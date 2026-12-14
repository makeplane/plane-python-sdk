"""Offline coverage for `WorkItems` (the flat depth-2 pattern), `WorkItemComments`
(the depth-3 exemplar: `slug, project, work_item` leading parameters), and the other
seven work-item children on the same depth-3 shape. The children are constructed
directly rather than through `work_items.attachments` -- a resource's methods work
identically either way now that `V2Resource.__init__` binds no scope, and the tree
wiring itself is proved by `tests/v2/test_tree.py`."""

import json
from urllib.parse import parse_qs, urlsplit

import pytest
import responses
from pydantic import ValidationError

from plane import PlaneClient
from plane.api.v2 import PlaneAPIError, V2Namespace
from plane.api.v2._kernel.errors import FieldNotRequested
from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.work_items import WorkItems
from plane.api.v2.work_items.activities import WorkItemActivities
from plane.api.v2.work_items.attachments import WorkItemAttachments
from plane.api.v2.work_items.dependencies import WorkItemDependencies
from plane.api.v2.work_items.links import WorkItemLinks
from plane.api.v2.work_items.relation_entries import WorkItemRelationEntries
from plane.api.v2.work_items.relations import WorkItemRelations
from plane.api.v2.work_items.subscribers import WorkItemSubscribersResource
from plane.api.v2.work_items.worklogs import WorkItemWorklogs
from plane.config import Configuration
from plane.errors import PlaneError
from plane.models.v2.work_items import (
    CreateWorkItem,
    CreateWorkItemAttachment,
    CreateWorkItemComment,
    CreateWorkItemLink,
    CreateWorkItemWorklog,
    UpdateWorkItem,
    UpdateWorkItemComment,
    UpdateWorkItemLink,
    UpdateWorkItemSubscribers,
    UpdateWorkItemWorklog,
    WorkItemAttachment,
    WorkItemAttachmentConfirm,
    WorkItemDependencyCreate,
    WorkItemRelationCreate,
    WorkItemRelationEntryCreate,
)

BASE = "https://api.example.com/api/v2/workspaces/acme/projects/ENG/work-items"


@pytest.fixture
def work_items(config: Configuration) -> WorkItems:
    return WorkItems(V2Transport(config))


# -- CRUD -------------------------------------------------------------------


@pytest.mark.parametrize(
    "field",
    [
        "archived_at",
        "completed_at",
        "name",
        "start_date",
        "state_group",
        "target_date",
    ],
)
@pytest.mark.parametrize("descending", [False, True])
@responses.activate
def test_list_sends_documented_v2_order_by(work_items, field, descending) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})
    order_by = f"-{field}" if descending else field

    work_items.list("acme", "ENG", order_by=order_by)

    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {"order_by": [order_by]}


@responses.activate
def test_list_sends_pql_and_archive_filter(work_items) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})
    pql = '(priority = "urgent" OR priority = "high") AND NOT priority = "high"'
    work_items.list("acme", "ENG", pql=pql, archived="only")
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "archived": ["only"],
        "pql": [pql],
    }


@responses.activate
def test_custom_field_clear_preserves_nested_null_and_omits_other_properties(work_items: WorkItems):
    responses.patch(f"{BASE}/ENG-1/", json={"id": "wi-1"})
    work_items.update(
        "acme", "ENG", "ENG-1", UpdateWorkItem(custom_fields={"notes": None}), fields=["id"]
    )
    assert json.loads(responses.calls[0].request.body) == {"custom_fields": {"notes": None}}


@responses.activate
def test_custom_field_rows_are_opt_in_and_can_be_resolved_by_uuid_or_name(work_items: WorkItems):
    field_id = "34a54c21-5915-4f86-a4d1-0586a214d400"
    responses.get(
        f"{BASE}/ENG-1/",
        json={
            "id": "wi-1",
            "custom_fields": {
                "check": {
                    "id": field_id,
                    "value": False,
                    "value_detail": None,
                    "value_type": "BOOLEAN",
                    "rows": [
                        {"id": "row-1", "value": False, "created_at": "old", "updated_at": "new"}
                    ],
                }
            },
        },
    )
    row = work_items.retrieve(
        "acme", "ENG", "ENG-1", fields=["id", "custom_fields"], include_custom_field_rows=True
    )
    assert "include_custom_field_rows=true" in responses.calls[0].request.url
    field = row.get_custom_field("check")
    assert field == row.get_custom_field(field_id.upper())
    assert field.rows[0].value is False
    assert row.get_custom_field("missing") is None


@responses.activate
def test_list_work_items(work_items: WorkItems) -> None:
    responses.get(
        f"{BASE}/",
        json={
            "data": [{"id": "1", "name": "Fix bug", "identifier": "ENG-1"}],
            "pagination": {"style": "offset"},
            "total_count": 1,
        },
    )

    page = work_items.list("acme", "ENG")

    assert page.total_count == 1
    assert page.data[0].identifier == "ENG-1"


@responses.activate
def test_list_passes_expand_and_filters(work_items: WorkItems) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    work_items.list("acme", "ENG", expand=["state", "labels"], priority="urgent")

    query = responses.calls[0].request.url
    assert "expand=state%2Clabels" in query
    assert "priority=urgent" in query


def test_list_rejects_unknown_expand_before_the_request(work_items: WorkItems) -> None:
    with pytest.raises(ValueError, match="bogus"):
        work_items.list("acme", "ENG", expand=["bogus"])


@responses.activate
def test_retrieve_work_item_navigates_to_comments(work_items: WorkItems) -> None:
    responses.get(f"{BASE}/wi-1/", json={"id": "wi-1", "name": "Fix bug"})

    row = work_items.retrieve("acme", "ENG", "wi-1")

    assert row.id == "wi-1"
    assert row.comments._ids == ("acme", "ENG", "wi-1")


@responses.activate
def test_create_prefers_readable_fields(work_items: WorkItems) -> None:
    responses.post(f"{BASE}/", json={"id": "wi-1", "name": "Fix bug"}, status=201)

    work_items.create(
        "acme",
        "ENG",
        CreateWorkItem(name="Fix bug", state="Todo", labels=["bug"], assignees=["a@b.com"]),
    )

    body = json.loads(responses.calls[0].request.body)
    assert body == {
        "name": "Fix bug",
        "state": "Todo",
        "labels": ["bug"],
        "assignees": ["a@b.com"],
    }


@responses.activate
def test_update_uses_patch(work_items: WorkItems) -> None:
    responses.patch(f"{BASE}/wi-1/", json={"id": "wi-1", "name": "Renamed"})

    updated = work_items.update("acme", "ENG", "wi-1", UpdateWorkItem(name="Renamed"))

    assert updated.name == "Renamed"


@responses.activate
def test_delete_returns_none(work_items: WorkItems) -> None:
    responses.delete(f"{BASE}/wi-1/", status=204)

    assert work_items.delete("acme", "ENG", "wi-1") is None


@responses.activate
def test_upsert(work_items: WorkItems) -> None:
    responses.post(f"{BASE}/upsert/", json={"id": "wi-1", "name": "Fix bug"})

    assert work_items.upsert("acme", "ENG", CreateWorkItem(name="Fix bug")).id == "wi-1"


@responses.activate
def test_bulk_create(work_items: WorkItems) -> None:
    responses.post(
        f"{BASE}/bulk-create/",
        json={
            "results": [{"index": 0, "result": "created", "id": "1"}],
            "succeeded": 1,
            "failed": 0,
        },
    )

    result = work_items.bulk_create("acme", "ENG", [CreateWorkItem(name="A")])

    assert result.succeeded == 1


@responses.activate
def test_bulk_update(work_items: WorkItems) -> None:
    responses.post(
        f"{BASE}/bulk-update/",
        json={
            "results": [{"index": 0, "result": "updated", "id": "1"}],
            "succeeded": 1,
            "failed": 0,
        },
    )

    result = work_items.bulk_update("acme", "ENG", [{"id": "1", "name": "B"}])

    assert result.succeeded == 1


@responses.activate
def test_bulk_delete(work_items: WorkItems) -> None:
    responses.post(
        f"{BASE}/bulk-delete/",
        json={
            "results": [{"index": 0, "result": "deleted", "id": "1"}],
            "succeeded": 1,
            "failed": 0,
        },
    )

    result = work_items.bulk_delete("acme", "ENG", ["1"])

    assert result.succeeded == 1


# -- archive/unarchive (_action) ------------------------------------------------


@responses.activate
def test_archive_posts_to_archive_sub_path_and_returns_the_row(work_items: WorkItems) -> None:
    responses.post(
        f"{BASE}/wi-1/archive/", json={"id": "wi-1", "archived_at": "2026-01-01T00:00:00Z"}
    )

    row = work_items.archive("acme", "ENG", "wi-1")

    assert row.id == "wi-1"
    assert row.archived_at is not None


@responses.activate
def test_unarchive_posts_to_unarchive_sub_path(work_items: WorkItems) -> None:
    responses.post(f"{BASE}/wi-1/unarchive/", json={"id": "wi-1", "archived_at": None})

    row = work_items.unarchive("acme", "ENG", "wi-1")

    assert row.id == "wi-1"
    assert row.archived_at is None


# -- Sub-resource: comments (depth-3 exemplar) -----------------------------------


@responses.activate
def test_comments_crud(work_items: WorkItems) -> None:
    responses.get(
        f"{BASE}/wi-1/comments/",
        json={
            "data": [{"id": "c1", "comment_html": "<p>hi</p>"}],
            "pagination": {"style": "offset"},
        },
    )
    responses.post(
        f"{BASE}/wi-1/comments/", json={"id": "c1", "comment_html": "<p>hi</p>"}, status=201
    )
    responses.get(f"{BASE}/wi-1/comments/c1/", json={"id": "c1", "comment_html": "<p>hi</p>"})
    responses.patch(f"{BASE}/wi-1/comments/c1/", json={"id": "c1", "comment_html": "<p>bye</p>"})
    responses.delete(f"{BASE}/wi-1/comments/c1/", status=204)

    page = work_items.comments.list("acme", "ENG", "wi-1")
    assert page.data[0].id == "c1"

    created = work_items.comments.create(
        "acme", "ENG", "wi-1", CreateWorkItemComment(comment_html="<p>hi</p>")
    )
    assert created.id == "c1"

    fetched = work_items.comments.retrieve("acme", "ENG", "wi-1", "c1")
    assert fetched.id == "c1"

    updated = work_items.comments.update(
        "acme", "ENG", "wi-1", "c1", UpdateWorkItemComment(comment_html="<p>bye</p>")
    )
    assert updated.comment_html == "<p>bye</p>"

    assert work_items.comments.delete("acme", "ENG", "wi-1", "c1") is None


@responses.activate
def test_comments_upsert(work_items: WorkItems) -> None:
    responses.post(f"{BASE}/wi-1/comments/upsert/", json={"id": "c1", "comment_html": "<p>hi</p>"})

    result = work_items.comments.upsert(
        "acme", "ENG", "wi-1", CreateWorkItemComment(comment_html="<p>hi</p>")
    )

    assert result.id == "c1"


@responses.activate
def test_comments_filter_and_expand_by_agent_run(work_items: WorkItems) -> None:
    """A comment that started an agent run carries `agent_run_id`; `?agent_run_id=` finds
    it, and `expand=["agent_run"]` inlines the run's id, status and agent."""
    responses.get(
        f"{BASE}/wi-1/comments/",
        json={
            "data": [
                {
                    "id": "c1",
                    "agent_run_id": "r1",
                    "agent_run": {
                        "id": "r1",
                        "status": "awaiting",
                        "agent_user_id": "bot-1",
                        "native_agent_id": None,
                    },
                }
            ],
            "pagination": {"style": "offset"},
        },
    )

    page = work_items.comments.list(
        "acme",
        "ENG",
        "wi-1",
        agent_run_id="r1",
        expand=["actor", "agent_run"],
        fields=["id", "agent_run_id"],
    )

    query = responses.calls[0].request.url.split("?", 1)[1]
    assert "agent_run_id=r1" in query
    assert "expand=actor%2Cagent_run" in query
    assert "fields=id%2Cagent_run_id" in query
    comment = page.data[0]
    assert comment.agent_run_id == "r1"
    assert comment.agent_run is not None
    assert (comment.agent_run.status, comment.agent_run.agent_user_id) == ("awaiting", "bot-1")


@responses.activate
def test_a_comment_without_a_run_reads_agent_run_id_as_none(work_items: WorkItems) -> None:
    responses.get(f"{BASE}/wi-1/comments/c2/", json={"id": "c2", "agent_run_id": None})

    comment = work_items.comments.retrieve("acme", "ENG", "wi-1", "c2", expand=["agent_run"])

    assert comment.agent_run_id is None
    assert comment.agent_run is None


def test_comments_reject_an_expand_the_golden_does_not_offer(work_items: WorkItems) -> None:
    with pytest.raises(ValueError, match="Unknown expand"):
        work_items.comments.list("acme", "ENG", "wi-1", expand=["agent_runs"])


@responses.activate
def test_comments_have_their_own_bulk_operations(work_items: WorkItems) -> None:
    """Comments' bulk ops (`work_item_comments_bulk_*`) are distinct operationIds
    from the parent work item's own bulk ops -- this hits the comments sub-path,
    not the work-items one."""
    responses.post(
        f"{BASE}/wi-1/comments/bulk-create/",
        json={
            "results": [{"index": 0, "result": "created", "id": "c1"}],
            "succeeded": 1,
            "failed": 0,
        },
    )

    result = work_items.comments.bulk_create(
        "acme", "ENG", "wi-1", [CreateWorkItemComment(comment_html="<p>hi</p>")]
    )

    assert result.succeeded == 1
    assert "/comments/bulk-create/" in responses.calls[0].request.url


@responses.activate
def test_comments_take_three_path_ids(config: Configuration) -> None:
    responses.get(
        f"{BASE}/ENG-12/comments/",
        json={"data": [{"id": "c1"}], "pagination": {"style": "offset"}, "total_count": 1},
    )

    page = V2Namespace(config).workspaces.projects.work_items.comments.list("acme", "ENG", "ENG-12")

    assert page.data[0].id == "c1"


@responses.activate
def test_fetched_work_item_reaches_comments_with_no_ids_repeated(
    config: Configuration,
) -> None:
    responses.get(f"{BASE}/ENG-12/", json={"id": "w1", "sequence_id": 12})
    responses.get(
        f"{BASE}/w1/comments/",
        json={"data": [], "pagination": {"style": "offset"}, "total_count": 0},
    )

    work_item = V2Namespace(config).workspaces.projects.work_items.retrieve("acme", "ENG", "ENG-12")
    work_item.comments.list()

    assert responses.calls[1].request.url == f"{BASE}/w1/comments/"


# -- `fields=` must reach `Loaded.build`, not just `Loaded` unit tests -----------
# (regression: `_load` forgot to forward it, so every field read as `None`
# instead of raising for a field never requested from a sparse response)


@responses.activate
def test_retrieve_with_fields_raises_on_an_unrequested_field(work_items: WorkItems) -> None:
    responses.get(f"{BASE}/wi-1/", json={"id": "wi-1"})

    row = work_items.retrieve("acme", "ENG", "wi-1", fields=["id"])

    assert len(row._present) == 1
    with pytest.raises(FieldNotRequested, match="name"):
        _ = row.name


@responses.activate
def test_list_with_fields_raises_on_an_unrequested_field_for_a_page_row(
    work_items: WorkItems,
) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "wi-1"}], "pagination": {"style": "offset"}, "total_count": 1},
    )

    page = work_items.list("acme", "ENG", fields=["id"])
    row = page.data[0]

    assert len(row._present) == 1
    with pytest.raises(FieldNotRequested, match="name"):
        _ = row.name


@responses.activate
def test_retrieve_with_fields_reads_a_requested_but_null_field_as_none(
    work_items: WorkItems,
) -> None:
    responses.get(f"{BASE}/wi-1/", json={"id": "wi-1", "name": None})

    row = work_items.retrieve("acme", "ENG", "wi-1", fields=["id", "name"])

    assert row.name is None


# -- `iterate`/`update`/`upsert` must return navigable rows too, like `retrieve`/
# `create`/`list` -- a caller who switches from `list` to `iterate` to page
# through results must not silently lose navigation.


@responses.activate
def test_iterate_yields_navigable_rows(work_items: WorkItems) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "wi-1"}], "pagination": {"style": "offset"}},
    )
    responses.get(
        f"{BASE}/wi-1/comments/",
        json={"data": [], "pagination": {"style": "offset"}, "total_count": 0},
    )

    row = next(iter(work_items.iterate("acme", "ENG")))
    row.comments.list()

    assert responses.calls[-1].request.url == f"{BASE}/wi-1/comments/"


@responses.activate
def test_iterate_is_lazy_and_costs_exactly_one_request_for_one_row(
    work_items: WorkItems,
) -> None:
    """Two pages are on offer and only one row is taken, so an eager implementation
    would show up as a second request. Mocking a single page -- as this test used to
    -- cannot tell the two apart: `has_more`/`next` would be exhausted either way."""
    responses.get(
        f"{BASE}/",
        json={
            "data": [{"id": "wi-1"}, {"id": "wi-2"}],
            "pagination": {"style": "offset"},
            "next": 2,
        },
    )
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "wi-3"}], "pagination": {"style": "offset"}, "next": None},
    )

    rows = work_items.iterate("acme", "ENG")
    first = next(iter(rows))

    assert first.id == "wi-1"
    assert len(responses.calls) == 1

    # The second page arrives only once the generator is driven past the first.
    assert [row.id for row in rows] == ["wi-2", "wi-3"]
    assert len(responses.calls) == 2


@responses.activate
def test_iterate_with_fields_raises_on_an_unrequested_field(work_items: WorkItems) -> None:
    """`fields=` must survive the trip through the generator, not just through `list`."""
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "wi-1"}], "pagination": {"style": "offset"}},
    )

    row = next(iter(work_items.iterate("acme", "ENG", fields=["id"])))

    assert len(row._present) == 1
    with pytest.raises(FieldNotRequested, match="name"):
        _ = row.name


@responses.activate
def test_update_returns_a_navigable_row(work_items: WorkItems) -> None:
    responses.patch(f"{BASE}/wi-1/", json={"id": "wi-1", "name": "Renamed"})
    responses.get(
        f"{BASE}/wi-1/comments/",
        json={"data": [], "pagination": {"style": "offset"}, "total_count": 0},
    )

    row = work_items.update("acme", "ENG", "wi-1", UpdateWorkItem(name="Renamed"))
    row.comments.list()

    assert row.name == "Renamed"
    assert responses.calls[-1].request.url == f"{BASE}/wi-1/comments/"


# -- The other six work-item children, on the same depth-3 shape ------------------


@pytest.fixture
def activities(config: Configuration) -> WorkItemActivities:
    return WorkItemActivities(V2Transport(config))


@pytest.fixture
def attachments(config: Configuration) -> WorkItemAttachments:
    return WorkItemAttachments(V2Transport(config))


@pytest.fixture
def links(config: Configuration) -> WorkItemLinks:
    return WorkItemLinks(V2Transport(config))


@pytest.fixture
def relations(config: Configuration) -> WorkItemRelations:
    return WorkItemRelations(V2Transport(config))


@pytest.fixture
def dependencies(config: Configuration) -> WorkItemDependencies:
    return WorkItemDependencies(V2Transport(config))


@pytest.fixture
def subscribers(config: Configuration) -> WorkItemSubscribersResource:
    return WorkItemSubscribersResource(V2Transport(config))


@pytest.fixture
def worklogs(config: Configuration) -> WorkItemWorklogs:
    return WorkItemWorklogs(V2Transport(config))


@responses.activate
def test_activities_list_and_retrieve_take_three_ids(activities: WorkItemActivities) -> None:
    responses.get(
        f"{BASE}/w1/activities/",
        json={"data": [{"id": "a1"}], "pagination": {"style": "offset"}, "total_count": 1},
    )
    responses.get(f"{BASE}/w1/activities/a1/", json={"id": "a1", "field": "state"})

    page = activities.list("acme", "ENG", "w1")
    assert page.data[0].id == "a1"
    assert responses.calls[0].request.url == f"{BASE}/w1/activities/"

    row = activities.retrieve("acme", "ENG", "w1", "a1")
    assert row.field == "state"
    assert responses.calls[1].request.url == f"{BASE}/w1/activities/a1/"


@responses.activate
def test_attachments_crud_takes_three_leading_ids(attachments: WorkItemAttachments) -> None:
    responses.get(
        f"{BASE}/w1/attachments/",
        json={"data": [{"id": "att1"}], "pagination": {"style": "offset"}, "total_count": 1},
    )
    responses.get(f"{BASE}/w1/attachments/att1/", json={"id": "att1", "name": "spec.pdf"})
    responses.post(
        f"{BASE}/w1/attachments/",
        json={
            "asset_id": "asset-1",
            "asset_url": "https://uploads.example.com/asset-1",
            "upload_data": {"url": "https://uploads.example.com/", "fields": {}},
            "attachment": {"id": "att1", "name": "spec.pdf"},
        },
        status=201,
    )
    responses.patch(f"{BASE}/w1/attachments/att1/", json={"id": "att1", "is_uploaded": True})
    responses.delete(f"{BASE}/w1/attachments/att1/", status=204)

    page = attachments.list("acme", "ENG", "w1")
    assert page.data[0].id == "att1"
    assert responses.calls[0].request.url == f"{BASE}/w1/attachments/"

    fetched = attachments.retrieve("acme", "ENG", "w1", "att1")
    assert fetched.name == "spec.pdf"
    assert responses.calls[1].request.url == f"{BASE}/w1/attachments/att1/"

    created = attachments.create(
        "acme", "ENG", "w1", CreateWorkItemAttachment(name="spec.pdf", size=100)
    )
    assert created.asset_id == "asset-1"
    assert responses.calls[2].request.url == f"{BASE}/w1/attachments/"

    updated = attachments.update(
        "acme", "ENG", "w1", "att1", WorkItemAttachmentConfirm(is_uploaded=True)
    )
    assert updated.is_uploaded is True
    assert responses.calls[3].request.url == f"{BASE}/w1/attachments/att1/"

    assert attachments.delete("acme", "ENG", "w1", "att1") is None
    assert responses.calls[4].request.url == f"{BASE}/w1/attachments/att1/"


@pytest.mark.parametrize("storage_status", [204, 307, 403])
@responses.activate
def test_upload_from_bytes_confirms_only_after_storage_succeeds(storage_status: int) -> None:
    client = PlaneClient(base_url="https://api.example.com", api_key="plane-secret")
    attachments = client.v2.workspaces.projects.work_items.attachments
    attachments.transport.session.cookies.set("sessionid", "plane-session")
    api_url = f"{BASE}/w1/attachments/"
    storage = "https://uploads.example.com/"
    responses.post(
        api_url,
        json={
            "asset_id": "att1",
            "asset_url": "https://plane.example.test/asset",
            "upload_data": {"url": storage, "fields": {"key": "signed-object"}},
            "attachment": {"id": "att1", "is_uploaded": False},
        },
    )
    responses.post(storage, status=storage_status)
    if storage_status == 204:
        responses.patch(f"{api_url}att1/", json={"id": "att1", "is_uploaded": True})

    def upload() -> WorkItemAttachment:
        return attachments.upload_from_bytes(
            "acme",
            "ENG",
            "w1",
            file_bytes=b"fixture bytes",
            name="fixture.txt",
            content_type="text/plain",
        )

    if storage_status == 204:
        assert upload().is_uploaded is True
        assert json.loads(responses.calls[2].request.body) == {"is_uploaded": True}
    else:
        with pytest.raises(PlaneError, match=f"HTTP {storage_status}"):
            upload()
        assert len(responses.calls) == 2
    storage_request = responses.calls[1].request
    assert "X-API-Key" not in storage_request.headers
    assert "Authorization" not in storage_request.headers
    assert "Cookie" not in storage_request.headers
    assert b"signed-object" in storage_request.body
    assert b"fixture bytes" in storage_request.body


ATTACHMENT_DOWNLOAD = f"{BASE}/w1/attachments/att1/download/"
STORAGE_URL = "https://api.example.com/bucket/fixture.txt?signature=test"


@responses.activate
@pytest.mark.parametrize(
    ("credentials", "header", "value"),
    [
        ({"api_key": "key"}, "X-Api-Key", "key"),
        ({"access_token": "token"}, "Authorization", "Bearer token"),
    ],
)
def test_attachment_download_separates_plane_and_storage_requests(
    credentials: dict[str, str], header: str, value: str
) -> None:
    client = PlaneClient(base_url="https://api.example.com", **credentials)
    attachments = client.v2.workspaces.projects.work_items.attachments
    attachments.transport.session.cookies.set("sessionid", "plane-session")
    redirect = responses.get(ATTACHMENT_DOWNLOAD, status=302, headers={"Location": STORAGE_URL})
    storage = responses.get(STORAGE_URL, body=b"fixture bytes")

    args = ("acme", "ENG", "w1", "att1")
    assert attachments.get_download_url(*args) == STORAGE_URL
    assert redirect.call_count == 1
    assert storage.call_count == 0

    assert attachments.download(*args, max_bytes=13) == b"fixture bytes"
    assert redirect.call_count == 2
    assert storage.call_count == 1
    for call in redirect.calls:
        assert call.request.headers[header] == value
        assert call.request.headers["Cookie"] == "sessionid=plane-session"
    assert {"x-api-key", "authorization", "cookie"}.isdisjoint(
        name.lower() for name in storage.calls[0].request.headers
    )


@responses.activate
@pytest.mark.parametrize("status", [401, 403, 404, 500])
def test_attachment_download_uses_v2_problem_errors(
    attachments: WorkItemAttachments, status: int
) -> None:
    responses.get(
        ATTACHMENT_DOWNLOAD,
        status=status,
        json={"status": status, "code": "fixture_error", "detail": "Download unavailable."},
        content_type="application/problem+json",
    )

    with pytest.raises(PlaneAPIError, match="Download unavailable") as error:
        attachments.download("acme", "ENG", "w1", "att1")
    assert error.value.status == status
    assert error.value.code == "fixture_error"
    assert len(responses.calls) == 1


@responses.activate
@pytest.mark.parametrize(
    ("status", "location", "message"),
    [
        (302, None, "missing the Location"),
        (302, "None", "Invalid download redirect"),
        (302, "ftp://storage.example.com/file", "Invalid download redirect"),
        (302, "https://[broken/file", "Invalid download redirect"),
        (302, "https://storage.example.com:bad/file", "Invalid download redirect"),
        (302, "https://user:pass@storage.example.com/file", "Invalid download redirect"),
        (200, None, "Expected a download redirect"),
    ],
)
def test_attachment_download_rejects_unusable_redirect(
    attachments: WorkItemAttachments, status: int, location: str | None, message: str
) -> None:
    headers = {} if location is None else {"Location": location}
    responses.get(ATTACHMENT_DOWNLOAD, status=status, headers=headers)
    with pytest.raises(PlaneError, match=message):
        attachments.get_download_url("acme", "ENG", "w1", "att1")
    assert len(responses.calls) == 1


@responses.activate
@pytest.mark.parametrize(
    ("storage_status", "message"),
    [
        (200, "exceeds the 3 byte limit"),
        (302, "storage returned HTTP 302"),
        (503, "storage returned HTTP 503"),
    ],
)
def test_attachment_download_rejects_storage_errors_and_over_limit_body(
    attachments: WorkItemAttachments, storage_status: int, message: str
) -> None:
    responses.get(ATTACHMENT_DOWNLOAD, status=302, headers={"Location": STORAGE_URL})
    responses.get(
        STORAGE_URL,
        status=storage_status,
        headers={"Location": "https://api.example.com/unexpected"},
        body=b"four",
    )
    with pytest.raises(PlaneError, match=message):
        attachments.download("acme", "ENG", "w1", "att1", max_bytes=3)
    assert len(responses.calls) == 2


DESCRIPTION_ASSET = f"{BASE}/w1/description-assets/img1/"


@responses.activate
@pytest.mark.parametrize(
    ("credentials", "header", "value"),
    [
        ({"api_key": "key"}, "X-Api-Key", "key"),
        ({"access_token": "token"}, "Authorization", "Bearer token"),
    ],
)
@pytest.mark.parametrize(
    "headers",
    [
        {"Content-Type": "Image/PNG; charset=binary"},
        {"Content-Type": "", "Content-Disposition": 'attachment; filename="example.png"'},
    ],
)
def test_description_asset_download_uses_a_separate_storage_request(
    credentials, header, value, headers
):
    client = PlaneClient(base_url="https://api.example.com", **credentials)
    items = client.v2.workspaces.projects.work_items
    items.transport.session.cookies.set("sessionid", "plane-session")
    api = responses.get(DESCRIPTION_ASSET, status=302, headers={"Location": STORAGE_URL})
    storage = responses.get(STORAGE_URL, body=b"fixture", headers=headers)

    result = items.download_description_asset(
        "acme", "ENG", "w1", "img1", max_bytes=7, allowed_content_types={"image/png"}
    )

    assert (result.data, result.content_type) == (b"fixture", "image/png")
    assert len(responses.calls) == 2
    assert api.calls[0].request.headers[header] == value
    assert api.calls[0].request.headers["Cookie"] == "sessionid=plane-session"
    assert {"x-api-key", "authorization", "cookie"}.isdisjoint(
        name.lower() for name in storage.calls[0].request.headers
    )


@responses.activate
@pytest.mark.parametrize("status", [403, 404, 500])
def test_description_asset_api_errors_preserve_problem_status(work_items, status):
    responses.get(
        DESCRIPTION_ASSET,
        status=status,
        json={"status": status, "code": "fixture_error", "detail": "Download unavailable."},
    )

    with pytest.raises(PlaneAPIError, match="Download unavailable") as error:
        work_items.download_description_asset("acme", "ENG", "w1", "img1")
    assert error.value.status == status
    assert len(responses.calls) == 1


@responses.activate
def test_missing_description_asset_location_prevents_a_storage_request(work_items):
    responses.get(DESCRIPTION_ASSET, status=302)

    with pytest.raises(PlaneError, match="missing the Location"):
        work_items.download_description_asset("acme", "ENG", "w1", "img1")
    assert len(responses.calls) == 1


@responses.activate
@pytest.mark.parametrize(
    ("status", "media_type", "message"),
    [
        (200, "image/svg+xml", "Unsupported content type"),
        (200, "image/png", "exceeds the 3 byte limit"),
        (302, "image/png", "storage returned HTTP 302"),
        (503, "image/png", "storage returned HTTP 503"),
    ],
)
def test_description_asset_storage_errors_and_limits(work_items, status, media_type, message):
    responses.get(DESCRIPTION_ASSET, status=302, headers={"Location": STORAGE_URL})
    responses.get(
        STORAGE_URL,
        status=status,
        content_type=media_type,
        headers={"Location": "https://api.example.com/unexpected"},
        body=b"four",
    )

    with pytest.raises(PlaneError, match=message):
        work_items.download_description_asset(
            "acme", "ENG", "w1", "img1", max_bytes=3, allowed_content_types={"image/png"}
        )
    assert len(responses.calls) == 2


@responses.activate
def test_work_item_links_take_three_ids(links: WorkItemLinks) -> None:
    responses.get(
        f"{BASE}/w1/links/",
        json={"data": [{"id": "l1"}], "pagination": {"style": "offset"}, "total_count": 1},
    )

    page = links.list("acme", "ENG", "w1")

    assert page.data[0].id == "l1"
    assert responses.calls[0].request.url == f"{BASE}/w1/links/"


@responses.activate
def test_links_full_crud(links: WorkItemLinks) -> None:
    responses.get(f"{BASE}/w1/links/l1/", json={"id": "l1", "url": "https://a.example.com"})
    responses.post(
        f"{BASE}/w1/links/", json={"id": "l1", "url": "https://a.example.com"}, status=201
    )
    responses.patch(f"{BASE}/w1/links/l1/", json={"id": "l1", "url": "https://b.example.com"})
    responses.delete(f"{BASE}/w1/links/l1/", status=204)

    created = links.create("acme", "ENG", "w1", CreateWorkItemLink(url="https://a.example.com"))
    assert created.id == "l1"
    assert responses.calls[0].request.url == f"{BASE}/w1/links/"

    fetched = links.retrieve("acme", "ENG", "w1", "l1")
    assert fetched.url == "https://a.example.com"
    assert responses.calls[1].request.url == f"{BASE}/w1/links/l1/"

    updated = links.update(
        "acme", "ENG", "w1", "l1", UpdateWorkItemLink(url="https://b.example.com")
    )
    assert updated.url == "https://b.example.com"
    assert responses.calls[2].request.url == f"{BASE}/w1/links/l1/"

    assert links.delete("acme", "ENG", "w1", "l1") is None
    assert responses.calls[3].request.url == f"{BASE}/w1/links/l1/"


def test_relation_entry_create_requires_direction() -> None:
    with pytest.raises(ValidationError) as error:
        WorkItemRelationEntryCreate.model_validate(
            {
                "relation_definition_id": "rd1",
                "work_item_ids": ["w2"],
                "direction_label": "implemented by",
            }
        )

    assert error.value.errors()[0]["loc"] == ("direction",)
    assert error.value.errors()[0]["type"] == "missing"


@pytest.mark.parametrize("cursor_mode", [False, True])
@responses.activate
def test_relation_entries_use_standard_pages_and_ids(
    config: Configuration, cursor_mode: bool
) -> None:
    relations = WorkItemRelationEntries(V2Transport(config))
    url = f"{BASE}/w1/relation-entries/"
    row = {
        "id": "r1",
        "related_work_item_id": "w2",
        "relation_definition_id": "rd1",
        "direction": "inward",
        "direction_label": "implemented by",
        "created_at": "2026-09-07T12:00:00Z",
        "created_by_id": None,
    }
    pagination = (
        {"pagination": {"style": "cursor"}, "next_cursor": None, "has_more": False}
        if cursor_mode
        else {"pagination": {"style": "offset"}, "total_count": 3, "next": 2, "previous": None}
    )
    responses.get(url, json={"data": [row], **pagination})
    responses.get(url + "r1/", json=row)
    responses.post(url, json=[row], status=201)
    responses.delete(url + "r1/", status=204)

    query = {"paginate": "cursor", "cursor": "next-page"} if cursor_mode else {"offset": 1}
    page = relations.list(
        "acme",
        "ENG",
        "w1",
        related_work_item_id="w2",
        relation_definition_id="rd1",
        direction="inward",
        **query,
    )
    assert page.data[0].id == "r1"
    assert page.data[0].direction_label == "implemented by"
    assert page.pagination.style == ("cursor" if cursor_mode else "offset")
    assert responses.calls[0].request.params == {
        "related_work_item_id": "w2",
        "relation_definition_id": "rd1",
        "direction": "inward",
        **{name: str(value) for name, value in query.items()},
    }
    assert relations.retrieve("acme", "ENG", "w1", "r1").related_work_item_id == "w2"
    data = WorkItemRelationEntryCreate(
        direction="inward",
        relation_definition_id="rd1",
        work_item_ids=["w2"],
    )
    assert relations.create("acme", "ENG", "w1", data)[0].id == "r1"
    assert json.loads(responses.calls[2].request.body) == {
        "relation_definition_id": "rd1",
        "work_item_ids": ["w2"],
        "direction": "inward",
    }
    assert relations.delete("acme", "ENG", "w1", "r1") is None
    assert [call.request.url.split("?")[0] for call in responses.calls] == [
        url,
        url + "r1/",
        url,
        url + "r1/",
    ]


@responses.activate
def test_dependencies_keep_grouped_responses_and_pair_delete(
    dependencies: WorkItemDependencies,
) -> None:
    url = f"{BASE}/w1/dependencies/"
    grouped = {"blocking": ["w2"]}
    responses.get(url, json=grouped)
    responses.post(url, json=grouped, status=201)
    responses.delete(url + "w2/", status=204)

    assert dependencies.list("acme", "ENG", "w1").blocking == ["w2"]
    data = WorkItemDependencyCreate(relation_type="blocking", work_item_ids=["w2"])
    assert dependencies.create("acme", "ENG", "w1", data).blocking == ["w2"]
    dependencies.delete("acme", "ENG", "w1", "w2")
    assert [(call.request.method, call.request.url) for call in responses.calls] == [
        ("GET", url),
        ("POST", url),
        ("DELETE", url + "w2/"),
    ]
    assert json.loads(responses.calls[1].request.body) == data.model_dump()


@responses.activate
def test_relations_keep_grouped_responses_and_label_directions(
    relations: WorkItemRelations,
) -> None:
    url = f"{BASE}/w1/relations/"
    grouped = {"implements": ["w2"], "implemented by": []}
    responses.get(url, json=grouped)
    responses.post(url, json=grouped, status=201)
    responses.delete(url + "w2/", status=204)

    assert relations.list("acme", "ENG", "w1").model_dump() == grouped
    data = WorkItemRelationCreate(
        direction="implements", relation_definition_id="rd1", work_item_ids=["w2"]
    )
    assert relations.create("acme", "ENG", "w1", data).model_dump() == grouped
    relations.delete("acme", "ENG", "w1", "w2")
    assert [(call.request.method, call.request.url) for call in responses.calls] == [
        ("GET", url),
        ("POST", url),
        ("DELETE", url + "w2/"),
    ]
    assert json.loads(responses.calls[1].request.body) == data.model_dump()


@responses.activate
def test_subscribers_retrieve_and_update_hit_the_singleton_url(
    subscribers: WorkItemSubscribersResource,
) -> None:
    responses.get(f"{BASE}/w1/subscribers/", json={"subscriber_ids": ["u1"]})
    responses.patch(f"{BASE}/w1/subscribers/", json={"subscriber_ids": ["u2"]})

    assert subscribers.retrieve("acme", "ENG", "w1").subscriber_ids == ["u1"]
    assert responses.calls[0].request.url == f"{BASE}/w1/subscribers/"

    updated = subscribers.update(
        "acme", "ENG", "w1", UpdateWorkItemSubscribers(add=["u2"], remove=["u1"])
    )
    assert updated.subscriber_ids == ["u2"]
    assert responses.calls[1].request.method == "PATCH"
    assert json.loads(responses.calls[1].request.body) == {"add": ["u2"], "remove": ["u1"]}


@responses.activate
def test_subscribers_by_identifier_need_no_project(
    subscribers: WorkItemSubscribersResource,
) -> None:
    url = "https://api.example.com/api/v2/workspaces/acme/work-items/ENG-12/subscribers/"
    responses.get(url, json={"subscriber_ids": ["u1"]})
    responses.patch(url, json={"subscriber_ids": []})

    assert subscribers.retrieve_by_identifier("acme", "ENG-12").subscriber_ids == ["u1"]
    removed = subscribers.update_by_identifier(
        "acme", "ENG-12", UpdateWorkItemSubscribers(remove=["u1"])
    )
    assert removed.subscriber_ids == []
    assert [call.request.url for call in responses.calls] == [url, url]
    assert json.loads(responses.calls[1].request.body) == {"remove": ["u1"]}


@responses.activate
def test_worklogs_full_crud_with_expand(worklogs: WorkItemWorklogs) -> None:
    responses.get(
        f"{BASE}/w1/worklogs/",
        json={"data": [{"id": "wl1"}], "pagination": {"style": "offset"}, "total_count": 1},
    )
    responses.post(f"{BASE}/w1/worklogs/", json={"id": "wl1", "duration": 60}, status=201)
    responses.get(f"{BASE}/w1/worklogs/wl1/", json={"id": "wl1", "duration": 60})
    responses.patch(f"{BASE}/w1/worklogs/wl1/", json={"id": "wl1", "duration": 90})
    responses.delete(f"{BASE}/w1/worklogs/wl1/", status=204)

    page = worklogs.list("acme", "ENG", "w1", expand=["logged_by"])
    assert page.data[0].id == "wl1"
    assert "expand=logged_by" in responses.calls[0].request.url

    created = worklogs.create("acme", "ENG", "w1", CreateWorkItemWorklog(duration=60))
    assert created.duration == 60
    assert responses.calls[1].request.url == f"{BASE}/w1/worklogs/"

    fetched = worklogs.retrieve("acme", "ENG", "w1", "wl1")
    assert fetched.duration == 60
    assert responses.calls[2].request.url == f"{BASE}/w1/worklogs/wl1/"

    updated = worklogs.update("acme", "ENG", "w1", "wl1", UpdateWorkItemWorklog(duration=90))
    assert updated.duration == 90
    assert responses.calls[3].request.url == f"{BASE}/w1/worklogs/wl1/"

    assert worklogs.delete("acme", "ENG", "w1", "wl1") is None
    assert responses.calls[4].request.url == f"{BASE}/w1/worklogs/wl1/"


# -- Presence follows the *response*, not the request ----------------------------
# (regression: `_present` was derived from the caller's `fields=`, so a partial row
# returned with no `fields=` in play -- which is what collection deferral does --
# marked every field present and read back as a silent `None`.)


@responses.activate
def test_retrieve_with_no_fields_argument_raises_for_a_field_the_server_omitted(
    work_items: WorkItems,
) -> None:
    responses.get(f"{BASE}/wi-1/", json={"id": "wi-1", "name": "Fix bug"})

    row = work_items.retrieve("acme", "ENG", "wi-1")

    assert row._present == frozenset({"id", "name"})
    with pytest.raises(FieldNotRequested, match="priority"):
        _ = row.priority


@responses.activate
def test_list_with_no_fields_argument_raises_for_a_deferred_field(
    work_items: WorkItems,
) -> None:
    """Collection deferral: the list route returns a narrower row than the detail
    route even though the caller passed no `fields=`."""
    responses.get(
        f"{BASE}/",
        json={
            "data": [{"id": "wi-1", "name": "Fix bug"}],
            "pagination": {"style": "offset"},
            "total_count": 1,
        },
    )

    row = work_items.list("acme", "ENG").data[0]

    assert row.name == "Fix bug"
    assert row._present == frozenset({"id", "name"})
    with pytest.raises(FieldNotRequested, match="state_id"):
        _ = row.state_id


@responses.activate
def test_a_field_the_server_returned_but_the_caller_narrowed_away_stays_hidden(
    work_items: WorkItems,
) -> None:
    responses.get(f"{BASE}/wi-1/", json={"id": "wi-1", "name": "Fix bug"})

    row = work_items.retrieve("acme", "ENG", "wi-1", fields=["id"])

    assert row._present == frozenset({"id"})
    with pytest.raises(FieldNotRequested, match="name"):
        _ = row.name


# -- Every method answering with a row of a navigable type returns the loaded form --


@responses.activate
def test_archive_returns_a_navigable_row(work_items: WorkItems) -> None:
    responses.post(
        f"{BASE}/wi-1/archive/", json={"id": "wi-1", "archived_at": "2026-01-01T00:00:00Z"}
    )
    responses.get(
        f"{BASE}/wi-1/comments/",
        json={"data": [], "pagination": {"style": "offset"}, "total_count": 0},
    )

    row = work_items.archive("acme", "ENG", "wi-1")
    row.comments.list()

    assert responses.calls[-1].request.url == f"{BASE}/wi-1/comments/"


@responses.activate
def test_unarchive_returns_a_navigable_row(work_items: WorkItems) -> None:
    responses.post(f"{BASE}/wi-1/unarchive/", json={"id": "wi-1", "archived_at": None})
    responses.get(
        f"{BASE}/wi-1/comments/",
        json={"data": [], "pagination": {"style": "offset"}, "total_count": 0},
    )

    row = work_items.unarchive("acme", "ENG", "wi-1")
    row.comments.list()

    assert responses.calls[-1].request.url == f"{BASE}/wi-1/comments/"


# -- A fetched work item reaches all seven children, not just comments -----------


@responses.activate
def test_fetched_work_item_reaches_every_child(config: Configuration) -> None:
    base = "https://api.example.com/api/v2/workspaces/acme/projects/ENG"
    responses.get(f"{base}/work-items/ENG-12/", json={"id": "w1", "sequence_id": 12})
    responses.get(
        f"{base}/work-items/w1/links/",
        json={"data": [], "pagination": {"style": "offset"}, "total_count": 0},
    )

    item = V2Namespace(config).workspaces.projects.work_items.retrieve("acme", "ENG", "ENG-12")
    item.links.list()

    assert responses.calls[1].request.url == f"{BASE}/w1/links/"
    for child in (
        "comments",
        "attachments",
        "links",
        "worklogs",
        "activities",
        "relations",
        "dependencies",
        "subscribers",
    ):
        assert hasattr(item, child), f"LoadedWorkItem is missing {child}"


@pytest.fixture(params=["project", "workspace"])
def pql_listing(config, request):
    workspaces = V2Namespace(config).workspaces
    if request.param == "workspace":
        return (
            workspaces.work_items.list,
            ("acme",),
            "https://api.example.com/api/v2/workspaces/acme/work-items/",
        )
    return workspaces.projects.work_items.list, ("acme", "ENG"), f"{BASE}/"


@responses.activate
def test_list_forwards_pql_without_response_marker(pql_listing):
    list_items, scope, url = pql_listing
    responses.get(url, json={"data": [], "pagination": {"style": "offset"}})
    assert list_items(*scope, pql='priority = "urgent"').data == []
    (call,) = responses.calls
    assert call.request.params == {"pql": 'priority = "urgent"'}


@responses.activate
def test_list_keeps_the_api_error_when_a_filter_request_fails(pql_listing):
    list_items, scope, url = pql_listing
    responses.get(url, status=400, json={"code": "invalid_request", "detail": "Invalid PQL."})

    with pytest.raises(PlaneAPIError, match="Invalid PQL") as error:
        list_items(*scope, pql="bad PQL")
    assert error.value.status_code == 400


@pytest.mark.parametrize("fields", [["id", "description_html"], "id, description_html"])
@pytest.mark.parametrize("expand", [["state"], "state"])
@responses.activate
def test_list_preserves_expansions_with_sparse_fields(work_items, fields, expand):
    responses.get(
        f"{BASE}/",
        json={
            "data": [
                {
                    "id": "1",
                    "description_html": "<p>Details</p>",
                    "state": {"id": "s", "name": "Todo"},
                }
            ],
            "pagination": {"style": "offset"},
        },
    )
    result = work_items.list(
        "acme",
        "ENG",
        fields=fields,
        expand=expand,
        pql='priority = "urgent"',
    )
    assert result.data[0].description_html == "<p>Details</p>"
    assert result.data[0].state["id"] == "s"


@pytest.mark.parametrize("workspace_scope", [False, True])
@responses.activate
def test_milestone_filters_and_membership_fields_serialize(config, workspace_scope):
    client = V2Namespace(config)
    work_items = (
        client.workspaces.work_items if workspace_scope else client.workspaces.projects.work_items
    )
    args = ("acme",) if workspace_scope else ("acme", "ENG")
    url = BASE.replace("/projects/ENG", "") if workspace_scope else BASE
    milestone = "49c2afcf-9154-59fa-9711-3903f81344cb"
    other = "40a48b6d-07fa-56be-92cd-328785c436e1"
    responses.get(
        f"{url}/",
        json={
            "data": [{"id": "one", "milestone_membership_id": "membership"}],
            "pagination": {"style": "offset"},
        },
    )
    for filters, expected in (
        ({"milestone_id": milestone}, {"milestone_id": [milestone]}),
        ({"milestone_id__in": [milestone, other]}, {"milestone_id__in": [f"{milestone},{other}"]}),
        ({"milestone_id__isnull": True}, {"milestone_id__isnull": ["true"]}),
        ({"milestone_id__isnull": False}, {"milestone_id__isnull": ["false"]}),
    ):
        page = work_items.list(*args, fields=["id", "milestone_membership_id"], **filters)
        assert page.data[0].milestone_membership_id == "membership"
        query = parse_qs(urlsplit(responses.calls[-1].request.url).query)
        assert query == {"fields": ["id,milestone_membership_id"], **expected}


@pytest.mark.parametrize("workspace_scope", [False, True])
@pytest.mark.parametrize(
    "selection",
    [
        ["completed_at"],
        ["updated_at"],
        ["estimate_point_id"],
        ["description_html"],
        ["completed_at", "updated_at", "estimate_point_id", "description_html"],
    ],
)
@responses.activate
def test_work_item_detail_projection(config, work_items, workspace_scope, selection):
    from datetime import datetime

    from plane.api.v2.work_items.workspace import WorkspaceWorkItems

    values = {
        "completed_at": "2026-12-12T02:00:00Z",
        "updated_at": "2026-12-12T02:30:00Z",
        "estimate_point_id": "point-id",
        "description_html": "<p>Saved</p>",
    }
    payload = {name: values[name] for name in selection}
    if workspace_scope:
        url = "https://api.example.com/api/v2/workspaces/acme/work-items/ENG-1/"
    else:
        url = f"{BASE}/work-item-id/"

    def respond(request):
        fields = parse_qs(urlsplit(request.url).query)["fields"][0].split(",")
        assert fields == selection
        return 200, {}, json.dumps({"id": "work-item-id", **payload})

    responses.add_callback(responses.GET, url, callback=respond, content_type="application/json")
    if workspace_scope:
        row = WorkspaceWorkItems(V2Transport(config)).retrieve_by_identifier(
            "acme", "ENG-1", fields=selection
        )
    else:
        row = work_items.retrieve("acme", "ENG", "work-item-id", fields=selection)
    assert row.id == "work-item-id"
    assert row.model_fields_set == {"id", *selection}
    assert len(responses.calls) == 1
    for name, value in payload.items():
        expected = value
        if name.endswith("_at"):
            expected = datetime.fromisoformat(value.removesuffix("Z") + "+00:00")
        assert getattr(row, name) == expected


@responses.activate
def test_retrieve_keeps_project_expand_with_sparse_fields(work_items: WorkItems) -> None:
    project = {"id": "p1", "name": "Private engineering", "identifier": "ENG", "logo_props": {}}
    responses.get(f"{BASE}/1/", json={"id": "1", "project_id": "p1", "project": project})
    row = work_items.retrieve("acme", "ENG", "1", fields=["project_id"], expand=["project"])
    assert row.project == project
    assert row.project_id == "p1"
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "fields": ["project_id"],
        "expand": ["project"],
    }


@responses.activate
def test_patch_distinguishes_explicit_null_zero_and_omission(work_items: WorkItems) -> None:
    responses.patch(f"{BASE}/1/", json={"id": "1"})
    work_items.update("acme", "ENG", "1", UpdateWorkItem(point=0, parent_id=None, label_ids=[]))
    assert json.loads(responses.calls[0].request.body) == {
        "point": 0,
        "parent_id": None,
        "label_ids": [],
    }


@pytest.mark.parametrize("delta_field", ["assignee_delta", "label_delta"])
@responses.activate
def test_sparse_relation_delta_uses_one_patch(work_items: WorkItems, delta_field: str) -> None:
    url = f"{BASE}/wi-1/"
    delta = {"add": ["id-1"], "remove": ["id-1"]}
    responses.patch(url, json={"id": "wi-1"})
    row = work_items.update(
        "acme",
        "ENG",
        "wi-1",
        UpdateWorkItem.model_validate({delta_field: delta, "parent_id": None}),
        fields=["id"],
    )
    assert row.id == "wi-1"
    assert len(responses.calls) == 1
    assert responses.calls[0].request.params == {"fields": "id"}
    assert json.loads(responses.calls[0].request.body) == {delta_field: delta, "parent_id": None}


@responses.activate
def test_bulk_relation_delta_uses_standard_bulk_update(work_items: WorkItems) -> None:
    url = f"{BASE}/bulk-update/"
    items = [{"id": "wi-1", "label_delta": {"add": ["label-1"]}, "parent_id": None}]
    responses.post(url, json={"results": []})

    work_items.bulk_update("acme", "ENG", items, all_or_none=True)

    (call,) = responses.calls
    assert (call.request.method, call.request.url) == ("POST", url)
    assert json.loads(call.request.body) == {"items": items, "all_or_none": True}


def test_custom_field_multi_omission_is_distinct_from_false():
    from plane.models.v2.work_items import WorkItemCustomField

    payload = {"id": "prop", "value": "value"}
    assert WorkItemCustomField.model_validate(payload).is_multi is None
    assert WorkItemCustomField.model_validate({**payload, "is_multi": False}).is_multi is False
