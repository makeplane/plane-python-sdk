"""Initiative projects (api_v2) -- membership bridge between an initiative and
projects."""

from __future__ import annotations

import builtins
from collections.abc import Sequence
from typing import Literal

from ....models.v2.initiatives import InitiativeChildManageRequest, InitiativeChildManageResponse
from ....models.v2.projects import Project
from .._generated.constants import InitiativesProjectsListField
from .._kernel.pagination import Page, PaginateStyle, parse_page
from .._kernel.resource import V2Resource

InitiativeProjectsExpand = Literal["project_lead", "default_assignee"]

__all__ = ["InitiativeProjects"]


class InitiativeProjects(
    V2Resource[
        InitiativeChildManageResponse, InitiativeChildManageRequest, InitiativeChildManageRequest
    ]
):
    """Membership bridge between an initiative and projects: `add` attaches
    projects to the initiative, `remove` detaches them. Both POST to
    `.../initiatives/{initiative_id}/projects/` and return confirmed links for
    adds and actual removals for removes."""

    path = "/workspaces/{slug}/initiatives/{initiative_id}/projects/"
    model = InitiativeChildManageResponse
    operations = {
        "list": "initiatives_projects_list",
        "bridge": "initiatives_projects",
    }

    def list(
        self,
        slug: str,
        initiative: str,
        *,
        fields: Sequence[InitiativesProjectsListField] | None = None,
        expand: Sequence[InitiativeProjectsExpand] | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        count: bool | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
    ) -> Page[Project]:
        """List the visible projects linked to this initiative."""
        payload = self._custom_request(
            "list",
            method="GET",
            params={
                "fields": fields,
                "expand": expand,
                "per_page": per_page,
                "offset": offset,
                "count": count,
                "paginate": paginate,
                "cursor": cursor,
            },
            slug=slug,
            initiative_id=initiative,
        )
        return parse_page(payload, Project)

    def add(self, slug: str, initiative: str, project_ids: Sequence[str]) -> builtins.list[str]:
        """Attach 1..100 projects to this initiative; returns confirmed links,
        including already-attached projects."""
        return self._bridge(key="add", ids=project_ids, slug=slug, initiative_id=initiative)

    def remove(self, slug: str, initiative: str, project_ids: Sequence[str]) -> builtins.list[str]:
        """Detach 1..100 projects from this initiative; returns the ids
        actually removed."""
        return self._bridge(key="remove", ids=project_ids, slug=slug, initiative_id=initiative)
