"""Offline coverage for project/workspace work item templates plus the project-only `use` action,
which returns a `WorkItem`.

Both are migrated flat: `WorkspaceWorkItemTemplates` (leading `slug`), per Task 3, and
`ProjectWorkItemTemplates` (leading `slug, project`), per Task 1."""

from __future__ import annotations

import json

import pytest
import responses
from pydantic import ValidationError

from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.work_item_templates.project import ProjectWorkItemTemplates
from plane.api.v2.work_item_templates.workspace import WorkspaceWorkItemTemplates
from plane.config import Configuration
from plane.models.v2.work_item_templates import (
    CreateWorkItemTemplate,
    UpdateWorkItemTemplate,
    WorkItemTemplateData,
    WorkItemTemplateUse,
)

BASE = "https://api.example.com/api/v2"


@pytest.fixture
def project_templates(config: Configuration) -> ProjectWorkItemTemplates:
    return ProjectWorkItemTemplates(V2Transport(config))


@pytest.fixture
def workspace_templates(config: Configuration) -> WorkspaceWorkItemTemplates:
    return WorkspaceWorkItemTemplates(V2Transport(config))


@responses.activate
def test_project_templates_crud(project_templates: ProjectWorkItemTemplates) -> None:
    responses.get(
        f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/",
        json={
            "data": [{"id": "1", "name": "Bug report"}],
            "pagination": {"style": "offset"},
        },
    )
    responses.post(
        f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/",
        json={"id": "2", "name": "Feature request"},
        status=201,
    )
    responses.patch(
        f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/2/",
        json={"id": "2", "name": "Feature"},
    )
    responses.delete(f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/2/", status=204)

    page = project_templates.list("acme", "ENG")
    assert page.data[0].name == "Bug report"
    assert responses.calls[0].request.url.startswith(
        f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/"
    )

    created = project_templates.create(
        "acme",
        "ENG",
        CreateWorkItemTemplate(
            name="Feature request", template_data=WorkItemTemplateData(name="Feature request")
        ),
    )
    assert created.id == "2"
    assert (
        responses.calls[1].request.url
        == f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/"
    )

    updated = project_templates.update(
        "acme", "ENG", created.id, UpdateWorkItemTemplate(name="Feature")
    )
    assert updated.name == "Feature"
    assert (
        responses.calls[2].request.url
        == f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/2/"
    )

    assert project_templates.delete("acme", "ENG", created.id) is None
    assert (
        responses.calls[3].request.url
        == f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/2/"
    )


@responses.activate
def test_project_template_use_parses_a_work_item_not_a_template(
    project_templates: ProjectWorkItemTemplates,
) -> None:
    """`use` returns a `WorkItem`, not this resource's own `model`
    (`WorkItemTemplate`) -- this is why it cannot go through `_action`."""
    responses.post(
        f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/1/use/",
        json={"id": "wi-1", "name": "Feature request", "sequence_id": 42},
        status=201,
    )

    work_item = project_templates.use("acme", "ENG", "1")

    assert work_item.id == "wi-1"
    assert work_item.sequence_id == 42
    assert responses.calls[0].request.body is None
    assert (
        responses.calls[0].request.url
        == f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/1/use/"
    )


@responses.activate
def test_project_template_use_sends_overrides(
    project_templates: ProjectWorkItemTemplates,
) -> None:
    responses.post(
        f"{BASE}/workspaces/acme/projects/ENG/work-item-templates/1/use/",
        json={"id": "wi-1", "name": "Custom name"},
        status=201,
    )

    project_templates.use("acme", "ENG", "1", WorkItemTemplateUse(name="Custom name"))

    body = json.loads(responses.calls[0].request.body)
    assert body == {"name": "Custom name"}


@responses.activate
def test_workspace_templates_crud(workspace_templates: WorkspaceWorkItemTemplates) -> None:
    responses.get(
        f"{BASE}/workspaces/acme/work-item-templates/",
        json={"data": [{"id": "1", "name": "Bug report"}], "pagination": {"style": "offset"}},
    )
    responses.post(
        f"{BASE}/workspaces/acme/work-item-templates/",
        json={"id": "2", "name": "Feature request"},
        status=201,
    )
    responses.patch(
        f"{BASE}/workspaces/acme/work-item-templates/2/",
        json={"id": "2", "name": "Feature"},
    )
    responses.delete(f"{BASE}/workspaces/acme/work-item-templates/2/", status=204)

    page = workspace_templates.list("acme")
    assert page.data[0].name == "Bug report"
    assert responses.calls[0].request.url.startswith(f"{BASE}/workspaces/acme/work-item-templates/")

    created = workspace_templates.create(
        "acme",
        CreateWorkItemTemplate(
            name="Feature request", template_data=WorkItemTemplateData(name="Feature request")
        ),
    )
    assert created.id == "2"
    assert responses.calls[1].request.url == f"{BASE}/workspaces/acme/work-item-templates/"

    updated = workspace_templates.update("acme", created.id, UpdateWorkItemTemplate(name="Feature"))
    assert updated.name == "Feature"
    assert responses.calls[2].request.url == f"{BASE}/workspaces/acme/work-item-templates/2/"

    assert workspace_templates.delete("acme", created.id) is None
    assert responses.calls[3].request.url == f"{BASE}/workspaces/acme/work-item-templates/2/"


@responses.activate
def test_workspace_templates_retrieve(workspace_templates: WorkspaceWorkItemTemplates) -> None:
    responses.get(
        f"{BASE}/workspaces/acme/work-item-templates/1/", json={"id": "1", "name": "Bug report"}
    )

    template = workspace_templates.retrieve("acme", "1")

    assert template.name == "Bug report"
    assert responses.calls[0].request.url == f"{BASE}/workspaces/acme/work-item-templates/1/"


@responses.activate
def test_workspace_templates_iterate(workspace_templates: WorkspaceWorkItemTemplates) -> None:
    responses.get(
        f"{BASE}/workspaces/acme/work-item-templates/",
        json={"data": [{"id": "1", "name": "Bug report"}], "pagination": {"style": "offset"}},
    )

    rows = list(workspace_templates.iterate("acme"))

    assert rows[0].id == "1"
    assert responses.calls[0].request.url.startswith(f"{BASE}/workspaces/acme/work-item-templates/")


@responses.activate
def test_workspace_templates_list_per_page_and_offset(
    workspace_templates: WorkspaceWorkItemTemplates,
) -> None:
    responses.get(
        f"{BASE}/workspaces/acme/work-item-templates/",
        json={"data": [], "pagination": {"style": "offset"}},
    )

    workspace_templates.list("acme", per_page=12, offset=24)

    request_url = responses.calls[0].request.url
    assert "per_page=12" in request_url
    assert "offset=24" in request_url


def test_workspace_templates_have_no_use_action(
    workspace_templates: WorkspaceWorkItemTemplates,
) -> None:
    """`use` is only offered on the project-scoped variant in the golden -- there
    is no `.../work-item-templates/{pk}/use/` route under `.../workspaces/{slug}/
    work-item-templates/`."""
    assert not hasattr(workspace_templates, "use")


@pytest.mark.parametrize("scope", ["workspace", "project"])
@responses.activate
def test_priority_only_patch(
    scope: str,
    project_templates: ProjectWorkItemTemplates,
    workspace_templates: WorkspaceWorkItemTemplates,
) -> None:
    prefix = f"{BASE}/workspaces/acme/"
    if scope == "project":
        prefix += "projects/ENG/"
    url = f"{prefix}work-item-templates/1/"
    payload = {"template_data": {"priority": "high"}}
    responses.patch(url, json={"id": "1", **payload})

    data = UpdateWorkItemTemplate.model_validate(payload)
    if scope == "project":
        updated = project_templates.update("acme", "ENG", "1", data)
    else:
        updated = workspace_templates.update("acme", "1", data)

    assert updated.template_data == payload["template_data"]
    assert json.loads(responses.calls[0].request.body) == payload


def test_template_patch_accepts_the_existing_named_seed_model() -> None:
    data = UpdateWorkItemTemplate(template_data=WorkItemTemplateData(name="Seed", priority="high"))

    assert data.model_dump(mode="json", exclude_none=True) == {
        "template_data": {"name": "Seed", "priority": "high"}
    }


@pytest.mark.parametrize(
    ("body", "missing"),
    [
        ({"template_data": {"name": "Seed"}}, ("name",)),
        ({"name": "Catalog"}, ("template_data",)),
        ({"name": "Catalog", "template_data": {"priority": "high"}}, ("template_data", "name")),
    ],
)
def test_create_template_preserves_required_fields(
    body: dict[str, object], missing: tuple[str, ...]
) -> None:
    with pytest.raises(ValidationError) as exc:
        CreateWorkItemTemplate.model_validate(body)

    assert exc.value.errors(include_input=False)[0]["loc"] == missing
