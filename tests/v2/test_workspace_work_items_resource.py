"""Offline coverage for `WorkspaceWorkItems`; carries `retrieve_by_identifier`, fetching a work
item by its human-readable key with no project id."""

from collections.abc import Sequence
from urllib.parse import parse_qs, urlsplit

import pytest
import responses

from plane import PlaneClient
from plane.api.v2._generated.constants import WorkItemsListFilters, WorkspaceWorkItemsListFilters
from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.work_items.workspace import WorkspaceWorkItems
from plane.config import Configuration

BASE = "https://api.example.com/api/v2/workspaces/acme/work-items"


@pytest.fixture
def workspace_work_items(config: Configuration) -> WorkspaceWorkItems:
    return WorkspaceWorkItems(V2Transport(config))


@pytest.mark.parametrize(
    "field",
    [
        "archived_at",
        "completed_at",
        "name",
        "start_date",
        "state__group",
        "state__name",
        "target_date",
    ],
)
@pytest.mark.parametrize("descending", [False, True])
@responses.activate
def test_list_sends_legacy_order_by(workspace_work_items, field, descending) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})
    order_by = f"-{field}" if descending else field

    workspace_work_items.list("acme", order_by=order_by)

    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {"order_by": [order_by]}


@responses.activate
def test_list_sends_pql_and_archive_filter(workspace_work_items) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})
    pql = '(priority = "urgent" OR priority = "high") AND NOT priority = "high"'
    workspace_work_items.list("acme", pql=pql, archived="only")
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "archived": ["only"],
        "pql": [pql],
    }


@responses.activate
def test_list_hits_the_workspace_level_path_not_the_project_one(
    workspace_work_items: WorkspaceWorkItems,
) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "1"}], "pagination": {"style": "offset"}},
    )

    page = workspace_work_items.list("acme")

    assert page.data[0].id == "1"
    assert responses.calls[0].request.url.startswith(f"{BASE}/")
    assert "projects" not in responses.calls[0].request.url


@responses.activate
def test_list_passes_expand_and_filters(workspace_work_items: WorkspaceWorkItems) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    workspace_work_items.list("acme", expand=["state"], project_id="proj-1")

    query = responses.calls[0].request.url
    assert "expand=state" in query
    assert "project_id=proj-1" in query


@responses.activate
def test_list_per_page_and_offset_reach_the_query_string(
    workspace_work_items: WorkspaceWorkItems,
) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    workspace_work_items.list("acme", per_page=25, offset=50)

    query = responses.calls[0].request.url
    assert "per_page=25" in query
    assert "offset=50" in query


def test_list_rejects_unknown_expand_before_the_request(
    workspace_work_items: WorkspaceWorkItems,
) -> None:
    with pytest.raises(ValueError, match="bogus"):
        workspace_work_items.list("acme", expand=["bogus"])


@responses.activate
def test_iterate_follows_pages(workspace_work_items: WorkspaceWorkItems) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "1"}], "pagination": {"style": "offset"}, "next": 1},
    )
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "2"}], "pagination": {"style": "offset"}, "next": None},
    )

    rows = list(workspace_work_items.iterate("acme"))

    assert [row.id for row in rows] == ["1", "2"]
    assert responses.calls[0].request.url.startswith(f"{BASE}/")


@pytest.mark.parametrize("scope", ["project", "workspace"])
@responses.activate
def test_uuid_filters_and_cursor_reach_the_list_endpoint(scope: str) -> None:
    client = PlaneClient(base_url="https://api.example.com", api_key="test-key")
    workspace = client.v2.workspaces
    first = "00000000-0000-4000-8000-000000000001"
    second = "00000000-0000-4000-8000-000000000002"
    token = "another-page"
    if scope == "project":
        url = "https://api.example.com/api/v2/workspaces/acme/projects/ENG/work-items/"
        assert WorkItemsListFilters.__annotations__["id"] is str
        assert WorkItemsListFilters.__annotations__["id__in"] == Sequence[str]
        project_filters: WorkItemsListFilters = {"id": first, "id__in": (first, second)}
    else:
        url = f"{BASE}/"
        assert WorkspaceWorkItemsListFilters.__annotations__["id"] is str
        assert WorkspaceWorkItemsListFilters.__annotations__["id__in"] == Sequence[str]
        workspace_filters: WorkspaceWorkItemsListFilters = {"id": first, "id__in": (first, second)}
    responses.get(
        url,
        json={
            "data": [{"id": first, "name": "One"}],
            "pagination": {"style": "cursor"},
            "has_more": True,
            "next_cursor": token,
        },
    )
    if scope == "project":
        page = workspace.projects.work_items.list(
            "acme",
            "ENG",
            fields=["name", "sort_order", "updated_at", "updated_by_id"],
            paginate="cursor",
            per_page=1,
            cursor="previous-page",
            **project_filters,
        )
    else:
        page = workspace.work_items.list(
            "acme",
            fields=["name", "sort_order", "updated_at", "updated_by_id"],
            paginate="cursor",
            per_page=1,
            cursor="previous-page",
            **workspace_filters,
        )

    assert [(row.id, row.name) for row in page.data] == [(first, "One")]
    assert page.next_cursor == token
    request = responses.calls[0].request
    assert request.method == "GET"
    assert request.headers["X-Api-Key"] == "test-key"
    assert parse_qs(urlsplit(request.url).query) == {
        "fields": ["name,sort_order,updated_at,updated_by_id"],
        "id": [first],
        "id__in": [f"{first},{second}"],
        "paginate": ["cursor"],
        "per_page": ["1"],
        "cursor": ["previous-page"],
    }


@responses.activate
def test_retrieve_by_identifier_is_the_readable_key_lookup(
    workspace_work_items: WorkspaceWorkItems,
) -> None:
    responses.get(
        f"{BASE}/ENG-12/",
        json={"id": "wi-1", "identifier": "ENG-12"},
    )

    row = workspace_work_items.retrieve_by_identifier("acme", "ENG-12")

    assert row.identifier == "ENG-12"
    assert responses.calls[0].request.url == f"{BASE}/ENG-12/"
    # No project id anywhere in the URL -- the whole point of this lookup.
    assert "projects" not in responses.calls[0].request.url


@responses.activate
def test_retrieve_by_identifier_uses_the_readable_key_route(
    workspace_work_items: WorkspaceWorkItems,
) -> None:
    responses.get(
        "https://api.example.com/api/v2/workspaces/acme/work-items/ENG-12/",
        json={"id": "w1", "sequence_id": 12},
    )

    row = workspace_work_items.retrieve_by_identifier("acme", "ENG-12")

    assert row.id == "w1"
    assert responses.calls[0].request.url.endswith("/work-items/ENG-12/")


@responses.activate
def test_count_sends_project_pql_and_grouping_on_one_request(
    workspace_work_items: WorkspaceWorkItems,
) -> None:
    responses.get(
        f"{BASE}/count/",
        json={
            "grouped_by": "priority",
            "sub_grouped_by": "labels__id",
            "total_count": 1,
            "grouped_counts": {
                "urgent": {"count": 1, "sub_grouped_counts": {"None": {"count": 1}}}
            },
        },
    )
    pql = 'priority = "urgent"'
    result = workspace_work_items.count(
        "acme", project_id="project", pql=pql, group_by="priority", sub_group_by="labels__id"
    )
    assert len(responses.calls) == 1
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "project_id": ["project"],
        "pql": [pql],
        "group_by": ["priority"],
        "sub_group_by": ["labels__id"],
    }
    assert result.total_count == 1
    nested = result.grouped_counts["urgent"].sub_grouped_counts
    assert nested is not None and nested["None"].count == 1


@responses.activate
def test_count_without_grouping(workspace_work_items: WorkspaceWorkItems) -> None:
    responses.get(
        f"{BASE}/count/",
        json={
            "grouped_by": None,
            "sub_grouped_by": None,
            "total_count": 0,
            "grouped_counts": {},
        },
    )
    result = workspace_work_items.count("acme")
    assert result.total_count == 0 and result.grouped_counts == {}
    assert responses.calls[0].request.url == f"{BASE}/count/"


@responses.activate
@pytest.mark.parametrize("confirmed", [False, True])
def test_count_can_require_pql_confirmation(workspace_work_items, confirmed):
    responses.get(
        f"{BASE}/count/",
        headers={"X-Plane-PQL-Applied": "true"} if confirmed else {},
        json={"grouped_by": None, "sub_grouped_by": None, "total_count": 2, "grouped_counts": {}},
    )
    kwargs = {"pql": 'priority = "urgent"', "require_pql_confirmation": True}
    if confirmed:
        assert workspace_work_items.count("acme", **kwargs).total_count == 2
    else:
        with pytest.raises(ValueError, match="did not confirm the PQL filter"):
            workspace_work_items.count("acme", **kwargs)
    assert len(responses.calls) == 1


@responses.activate
def test_list_passes_opt_in_search_mode(workspace_work_items) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})
    workspace_work_items.list("acme", search="ENG-12", search_mode="full")
    workspace_work_items.list("acme", search="ENG-12")
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "search": ["ENG-12"],
        "search_mode": ["full"],
    }
    assert parse_qs(urlsplit(responses.calls[1].request.url).query) == {"search": ["ENG-12"]}
