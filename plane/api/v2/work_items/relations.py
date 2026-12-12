"""Work item relations (api_v2). `list`/`create` return a single dict-shaped
object, not a paginated collection -- directions are a per-workspace-defined
dynamic label set (see `work_item_relation_definitions`)."""

from __future__ import annotations

from uuid import UUID

from pydantic import TypeAdapter

from ....models.v2.work_items import (
    WorkItemRelationCreate,
    WorkItemRelationCreatedItem,
    WorkItemRelationList,
)
from .._kernel.resource import V2Resource


class WorkItemRelations(
    V2Resource[WorkItemRelationList, WorkItemRelationCreate, WorkItemRelationCreate]
):
    path = "/workspaces/{slug}/projects/{project_id}/work-items/{work_item_id}/relations/"
    model = WorkItemRelationList
    operations = {
        "list": "work_item_relations_list",
        "create": "work_item_relations_create",
        "delete": "work_item_relations_destroy",
        "delete_by_definition": "work_item_relations_destroy_by_definition",
    }

    extra_paths = {
        "delete_by_definition": path
        + "{related_work_item_id}/by-definition/{relation_definition_id}/",
    }

    def list(self, slug: str, project: str, work_item: str) -> WorkItemRelationList:
        """Every related work item id, grouped by relation-definition direction.

        The response is one dict-shaped object rather than a paginated collection, so
        this is `_retrieve_singleton` under a `list` action -- the same URL a
        hand-rolled `transport.request` built, plus `_query`'s validation of anything
        the golden declares on `work_item_relations_list`."""
        return self._retrieve_singleton(
            action="list", slug=slug, project_id=project, work_item_id=work_item
        )

    def create(
        self, slug: str, project: str, work_item: str, data: WorkItemRelationCreate
    ) -> WorkItemRelationList:
        return self._create(data, slug=slug, project_id=project, work_item_id=work_item)

    def create_items(
        self, slug: str, project: str, work_item: str, data: WorkItemRelationCreate
    ) -> list[WorkItemRelationCreatedItem]:
        """Create edges and return the legacy projection of newly linked items."""
        payload = self.transport.request(
            "POST",
            self._collection_url("create", slug=slug, project_id=project, work_item_id=work_item)
            + "create-items/",
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return TypeAdapter(list[WorkItemRelationCreatedItem]).validate_python(payload)

    def delete(self, slug: str, project: str, work_item: str, related_work_item: str) -> None:
        """Delete by the *related* work item's id, not a relation-row id -- the API
        has no separate id for a relation; the pair `(work_item, related_work_item)`
        identifies which one to remove."""
        return self._delete(
            pk=related_work_item, slug=slug, project_id=project, work_item_id=work_item
        )

    def delete_by_definition(
        self,
        slug: str,
        project: str,
        work_item: str,
        related_work_item: str,
        definition: str,
    ) -> None:
        """Unlink one definition using the version-specific endpoint. No fallback delete."""
        self._custom_request(
            "delete_by_definition",
            method="DELETE",
            slug=slug,
            project_id=project,
            work_item_id=work_item,
            related_work_item_id=related_work_item,
            relation_definition_id=str(UUID(definition)),
        )
