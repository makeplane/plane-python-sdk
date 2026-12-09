"""Wire contracts for partial template updates through both typed v2 namespaces."""

import json

import pytest
import responses
from pydantic import ValidationError

from plane import PlaneClient
from plane.models.v2 import (
    CreatePageTemplate,
    CreateWorkItemTemplate,
    PageTemplateData,
    UpdatePageTemplate,
    UpdatePageTemplateData,
    UpdateWorkItemTemplate,
    UpdateWorkItemTemplateData,
    WorkItemTemplateData,
)

BASE = "https://api.example.com"


@pytest.mark.parametrize("project", [False, True], ids=["workspace", "project"])
@pytest.mark.parametrize("kind", ["page", "work-item"])
@pytest.mark.parametrize("case", ["omitted", "empty", "one-field", "clear"])
@responses.activate
def test_template_patch_preserves_field_presence(kind: str, project: bool, case: str) -> None:
    client = PlaneClient(base_url=BASE, api_key="test")
    arguments = ("acme", "project-id") if project else ("acme",)
    prefix = "/projects/project-id" if project else ""
    workspace = client.v2.workspaces
    scope = workspace.projects if project else workspace
    url = f"{BASE}/api/v2/workspaces/acme{prefix}/{kind}-templates/template-id/"
    responses.patch(url, json={"id": "template-id"})

    if kind == "page":
        page_data = {
            "omitted": UpdatePageTemplate(name="Updated catalog"),
            "empty": UpdatePageTemplate(template_data=UpdatePageTemplateData()),
            "one-field": UpdatePageTemplate(template_data=UpdatePageTemplateData(color="#ef4444")),
            "clear": UpdatePageTemplate(
                short_description=None, template_data=UpdatePageTemplateData(color="", parent={})
            ),
        }
        scope.page_templates.update(*arguments, "template-id", page_data[case])
        seed = {"color": "#ef4444"}
        cleared = {"color": "", "parent": {}}
    else:
        work_item_data = {
            "omitted": UpdateWorkItemTemplate(name="Updated catalog"),
            "empty": UpdateWorkItemTemplate(template_data=UpdateWorkItemTemplateData()),
            "one-field": UpdateWorkItemTemplate(
                template_data=UpdateWorkItemTemplateData(priority="high")
            ),
            "clear": UpdateWorkItemTemplate(
                short_description=None,
                template_data=UpdateWorkItemTemplateData(labels=[], state={}),
            ),
        }
        scope.work_item_templates.update(*arguments, "template-id", work_item_data[case])
        seed = {"priority": "high"}
        cleared = {"labels": [], "state": {}}

    expected = {
        "omitted": {"name": "Updated catalog"},
        "empty": {"template_data": {}},
        "one-field": {"template_data": seed},
        "clear": {"short_description": None, "template_data": cleared},
    }
    assert len(responses.calls) == 1
    assert json.loads(responses.calls[0].request.body) == expected[case]


@pytest.mark.parametrize("project", [False, True], ids=["workspace", "project"])
@responses.activate
def test_page_template_create_and_read(project: bool) -> None:
    client = PlaneClient(base_url=BASE, api_key="test")
    workspace = client.v2.workspaces
    data = CreatePageTemplate(name="Catalog", template_data=PageTemplateData(name="Root"))
    payload = {"id": "template-id", "project_id": "project-id" if project else None}
    prefix = "/projects/project-id" if project else ""
    url = f"{BASE}/api/v2/workspaces/acme{prefix}/page-templates/"
    responses.post(url, json=payload, status=201)
    responses.get(f"{url}template-id/", json=payload)
    responses.get(url, json={"data": [payload], "pagination": {"style": "offset"}})
    responses.delete(f"{url}template-id/", status=204)

    if project:
        pages = workspace.projects.page_templates
        created = pages.create("acme", "project-id", data)
        assert pages.retrieve("acme", "project-id", created.id) == created
        assert list(pages.iterate("acme", "project-id")) == [created]
        pages.delete("acme", "project-id", created.id)
    else:
        workspace_pages = workspace.page_templates
        created = workspace_pages.create("acme", data)
        assert workspace_pages.retrieve("acme", created.id) == created
        assert list(workspace_pages.iterate("acme", scope="all")) == [created]
        assert responses.calls[2].request.params == {"scope": "all"}
        workspace_pages.delete("acme", created.id)

    assert json.loads(responses.calls[0].request.body) == {
        "name": "Catalog",
        "template_data": {"name": "Root"},
    }


@pytest.mark.parametrize("model", [CreatePageTemplate, CreateWorkItemTemplate])
def test_create_still_requires_catalog_and_seed_names(model: type) -> None:
    with pytest.raises(ValidationError) as caught:
        model.model_validate({"template_data": {}})
    assert {error["loc"] for error in caught.value.errors()} == {
        ("name",),
        ("template_data", "name"),
    }
    for seed_model in (PageTemplateData, WorkItemTemplateData):
        assert seed_model(name="Root").model_dump(exclude_none=True) == {"name": "Root"}
