import pytest
import responses

from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.teamspaces import Teamspaces
from plane.config import Configuration
from plane.models.v2.teamspaces import CreateTeamspace, UpdateTeamspace

BASE = "https://api.example.com/api/v2/workspaces/acme/teamspaces"


@pytest.fixture
def teamspaces(config: Configuration) -> Teamspaces:
    return Teamspaces(V2Transport(config))


@responses.activate
def test_create_posts_to_the_workspace_collection(teamspaces: Teamspaces) -> None:
    responses.post(
        "https://api.example.com/api/v2/workspaces/acme/teamspaces/",
        json={"id": "t1", "name": "Platform"},
    )

    created = teamspaces.create("acme", CreateTeamspace(name="Platform"))

    assert created.id == "t1"
    assert responses.calls[0].request.url.endswith("/workspaces/acme/teamspaces/")


@responses.activate
def test_create_and_update_pass_expand(teamspaces: Teamspaces) -> None:
    """`teamspaces_create`/`teamspaces_partial_update` both expand `lead` in the
    golden; the parameter was missing, so the capability was unreachable."""
    responses.post(f"{BASE}/", json={"id": "t1", "name": "Platform"})
    responses.patch(f"{BASE}/t1/", json={"id": "t1", "name": "Platform"})

    teamspaces.create("acme", CreateTeamspace(name="Platform"), expand=["lead"])
    teamspaces.update("acme", "t1", UpdateTeamspace(name="Platform"), expand=["lead"])

    assert "expand=lead" in responses.calls[0].request.url
    assert "expand=lead" in responses.calls[1].request.url


def test_create_rejects_unknown_expand_before_the_request(teamspaces: Teamspaces) -> None:
    with pytest.raises(ValueError, match="Unknown expand"):
        teamspaces.create("acme", CreateTeamspace(name="Platform"), expand=["bogus"])


@responses.activate
def test_list_teamspaces(teamspaces: Teamspaces) -> None:
    responses.get(
        f"{BASE}/",
        json={
            "data": [{"id": "1", "name": "Platform", "member_ids": ["u1"]}],
            "pagination": {"style": "offset"},
            "total_count": 1,
        },
    )

    page = teamspaces.list("acme")

    assert page.total_count == 1
    assert page.data[0].member_ids == ["u1"]
    assert responses.calls[0].request.url.startswith(f"{BASE}/")


@responses.activate
def test_list_passes_expand_and_filters(teamspaces: Teamspaces) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    teamspaces.list("acme", expand=["lead"], name="Platform")

    query = responses.calls[0].request.url
    assert query.startswith(f"{BASE}/")
    assert "expand=lead" in query
    assert "name=Platform" in query


def test_list_rejects_unknown_expand_before_the_request(teamspaces: Teamspaces) -> None:
    with pytest.raises(ValueError, match="Unknown expand"):
        teamspaces.list("acme", expand=["bogus"])


@responses.activate
def test_list_per_page_and_offset_reach_the_query_string(teamspaces: Teamspaces) -> None:
    responses.get(f"{BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    teamspaces.list("acme", per_page=15, offset=30)

    request_url = responses.calls[0].request.url
    assert "per_page=15" in request_url
    assert "offset=30" in request_url


@responses.activate
def test_iterate_takes_the_workspace_slug(teamspaces: Teamspaces) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "1", "name": "Platform"}], "pagination": {"style": "offset"}},
    )

    rows = list(teamspaces.iterate("acme"))

    assert rows[0].id == "1"
    assert responses.calls[0].request.url.startswith(f"{BASE}/")


@responses.activate
def test_retrieve(teamspaces: Teamspaces) -> None:
    responses.get(f"{BASE}/1/", json={"id": "1", "name": "Platform"})

    teamspace = teamspaces.retrieve("acme", "1")

    assert teamspace.name == "Platform"
    assert responses.calls[0].request.url == f"{BASE}/1/"


@responses.activate
def test_create_then_patch(teamspaces: Teamspaces) -> None:
    responses.post(f"{BASE}/", json={"id": "1", "name": "Platform"}, status=201)
    responses.patch(f"{BASE}/1/", json={"id": "1", "name": "Platform (renamed)"})

    created = teamspaces.create("acme", CreateTeamspace(name="Platform"))
    assert responses.calls[0].request.url == f"{BASE}/"

    updated = teamspaces.update("acme", created.id, UpdateTeamspace(name="Platform (renamed)"))

    assert updated.name == "Platform (renamed)"
    assert responses.calls[1].request.url == f"{BASE}/1/"


@responses.activate
def test_delete(teamspaces: Teamspaces) -> None:
    responses.delete(f"{BASE}/1/", status=204)

    assert teamspaces.delete("acme", "1") is None
    assert responses.calls[0].request.url == f"{BASE}/1/"


@responses.activate
def test_find_by_name(teamspaces: Teamspaces) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "1", "name": "Platform"}], "pagination": {"style": "offset"}},
    )

    found = teamspaces.find_by_name("acme", "Platform")

    assert found.id == "1"
    assert responses.calls[0].request.url.startswith(f"{BASE}/")


@pytest.mark.parametrize(
    ("tail", "field", "expansion", "record", "type_name"),
    [
        ("members", "member_id", "member", {"id": "m1", "member_id": "u1"}, "Member"),
        ("projects", "name", "project_lead", {"id": "p1", "name": "Project"}, "Project"),
    ],
)
@responses.activate
def test_list_teamspace_children(teamspaces, tail, field, expansion, record, type_name):
    from urllib.parse import parse_qs, urlsplit

    responses.get(
        f"{BASE}/t1/{tail}/",
        json={"data": [record], "pagination": {"style": "offset"}, "total_count": 3},
    )
    method = getattr(teamspaces, f"list_{tail}")
    page = method(
        "acme", "t1", fields=["id", field], expand=[expansion], per_page=1, offset=2, count=True
    )
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "fields": [f"id,{field}"],
        "expand": [expansion],
        "per_page": ["1"],
        "offset": ["2"],
        "count": ["True"],
    }
    assert type(page.data[0]).__name__ == type_name
    assert page.data[0].model_dump(exclude_unset=True) == record
    assert page.total_count == 3
    with pytest.raises(ValueError, match="bogus"):
        method("acme", "t1", expand=["bogus"])
    assert len(responses.calls) == 1


@responses.activate
def test_list_members_supports_roster_role_and_active_projection(teamspaces):
    responses.get(
        f"{BASE}/team/members/",
        json={
            "pagination": {"style": "offset"},
            "data": [{"id": "member", "role_value": 5, "is_active": True}],
        },
    )
    page = teamspaces.list_members("acme", "team", fields=["role_value", "is_active"])
    assert page.data[0].role_value == 5 and page.data[0].is_active is True
