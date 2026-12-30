"""Offline coverage for `ProjectPages`/`WikiPages`; pins that each variant hits its own distinct
URL despite sharing `Page`/`CreatePage`/`UpdatePage`."""

import json
from inspect import signature

import pytest
import responses

from plane.api.v2._kernel.errors import PlaneAPIError
from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.pages import ProjectPages, WikiPages
from plane.config import Configuration
from plane.models.v2.pages import CreatePage, RemovedMarkup, UpdatePage

PROJECT_BASE = "https://api.example.com/api/v2/workspaces/acme/projects/ENG/pages"
WORKSPACE_BASE = "https://api.example.com/api/v2/workspaces/acme/pages"


@pytest.fixture
def project_pages(config: Configuration) -> ProjectPages:
    return ProjectPages(V2Transport(config))


@pytest.fixture
def workspace_pages(config: Configuration) -> WikiPages:
    return WikiPages(V2Transport(config))


# -- ProjectPages ------------------------------------------------------------------


@responses.activate
def test_project_pages_list(project_pages: ProjectPages) -> None:
    responses.get(
        f"{PROJECT_BASE}/",
        json={
            "data": [{"id": "p1", "name": "Runbook"}],
            "pagination": {"style": "offset"},
            "total_count": 1,
        },
    )

    page = project_pages.list("acme", "ENG")

    assert page.total_count == 1
    assert page.data[0].name == "Runbook"


@responses.activate
def test_project_pages_list_passes_expand(project_pages: ProjectPages) -> None:
    responses.get(f"{PROJECT_BASE}/", json={"data": [], "pagination": {"style": "offset"}})

    project_pages.list("acme", "ENG", expand=["owned_by", "parent"])

    assert "expand=owned_by%2Cparent" in responses.calls[0].request.url


def test_project_pages_list_rejects_unknown_expand(project_pages: ProjectPages) -> None:
    with pytest.raises(ValueError, match="bogus"):
        project_pages.list("acme", "ENG", expand=["bogus"])


@responses.activate
def test_project_pages_retrieve(project_pages: ProjectPages) -> None:
    responses.get(f"{PROJECT_BASE}/p1/", json={"id": "p1", "name": "Runbook"})

    row = project_pages.retrieve("acme", "ENG", "p1")

    assert row.id == "p1"


@responses.activate
def test_project_pages_find_by_name(project_pages: ProjectPages) -> None:
    responses.get(
        f"{PROJECT_BASE}/",
        json={"data": [{"id": "p1", "name": "Runbook"}], "pagination": {"style": "offset"}},
    )

    assert project_pages.find_by_name("acme", "ENG", "Runbook").id == "p1"


@responses.activate
def test_project_pages_create_requires_only_name(project_pages: ProjectPages) -> None:
    responses.post(f"{PROJECT_BASE}/", json={"id": "p1", "name": "Runbook"}, status=201)

    project_pages.create("acme", "ENG", CreatePage(name="Runbook"))

    body = json.loads(responses.calls[0].request.body)
    assert body == {"name": "Runbook"}


@responses.activate
def test_project_pages_create_carries_collection_id(project_pages: ProjectPages) -> None:
    responses.post(f"{PROJECT_BASE}/", json={"id": "p1", "name": "Runbook"}, status=201)

    project_pages.create("acme", "ENG", CreatePage(name="Runbook", collection_id="c1"))

    body = json.loads(responses.calls[0].request.body)
    assert body["collection_id"] == "c1"


@responses.activate
def test_project_pages_update_uses_patch(project_pages: ProjectPages) -> None:
    responses.patch(f"{PROJECT_BASE}/p1/", json={"id": "p1", "name": "Renamed"})

    updated = project_pages.update("acme", "ENG", "p1", UpdatePage(name="Renamed"))

    assert updated.name == "Renamed"


@responses.activate
def test_project_pages_delete_returns_none(project_pages: ProjectPages) -> None:
    responses.delete(f"{PROJECT_BASE}/p1/", status=204)

    assert project_pages.delete("acme", "ENG", "p1") is None


# -- WikiPages ------------------------------------------------------------------


@responses.activate
def test_workspace_pages_hits_the_workspace_level_path_not_the_project_one(
    workspace_pages: WikiPages,
) -> None:
    responses.get(
        f"{WORKSPACE_BASE}/",
        json={"data": [{"id": "p1", "is_global": True}], "pagination": {"style": "offset"}},
    )

    page = workspace_pages.list("acme")

    assert page.data[0].is_global is True
    assert "projects" not in responses.calls[0].request.url


@responses.activate
def test_workspace_pages_retrieve(workspace_pages: WikiPages) -> None:
    responses.get(f"{WORKSPACE_BASE}/p1/", json={"id": "p1", "is_global": True})

    row = workspace_pages.retrieve("acme", "p1")

    assert row.id == "p1"


@responses.activate
def test_workspace_pages_create(workspace_pages: WikiPages) -> None:
    responses.post(f"{WORKSPACE_BASE}/", json={"id": "p1", "name": "Wiki Home"}, status=201)

    created = workspace_pages.create("acme", CreatePage(name="Wiki Home"))

    assert created.id == "p1"


@responses.activate
def test_workspace_pages_update(workspace_pages: WikiPages) -> None:
    responses.patch(f"{WORKSPACE_BASE}/p1/", json={"id": "p1", "is_locked": True})

    updated = workspace_pages.update("acme", "p1", UpdatePage(is_locked=True))

    assert updated.is_locked is True


@responses.activate
def test_workspace_pages_delete_returns_none(workspace_pages: WikiPages) -> None:
    responses.delete(f"{WORKSPACE_BASE}/p1/", status=204)

    assert workspace_pages.delete("acme", "p1") is None


@pytest.mark.parametrize("status", [201, 202])
@responses.activate
def test_workspace_child_create_preserves_status(workspace_pages: WikiPages, status: int) -> None:
    responses.post(f"{WORKSPACE_BASE}/", json={"id": "child", "parent_id": "parent"}, status=status)

    page, actual_status = workspace_pages.create_with_status(
        "acme", CreatePage(name="Child", parent_id="parent"), fields=["id", "parent_id"]
    )

    assert (page.id, page.parent_id, actual_status) == ("child", "parent", status)
    request = responses.calls[0].request
    assert json.loads(request.body) == {"name": "Child", "parent_id": "parent"}
    assert "fields=id%2Cparent_id" in request.url


@responses.activate
def test_workspace_child_create_raises_on_live_auth_rejection(workspace_pages: WikiPages) -> None:
    responses.post(f"{WORKSPACE_BASE}/", json={"detail": "Live rejected the link"}, status=502)

    with pytest.raises(PlaneAPIError) as error:
        workspace_pages.create_with_status("acme", CreatePage(name="Child", parent_id="parent"))

    assert error.value.status_code == 502


@responses.activate
def test_workspace_create_without_idempotency_key(workspace_pages: WikiPages) -> None:
    for method in (workspace_pages.create, workspace_pages.create_with_status):
        assert "idempotency_key" not in signature(method).parameters

    url = f"{WORKSPACE_BASE}/"
    responses.post(url, json={"id": "page-1"}, status=201)
    page = workspace_pages.create("acme", CreatePage(name="Wiki Home"))

    assert page.id == "page-1"
    assert len(responses.calls) == 1
    request = responses.calls[0].request
    assert request.url == url
    assert "Idempotency-Key" not in request.headers
    assert json.loads(request.body) == {"name": "Wiki Home"}


@pytest.mark.parametrize("verb", ["archive", "unarchive"])
@responses.activate
def test_page_lifecycle_posts_without_body(project_pages, workspace_pages, verb):
    for prefix in (PROJECT_BASE, WORKSPACE_BASE):
        responses.post(f"{prefix}/p1/{verb}/", status=204)
    assert getattr(project_pages, verb)("acme", "ENG", "p1") is None
    assert getattr(workspace_pages, verb)("acme", "p1") is None
    assert len(responses.calls) == 2
    assert all(call.request.body is None for call in responses.calls)


# -- removed_markup ----------------------------------------------------------------
# A create or update answers with what the save removed from `description_html`. The
# API adds the key whatever `?fields=` says, and refuses it as a `fields` value.

REMOVED_MARKUP = {"tags": {"iframe": 1}, "attributes": {"p": ["onclick"]}}


@responses.activate
def test_project_pages_create_reads_removed_markup(project_pages: ProjectPages) -> None:
    responses.post(
        f"{PROJECT_BASE}/", json={"id": "p1", "removed_markup": REMOVED_MARKUP}, status=201
    )

    created = project_pages.create("acme", "ENG", CreatePage(name="Runbook"))

    assert created.removed_markup == RemovedMarkup(**REMOVED_MARKUP)


@responses.activate
def test_workspace_pages_create_keeps_removed_markup_when_fields_narrows_the_row(
    workspace_pages: WikiPages,
) -> None:
    responses.post(
        f"{WORKSPACE_BASE}/", json={"id": "p1", "removed_markup": REMOVED_MARKUP}, status=201
    )

    created = workspace_pages.create("acme", CreatePage(name="Wiki Home"), fields=["id"])

    assert created.removed_markup == RemovedMarkup(**REMOVED_MARKUP)
    assert created.model_dump(mode="json", exclude_unset=True) == {
        "id": "p1",
        "removed_markup": REMOVED_MARKUP,
    }


@responses.activate
def test_workspace_pages_update_keeps_removed_markup_when_fields_narrows_the_row(
    workspace_pages: WikiPages,
) -> None:
    responses.patch(f"{WORKSPACE_BASE}/p1/", json={"id": "p1", "removed_markup": REMOVED_MARKUP})

    updated = workspace_pages.update(
        "acme", "p1", UpdatePage(description_html="<iframe></iframe>"), fields=["id"]
    )

    assert updated.removed_markup == RemovedMarkup(**REMOVED_MARKUP)
