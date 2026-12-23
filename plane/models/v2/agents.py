"""Native agent models for api_v2.

A native agent is a workspace's own AI agent: its instructions, the triggers that start it
(an event, a schedule, a mention) and the resources it is given (projects, web search, a
connector). It runs as its own bot user; its runs are `client.v2.workspaces.agent_runs`."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict

McpCredUsageType = Literal["agent_creator", "agent_user"]
"""Whose sign-in the agent's connectors use: its creator's, or that of the person whose action
started the run. With `agent_user`, scheduled runs and runs started by a `workitem_*` trigger use
the creator's."""

AgentTriggerType = Literal[
    "mention",
    "assignment",
    "schedule",
    "workitem_created",
    "workitem_updated",
    "workitem_state_changed",
    "workitem_assignee_changed",
    "workitem_comment_added",
    "slack_message_posted",
    "slack_reaction_added",
    "github_pr_opened",
    "github_pr_merged",
    "github_issue_opened",
    "github_label_added",
]
AgentResourceType = Literal["web_search", "mcp_application", "plane_project"]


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
    A `plane_project` with no `resource_id` covers every project."""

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
    model_id: str | None = None
    is_active: bool | None = None
    template_id: str | None = None
    max_credit_usage: int | None = None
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

    type: AgentTriggerType
    config: dict[str, Any] | None = None
    is_active: bool | None = None


class AgentResourceInput(BaseModel):
    """One resource grant in a create or update body. A `plane_project` without a
    `resource_id` grants every project; an `mcp_application` needs the connector's id. Give each
    row of one `resource_type` its own `slug`."""

    model_config = ConfigDict(extra="ignore")

    name: str
    resource_type: AgentResourceType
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
    avatar_props: Any = None
    instructions_html: str | None = None
    model_id: str | None = None
    is_active: bool | None = None
    max_credit_usage: int | None = None
    mcp_cred_usage_type: McpCredUsageType | None = None
    triggers: list[AgentTriggerInput] | None = None
    resources: list[AgentResourceInput] | None = None


class CreateAgent(_AgentWrite):
    """POST body."""

    name: str


class UpdateAgent(_AgentWrite):
    """PATCH body: only the fields you set are sent, so `model_id=None` clears it.

    `expected_updated_at` is the agent's `updated_at` as you read it. With it, the update is
    refused with a 409 `agent_changed` when someone changed the agent after that read,
    instead of overwriting their change."""

    name: str | None = None
    expected_updated_at: datetime | None = None
