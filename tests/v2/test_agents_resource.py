import json
from datetime import datetime, timezone

import pytest
import responses

from plane.api.v2._kernel.errors import PlaneAPIError
from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.agents import Agents
from plane.config import Configuration
from plane.models.v2.agents import (
    AgentResourceInput,
    AgentTriggerInput,
    CreateAgent,
    UpdateAgent,
)

BASE = "https://api.example.com/api/v2/workspaces/acme/agents"

AGENT = {
    "id": "a1",
    "name": "Triage helper",
    "is_active": True,
    "max_credit_usage": 200,
    "mcp_cred_usage_type": "agent_creator",
    "updated_at": "2026-12-18T09:30:12.345678Z",
    "triggers": [
        {
            "id": "t1",
            "type": "workitem_created",
            "config": {"project_id__in": ["p1"]},
            "is_active": True,
        }
    ],
    "resources": [
        {"id": "r1", "name": "All projects", "resource_type": "plane_project", "resource_id": None}
    ],
}


@pytest.fixture
def agents(config: Configuration) -> Agents:
    return Agents(V2Transport(config))


@responses.activate
def test_list_reads_rows_with_their_triggers_and_resources(agents: Agents) -> None:
    responses.get(f"{BASE}/", json={"data": [AGENT], "pagination": {"style": "offset"}})

    page = agents.list("acme", is_active=True)

    agent = page.data[0]
    assert agent.triggers is not None and agent.triggers[0].config == {"project_id__in": ["p1"]}
    assert agent.resources is not None and agent.resources[0].resource_id is None
    assert "is_active=true" in responses.calls[0].request.url.lower()


@responses.activate
def test_iterate_follows_the_cursor(agents: Agents) -> None:
    responses.get(
        f"{BASE}/",
        json={
            "data": [AGENT],
            "pagination": {"style": "cursor"},
            "has_more": True,
            "next_cursor": "c2",
        },
    )
    responses.get(
        f"{BASE}/",
        json={
            "data": [{**AGENT, "id": "a2"}],
            "pagination": {"style": "cursor"},
            "has_more": False,
        },
    )

    ids = [agent.id for agent in agents.iterate("acme", paginate="cursor")]

    assert ids == ["a1", "a2"]
    assert "cursor=c2" in responses.calls[1].request.url


def test_list_rejects_an_unknown_field_before_the_request(agents: Agents) -> None:
    with pytest.raises(ValueError, match="Unknown field"):
        agents.list("acme", fields=["bogus"])  # type: ignore[list-item]


@responses.activate
def test_retrieve_keeps_updated_at_to_the_microsecond(agents: Agents) -> None:
    responses.get(f"{BASE}/a1/", json=AGENT)

    agent = agents.retrieve("acme", "a1")

    assert agent.updated_at == datetime(2026, 12, 18, 9, 30, 12, 345678, tzinfo=timezone.utc)
    assert agent.mcp_cred_usage_type == "agent_creator"


@responses.activate
def test_create_sends_the_rows_and_leaves_out_what_was_not_given(agents: Agents) -> None:
    responses.post(f"{BASE}/", json=AGENT, status=201)

    agents.create(
        "acme",
        CreateAgent(
            name="Triage helper",
            triggers=[
                AgentTriggerInput(type="workitem_created", config={"project_id__in": ["p1"]})
            ],
            resources=[AgentResourceInput(name="All projects", resource_type="plane_project")],
        ),
    )

    assert json.loads(responses.calls[0].request.body) == {
        "name": "Triage helper",
        "triggers": [{"type": "workitem_created", "config": {"project_id__in": ["p1"]}}],
        "resources": [{"name": "All projects", "resource_type": "plane_project"}],
    }


@responses.activate
def test_update_sends_only_the_fields_set_and_an_explicit_null(agents: Agents) -> None:
    responses.patch(f"{BASE}/a1/", json=AGENT)
    read_at = datetime(2026, 12, 18, 9, 30, 12, 345678, tzinfo=timezone.utc)

    agents.update(
        "acme",
        "a1",
        UpdateAgent(max_credit_usage=500, model_id=None, triggers=[], expected_updated_at=read_at),
    )

    assert json.loads(responses.calls[0].request.body) == {
        "max_credit_usage": 500,
        "model_id": None,
        "triggers": [],
        "expected_updated_at": "2026-12-18T09:30:12.345678Z",
    }


@responses.activate
def test_a_stale_update_raises_agent_changed(agents: Agents) -> None:
    responses.patch(
        f"{BASE}/a1/",
        status=409,
        json={
            "type": "about:blank",
            "title": "Conflict",
            "status": 409,
            "code": "agent_changed",
            "detail": "The agent was changed after it was read.",
        },
    )

    with pytest.raises(PlaneAPIError) as raised:
        agents.update("acme", "a1", UpdateAgent(name="Renamed"))

    assert raised.value.status == 409
    assert raised.value.code == "agent_changed"


@responses.activate
def test_find_by_name_asks_the_server_once(agents: Agents) -> None:
    responses.get(f"{BASE}/", json={"data": [AGENT], "pagination": {"style": "offset"}})

    found = agents.find_by_name("acme", "Triage helper")

    assert found.id == "a1"
    assert len(responses.calls) == 1
    assert "name=Triage+helper" in responses.calls[0].request.url
