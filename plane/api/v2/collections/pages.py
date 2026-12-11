"""Collection pages (api_v2) -- page membership and search on a wiki collection."""

from __future__ import annotations

import builtins
from collections.abc import Sequence

from ....models.v2.collections import (
    CollectionPageMembership,
    CollectionPageSearch,
    CollectionPagesManage,
    CollectionPagesManageResult,
    UpdateCollectionPage,
)
from ....models.v2.pages import Page as PageModel
from .._generated.constants import CollectionsPagesSearchField
from .._kernel.pagination import Page, PaginateStyle, parse_page
from .._kernel.resource import V2Resource

__all__ = ["CollectionPages"]


class CollectionPages(
    V2Resource[CollectionPageSearch, CollectionPagesManage, CollectionPagesManage]
):
    path = "/workspaces/{slug}/collections/{collection_id}/"
    extra_paths = {
        "list": "/workspaces/{slug}/collections/{collection_id}/pages/",
        "manage": "/workspaces/{slug}/collections/{collection_id}/pages/",
        "update": "/workspaces/{slug}/collections/{collection_id}/pages/{page_id}/",
        "add": "/workspaces/{slug}/collections/{collection_id}/pages/",
        "remove": "/workspaces/{slug}/collections/{collection_id}/pages/",
        "search": "/workspaces/{slug}/collections/{collection_id}/pages-search/",
    }
    model = CollectionPageSearch
    operations = {
        "search": "collections_pages_search",
        "bridge": "collections_pages",
    }

    def list(
        self,
        slug: str,
        collection: str,
        *,
        search: str | None = None,
        branch: bool | None = None,
        parent_id: str | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
    ) -> Page[PageModel]:
        """List visible collection pages, optionally filtering by search or parent."""
        payload = self._custom_request(
            "list",
            method="GET",
            params={
                "search": search,
                "branch": "true" if branch else None,
                "parent_id": parent_id,
                "per_page": per_page,
                "paginate": paginate,
                "cursor": cursor,
            },
            slug=slug,
            collection_id=collection,
        )
        return parse_page(payload, PageModel)

    def manage(
        self, slug: str, collection: str, data: CollectionPagesManage
    ) -> CollectionPagesManageResult:
        """Manage links and return the membership rows for the added pages."""
        return self._custom_action(
            "manage",
            model=CollectionPagesManageResult,
            data=data,
            slug=slug,
            collection_id=collection,
        )

    def update(
        self, slug: str, collection: str, page: str, data: UpdateCollectionPage
    ) -> CollectionPageMembership:
        """Move a page to another collection or reorder its existing link."""
        return self._custom_action(
            "update",
            model=CollectionPageMembership,
            method="PATCH",
            data=data,
            slug=slug,
            collection_id=collection,
            page_id=page,
        )

    def add(self, slug: str, collection: str, page_ids: Sequence[str]) -> builtins.list[str]:
        """Add 1..100 pages to this collection; returns the ids actually
        added."""
        return self._bridge(key="add", ids=page_ids, slug=slug, collection_id=collection)

    def remove(self, slug: str, collection: str, page_ids: Sequence[str]) -> builtins.list[str]:
        """Remove 1..100 pages from this collection; returns the ids actually
        removed."""
        return self._bridge(key="remove", ids=page_ids, slug=slug, collection_id=collection)

    def search(
        self,
        slug: str,
        collection: str,
        *,
        search: str | None = None,
        fields: Sequence[CollectionsPagesSearchField] | None = None,
    ) -> builtins.list[CollectionPageSearch]:
        """List pages eligible to be added to this collection."""
        return self._custom_action_list(
            "search",
            model=self.model,
            method="GET",
            params={"search": search, "fields": fields},
            slug=slug,
            collection_id=collection,
        )
