"""Native agents (api_v2) -- `/workspaces/{slug}/agents/`: a workspace's own AI agents,
each with the triggers that start it and the resources it is given.

Who may do what: workspace admins and members read agents; creating or changing one needs
permission to manage the workspace. Guests get 403, and a workspace without the Agents
feature answers 402.

There is no `delete`: an agent is removed in the web app. Its runs are
`client.v2.workspaces.agent_runs`."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from typing_extensions import Unpack

from ...models.v2.agents import Agent, CreateAgent, UpdateAgent
from ._generated.constants import (
    AgentsCreateField,
    AgentsListField,
    AgentsListFilters,
    AgentsListOrderBy,
    AgentsPartialUpdateField,
    AgentsRetrieveField,
)
from ._kernel.pagination import Page, PaginateStyle
from ._kernel.resource import V2Resource


class Agents(V2Resource[Agent, CreateAgent, UpdateAgent]):
    path = "/workspaces/{slug}/agents/"
    model = Agent
    patch_exclude_unset = True
    operations = {
        "list": "agents_list",
        "retrieve": "agents_retrieve",
        "create": "agents_create",
        "update": "agents_partial_update",
    }

    def list(
        self,
        slug: str,
        *,
        fields: Sequence[AgentsListField] | None = None,
        order_by: AgentsListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[AgentsListFilters],
    ) -> Page[Agent]:
        """One page of agents, newest first. Filter with `is_active` or `name` (exact,
        any case). Rows leave out the instructions unless `fields=` names them."""
        return self._list(
            params={
                "fields": fields,
                "order_by": order_by,
                "per_page": per_page,
                "offset": offset,
                "paginate": paginate,
                "cursor": cursor,
                "count": count,
                **filters,
            },
            slug=slug,
        )

    def iterate(
        self,
        slug: str,
        *,
        fields: Sequence[AgentsListField] | None = None,
        order_by: AgentsListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[AgentsListFilters],
    ) -> Iterator[Agent]:
        """Every agent, following pages automatically."""
        return self._iter(
            params={
                "fields": fields,
                "order_by": order_by,
                "per_page": per_page,
                "paginate": paginate,
                "cursor": cursor,
                **filters,
            },
            slug=slug,
        )

    def retrieve(
        self,
        slug: str,
        agent: str,
        *,
        fields: Sequence[AgentsRetrieveField] | None = None,
    ) -> Agent:
        """An agent by id, with its triggers, resources and instructions."""
        return self._retrieve(pk=agent, params={"fields": fields}, slug=slug)

    def find_by_name(self, slug: str, name: str) -> Agent:
        """The one agent with this name, any case; raises if none or several match."""
        return self._find_one(filters={"name": name}, slug=slug)

    def create(
        self,
        slug: str,
        data: CreateAgent,
        *,
        fields: Sequence[AgentsCreateField] | None = None,
    ) -> Agent:
        """Create an agent with its triggers and resources, checked as the web app checks
        them. A 400 names each bad row by its index (`triggers.1.config`)."""
        return self._create(data, params={"fields": fields}, slug=slug)

    def update(
        self,
        slug: str,
        agent: str,
        data: UpdateAgent,
        *,
        fields: Sequence[AgentsPartialUpdateField] | None = None,
    ) -> Agent:
        """Change an agent. Only the fields set on `data` are sent; a `triggers` or
        `resources` list replaces every saved row of its kind. With
        `data.expected_updated_at`, a change made by someone else since your read answers
        409 `agent_changed`."""
        return self._update(data, pk=agent, params={"fields": fields}, slug=slug)
