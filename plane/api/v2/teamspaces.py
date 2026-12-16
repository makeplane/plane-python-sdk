"""Teamspaces (api_v2) -- a named grouping of members + projects. Flat CRUD
(no bulk, no upsert). `expand` accepts `lead`."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from typing_extensions import Unpack

from ...models.v2.members import Member
from ...models.v2.projects import Project
from ...models.v2.teamspaces import CreateTeamspace, Teamspace, UpdateTeamspace
from ._generated.constants import (
    TeamspacesCreateField,
    TeamspacesListField,
    TeamspacesListFilters,
    TeamspacesListOrderBy,
    TeamspacesMembersListField,
    TeamspacesPartialUpdateField,
    TeamspacesProjectsListField,
    TeamspacesRetrieveField,
)
from ._kernel.pagination import Page, PaginateStyle, parse_page
from ._kernel.resource import V2Resource


class Teamspaces(V2Resource[Teamspace, CreateTeamspace, UpdateTeamspace]):
    path = "/workspaces/{slug}/teamspaces/"
    extra_paths = {
        "list_members": "/workspaces/{slug}/teamspaces/{teamspace_id}/members/",
        "list_projects": "/workspaces/{slug}/teamspaces/{teamspace_id}/projects/",
    }
    model = Teamspace
    operations = {
        "list": "teamspaces_list",
        "list_members": "teamspaces_members_list",
        "list_projects": "teamspaces_projects_list",
        "retrieve": "teamspaces_retrieve",
        "create": "teamspaces_create",
        "update": "teamspaces_partial_update",
        "delete": "teamspaces_destroy",
    }

    def list(
        self,
        slug: str,
        *,
        fields: Sequence[TeamspacesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: TeamspacesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[TeamspacesListFilters],
    ) -> Page[Teamspace]:
        """One page of teamspaces. `**filters` covers the golden's query filters
        directly, e.g. `lead_id=...`, `name="Platform"`, `search="plat"`."""
        return self._list(
            params={
                "fields": fields,
                "expand": expand,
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
        fields: Sequence[TeamspacesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: TeamspacesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[TeamspacesListFilters],
    ) -> Iterator[Teamspace]:
        """Every teamspace, following pages automatically."""
        return self._iter(
            params={
                "fields": fields,
                "expand": expand,
                "order_by": order_by,
                "per_page": per_page,
                "paginate": paginate,
                "cursor": cursor,
                **filters,
            },
            slug=slug,
        )

    def list_members(
        self,
        slug: str,
        teamspace: str,
        *,
        fields: Sequence[TeamspacesMembersListField] | None = None,
        expand: Sequence[str] | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        count: bool | None = None,
    ) -> Page[Member]:
        """One offset page of active workspace roster rows on this teamspace."""
        payload = self._custom_request(
            "list_members",
            method="GET",
            params={
                "fields": fields,
                "expand": expand,
                "per_page": per_page,
                "offset": offset,
                "count": count,
            },
            slug=slug,
            teamspace_id=teamspace,
        )
        return parse_page(payload, Member)

    def list_projects(
        self,
        slug: str,
        teamspace: str,
        *,
        fields: Sequence[TeamspacesProjectsListField] | None = None,
        expand: Sequence[str] | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        count: bool | None = None,
    ) -> Page[Project]:
        """One offset page of visible projects on this teamspace."""
        payload = self._custom_request(
            "list_projects",
            method="GET",
            params={
                "fields": fields,
                "expand": expand,
                "per_page": per_page,
                "offset": offset,
                "count": count,
            },
            slug=slug,
            teamspace_id=teamspace,
        )
        return parse_page(payload, Project)

    def retrieve(
        self,
        slug: str,
        teamspace: str,
        *,
        fields: Sequence[TeamspacesRetrieveField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> Teamspace:
        return self._retrieve(
            pk=teamspace,
            params={"fields": fields, "expand": expand},
            slug=slug,
        )

    def find_by_name(self, slug: str, name: str) -> Teamspace:
        """The one teamspace with this name; raises if none or several match."""
        return self._find_one(filters={"name": name}, slug=slug)

    def create(
        self,
        slug: str,
        data: CreateTeamspace,
        *,
        fields: Sequence[TeamspacesCreateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> Teamspace:
        return self._create(data, params={"fields": fields, "expand": expand}, slug=slug)

    def update(
        self,
        slug: str,
        teamspace: str,
        data: UpdateTeamspace,
        *,
        fields: Sequence[TeamspacesPartialUpdateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> Teamspace:
        return self._update(
            data,
            pk=teamspace,
            params={"fields": fields, "expand": expand},
            nullable_fields=("lead_id",),
            slug=slug,
        )

    def delete(self, slug: str, teamspace: str) -> None:
        return self._delete(pk=teamspace, slug=slug)
