"""Work item types (api_v2) -- `WorkItemTypes` (project-scoped) and
`WorkspaceWorkItemTypes` (workspace-scoped) are a different path template, not a
filtered view of each other -- each has its own operationIds. Both expose
`.properties`; `enable`/`import_types`/`schema` are project-only, and two of them
(`enable`, `import_types`) hand no `{pk}` -- they go through the kernel's
`_custom_action`/`_custom_request` against a collection-level `extra_paths`
override, not `_action`. A fetched row comes back `Loaded`
(`LoadedWorkItemType`/`LoadedWorkspaceWorkItemType`), reaching `.properties`
without repeating ids."""

from __future__ import annotations

import builtins
from collections.abc import Iterator, Sequence

from typing_extensions import Unpack

from ....models.v2.work_item_types import (
    CreateWorkItemType,
    UpdateWorkItemType,
    WorkItemType,
    WorkItemTypeImport,
    WorkItemTypeSchema,
)
from .._generated.constants import (
    WorkItemTypesCreateField,
    WorkItemTypesEnableField,
    WorkItemTypesImportField,
    WorkItemTypesListField,
    WorkItemTypesListFilters,
    WorkItemTypesListOrderBy,
    WorkItemTypesMarkDefaultField,
    WorkItemTypesPartialUpdateField,
    WorkItemTypesRetrieveField,
    WorkItemTypesSchemaFilters,
    WorkspaceWorkItemTypesCreateField,
    WorkspaceWorkItemTypesListField,
    WorkspaceWorkItemTypesListFilters,
    WorkspaceWorkItemTypesListOrderBy,
    WorkspaceWorkItemTypesMarkDefaultField,
    WorkspaceWorkItemTypesPartialUpdateField,
    WorkspaceWorkItemTypesRetrieveField,
)
from .._kernel.loaded import LoadsNavigableRows
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource
from .._kernel.transport import V2Transport
from .._loaded.work_item_type import LoadedWorkItemType, LoadedWorkspaceWorkItemType
from .properties import WorkItemTypeProperties, WorkspaceWorkItemTypeProperties

__all__ = [
    "WorkItemTypeProperties",
    "WorkItemTypes",
    "WorkspaceWorkItemTypeProperties",
    "WorkspaceWorkItemTypes",
]


class WorkItemTypes(
    V2Resource[WorkItemType, CreateWorkItemType, UpdateWorkItemType],
    LoadsNavigableRows[LoadedWorkItemType],
):
    path = "/workspaces/{slug}/projects/{project_id}/work-item-types/"
    model = WorkItemType
    loaded_model = LoadedWorkItemType
    loaded_names = ("slug", "project", "type")
    extra_paths = {
        "enable": "/workspaces/{slug}/projects/{project_id}/work-item-types/enable/",
        "import_types": "/workspaces/{slug}/projects/{project_id}/work-item-types/import/",
        "remove_imported_types": "/workspaces/{slug}/projects/{project_id}/work-item-types/import/",
    }
    operations = {
        "remove_imported_types": "work_item_types_remove_imported",
        "list": "work_item_types_list",
        "retrieve": "work_item_types_retrieve",
        "create": "work_item_types_create",
        "update": "work_item_types_partial_update",
        "delete": "work_item_types_destroy",
        "enable": "work_item_types_enable",
        "import_types": "work_item_types_import",
        "mark-default": "work_item_types_mark_default",
        "schema": "work_item_types_schema",
    }

    def __init__(self, transport: V2Transport) -> None:
        super().__init__(transport)
        self.properties = WorkItemTypeProperties(transport)

    def list(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[WorkItemTypesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: WorkItemTypesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[WorkItemTypesListFilters],
    ) -> Page[LoadedWorkItemType]:
        """One page of work item types in this project."""
        page = self._list(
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
            project_id=project,
        )
        return self._load_page(page, slug, project, fields=fields, expand=expand)

    def iterate(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[WorkItemTypesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: WorkItemTypesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[WorkItemTypesListFilters],
    ) -> Iterator[LoadedWorkItemType]:
        """Every work item type in this project, following pages automatically."""
        rows = self._iter(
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
            project_id=project,
        )
        return (self._load(row, slug, project, fields=fields, expand=expand) for row in rows)

    def retrieve(
        self,
        slug: str,
        project: str,
        type: str,
        *,
        fields: Sequence[WorkItemTypesRetrieveField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItemType:
        row = self._retrieve(
            pk=type, params={"fields": fields, "expand": expand}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def find_by_name(self, slug: str, project: str, name: str) -> LoadedWorkItemType:
        """The one work item type with this name; raises if none or several match."""
        row = self._find_one(filters={"name": name}, slug=slug, project_id=project)
        return self._load(row, slug, project)

    def create(
        self,
        slug: str,
        project: str,
        data: CreateWorkItemType,
        *,
        fields: Sequence[WorkItemTypesCreateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItemType:
        row = self._create(
            data, params={"fields": fields, "expand": expand}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def update(
        self,
        slug: str,
        project: str,
        type: str,
        data: UpdateWorkItemType,
        *,
        fields: Sequence[WorkItemTypesPartialUpdateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItemType:
        row = self._update(
            data,
            pk=type,
            params={"fields": fields, "expand": expand},
            slug=slug,
            project_id=project,
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def delete(self, slug: str, project: str, type: str) -> None:
        return self._delete(pk=type, slug=slug, project_id=project)

    def enable(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[WorkItemTypesEnableField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItemType:
        """Enable this project's epic/system work item type (idempotent).
        Collection-level, not per-row -- there is no `{pk}` in
        `.../work-item-types/enable/` -- so this goes through the kernel's
        `_custom_action` against the `extra_paths` override, not `_action`."""
        row = self._custom_action(
            "enable",
            model=self.model,
            params={"fields": fields, "expand": expand},
            slug=slug,
            project_id=project,
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def import_types(
        self,
        slug: str,
        project: str,
        type_ids: Sequence[str],
        *,
        fields: Sequence[WorkItemTypesImportField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> builtins.list[LoadedWorkItemType]:
        """Import a batch and return the project type rows confirmed by the API."""
        payload = self._custom_request(
            "import_types",
            params={"fields": fields, "expand": expand},
            data=WorkItemTypeImport(work_item_types=list(type_ids)),
            slug=slug,
            project_id=project,
        )
        if not isinstance(payload, list):
            raise ValueError("The Plane API did not return an imported type list.")
        return [
            self._load(self.model.model_validate(row), slug, project, fields=fields, expand=expand)
            for row in payload
        ]

    def remove_imported_types(self, slug: str, project: str, type_ids: Sequence[str]) -> None:
        """Remove imported workspace types from a governed project."""
        self._custom_request(
            "remove_imported_types",
            method="DELETE",
            data=WorkItemTypeImport(work_item_types=list(type_ids)),
            slug=slug,
            project_id=project,
        )

    def mark_default(
        self,
        slug: str,
        project: str,
        type: str,
        *,
        fields: Sequence[WorkItemTypesMarkDefaultField] | None = None,
    ) -> LoadedWorkItemType:
        """Make this the project's default work item type for new work items."""
        row = self._action(
            "mark-default", pk=type, params={"fields": fields}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=fields)

    def schema(
        self, slug: str, project: str, type: str, **filters: Unpack[WorkItemTypesSchemaFilters]
    ) -> WorkItemTypeSchema:
        """The type's writable standard fields (with options inline) plus its
        custom properties -- what a client needs to build a create/update form.
        The response is its own envelope (`WorkItemTypeSchema`), not a
        `WorkItemType` row, so it is not loaded -- there is nothing here for it to
        reach. A GET, unlike every other custom action on this class, so it goes
        through `_custom_action` rather than `_action`."""
        return self._custom_action(
            "schema",
            model=WorkItemTypeSchema,
            method="GET",
            pk=type,
            params=dict(filters),
            slug=slug,
            project_id=project,
        )


class WorkspaceWorkItemTypes(
    V2Resource[WorkItemType, CreateWorkItemType, UpdateWorkItemType],
    LoadsNavigableRows[LoadedWorkspaceWorkItemType],
):
    path = "/workspaces/{slug}/work-item-types/"
    model = WorkItemType
    loaded_model = LoadedWorkspaceWorkItemType
    loaded_names = ("slug", "type")
    operations = {
        "list": "workspace_work_item_types_list",
        "retrieve": "workspace_work_item_types_retrieve",
        "create": "workspace_work_item_types_create",
        "update": "workspace_work_item_types_partial_update",
        "delete": "workspace_work_item_types_destroy",
        "mark-default": "workspace_work_item_types_mark_default",
    }

    def __init__(self, transport: V2Transport) -> None:
        super().__init__(transport)
        self.properties = WorkspaceWorkItemTypeProperties(transport)

    def list(
        self,
        slug: str,
        *,
        fields: Sequence[WorkspaceWorkItemTypesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: WorkspaceWorkItemTypesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[WorkspaceWorkItemTypesListFilters],
    ) -> Page[LoadedWorkspaceWorkItemType]:
        """One page of work item types across the whole workspace."""
        page = self._list(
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
        return self._load_page(page, slug, fields=fields, expand=expand)

    def iterate(
        self,
        slug: str,
        *,
        fields: Sequence[WorkspaceWorkItemTypesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: WorkspaceWorkItemTypesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[WorkspaceWorkItemTypesListFilters],
    ) -> Iterator[LoadedWorkspaceWorkItemType]:
        """Every work item type in the workspace, following pages automatically."""
        rows = self._iter(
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
        return (self._load(row, slug, fields=fields, expand=expand) for row in rows)

    def retrieve(
        self,
        slug: str,
        type: str,
        *,
        fields: Sequence[WorkspaceWorkItemTypesRetrieveField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkspaceWorkItemType:
        row = self._retrieve(pk=type, params={"fields": fields, "expand": expand}, slug=slug)
        return self._load(row, slug, fields=fields, expand=expand)

    def find_by_name(self, slug: str, name: str) -> LoadedWorkspaceWorkItemType:
        """The one workspace-level type with this name; raises if none or several match."""
        row = self._find_one(filters={"name": name}, slug=slug)
        return self._load(row, slug)

    def create(
        self,
        slug: str,
        data: CreateWorkItemType,
        *,
        fields: Sequence[WorkspaceWorkItemTypesCreateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkspaceWorkItemType:
        row = self._create(data, params={"fields": fields, "expand": expand}, slug=slug)
        return self._load(row, slug, fields=fields, expand=expand)

    def update(
        self,
        slug: str,
        type: str,
        data: UpdateWorkItemType,
        *,
        fields: Sequence[WorkspaceWorkItemTypesPartialUpdateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkspaceWorkItemType:
        row = self._update(data, pk=type, params={"fields": fields, "expand": expand}, slug=slug)
        return self._load(row, slug, fields=fields, expand=expand)

    def delete(self, slug: str, type: str) -> None:
        return self._delete(pk=type, slug=slug)

    def mark_default(
        self,
        slug: str,
        type: str,
        *,
        fields: Sequence[WorkspaceWorkItemTypesMarkDefaultField] | None = None,
    ) -> LoadedWorkspaceWorkItemType:
        """Make this the workspace's default work item type."""
        row = self._action("mark-default", pk=type, params={"fields": fields}, slug=slug)
        return self._load(row, slug, fields=fields)
