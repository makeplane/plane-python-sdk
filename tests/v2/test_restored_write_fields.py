"""Assert the wire contract of fields restored in WEB-10518."""

import pytest
import responses
from responses import matchers

from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.customer_properties import CustomerProperties
from plane.api.v2.cycles import Cycles
from plane.api.v2.estimates import Estimates
from plane.api.v2.modules import Modules
from plane.api.v2.projects import Projects
from plane.models.v2.customer_properties import (
    CreateCustomerProperty,
    CreateCustomerPropertyOption,
    UpdateCustomerProperty,
    UpdateCustomerPropertyOption,
)
from plane.models.v2.cycles import CreateCycle, UpdateCycle
from plane.models.v2.estimates import CreateEstimate, UpdateEstimate
from plane.models.v2.modules import CreateModule, UpdateModule
from plane.models.v2.projects import CreateProject, UpdateProject

BASE = "https://api.example.com/api/v2/workspaces/acme/"
OWNER = "c2e93435-5588-4efb-8dbb-537b5ea317fe"
OPTION = "7dce6651-fef2-4d2e-8ea3-1b6cdc0be5ef"

PROJECT_CASES = [
    ("cycles", Cycles, CreateCycle, UpdateCycle, {"owned_by_id": OWNER}, {}),
    ("modules", Modules, CreateModule, UpdateModule, {"member_ids": [OWNER]}, {"member_ids": []}),
    (
        "estimates",
        Estimates,
        CreateEstimate,
        UpdateEstimate,
        {"last_used": True},
        {"last_used": False},
    ),
]


@pytest.mark.parametrize(
    ("resource", "api", "create", "update", "explicit", "clear"), PROJECT_CASES
)
@responses.activate
def test_project_scoped_writes(config, resource, api, create, update, explicit, clear):
    methods = api(V2Transport(config))
    collection = f"{BASE}projects/ENG/{resource}/"
    detail = collection + "id/"
    for values in (explicit, clear, {}):
        body = {"name": "Test", **values}
        responses.post(
            collection,
            status=201,
            json={"id": "id", **body},
            match=[matchers.json_params_matcher(body)],
        )
        responses.patch(
            detail,
            json={"id": "id", **values},
            match=[matchers.json_params_matcher(values)],
        )
        created = methods.create("acme", "ENG", create(**body))
        updated = methods.update("acme", "ENG", created.id, update(**values))
        for field, value in values.items():
            assert getattr(created, field) == getattr(updated, field) == value


@pytest.mark.parametrize(
    "html",
    [{"description_html": "<p>Both</p>"}, {"description_html": None}, {"description_html": ""}, {}],
)
@responses.activate
def test_project_html_and_plain_description(config, html):
    projects = Projects(V2Transport(config))
    body = {"description": "Caller plain", **html}
    responses.post(
        f"{BASE}projects/",
        status=201,
        json={"id": "id", **body},
        match=[matchers.json_params_matcher({"name": "Test", "identifier": "ENG", **body})],
    )
    responses.patch(
        f"{BASE}projects/id/",
        json={"id": "id", **body},
        match=[matchers.json_params_matcher(body)],
    )
    created = projects.create("acme", CreateProject(name="Test", identifier="ENG", **body))
    updated = projects.update("acme", created.id, UpdateProject(**body))
    assert created.description == updated.description == "Caller plain"
    if html:
        assert updated.description_html == html["description_html"]


@pytest.mark.parametrize(
    "options",
    [
        [{"id": OPTION, "is_default": False}, {"name": "Append"}],
        [],
        None,
    ],
)
@responses.activate
def test_picklist_option_edit_append_and_omission(config, options):
    properties = CustomerProperties(V2Transport(config))
    url = BASE + "customer-properties/id/"
    body = {"options": options} if options is not None else {}
    option = {
        "id": OPTION,
        "name": "Retained",
        "description": "",
        "is_default": False,
        "is_active": True,
        "sort_order": 0,
        "logo_props": {},
        "external_id": None,
        "external_source": None,
        "parent_id": None,
        "property_id": "id",
        "workspace_id": "workspace",
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-01T00:00:00Z",
        "created_by_id": None,
        "updated_by_id": None,
    }
    response = {"id": "id", "options": [option]}
    responses.patch(url, json=response, match=[matchers.json_params_matcher(body)])
    data = UpdateCustomerProperty()
    if options is not None:
        data = UpdateCustomerProperty(
            options=[UpdateCustomerPropertyOption(**option) for option in options]
        )
    updated = properties.update("acme", "id", data)
    assert updated.options and updated.options[0].id == OPTION
    assert updated.options[0].is_default is False


@pytest.mark.parametrize("options", [[{"name": "First", "is_default": False}], [], None])
@responses.activate
def test_picklist_create_options(config, options):
    properties = CustomerProperties(V2Transport(config))
    body = {"display_name": "Tier", "property_type": "OPTION"}
    if options is not None:
        body["options"] = options
    responses.post(
        BASE + "customer-properties/",
        status=201,
        json={"id": "id", "display_name": "Tier"},
        match=[matchers.json_params_matcher(body)],
    )
    data = CreateCustomerProperty(
        display_name="Tier",
        property_type="OPTION",
        options=(
            None
            if options is None
            else [CreateCustomerPropertyOption(**option) for option in options]
        ),
    )
    assert properties.create("acme", data).id == "id"
