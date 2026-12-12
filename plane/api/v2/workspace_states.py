"""Workspace state catalog and cross-project state reads (api_v2)."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from typing_extensions import Unpack

from ...models.v2.states import CreateWorkspaceState, State, UpdateWorkspaceState
from ._generated.constants import (
    WorkspaceStatesCreateField,
    WorkspaceStatesListField,
    WorkspaceStatesListFilters,
    WorkspaceStatesListOrderBy,
    WorkspaceStatesPartialUpdateField,
    WorkspaceStatesRetrieveField,
)
from ._kernel.pagination import Page, PaginateStyle
from ._kernel.resource import V2Resource


class WorkspaceStates(V2Resource[State, CreateWorkspaceState, UpdateWorkspaceState]):
    path = "/workspaces/{slug}/states/"
    model = State
    operations = {
        "list": "workspace_states_list",
        "retrieve": "workspace_states_retrieve",
        "create": "workspace_states_create",
        "update": "workspace_states_partial_update",
        "delete": "workspace_states_destroy",
    }

    def list(
        self,
        slug: str,
        *,
        fields: Sequence[WorkspaceStatesListField] | None = None,
        order_by: WorkspaceStatesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[WorkspaceStatesListFilters],
    ) -> Page[State]:
        """One page of states visible in this workspace."""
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
        fields: Sequence[WorkspaceStatesListField] | None = None,
        order_by: WorkspaceStatesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[WorkspaceStatesListFilters],
    ) -> Iterator[State]:
        """Every state, following pages automatically."""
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
        state: str,
        *,
        fields: Sequence[WorkspaceStatesRetrieveField] | None = None,
    ) -> State:
        return self._retrieve(pk=state, params={"fields": fields}, slug=slug)

    def find_by_name(self, slug: str, name: str) -> State:
        """The one state with this name; raises if none or several match."""
        return self._find_one(filters={"name": name}, slug=slug)

    def create(
        self,
        slug: str,
        data: CreateWorkspaceState,
        *,
        fields: Sequence[WorkspaceStatesCreateField] | None = None,
    ) -> State:
        return self._create(data, params={"fields": fields}, slug=slug)

    def update(
        self,
        slug: str,
        state: str,
        data: UpdateWorkspaceState,
        *,
        fields: Sequence[WorkspaceStatesPartialUpdateField] | None = None,
    ) -> State:
        return self._update(data, pk=state, params={"fields": fields}, slug=slug)

    def delete(self, slug: str, state: str) -> None:
        return self._delete(pk=state, slug=slug)
