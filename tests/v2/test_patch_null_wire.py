"""An explicit `None` on a clearable field reaches the wire as `null`, and nothing else does."""

import json
import re

import pytest
import responses

from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.customers import Customers
from plane.api.v2.initiatives import Initiatives
from plane.api.v2.milestones import Milestones
from plane.api.v2.modules import Modules
from plane.api.v2.pages import ProjectPages, WikiPages
from plane.api.v2.projects import Projects
from plane.api.v2.releases import Releases
from plane.api.v2.teamspaces import Teamspaces
from plane.models.v2.customers import UpdateCustomer
from plane.models.v2.initiatives import UpdateInitiative
from plane.models.v2.milestones import UpdateMilestone
from plane.models.v2.modules import UpdateModule
from plane.models.v2.pages import UpdatePage
from plane.models.v2.projects import UpdateProject
from plane.models.v2.releases import UpdateRelease
from plane.models.v2.teamspaces import UpdateTeamspace

CLEARABLE = [
    (Customers, UpdateCustomer, ("acme", "row"), ("employees",)),
    (Initiatives, UpdateInitiative, ("acme", "row"), ("start_date", "end_date", "lead_id")),
    (Milestones, UpdateMilestone, ("acme", "ENG", "row"), ("target_date",)),
    (Modules, UpdateModule, ("acme", "ENG", "row"), ("lead_id", "start_date", "target_date")),
    (
        Projects,
        UpdateProject,
        ("acme", "row"),
        ("project_lead_id", "default_assignee_id", "estimate_id", "start_date", "target_date"),
    ),
    (
        Releases,
        UpdateRelease,
        ("acme", "row"),
        ("release_date", "target_date", "lead_id", "tag_id"),
    ),
    (Teamspaces, UpdateTeamspace, ("acme", "row"), ("lead_id",)),
    (ProjectPages, UpdatePage, ("acme", "ENG", "row"), ("parent_id",)),
    (WikiPages, UpdatePage, ("acme", "row"), ("parent_id",)),
]


@pytest.mark.parametrize(
    ("resource", "model", "ids", "field"),
    [
        pytest.param(resource, model, ids, field, id=f"{resource.__name__}.{field}")
        for resource, model, ids, fields in CLEARABLE
        for field in fields
    ],
)
@responses.activate
def test_update_sends_null_only_for_the_field_the_caller_cleared(
    config, resource, model, ids, field
):
    responses.patch(re.compile(r".*/row/$"), json={"id": "row", "name": "Row"})
    resource(V2Transport(config)).update(*ids, model(**{field: None}))
    assert json.loads(responses.calls[0].request.body) == {field: None}


@pytest.mark.parametrize(
    ("resource", "model", "ids"),
    [pytest.param(*case[:3], id=case[0].__name__) for case in CLEARABLE],
)
@responses.activate
def test_a_field_that_the_caller_left_out_is_not_sent(config, resource, model, ids):
    responses.patch(re.compile(r".*/row/$"), json={"id": "row", "name": "Row"})
    name = "title" if model is UpdateMilestone else "name"
    resource(V2Transport(config)).update(*ids, model(**{name: "Renamed"}))
    assert json.loads(responses.calls[0].request.body) == {name: "Renamed"}


@responses.activate
def test_a_none_outside_the_list_stays_out_next_to_one_that_clears(config):
    responses.patch(re.compile(r".*/row/$"), json={"id": "row", "name": "Row"})
    Customers(V2Transport(config)).update(
        "acme", "row", UpdateCustomer(name="Row", email=None, employees=None)
    )
    assert json.loads(responses.calls[0].request.body) == {"name": "Row", "employees": None}
