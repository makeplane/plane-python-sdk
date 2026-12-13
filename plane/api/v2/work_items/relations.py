"""Typed work-item relations identified by link UUID."""

from __future__ import annotations

from typing import Literal

from pydantic import TypeAdapter

from ....models.v2.work_items import RelationDirection, WorkItemRelation, WorkItemRelationCreate
from .._kernel.pagination import Page
from .._kernel.resource import V2Resource


class WorkItemRelations(
    V2Resource[WorkItemRelation, WorkItemRelationCreate, WorkItemRelationCreate]
):
    path = "/workspaces/{slug}/projects/{project_id}/work-items/{work_item_id}/relations/"
    model = WorkItemRelation
    operations = {
        "list": "work_item_relations_list",
        "retrieve": "work_item_relations_retrieve",
        "create": "work_item_relations_create",
        "delete": "work_item_relations_destroy",
    }

    def list(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        related_work_item_id: str | None = None,
        relation_definition_id: str | None = None,
        direction: RelationDirection | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        cursor: str | None = None,
        paginate: Literal["offset", "cursor"] | None = None,
        count: bool | None = None,
    ) -> Page[WorkItemRelation]:
        """Fetch a page of links relative to the path work item."""
        return self._list(
            slug=slug,
            project_id=project,
            work_item_id=work_item,
            params={
                "related_work_item_id": related_work_item_id,
                "relation_definition_id": relation_definition_id,
                "direction": direction,
                "per_page": per_page,
                "offset": offset,
                "cursor": cursor,
                "paginate": paginate,
                "count": count,
            },
        )

    def create(
        self, slug: str, project: str, work_item: str, data: WorkItemRelationCreate
    ) -> list[WorkItemRelation]:
        """Create links and return all confirmed links for the requested targets."""
        payload = self._custom_request(
            "create", data=data, slug=slug, project_id=project, work_item_id=work_item
        )
        return TypeAdapter(list[WorkItemRelation]).validate_python(payload)

    def retrieve(
        self, slug: str, project: str, work_item: str, relation_id: str
    ) -> WorkItemRelation:
        return self._retrieve(pk=relation_id, slug=slug, project_id=project, work_item_id=work_item)

    def delete(self, slug: str, project: str, work_item: str, relation_id: str) -> None:
        """Unlink by the link's UUID."""
        self._delete(pk=relation_id, slug=slug, project_id=project, work_item_id=work_item)
