"""Offline coverage for `Collections`; covers CRUD, `default()`, and the `members`/`pages`
sub-resources' list/membership-bridge (`add`/`remove`) verbs."""

import json

import pytest
import responses

from plane.api.v2._kernel.errors import NoMatchFound, PlaneAPIError
from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.collections import Collections
from plane.config import Configuration
from plane.models.v2.collections import (
    CollectionMemberAdd,
    CollectionPagesManage,
    CreateCollection,
    UpdateCollection,
    UpdateCollectionMember,
    UpdateCollectionPage,
)

BASE = "https://api.example.com/api/v2/workspaces/acme/collections"


@pytest.fixture
def collections(config: Configuration) -> Collections:
    return Collections(V2Transport(config))


# -- CRUD --------------------------------------------------------------------------


@responses.activate
def test_list_collections(collections: Collections) -> None:
    responses.get(
        f"{BASE}/",
        json={
            "data": [{"id": "c1", "name": "Runbooks"}],
            "pagination": {"style": "offset"},
            "total_count": 1,
        },
    )

    page = collections.list("acme")

    assert page.total_count == 1
    assert page.data[0].name == "Runbooks"
    assert responses.calls[0].request.url == f"{BASE}/"


@responses.activate
def test_list_passes_expand(collections: Collections) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    collections.list("acme", expand=["owned_by"])

    assert responses.calls[0].request.url == f"{BASE}/?expand=owned_by"


@responses.activate
def test_retrieve_collection(collections: Collections) -> None:
    responses.get(f"{BASE}/c1/", json={"id": "c1", "name": "Runbooks"})

    row = collections.retrieve("acme", "c1")

    assert row.id == "c1"
    assert responses.calls[0].request.url == f"{BASE}/c1/"


@responses.activate
def test_find_by_name(collections: Collections) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "c1", "name": "Runbooks"}], "pagination": {"style": "offset"}},
    )

    assert collections.find_by_name("acme", "Runbooks").id == "c1"


@responses.activate
def test_default_uses_the_is_default_query_filter(collections: Collections) -> None:
    responses.get(
        f"{BASE}/",
        json={
            "data": [{"id": "c1", "name": "General", "is_default": True}],
            "pagination": {"style": "offset"},
        },
    )

    default = collections.default("acme")

    assert default.id == "c1"
    assert "is_default=True" in responses.calls[0].request.url


@responses.activate
def test_default_raises_when_none_found(collections: Collections) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    with pytest.raises(NoMatchFound):
        collections.default("acme")


@responses.activate
def test_create_accepts_a_bare_body(collections: Collections) -> None:
    """`CollectionWriteRequest` names no required field in the golden."""
    responses.post(f"{BASE}/", json={"id": "c1"}, status=201)

    created = collections.create("acme", CreateCollection())

    assert created.id == "c1"
    assert json.loads(responses.calls[0].request.body) == {}
    assert responses.calls[0].request.url == f"{BASE}/"


@responses.activate
def test_update_uses_patch(collections: Collections) -> None:
    responses.patch(f"{BASE}/c1/", json={"id": "c1", "name": "Renamed"})

    updated = collections.update("acme", "c1", UpdateCollection(name="Renamed"))

    assert updated.name == "Renamed"
    assert responses.calls[0].request.url == f"{BASE}/c1/"


@responses.activate
def test_delete_returns_none(collections: Collections) -> None:
    responses.delete(f"{BASE}/c1/", status=204)

    assert collections.delete("acme", "c1") is None
    assert responses.calls[0].request.url == f"{BASE}/c1/"


# -- Members (collections.members) ----------------------------------------------


@responses.activate
def test_members_list_parses_a_plain_array(collections: Collections) -> None:
    """The golden documents a bare `CollectionMember` (not an array, not an
    envelope) for this operation, and it carries no pagination params -- the
    real shape is a plain JSON array of rows."""
    responses.get(
        f"{BASE}/c1/members/",
        json=[
            {"id": "m1", "member_id": "u1", "access": 2},
            {"id": "m2", "member_id": "u2", "access": 0},
        ],
    )

    members = collections.members.list("acme", "c1")

    assert [m.member_id for m in members] == ["u1", "u2"]
    assert members[0].access == 2
    assert responses.calls[0].request.url == f"{BASE}/c1/members/"


@responses.activate
def test_members_list_passes_expand(collections: Collections) -> None:
    responses.get(f"{BASE}/c1/members/", json=[])

    collections.members.list("acme", "c1", expand=["member"])

    assert responses.calls[0].request.url == f"{BASE}/c1/members/?expand=member"


def test_members_list_rejects_unknown_expand(collections: Collections) -> None:
    with pytest.raises(ValueError, match="bogus"):
        collections.members.list("acme", "c1", expand=["bogus"])


@responses.activate
def test_members_add_sends_add_body_and_returns_added(collections: Collections) -> None:
    responses.post(f"{BASE}/c1/members/", json={"added": ["u1"], "removed": []})

    result = collections.members.add("acme", "c1", [CollectionMemberAdd(member_id="u1", access=1)])

    assert result == ["u1"]
    body = json.loads(responses.calls[0].request.body)
    assert body == {"add": [{"member_id": "u1", "access": 1}]}
    assert responses.calls[0].request.url == f"{BASE}/c1/members/"


@responses.activate
def test_members_remove_sends_remove_body_and_returns_removed(collections: Collections) -> None:
    responses.post(f"{BASE}/c1/members/", json={"added": [], "removed": ["u2"]})

    result = collections.members.remove("acme", "c1", ["u2"])

    assert result == ["u2"]
    body = json.loads(responses.calls[0].request.body)
    assert body == {"remove": ["u2"]}
    assert responses.calls[0].request.url == f"{BASE}/c1/members/"


@responses.activate
def test_members_bridge_rejects_empty_or_oversized_ids(collections: Collections) -> None:
    with pytest.raises(ValueError):
        collections.members.add("acme", "c1", [])
    with pytest.raises(ValueError):
        collections.members.add(
            "acme", "c1", [CollectionMemberAdd(member_id=f"u-{i}") for i in range(101)]
        )
    with pytest.raises(ValueError):
        collections.members.remove("acme", "c1", [])
    with pytest.raises(ValueError):
        collections.members.remove("acme", "c1", [f"u-{i}" for i in range(101)])

    assert len(responses.calls) == 0


# -- Pages (collections.pages) ---------------------------------------------------


@responses.activate
def test_pages_add_sends_add_body_and_returns_added(collections: Collections) -> None:
    responses.post(f"{BASE}/c1/pages/", json={"added": ["p1"], "removed": []})

    result = collections.pages.add("acme", "c1", ["p1"])

    assert result == ["p1"]
    body = json.loads(responses.calls[0].request.body)
    assert body == {"add": ["p1"]}
    assert responses.calls[0].request.url == f"{BASE}/c1/pages/"


@responses.activate
def test_pages_remove_sends_remove_body_and_returns_removed(collections: Collections) -> None:
    responses.post(f"{BASE}/c1/pages/", json={"added": [], "removed": ["p2"]})

    result = collections.pages.remove("acme", "c1", ["p2"])

    assert result == ["p2"]
    body = json.loads(responses.calls[0].request.body)
    assert body == {"remove": ["p2"]}
    assert responses.calls[0].request.url == f"{BASE}/c1/pages/"


@responses.activate
def test_pages_bridge_rejects_empty_or_oversized_ids(collections: Collections) -> None:
    with pytest.raises(ValueError):
        collections.pages.add("acme", "c1", [])
    with pytest.raises(ValueError):
        collections.pages.add("acme", "c1", [f"p-{i}" for i in range(101)])
    with pytest.raises(ValueError):
        collections.pages.remove("acme", "c1", [])
    with pytest.raises(ValueError):
        collections.pages.remove("acme", "c1", [f"p-{i}" for i in range(101)])

    assert len(responses.calls) == 0


@responses.activate
def test_pages_search_parses_a_plain_array(collections: Collections) -> None:
    """Same unpaginated-array shape as `members.list` -- see the module
    docstrings in `plane.api.v2.collections`."""
    responses.get(
        f"{BASE}/c1/pages-search/",
        json=[{"id": "p1", "name": "Runbook"}, {"id": "p2", "name": "Onboarding"}],
    )

    rows = collections.pages.search("acme", "c1")

    assert [r.name for r in rows] == ["Runbook", "Onboarding"]
    assert responses.calls[0].request.url == f"{BASE}/c1/pages-search/"


@responses.activate
def test_pages_search_passes_fields(collections: Collections) -> None:
    responses.get(f"{BASE}/c1/pages-search/", json=[])

    collections.pages.search("acme", "c1", fields=["id", "name"])

    assert responses.calls[0].request.url == f"{BASE}/c1/pages-search/?fields=id%2Cname"


@responses.activate
def test_collection_page_link_round_trip(collections: Collections) -> None:
    """Page ids and membership ids address different parts of the contract."""
    path = f"{BASE}/c1/pages/"
    row = {"id": "link1", "page_id": "p1", "collection_id": "c1"}
    responses.post(path, json={"added": ["p1"], "removed": [], "memberships": [row]})
    responses.patch(f"{path}p1/", json={**row, "collection_id": "c2"})
    responses.post(path, json={"added": [], "removed": ["p1"]})
    responses.get(
        path,
        json={
            "data": [{"id": "p1", "page_collection_id": "link1"}],
            "pagination": {"style": "cursor"},
            "next_cursor": "next",
            "has_more": True,
        },
    )

    added = collections.pages.manage(
        "acme", "c1", CollectionPagesManage(add=["p1"], include_memberships=True)
    )
    moved = collections.pages.update("acme", "c1", "p1", UpdateCollectionPage(collection_id="c2"))
    collections.pages.manage("acme", "c1", CollectionPagesManage(remove_membership_ids=["link1"]))
    listed = collections.pages.list("acme", "c1", search="Notes", branch=True, paginate="cursor")

    assert added.memberships[0].id == "link1"
    assert moved.collection_id == "c2"
    assert listed.data[0].page_collection_id == "link1"
    assert json.loads(responses.calls[0].request.body) == {
        "add": ["p1"],
        "include_memberships": True,
    }
    assert json.loads(responses.calls[1].request.body) == {"collection_id": "c2"}
    assert json.loads(responses.calls[2].request.body) == {"remove_membership_ids": ["link1"]}
    assert dict(responses.calls[3].request.params) == {
        "search": "Notes",
        "branch": "true",
        "paginate": "cursor",
    }


@responses.activate
def test_membership_detail_propagates_plan_gate_and_allows_remove(collections: Collections) -> None:
    path = f"{BASE}/c1/members/"
    row = {"id": "m1", "collection_id": "c1", "member_id": "u1", "access": 0}
    responses.post(path, json={"added": ["u1"], "removed": [], "memberships": [row]})
    responses.patch(
        f"{path}m1/",
        status=402,
        json={
            "status": 402,
            "code": "payment_required",
            "detail": "The feature 'PRIVATE_COLLECTIONS' is not enabled for this workspace.",
        },
        content_type="application/problem+json",
    )
    responses.delete(f"{path}m1/", status=204)

    assert (
        collections.members.create("acme", "c1", CollectionMemberAdd(member_id="u1", access=0)).id
        == "m1"
    )
    with pytest.raises(PlaneAPIError) as error:
        collections.members.update("acme", "c1", "m1", UpdateCollectionMember(access=2))
    assert (error.value.status, error.value.code) == (402, "payment_required")
    assert collections.members.remove_membership("acme", "c1", "m1") is None
    assert json.loads(responses.calls[0].request.body) == {
        "create_only": True,
        "add": [{"member_id": "u1", "access": 0}],
    }
    assert json.loads(responses.calls[1].request.body) == {"access": 2}


@responses.activate
def test_delete_can_keep_public_pages_unarchived(collections: Collections) -> None:
    responses.delete(f"{BASE}/c1/", status=204)
    collections.delete("acme", "c1", archive_pages=False)
    assert responses.calls[0].request.url == f"{BASE}/c1/?archive_pages=false"


@responses.activate
def test_list_attached_pages_with_filters_and_offset(collections: Collections) -> None:
    responses.get(
        f"{BASE}/c1/pages/",
        json={
            "data": [
                {
                    "id": "p2",
                    "parent_id": "p0",
                    "page_collection_id": "link2",
                    "page_summary": {"id": "p2", "name": "Migration & setup"},
                }
            ],
            "pagination": {"style": "offset"},
            "total_count": 3,
            "next": 2,
            "previous": 0,
        },
    )
    page = collections.pages.list(
        "acme",
        "c1",
        search="Migration & setup",
        parent_id="p0",
        per_page=1,
        offset=1,
        include_page_summary=True,
    )

    assert page.data[0].page_collection_id == "link2"
    assert page.data[0].page_summary == {"id": "p2", "name": "Migration & setup"}
    assert page.pagination.style == "offset"
    assert page.total_count == 3 and page.next == 2 and page.previous == 0
    assert dict(responses.calls[0].request.params) == {
        "search": "Migration & setup",
        "parent_id": "p0",
        "per_page": "1",
        "offset": "1",
        "fields": "collection_id,page_collection_id,collection_sort_order,parent_id,page_summary",
    }


@responses.activate
def test_list_attached_pages_with_counted_cursor(collections: Collections) -> None:
    responses.get(
        f"{BASE}/c1/pages/",
        json={
            "data": [{"id": "p2", "parent_id": "p0"}],
            "pagination": {"style": "cursor"},
            "has_more": True,
            "next_cursor": "next",
            "prev_cursor": "previous",
            "total_count": 3,
        },
    )
    page = collections.pages.list(
        "acme",
        "c1",
        search="Migration",
        parent_id="p0",
        per_page=1,
        cursor="current",
        paginate="cursor",
        count=True,
    )
    assert page.pagination.style == "cursor"
    assert page.prev_cursor == "previous" and page.next_cursor == "next"
    assert page.total_count == 3 and page.data[0].id == "p2"
    assert dict(responses.calls[0].request.params) == {
        "search": "Migration",
        "parent_id": "p0",
        "per_page": "1",
        "cursor": "current",
        "paginate": "cursor",
        "count": "True",
    }


@pytest.mark.parametrize("direction", ["append", "before", "after"])
@responses.activate
def test_move_or_reorder_accepts_typed_placement(collections: Collections, direction: str) -> None:
    from plane.models.v2.collections import CollectionPagePlacement

    expected = {"type": direction}
    if direction != "append":
        expected["target_page_id"] = "neighbor"
        expected["parent_id"] = "branch"
    responses.patch(
        f"{BASE}/c1/pages/p1/",
        json={"id": "membership", "collection_id": "c2", "page_id": "p1", "sort_order": 12.5},
    )
    updated = collections.pages.update(
        "acme",
        "c1",
        "p1",
        UpdateCollectionPage(
            collection_id="c2", sort_order=0, placement=CollectionPagePlacement(**expected)
        ),
    )
    assert len(responses.calls) == 1
    assert json.loads(responses.calls[0].request.body) == {
        "collection_id": "c2",
        "sort_order": 0,
        "placement": expected,
    }
    assert (updated.id, updated.collection_id, updated.page_id, updated.sort_order) == (
        "membership",
        "c2",
        "p1",
        12.5,
    )


def test_directional_placement_requires_a_target() -> None:
    from pydantic import ValidationError

    from plane.models.v2.collections import CollectionPagePlacement

    with pytest.raises(ValidationError, match="target_page_id"):
        CollectionPagePlacement(type="before")
