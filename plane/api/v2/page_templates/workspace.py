"""Workspace-scoped page templates (api_v2)."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from typing import Literal

from typing_extensions import Unpack

from ....models.v2.page_templates import (
    CreatePageTemplate,
    PageTemplate,
    UpdatePageTemplate,
)
from .._generated.constants import (
    WorkspacePageTemplatesCreateField,
    WorkspacePageTemplatesListField,
    WorkspacePageTemplatesListFilters,
    WorkspacePageTemplatesListOrderBy,
    WorkspacePageTemplatesPartialUpdateField,
    WorkspacePageTemplatesRetrieveField,
)
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource


class WorkspacePageTemplates(V2Resource[PageTemplate, CreatePageTemplate, UpdatePageTemplate]):
    path = "/workspaces/{slug}/page-templates/"
    model = PageTemplate
    patch_exclude_unset = True
    operations = {
        "list": "workspace_page_templates_list",
        "retrieve": "workspace_page_templates_retrieve",
        "create": "workspace_page_templates_create",
        "update": "workspace_page_templates_partial_update",
        "delete": "workspace_page_templates_destroy",
    }

    def list(
        self,
        slug: str,
        *,
        fields: Sequence[WorkspacePageTemplatesListField] | None = None,
        order_by: WorkspacePageTemplatesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        scope: Literal["all"] | None = None,
        **filters: Unpack[WorkspacePageTemplatesListFilters],
    ) -> Page[PageTemplate]:
        """One page of workspace-level templates. `**filters` covers
        `is_published`, `short_id`."""
        return self._list(
            params={
                "fields": fields,
                "order_by": order_by,
                "per_page": per_page,
                "offset": offset,
                "paginate": paginate,
                "cursor": cursor,
                "count": count,
                "scope": scope,
                **filters,
            },
            slug=slug,
        )

    def iterate(
        self,
        slug: str,
        *,
        fields: Sequence[WorkspacePageTemplatesListField] | None = None,
        order_by: WorkspacePageTemplatesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        scope: Literal["all"] | None = None,
        **filters: Unpack[WorkspacePageTemplatesListFilters],
    ) -> Iterator[PageTemplate]:
        """Every workspace-level template, following pages automatically."""
        return self._iter(
            params={
                "fields": fields,
                "order_by": order_by,
                "per_page": per_page,
                "paginate": paginate,
                "cursor": cursor,
                "scope": scope,
                **filters,
            },
            slug=slug,
        )

    def retrieve(
        self,
        slug: str,
        template: str,
        *,
        fields: Sequence[WorkspacePageTemplatesRetrieveField] | None = None,
    ) -> PageTemplate:
        return self._retrieve(pk=template, params={"fields": fields}, slug=slug)

    def create(
        self,
        slug: str,
        data: CreatePageTemplate,
        *,
        fields: Sequence[WorkspacePageTemplatesCreateField] | None = None,
    ) -> PageTemplate:
        return self._create(data, params={"fields": fields}, slug=slug)

    def update(
        self,
        slug: str,
        template: str,
        data: UpdatePageTemplate,
        *,
        fields: Sequence[WorkspacePageTemplatesPartialUpdateField] | None = None,
    ) -> PageTemplate:
        return self._update(data, pk=template, params={"fields": fields}, slug=slug)

    def delete(self, slug: str, template: str) -> None:
        return self._delete(pk=template, slug=slug)
