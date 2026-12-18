"""Page label catalog (api_v2). Workspace-level, distinct from the per-page
association (`PageLabels.add`/`.remove`/`.list_attached`) -- the catalog CRUD
hits `path` (`.../pages/labels/`) while the per-page verbs go to the
`extra_paths` override (`.../pages/{page_id}/labels/`) via `url_for`. Reached as
`ws.wiki.pages.labels`, and from a fetched wiki page as `page.labels`.

Only wiki (workspace) pages carry labels in the API; project pages do not yet.
Every route answers 402 while the workspace's `PAGE_LABELS` feature is off."""

from __future__ import annotations

import builtins
from collections.abc import Iterator, Sequence

from typing_extensions import Unpack

from ...models.v2.pages import CreatePageLabel, PageLabel, UpdatePageLabel
from ._generated.constants import (
    PageLabelsCreateField,
    PageLabelsListField,
    PageLabelsListFilters,
    PageLabelsListOrderBy,
    PageLabelsPartialUpdateField,
    PageLabelsRetrieveField,
    WorkspacePagesLabelsListField,
)
from ._kernel.pagination import Page, PaginateStyle, parse_page
from ._kernel.resource import V2Resource

__all__ = ["PageLabels"]

_PER_PAGE_PATH = "/workspaces/{slug}/pages/{page_id}/labels/"


class PageLabels(V2Resource[PageLabel, CreatePageLabel, UpdatePageLabel]):
    path = "/workspaces/{slug}/pages/labels/"
    extra_paths = {"add": _PER_PAGE_PATH, "remove": _PER_PAGE_PATH, "list_attached": _PER_PAGE_PATH}
    model = PageLabel
    operations = {
        "list": "page_labels_list",
        "retrieve": "page_labels_retrieve",
        "create": "page_labels_create",
        "update": "page_labels_partial_update",
        "delete": "page_labels_destroy",
        "bridge": "workspace_pages_labels",
        "list_attached": "workspace_pages_labels_list",
    }

    def list(
        self,
        slug: str,
        *,
        fields: Sequence[PageLabelsListField] | None = None,
        order_by: PageLabelsListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[PageLabelsListFilters],
    ) -> Page[PageLabel]:
        """One page of the workspace's page-label catalog."""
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
        )

    def iterate(
        self,
        slug: str,
        *,
        fields: Sequence[PageLabelsListField] | None = None,
        order_by: PageLabelsListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[PageLabelsListFilters],
    ) -> Iterator[PageLabel]:
        """Every page label in the workspace, following pages automatically."""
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
        )

    def retrieve(
        self,
        slug: str,
        label: str,
        *,
        fields: Sequence[PageLabelsRetrieveField] | None = None,
    ) -> PageLabel:
        return self._retrieve(pk=label, params={"fields": fields}, slug=slug)

    def find_by_name(self, slug: str, name: str) -> PageLabel:
        """The one page label with this name (matched case-insensitively by the
        server); raises if none or several match."""
        return self._find_one(filters={"name": name}, slug=slug)

    def create(
        self,
        slug: str,
        data: CreatePageLabel,
        *,
        fields: Sequence[PageLabelsCreateField] | None = None,
    ) -> PageLabel:
        """Define a new label in the workspace catalog (workspace admins only; a
        duplicate name is a 409). To put an existing label on a page, use `.add`."""
        return self._create(data, params={"fields": fields}, slug=slug)

    def update(
        self,
        slug: str,
        label: str,
        data: UpdatePageLabel,
        *,
        fields: Sequence[PageLabelsPartialUpdateField] | None = None,
    ) -> PageLabel:
        return self._update(data, pk=label, params={"fields": fields}, slug=slug)

    def delete(self, slug: str, label: str) -> None:
        return self._delete(pk=label, slug=slug)

    # -- Per-page association (alternate path via `extra_paths`) ------------

    def list_attached(
        self,
        slug: str,
        page: str,
        *,
        fields: Sequence[WorkspacePagesLabelsListField] | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        count: bool | None = None,
    ) -> Page[PageLabel]:
        """One page of the labels on this wiki page. Offset-paginated only: the
        golden offers no `?paginate=` here."""
        payload = self._custom_request(
            "list_attached",
            method="GET",
            params={"fields": fields, "per_page": per_page, "offset": offset, "count": count},
            slug=slug,
            page_id=page,
        )
        return parse_page(payload, PageLabel)

    def add(self, slug: str, page: str, label_ids: Sequence[str]) -> builtins.list[str]:
        """Put 1..100 catalog labels on the page; returns the label ids requested,
        including ones already on it. Only the page owner or a workspace admin may
        change labels (403), and an archived or locked page is refused (400), as is
        an id that is not a page label in this workspace -- nothing is written then."""
        return self._bridge(key="add", ids=label_ids, slug=slug, page_id=page)

    def remove(self, slug: str, page: str, label_ids: Sequence[str]) -> builtins.list[str]:
        """Take 1..100 labels off the page; returns the ids whose links were removed."""
        return self._bridge(key="remove", ids=label_ids, slug=slug, page_id=page)
