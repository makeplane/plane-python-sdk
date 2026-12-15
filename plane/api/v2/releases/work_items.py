"""Release work-item membership bridge (api_v2)."""

from __future__ import annotations

import builtins
from collections.abc import Sequence

from ....models.v2.releases import (
    ReleaseChildManageRequest,
    ReleaseChildManageResult,
)
from ....models.v2.work_items import WorkItem
from .._generated.constants import ReleasesWorkItemsListField
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import BRIDGE_MAX_IDS, V2Resource


class ReleaseWorkItems(V2Resource[WorkItem, ReleaseChildManageRequest, ReleaseChildManageRequest]):
    """Membership bridge between a release and work items: `add` attaches work
    items to the release, `remove` detaches them. Both POST to
    `.../releases/{release_id}/work-items/` and return the ids actually
    changed."""

    path = "/workspaces/{slug}/releases/{release_id}/work-items/"
    model = WorkItem
    operations = {
        "bridge": "releases_work_items",
        "list": "releases_work_items_list",
    }

    def project_scoped(self) -> ProjectReleaseWorkItems:
        return (
            self
            if isinstance(self, ProjectReleaseWorkItems)
            else ProjectReleaseWorkItems(self.transport)
        )

    def _release_scope(self, project: str | None) -> tuple[ReleaseWorkItems, dict[str, str]]:
        if project is not None:
            if not project.strip():
                raise ValueError("Provide a project ID for project-scoped release work items.")
            return self.project_scoped(), {"project_id": project}
        if isinstance(self, ProjectReleaseWorkItems):
            raise ValueError("Provide a project ID for project-scoped release work items.")
        return self, {}

    def list(
        self,
        slug: str,
        release: str,
        *,
        fields: Sequence[ReleasesWorkItemsListField] | None = None,
        expand: Sequence[str] | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        count: bool | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        project: str | None = None,
    ) -> Page[WorkItem]:
        resource, scope = self._release_scope(project)
        return resource._list(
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
            release_id=release,
            **scope,
        )

    def manage(
        self,
        slug: str,
        release: str,
        data: ReleaseChildManageRequest,
        *,
        project: str | None = None,
    ) -> ReleaseChildManageResult:
        """Return confirmed additions and actual removals in one POST."""
        if not data.add and not data.remove:
            raise ValueError("Provide at least one id to add or remove.")
        if max(len(data.add or ()), len(data.remove or ())) > BRIDGE_MAX_IDS:
            raise ValueError(f"At most {BRIDGE_MAX_IDS} ids per side.")
        resource, scope = self._release_scope(project)
        url = resource._collection_url("bridge", slug=slug, release_id=release, **scope)
        payload = self.transport.request(
            "POST", url, json=data.model_dump(mode="json", exclude_none=True)
        )
        return ReleaseChildManageResult.model_validate(payload)

    def add(
        self, slug: str, release: str, work_item_ids: Sequence[str], *, project: str | None = None
    ) -> builtins.list[str]:
        """Attach 1..100 work items to this release; returns the ids actually
        confirmed (including already-attached items)."""
        resource, scope = self._release_scope(project)
        return resource._bridge(
            key="add", ids=work_item_ids, slug=slug, release_id=release, **scope
        )

    def remove(
        self, slug: str, release: str, work_item_ids: Sequence[str], *, project: str | None = None
    ) -> builtins.list[str]:
        """Detach 1..100 work items from this release; returns the ids
        actually removed."""
        resource, scope = self._release_scope(project)
        return resource._bridge(
            key="remove", ids=work_item_ids, slug=slug, release_id=release, **scope
        )


class ProjectReleaseWorkItems(ReleaseWorkItems):
    """Membership and child reads under an explicitly scoped project release."""

    path = "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/work-items/"
    operations = {
        "bridge": "project_releases_work_items",
        "list": "project_releases_work_items_list",
    }
