"""Typed custom work-item relation entries identified by entry UUID."""

from __future__ import annotations

from pydantic import TypeAdapter

from ....models.v2.work_items import (
    RelationDirection,
    WorkItemRelationEntry,
    WorkItemRelationEntryCreate,
)
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource


class WorkItemRelationEntries(
    V2Resource[WorkItemRelationEntry, WorkItemRelationEntryCreate, WorkItemRelationEntryCreate]
):
    path = "/workspaces/{slug}/projects/{project_id}/work-items/{work_item_id}/relation-entries/"
    model = WorkItemRelationEntry
    operations = {
        "list": "work_item_relation_entries_list",
        "retrieve": "work_item_relation_entries_retrieve",
        "create": "work_item_relation_entries_create",
        "delete": "work_item_relation_entries_destroy",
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
        paginate: PaginateStyle | None = None,
        count: bool | None = None,
    ) -> Page[WorkItemRelationEntry]:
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
        self, slug: str, project: str, work_item: str, data: WorkItemRelationEntryCreate
    ) -> list[WorkItemRelationEntry]:
        """Create links and return all confirmed links for the requested targets."""
        payload = self._custom_request(
            "create", data=data, slug=slug, project_id=project, work_item_id=work_item
        )
        return TypeAdapter(list[WorkItemRelationEntry]).validate_python(payload)

    def retrieve(
        self, slug: str, project: str, work_item: str, relation: str
    ) -> WorkItemRelationEntry:
        return self._retrieve(pk=relation, slug=slug, project_id=project, work_item_id=work_item)

    def delete(self, slug: str, project: str, work_item: str, relation: str) -> None:
        """Unlink by the link's UUID."""
        self._delete(pk=relation, slug=slug, project_id=project, work_item_id=work_item)
