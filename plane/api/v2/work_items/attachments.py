"""Work item attachments (api_v2). `create` returns presigned upload instructions;
`update(..., WorkItemAttachmentConfirm(is_uploaded=True))` marks it uploaded.
Download uses a separate presigned storage URL."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

import requests
from typing_extensions import Unpack

from ....errors import PlaneError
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

    def get_download_url(self, slug: str, project: str, work_item: str, attachment: str) -> str:
        """Get the time-limited storage URL for a confirmed work-item attachment."""
        detail = self._detail_url(
            attachment, "get_download_url", slug=slug, project_id=project, work_item_id=work_item
        )
        return self.transport.get_redirect_location(f"{detail}download/")

    def download(
        self,
        slug: str,
        project: str,
        work_item: str,
        attachment: str,
        *,
        max_bytes: int | None = None,
    ) -> bytes:
        """Fetch attachment bytes from storage, with an optional maximum decoded size."""
        url = self.get_download_url(slug, project, work_item, attachment)
        try:
            # The authenticated Plane session can carry headers and cookies.
            with requests.get(
                url, timeout=self.transport.config.timeout, allow_redirects=False, stream=True
            ) as response:
                if response.status_code != 200:
                    raise PlaneError(
                        f"Attachment storage returned HTTP {response.status_code}.",
                        response.status_code,
                    )
                payload = bytearray()
                for chunk in response.iter_content(chunk_size=64 * 1024):
                    if max_bytes is not None and len(payload) + len(chunk) > max_bytes:
                        raise PlaneError(f"Attachment exceeds the {max_bytes} byte limit.")
                    payload.extend(chunk)
                return bytes(payload)
        except requests.RequestException:
            raise PlaneError("Failed to fetch attachment content from storage.") from None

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

    def upload_from_bytes(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        file_bytes: bytes,
        name: str,
        content_type: str,
    ) -> WorkItemAttachment:
        """Register, send the signed multipart POST, then confirm the upload."""
        upload = self.create(
            slug,
            project,
            work_item,
            CreateWorkItemAttachment(name=name, type=content_type, size=len(file_bytes)),
        )
        try:
            # The API session carries Plane credentials. Storage needs only the signed form.
            with requests.post(
                upload.upload_data["url"],
                data=upload.upload_data["fields"],
                files={"file": (name, file_bytes, content_type)},
                timeout=120,
                allow_redirects=False,
            ) as response:
                if not 200 <= response.status_code < 300:
                    raise PlaneError(
                        f"Attachment storage returned HTTP {response.status_code}.",
                        response.status_code,
                    )
        except requests.RequestException:
            raise PlaneError("Failed to upload attachment content to storage.") from None
        return self.update(
            slug, project, work_item, upload.asset_id, WorkItemAttachmentConfirm(is_uploaded=True)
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
