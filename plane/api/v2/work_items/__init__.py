"""Work items (api_v2) -- the hardest, and largest, api_v2 resource family.
Project-scoped, with `archive`/`unarchive` plus nested `.comments`/`.attachments`/
`.links`/`.worklogs`/`.activities`/`.relations`/`.dependencies`/`.subscribers`.

A fetched row (`retrieve`/`create`, and every row in a `list` page) comes back as
a `LoadedWorkItem`: it carries the row's data and can reach every child -- `.comments`,
`.attachments`, `.links`, `.worklogs`, `.activities`, `.relations`, `.dependencies`,
`.subscribers` -- without the caller repeating `slug`/`project`/`work_item`."""

from __future__ import annotations

import builtins
from collections.abc import Collection, Iterator, Mapping, Sequence
from urllib.parse import quote

from typing_extensions import Unpack

from ....models.v2.common import BulkWriteResponse
from ....models.v2.work_items import CreateWorkItem, UpdateWorkItem, WorkItem
from .._generated.constants import (
    WorkItemsArchiveField,
    WorkItemsCreateField,
    WorkItemsListField,
    WorkItemsListFilters,
    WorkItemsListOrderBy,
    WorkItemsPartialUpdateField,
    WorkItemsRetrieveField,
    WorkItemsUnarchiveField,
    WorkItemsUpsertField,
)
from .._kernel.loaded import LoadsNavigableRows
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource
from .._kernel.transport import DownloadedAsset, V2Transport
from .._loaded.work_item import LoadedWorkItem
from .activities import WorkItemActivities
from .attachments import WorkItemAttachments
from .comments import WorkItemComments
from .dependencies import WorkItemDependencies
from .links import WorkItemLinks
from .pages import WorkItemPages
from .relations import WorkItemRelations
from .subscribers import WorkItemSubscribersResource
from .worklogs import WorkItemWorklogs
from .workspace import WorkspaceWorkItems

__all__ = [
    "WorkItemActivities",
    "WorkItemAttachments",
    "WorkItemComments",
    "WorkItemDependencies",
    "WorkItemLinks",
    "WorkItemRelations",
    "WorkItemSubscribersResource",
    "WorkItemWorklogs",
    "WorkItems",
    "WorkspaceWorkItems",
]


def _expanded_fields(
    fields: Sequence[str] | None, expand: Sequence[str] | None
) -> Sequence[str] | None:
    if not fields or not expand:
        return fields
    requested = fields.split(",") if isinstance(fields, str) else fields
    expanded = expand.split(",") if isinstance(expand, str) else expand
    return [name.strip() for name in (*requested, *expanded) if name.strip()]


class WorkItems(
    V2Resource[WorkItem, CreateWorkItem, UpdateWorkItem], LoadsNavigableRows[LoadedWorkItem]
):
    path = "/workspaces/{slug}/projects/{project_id}/work-items/"
    model = WorkItem
    patch_exclude_unset = True
    loaded_model = LoadedWorkItem
    loaded_names = ("slug", "project", "work_item")
    operations = {
        "list": "work_items_list",
        "retrieve": "work_items_retrieve",
        "create": "work_items_create",
        "update": "work_items_partial_update",
        "upsert": "work_items_upsert",
        "archive": "work_items_archive",
        "unarchive": "work_items_unarchive",
        "delete": "work_items_destroy",
        "bulk_create": "work_items_bulk_create",
        "bulk_update": "work_items_bulk_update",
        "bulk_delete": "work_items_bulk_delete",
    }

    def __init__(self, transport: V2Transport) -> None:
        super().__init__(transport)
        self.comments = WorkItemComments(transport)
        self.attachments = WorkItemAttachments(transport)
        self.links = WorkItemLinks(transport)
        self.pages = WorkItemPages(transport)
        self.worklogs = WorkItemWorklogs(transport)
        self.activities = WorkItemActivities(transport)
        self.relations = WorkItemRelations(transport)
        self.dependencies = WorkItemDependencies(transport)
        self.subscribers = WorkItemSubscribersResource(transport)

    # -- CRUD ---------------------------------------------------------------

    def list(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[WorkItemsListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: WorkItemsListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        require_pql_confirmation: bool = False,
        **filters: Unpack[WorkItemsListFilters],
    ) -> Page[LoadedWorkItem]:
        """One page of work items in this project.

        `**filters` covers `pql`, `archived="only"`, `state_id`, `priority`, `assignee_id__in`,
        `state_group`, and `search`."""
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
            require_pql_confirmation=require_pql_confirmation,
            slug=slug,
            project_id=project,
        )
        return self._load_page(page, slug, project, fields=_expanded_fields(fields, expand))

    def iterate(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[WorkItemsListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: WorkItemsListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[WorkItemsListFilters],
    ) -> Iterator[LoadedWorkItem]:
        """Every work item in this project, following pages automatically."""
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
        return (
            self._load(row, slug, project, fields=_expanded_fields(fields, expand)) for row in rows
        )

    def retrieve(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        fields: Sequence[WorkItemsRetrieveField] | None = None,
        expand: Sequence[str] | None = None,
        include_custom_field_rows: bool = False,
    ) -> LoadedWorkItem:
        """Fetch by UUID or human-readable key (e.g. `"ENG-12"`)."""
        row = self._retrieve(
            pk=work_item,
            params={
                "fields": fields,
                "expand": expand,
                "include_custom_field_rows": "true" if include_custom_field_rows else None,
            },
            slug=slug,
            project_id=project,
        )
        return self._load(row, slug, project, fields=_expanded_fields(fields, expand))

    def download_description_asset(
        self,
        slug: str,
        project: str,
        work_item: str,
        asset_id: str,
        *,
        max_bytes: int | None = None,
        allowed_content_types: Collection[str] | None = None,
    ) -> DownloadedAsset:
        """Fetch an uploaded description asset and its media type from storage.

        Plane authorizes the asset before handing out a short-lived storage URL.
        The separate storage request uses no Plane credentials.
        """
        detail = self._detail_url(
            work_item, "download_description_asset", slug=slug, project_id=project
        )
        path = f"{detail}description-assets/{quote(asset_id, safe='')}/"
        location = self.transport.get_redirect_location(path)
        return self.transport.download_from_storage(
            location,
            label="Image",
            max_bytes=max_bytes,
            allowed_content_types=allowed_content_types,
        )

    def create(
        self,
        slug: str,
        project: str,
        data: CreateWorkItem,
        *,
        fields: Sequence[WorkItemsCreateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItem:
        """Create a work item. Prefer readable fields over ids where you have them
        (e.g. `CreateWorkItem(name=..., state="Todo", labels=["bug"])`)."""
        row = self._create(
            data, params={"fields": fields, "expand": expand}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=_expanded_fields(fields, expand))

    def update(
        self,
        slug: str,
        project: str,
        work_item: str,
        data: UpdateWorkItem,
        *,
        fields: Sequence[WorkItemsPartialUpdateField] | None = None,
        expand: Sequence[str] | None = None,
        include_custom_field_rows: bool = False,
    ) -> LoadedWorkItem:
        if {"assignee_delta", "label_delta"} & data.model_fields_set:
            detail_url = self._detail_url(work_item, "update", slug=slug, project_id=project)
            payload = self.transport.request(
                "PATCH",
                f"{detail_url}relation-delta/",
                params=self._query({"fields": fields, "expand": expand}, action="update"),
                json=data.model_dump(mode="json", exclude_unset=True),
            )
            return self._load(self.model.model_validate(payload), slug, project, fields=fields)
        row = self._update(
            data,
            pk=work_item,
            params={
                "fields": fields,
                "expand": expand,
                "include_custom_field_rows": "true" if include_custom_field_rows else None,
            },
            slug=slug,
            project_id=project,
        )
        return self._load(row, slug, project, fields=_expanded_fields(fields, expand))

    def delete(self, slug: str, project: str, work_item: str) -> None:
        return self._delete(pk=work_item, slug=slug, project_id=project)

    def upsert(
        self,
        slug: str,
        project: str,
        data: CreateWorkItem,
        *,
        fields: Sequence[WorkItemsUpsertField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItem:
        """Reconciles on (external_source, external_id) when both are set."""
        row = self._upsert(
            data, params={"fields": fields, "expand": expand}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=_expanded_fields(fields, expand))

    def bulk_create(
        self,
        slug: str,
        project: str,
        items: builtins.list[CreateWorkItem],
        *,
        all_or_none: bool = False,
    ) -> BulkWriteResponse:
        return self._bulk_create(items, all_or_none=all_or_none, slug=slug, project_id=project)

    def bulk_update(
        self,
        slug: str,
        project: str,
        items: builtins.list[Mapping[str, object]],
        *,
        all_or_none: bool = False,
    ) -> BulkWriteResponse:
        """Each item is `{"id": <uuid>, ...fields to change}`."""
        if any({"assignee_delta", "label_delta"} & row.keys() for row in items):
            self._check_cap(
                len(items),
                empty_detail="Provide a non-empty list of write bodies, each with an id.",
            )
            return self._batch(
                "bulk-relation-delta",
                {"items": [dict(row) for row in items], "all_or_none": all_or_none},
                slug=slug,
                project_id=project,
            )
        return self._bulk_update(items, all_or_none=all_or_none, slug=slug, project_id=project)

    def bulk_delete(
        self,
        slug: str,
        project: str,
        ids: builtins.list[str],
        *,
        all_or_none: bool = False,
    ) -> BulkWriteResponse:
        return self._bulk_delete(ids, all_or_none=all_or_none, slug=slug, project_id=project)

    # -- Custom verb actions ------------------------------------------------------

    def archive(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        fields: Sequence[WorkItemsArchiveField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItem:
        """Archive a work item, returning it. Only work items in a completed or
        cancelled state can be archived (server-enforced).

        Returns a loaded row, like every other method here that answers with a work
        item -- an archived row still navigates to its own children."""
        row = self._action(
            "archive",
            pk=work_item,
            params={"fields": fields, "expand": expand},
            slug=slug,
            project_id=project,
        )
        return self._load(row, slug, project, fields=_expanded_fields(fields, expand))

    def unarchive(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        fields: Sequence[WorkItemsUnarchiveField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedWorkItem:
        """Restore an archived work item to active status, returning it."""
        row = self._action(
            "unarchive",
            pk=work_item,
            params={"fields": fields, "expand": expand},
            slug=slug,
            project_id=project,
        )
        return self._load(row, slug, project, fields=_expanded_fields(fields, expand))
