"""Work item attachments (api_v2). `create` returns presigned upload instructions;
`update(..., WorkItemAttachmentConfirm(is_uploaded=True))` marks it uploaded.
Use `upload_and_confirm` to transfer bytes to storage and confirm registration."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

import requests
from typing_extensions import Unpack

from ....models.v2.work_items import (
    CreateWorkItemAttachment,
    WorkItemAttachment,
    WorkItemAttachmentConfirm,
    WorkItemAttachmentUploadResult,
)
from .._generated.constants import (
    AttachmentsListField,
    AttachmentsListFilters,
    AttachmentsListOrderBy,
    AttachmentsPartialUpdateField,
    AttachmentsRetrieveField,
)
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource


class WorkItemAttachments(
    V2Resource[WorkItemAttachment, CreateWorkItemAttachment, WorkItemAttachmentConfirm]
):
    path = "/workspaces/{slug}/projects/{project_id}/work-items/{work_item_id}/attachments/"
    model = WorkItemAttachment
    operations = {
        "list": "attachments_list",
        "retrieve": "attachments_retrieve",
        "create": "attachments_create",
        "update": "attachments_partial_update",
        "delete": "attachments_destroy",
    }

    def list(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        fields: Sequence[AttachmentsListField] | None = None,
        order_by: AttachmentsListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[AttachmentsListFilters],
    ) -> Page[WorkItemAttachment]:
        """One page of attachments on a work item."""
        return self._list(
            params={
                "fields": fields,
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
            work_item_id=work_item,
        )

    def iterate(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        fields: Sequence[AttachmentsListField] | None = None,
        order_by: AttachmentsListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[AttachmentsListFilters],
    ) -> Iterator[WorkItemAttachment]:
        """Every attachment on a work item, following pages automatically."""
        return self._iter(
            params={
                "fields": fields,
                "order_by": order_by,
                "per_page": per_page,
                "paginate": paginate,
                "cursor": cursor,
                **filters,
            },
            slug=slug,
            project_id=project,
            work_item_id=work_item,
        )

    def retrieve(
        self,
        slug: str,
        project: str,
        work_item: str,
        attachment: str,
        *,
        fields: Sequence[AttachmentsRetrieveField] | None = None,
    ) -> WorkItemAttachment:
        return self._retrieve(
            pk=attachment,
            params={"fields": fields},
            slug=slug,
            project_id=project,
            work_item_id=work_item,
        )

    def create(
        self, slug: str, project: str, work_item: str, data: CreateWorkItemAttachment
    ) -> WorkItemAttachmentUploadResult:
        """Registers the metadata and returns presigned upload instructions.
        Golden documents a bare `WorkItemAttachment`; live server returns this richer
        envelope -- no `fields` param: `upload_data`'s presigned fields exist only in
        this reply, are not re-fetchable, and a projection could silently drop them
        beyond recovery, stranding the caller mid-upload."""
        return self._custom_action(
            "create",
            model=WorkItemAttachmentUploadResult,
            data=data,
            slug=slug,
            project_id=project,
            work_item_id=work_item,
        )

    def upload_and_confirm(
        self,
        slug: str,
        project: str,
        work_item: str,
        registration: WorkItemAttachmentUploadResult,
        *,
        file_bytes: bytes,
        name: str,
        content_type: str,
    ) -> WorkItemAttachment:
        """POST the bytes using a registration's signed form, then confirm the upload.

        The storage request uses a separate connection without Plane API credentials.
        If storage rejects the upload, confirmation is never sent.
        """
        form = registration.upload_data
        response = requests.post(
            form["url"],
            data=form["fields"],
            files={"file": (name, file_bytes, content_type)},
            timeout=120,
        )
        response.raise_for_status()
        return self.update(
            slug,
            project,
            work_item,
            registration.asset_id,
            WorkItemAttachmentConfirm(is_uploaded=True),
        )

    def update(
        self,
        slug: str,
        project: str,
        work_item: str,
        attachment: str,
        data: WorkItemAttachmentConfirm,
        *,
        fields: Sequence[AttachmentsPartialUpdateField] | None = None,
    ) -> WorkItemAttachment:
        return self._update(
            data,
            pk=attachment,
            params={"fields": fields},
            slug=slug,
            project_id=project,
            work_item_id=work_item,
        )

    def delete(self, slug: str, project: str, work_item: str, attachment: str) -> None:
        return self._delete(pk=attachment, slug=slug, project_id=project, work_item_id=work_item)
