"""Project template routing and replacement field presence."""

import json

import responses

from plane import PlaneClient
from plane.models.v2.project_templates import CreateProjectTemplate, UpdateProjectTemplate


@responses.activate
def test_workspace_project_template_crud():
    base = "https://api.example.com"
    path = f"{base}/api/v2/workspaces/acme/project-templates/"
    template = {"id": "template", "template_data": {"name": "Seed", "workitems": [{"name": "CI"}]}}
    responses.post(path, json=template, status=201)
    responses.get(path, json={"data": [template], "pagination": {"style": "offset"}})
    responses.patch(f"{path}template/", json=template)
    responses.delete(f"{path}template/", status=204)

    resource = PlaneClient(base_url=base, api_key="test").v2.workspaces.project_templates
    created = resource.create(
        "acme", CreateProjectTemplate(name="Catalog", template_data=template["template_data"])
    )
    assert created.template_data == template["template_data"]
    assert list(resource.iterate("acme", fields=["id", "template_data"])) == [created]
    resource.update("acme", created.id, UpdateProjectTemplate(template_data={"cover_asset": None}))
    resource.delete("acme", created.id)

    assert [call.request.method for call in responses.calls] == ["POST", "GET", "PATCH", "DELETE"]
    assert responses.calls[1].request.params == {"fields": "id,template_data"}
    assert json.loads(responses.calls[2].request.body) == {"template_data": {"cover_asset": None}}


@responses.activate
def test_project_template_copy_and_use():
    base = "https://api.example.com"
    path = f"{base}/api/v2/workspaces/acme/project-templates/"
    responses.post(f"{path}copy/", json={"id": "copy"}, status=201)
    responses.post(f"{path}copy/use/", json={"id": "project"}, status=201)
    resource = PlaneClient(base_url=base, api_key="test").v2.workspaces.project_templates
    assert resource.copy("acme", "source", fields=["id"]).id == "copy"
    project = resource.use("acme", "copy", name="Project", identifier="PRJ", fields=["id"])
    assert project.id == "project"
    assert [call.request.params for call in responses.calls] == [{"fields": "id"}, {"fields": "id"}]
    assert json.loads(responses.calls[0].request.body) == {"template_id": "source"}
    assert json.loads(responses.calls[1].request.body) == {"name": "Project", "identifier": "PRJ"}
