"""Native agent models for api_v2.

A native agent is a workspace's own AI agent: its instructions, the triggers that start it
(an event, a schedule, a mention) and the resources it is given (projects, web search, a
connector). It runs as its own bot user; its runs are `client.v2.workspaces.agent_runs`."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict

McpCredUsageType = Literal["agent_creator", "agent_user"]
"""Whose connector sign-in the agent uses: its creator's, or the person it is acting for."""


class AgentTrigger(BaseModel):
    """Something that starts the agent. `config` is shaped by `type`."""

    model_config = ConfigDict(extra="allow")

    id: str
    type: str | None = None
    config: dict[str, Any] | None = None
    is_active: bool | None = None
    last_fired_at: datetime | None = None
    next_fire_at: datetime | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class AgentResource(BaseModel):
    """Something the agent is given: projects, web search or a connector, by `resource_type`.
    A grant with no `resource_id` covers every resource of its type."""

    model_config = ConfigDict(extra="allow")

    id: str
    name: str | None = None
    slug: str | None = None
    resource_type: str | None = None
    resource_id: str | None = None
    is_enabled: bool | None = None
    enabled_tools: list[str] | None = None
    config: dict[str, Any] | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class Agent(BaseModel):
    """A native agent with its triggers and resources. A list leaves out `instructions`,
    `instructions_json` and `instructions_html` unless `fields=` asks for them."""

    model_config = ConfigDict(extra="allow")

    id: str
    name: str | None = None
    slug: str | None = None
    description: str | None = None
    skills: Any = None
    prompts: Any = None
    avatar_props: Any = None
    avatar_asset_id: str | None = None
    avatar_url: str | None = None
    instructions: str | None = None
    instructions_json: Any = None
    instructions_html: str | None = None
    model_provider: str | None = None
    model_id: str | None = None
    temperature: float | None = None
    max_iterations: int | None = None
    timeout_seconds: int | None = None
    is_active: bool | None = None
    template_id: str | None = None
    max_concurrent_runs: int | None = None
    max_token_usage: int | None = None
    max_credit_usage: int | None = None
    token_used: int | None = None
    test_run_status: Any = None
    credential_id: str | None = None
    mcp_cred_usage_type: McpCredUsageType | None = None
    bot_user_id: str | None = None
    triggers: list[AgentTrigger] | None = None
    resources: list[AgentResource] | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    created_by_id: str | None = None
    updated_by_id: str | None = None


class AgentTriggerInput(BaseModel):
    """One trigger in a create or update body. Plane checks `config` against `type`."""

    model_config = ConfigDict(extra="ignore")

    type: str
    config: dict[str, Any] | None = None
    is_active: bool | None = None


class AgentResourceInput(BaseModel):
    """One resource grant in a create or update body. Leave out `resource_id` to grant
    every resource of the type (every project, say)."""

    model_config = ConfigDict(extra="ignore")

    name: str
    resource_type: str
    slug: str | None = None
    resource_id: str | None = None
    is_enabled: bool | None = None
    enabled_tools: list[str] | None = None
    config: dict[str, Any] | None = None


class _AgentWrite(BaseModel):
    """The fields a create and an update share. A `triggers` or `resources` list replaces
    every saved row of its kind."""

    model_config = ConfigDict(extra="ignore")

    description: str | None = None
    skills: Any = None
    prompts: Any = None
    avatar_props: Any = None
    instructions_json: Any = None
    instructions_html: str | None = None
    model_provider: str | None = None
    model_id: str | None = None
    temperature: float | None = None
    max_iterations: int | None = None
    timeout_seconds: int | None = None
    is_active: bool | None = None
    max_concurrent_runs: int | None = None
    max_token_usage: int | None = None
    max_credit_usage: int | None = None
    mcp_cred_usage_type: McpCredUsageType | None = None
    triggers: list[AgentTriggerInput] | None = None
    resources: list[AgentResourceInput] | None = None


class CreateAgent(_AgentWrite):
    """POST body. `template_id` starts the agent from a template; it can't be changed later."""

    name: str
    template_id: str | None = None


class UpdateAgent(_AgentWrite):
    """PATCH body: only the fields you set are sent, so `model_id=None` clears it.

    `expected_updated_at` is the agent's `updated_at` as you read it. With it, the update is
    refused with a 409 `agent_changed` when someone changed the agent after that read,
    instead of overwriting their change."""

    name: str | None = None
    expected_updated_at: datetime | None = None
