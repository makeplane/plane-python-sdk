"""Project cycles (api_v2). `transfer` doesn't fit the CRUD request/response shape
`V2Resource` generates, so it goes through the kernel's custom-action helper
(`_custom_action`) instead of `_action`, which assumes the response is the resource's
own `model`; cycle membership is the `.work_items` bridge (`add`/`remove`).

A fetched row (`retrieve`/`create`, and every row in a `list` page) comes back as a
`LoadedCycle`: it carries the row's data and can reach `.work_items.add(...)` without
the caller repeating `slug`/`project`/`cycle`."""

from __future__ import annotations

import builtins
from collections.abc import Iterator, Mapping, Sequence
from typing import Any

from pydantic import BaseModel
from typing_extensions import Unpack

from ...models.v2.common import BulkWriteResponse
from ...models.v2.cycle_actions import (
    CycleArchive,
    CycleTransfer,
    CycleTransferResult,
    CycleWorkItemManage,
    CycleWorkItemManageResult,
)
from ...models.v2.cycles import CreateCycle, Cycle, UpdateCycle
from ._generated.constants import (
    CyclesCreateField,
    CyclesListField,
    CyclesListFilters,
    CyclesListOrderBy,
    CyclesPartialUpdateField,
    CyclesRetrieveField,
    CyclesUpsertField,
)
from ._kernel.loaded import LoadsNavigableRows
from ._kernel.pagination import Page, PaginateStyle
from ._kernel.resource import V2Resource
from ._kernel.transport import V2Transport
from ._loaded.cycle import LoadedCycle


class CycleWorkItems(
    V2Resource[CycleWorkItemManageResult, CycleWorkItemManage, CycleWorkItemManage]
):
    """Membership bridge between a cycle and work items: `add` moves work items into the
    cycle (re-homing them from any other cycle), `remove` takes them out. Both POST to
    `.../cycles/{cycle_id}/work-items/` and return the ids actually changed."""

    path = "/workspaces/{slug}/projects/{project_id}/cycles/{cycle_id}/work-items/"
    model = CycleWorkItemManageResult
    operations = {
        "bridge": "cycles_work_items_manage",
    }

    def manage(
        self,
        slug: str,
        project: str,
        cycle: str,
        *,
        add: Sequence[str] = (),
        remove: Sequence[str] = (),
    ) -> CycleWorkItemManageResult:
        """Add and remove in one request, with removal winning for IDs on both lists."""
        if not add and not remove:
            raise ValueError("Provide at least one work item to add or remove.")
        return self._custom_action(
            "bridge",
            model=CycleWorkItemManageResult,
            data=CycleWorkItemManage(add=list(add) or None, remove=list(remove) or None),
            slug=slug,
            project_id=project,
            cycle_id=cycle,
        )

    def add(
        self, slug: str, project: str, cycle: str, work_item_ids: Sequence[str]
    ) -> builtins.list[str]:
        """Move 1..100 work items into this cycle; returns the ids actually added
        (already-present ones are omitted)."""
        return self._bridge(
            key="add", ids=work_item_ids, slug=slug, project_id=project, cycle_id=cycle
        )

    def remove(
        self, slug: str, project: str, cycle: str, work_item_ids: Sequence[str]
    ) -> builtins.list[str]:
        """Take 1..100 work items out of this cycle; returns the ids actually removed."""
        return self._bridge(
            key="remove", ids=work_item_ids, slug=slug, project_id=project, cycle_id=cycle
        )


class Cycles(V2Resource[Cycle, CreateCycle, UpdateCycle], LoadsNavigableRows[LoadedCycle]):
    path = "/workspaces/{slug}/projects/{project_id}/cycles/"
    model = Cycle
    loaded_model = LoadedCycle
    loaded_names = ("slug", "project", "cycle")
    operations = {
        "list": "cycles_list",
        "retrieve": "cycles_retrieve",
        "create": "cycles_create",
        "update": "cycles_partial_update",
        "upsert": "cycles_upsert",
        "delete": "cycles_destroy",
        "bulk_create": "cycles_bulk_create",
        "bulk_update": "cycles_bulk_update",
        "bulk_delete": "cycles_bulk_delete",
        "archive": "cycles_archive",
        "unarchive": "cycles_unarchive",
        "transfer": "cycles_transfer",
    }

    def __init__(self, transport: V2Transport) -> None:
        super().__init__(transport)
        self.work_items = CycleWorkItems(transport)

    def _write_payload(self, data: BaseModel) -> dict[str, Any]:
        payload = super()._write_payload(data)
        # An explicitly null bound clears the cycle date; an omitted bound is preserved.
        for field in data.model_fields_set & {"start_date", "end_date"}:
            if getattr(data, field) is None:
                payload[field] = None
        return payload

    def list(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[CyclesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: CyclesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[CyclesListFilters],
    ) -> Page[LoadedCycle]:
        """One page of cycles in this project."""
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
        fields: Sequence[CyclesListField] | None = None,
        expand: Sequence[str] | None = None,
        order_by: CyclesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[CyclesListFilters],
    ) -> Iterator[LoadedCycle]:
        """Every cycle, following pages automatically."""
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
        cycle: str,
        *,
        fields: Sequence[CyclesRetrieveField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedCycle:
        row = self._retrieve(
            pk=cycle, params={"fields": fields, "expand": expand}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def find_by_name(self, slug: str, project: str, name: str) -> LoadedCycle:
        """The one cycle with this name; raises if none or several match."""
        row = self._find_one(filters={"name": name}, slug=slug, project_id=project)
        return self._load(row, slug, project)

    def create(
        self,
        slug: str,
        project: str,
        data: CreateCycle,
        *,
        fields: Sequence[CyclesCreateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedCycle:
        row = self._create(
            data, params={"fields": fields, "expand": expand}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def update(
        self,
        slug: str,
        project: str,
        cycle: str,
        data: UpdateCycle,
        *,
        fields: Sequence[CyclesPartialUpdateField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedCycle:
        row = self._update(
            data,
            pk=cycle,
            params={"fields": fields, "expand": expand},
            slug=slug,
            project_id=project,
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def delete(self, slug: str, project: str, cycle: str) -> None:
        return self._delete(pk=cycle, slug=slug, project_id=project)

    def upsert(
        self,
        slug: str,
        project: str,
        data: CreateCycle,
        *,
        fields: Sequence[CyclesUpsertField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedCycle:
        """Reconciles on (external_source, external_id) when both are set."""
        row = self._upsert(
            data, params={"fields": fields, "expand": expand}, slug=slug, project_id=project
        )
        return self._load(row, slug, project, fields=fields, expand=expand)

    def bulk_create(
        self,
        slug: str,
        project: str,
        items: builtins.list[CreateCycle],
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

    # -- Custom actions ------------------------------------------------------

    def archive(
        self, slug: str, project: str, cycle: str, *, complete_running: bool = False
    ) -> None:
        """Archive an ended cycle or opt in to completing it in the same write."""
        data = CycleArchive(complete_running=True) if complete_running else None
        return self._void_action("archive", pk=cycle, data=data, slug=slug, project_id=project)

    def unarchive(self, slug: str, project: str, cycle: str) -> None:
        """Restore an archived cycle via the bodyless v2 action."""
        return self._void_action("unarchive", pk=cycle, slug=slug, project_id=project)

    def transfer(self, slug: str, project: str, cycle: str, new_cycle: str) -> CycleTransferResult:
        """Move `cycle`'s incomplete work items into `new_cycle`. The source cycle
        must already be completed (server-enforced); the destination must exist in
        the same project."""
        data = CycleTransfer(new_cycle_id=new_cycle)
        return self._custom_action(
            "transfer",
            model=CycleTransferResult,
            pk=cycle,
            data=data,
            slug=slug,
            project_id=project,
        )
