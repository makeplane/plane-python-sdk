"""Offline coverage for `ProjectMembers`/`WorkspaceMembers`; the latter is list-only plus `remove`,
keyed on email not a row id."""

import json
from urllib.parse import parse_qs, urlsplit

import pytest
import responses

from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.members import ProjectMembers, WorkspaceMembers
from plane.config import Configuration
from plane.models.v2.members import (
    CreateProjectMember,
    UpdateProjectMember,
    UpdateWorkspaceMember,
    WorkspaceMemberRemove,
)

PROJECT_BASE = "https://api.example.com/api/v2/workspaces/acme/projects/ENG/members"
WORKSPACE_BASE = "https://api.example.com/api/v2/workspaces/acme/members"


@pytest.fixture
def project_members(config: Configuration) -> ProjectMembers:
    return ProjectMembers(V2Transport(config))


@pytest.fixture
def workspace_members(config: Configuration) -> WorkspaceMembers:
    return WorkspaceMembers(V2Transport(config))


# -- ProjectMembers ----------------------------------------------------------------


@responses.activate
def test_project_members_list(project_members: ProjectMembers) -> None:
    responses.get(
        f"{PROJECT_BASE}/",
        json={
            "data": [{"id": "m1", "member_id": "u1", "role": "contributor"}],
            "pagination": {"style": "offset"},
            "total_count": 1,
        },
    )

    page = project_members.list("acme", "ENG")

    assert page.total_count == 1
    assert page.data[0].role == "contributor"
    assert responses.calls[0].request.url.startswith(f"{PROJECT_BASE}/")


@responses.activate
def test_project_members_list_passes_expand(project_members: ProjectMembers) -> None:
    responses.get(f"{PROJECT_BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    project_members.list("acme", "ENG", expand=["member"])

    assert "expand=member" in responses.calls[0].request.url


@pytest.mark.parametrize("scope", ["workspace", "project"])
@pytest.mark.parametrize("is_bot", [True, False, None])
@responses.activate
def test_roster_bot_filter_and_member_expansion(
    scope: str,
    is_bot: bool | None,
    workspace_members: WorkspaceMembers,
    project_members: ProjectMembers,
) -> None:
    base = WORKSPACE_BASE if scope == "workspace" else PROJECT_BASE
    expanded = {"id": "u1", "display_name": "Roster member", "is_bot": is_bot is True}
    responses.get(
        f"{base}/",
        json={
            "data": [{"id": "m1", "member_id": "u1", "member": expanded}],
            "pagination": {"style": "offset"},
        },
    )
    filters = {} if is_bot is None else {"is_bot": is_bot}
    if scope == "workspace":
        page = workspace_members.list("acme", expand=["member"], **filters)
    else:
        page = project_members.list("acme", "ENG", expand=["member"], **filters)

    query = parse_qs(urlsplit(responses.calls[0].request.url).query)
    assert query == {
        "expand": ["member"],
        **({} if is_bot is None else {"is_bot": [str(is_bot).lower()]}),
    }
    assert page.data[0].member == expanded
    assert "email" not in page.data[0].model_dump()["member"]


@responses.activate
def test_project_members_list_forwards_membership_status(project_members: ProjectMembers) -> None:
    responses.get(
        f"{PROJECT_BASE}/",
        json={"data": [{"id": "former", "member_id": "u1"}], "pagination": {"style": "offset"}},
    )
    page = project_members.list("acme", "ENG", status="inactive", search="Zoe", per_page=1)
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "status": ["inactive"],
        "search": ["Zoe"],
        "per_page": ["1"],
    }
    assert [member.id for member in page.data] == ["former"]


def test_project_members_list_rejects_unknown_expand(project_members: ProjectMembers) -> None:
    with pytest.raises(ValueError, match="bogus"):
        project_members.list("acme", "ENG", expand=["bogus"])


@responses.activate
def test_project_members_retrieve(project_members: ProjectMembers) -> None:
    responses.get(f"{PROJECT_BASE}/m1/", json={"id": "m1", "member_id": "u1"})

    row = project_members.retrieve("acme", "ENG", "m1")

    assert row.id == "m1"
    assert responses.calls[0].request.url == f"{PROJECT_BASE}/m1/"


@responses.activate
def test_project_members_create(project_members: ProjectMembers) -> None:
    responses.post(f"{PROJECT_BASE}/", json={"id": "m1", "member_id": "u1"}, status=201)

    created = project_members.create(
        "acme", "ENG", CreateProjectMember(member_id="u1", role="contributor")
    )

    assert created.id == "m1"
    assert responses.calls[0].request.url == f"{PROJECT_BASE}/"
    body = json.loads(responses.calls[0].request.body)
    assert body == {"member_id": "u1", "role": "contributor"}


@responses.activate
def test_project_members_update_changes_role(project_members: ProjectMembers) -> None:
    responses.patch(f"{PROJECT_BASE}/m1/", json={"id": "m1", "role": "admin"})

    updated = project_members.update("acme", "ENG", "m1", UpdateProjectMember(role="admin"))

    assert updated.role == "admin"
    assert responses.calls[0].request.url == f"{PROJECT_BASE}/m1/"


@responses.activate
def test_project_members_delete_returns_none(project_members: ProjectMembers) -> None:
    responses.delete(f"{PROJECT_BASE}/m1/", status=204)

    assert project_members.delete("acme", "ENG", "m1") is None
    assert responses.calls[0].request.url == f"{PROJECT_BASE}/m1/"


# -- WorkspaceMembers (list, role change, remove) ---------------------------------


@responses.activate
def test_workspace_members_list(workspace_members: WorkspaceMembers) -> None:
    responses.get(
        f"{WORKSPACE_BASE}/",
        json={
            "data": [{"id": "m1", "member_id": "u1", "role": "member"}],
            "pagination": {"style": "offset"},
        },
    )

    page = workspace_members.list("acme")

    assert page.data[0].role == "member"
    assert responses.calls[0].request.url == f"{WORKSPACE_BASE}/"


@responses.activate
def test_workspace_members_list_per_page_and_offset(workspace_members: WorkspaceMembers) -> None:
    responses.get(f"{WORKSPACE_BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    workspace_members.list("acme", per_page=15, offset=30)

    query = responses.calls[0].request.url
    assert "per_page=15" in query
    assert "offset=30" in query


@responses.activate
def test_workspace_members_has_no_detail_crud(workspace_members: WorkspaceMembers) -> None:
    """`WorkspaceMembers` deliberately exposes no `retrieve`/`create`/`delete` --
    the golden has no such operations for this resource."""
    assert not hasattr(workspace_members, "retrieve")
    assert not hasattr(workspace_members, "create")
    assert not hasattr(workspace_members, "delete")


@responses.activate
def test_workspace_members_update_changes_role(workspace_members: WorkspaceMembers) -> None:
    responses.patch(f"{WORKSPACE_BASE}/m1/", json={"id": "m1", "member_id": "u1", "role": "guest"})

    updated = workspace_members.update("acme", "m1", UpdateWorkspaceMember(role_id="r1"))

    assert updated.role == "guest"
    assert responses.calls[0].request.url == f"{WORKSPACE_BASE}/m1/"
    assert json.loads(responses.calls[0].request.body) == {"role_id": "r1"}


@responses.activate
def test_remove_posts_to_remove_sub_path_keyed_by_email(
    workspace_members: WorkspaceMembers,
) -> None:
    responses.post(f"{WORKSPACE_BASE}/remove/", status=204)

    result = workspace_members.remove(
        "acme", WorkspaceMemberRemove(email="gone@example.com", remove_seat=True)
    )

    assert result is None
    body = json.loads(responses.calls[0].request.body)
    assert body == {"email": "gone@example.com", "remove_seat": True}
    assert responses.calls[0].request.url == f"{WORKSPACE_BASE}/remove/"


@responses.activate
def test_resolve_workspace_role_change_target(workspace_members: WorkspaceMembers) -> None:
    responses.get(
        f"{WORKSPACE_BASE}/role-change-target/", json={"membership_id": "m1", "role_id": "r1"}
    )
    result = workspace_members.resolve_role_change_target("acme", member_id="u1", role_slug="guest")
    assert result.membership_id == "m1"
    assert result.role_id == "r1"
    assert responses.calls[0].request.url.endswith("?member_id=u1&role_slug=guest")


@responses.activate
def test_update_project_member_by_role_id(project_members: ProjectMembers) -> None:
    responses.patch(f"{PROJECT_BASE}/m1/", json={"id": "m1", "role": "custom"})
    project_members.update("acme", "ENG", "m1", UpdateProjectMember(role_id="r1"))
    assert json.loads(responses.calls[0].request.body) == {"role_id": "r1"}
