"""Typed work-item dependencies identified by link UUID."""

from __future__ import annotations

from typing import Literal

from pydantic import TypeAdapter

from ....models.v2.work_items import (
    DependencyRelationType,
    WorkItemDependency,
    WorkItemDependencyCreate,
)
from .._kernel.pagination import Page
from .._kernel.resource import V2Resource


class WorkItemDependencies(
    V2Resource[WorkItemDependency, WorkItemDependencyCreate, WorkItemDependencyCreate]
):
    path = "/workspaces/{slug}/projects/{project_id}/work-items/{work_item_id}/dependencies/"
    model = WorkItemDependency
    operations = {
        "list": "work_item_dependencies_list",
        "retrieve": "work_item_dependencies_retrieve",
        "create": "work_item_dependencies_create",
        "delete": "work_item_dependencies_destroy",
    }

    def list(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        related_work_item_id: str | None = None,
        relation_type: DependencyRelationType | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        cursor: str | None = None,
        paginate: Literal["offset", "cursor"] | None = None,
        count: bool | None = None,
    ) -> Page[WorkItemDependency]:
        """Fetch a page of links relative to the path work item."""
        return self._list(
            slug=slug,
            project_id=project,
            work_item_id=work_item,
            params={
                "related_work_item_id": related_work_item_id,
                "relation_type": relation_type,
                "per_page": per_page,
                "offset": offset,
                "cursor": cursor,
                "paginate": paginate,
                "count": count,
            },
        )

    def create(
        self, slug: str, project: str, work_item: str, data: WorkItemDependencyCreate
    ) -> list[WorkItemDependency]:
        """Create links and return all confirmed links for the requested targets."""
        payload = self._custom_request(
            "create", data=data, slug=slug, project_id=project, work_item_id=work_item
        )
        return TypeAdapter(list[WorkItemDependency]).validate_python(payload)

    def retrieve(
        self, slug: str, project: str, work_item: str, dependency_id: str
    ) -> WorkItemDependency:
        return self._retrieve(
            pk=dependency_id, slug=slug, project_id=project, work_item_id=work_item
        )

    def delete(self, slug: str, project: str, work_item: str, dependency_id: str) -> None:
        """Unlink by the link's UUID."""
        self._delete(pk=dependency_id, slug=slug, project_id=project, work_item_id=work_item)
