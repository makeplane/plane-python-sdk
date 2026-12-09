"""Project-scoped page templates (api_v2)."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from typing_extensions import Unpack

from ....models.v2.page_templates import (
    CreatePageTemplate,
    PageTemplate,
    UpdatePageTemplate,
)
from .._generated.constants import (
    ProjectPageTemplatesCreateField,
    ProjectPageTemplatesListField,
    ProjectPageTemplatesListFilters,
    ProjectPageTemplatesListOrderBy,
    ProjectPageTemplatesPartialUpdateField,
    ProjectPageTemplatesRetrieveField,
)
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource


class ProjectPageTemplates(V2Resource[PageTemplate, CreatePageTemplate, UpdatePageTemplate]):
    """Project-scoped work item templates, plus `use` (instantiate a work item
    from a template in one call)."""

    path = "/workspaces/{slug}/projects/{project_id}/page-templates/"
    model = PageTemplate
    patch_exclude_unset = True
    operations = {
        "list": "project_page_templates_list",
        "retrieve": "project_page_templates_retrieve",
        "create": "project_page_templates_create",
        "update": "project_page_templates_partial_update",
        "delete": "project_page_templates_destroy",
    }

    def list(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[ProjectPageTemplatesListField] | None = None,
        order_by: ProjectPageTemplatesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[ProjectPageTemplatesListFilters],
    ) -> Page[PageTemplate]:
        """One page of templates in this project. `**filters` covers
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
                **filters,
            },
            slug=slug,
            project_id=project,
        )

    def iterate(
        self,
        slug: str,
        project: str,
        *,
        fields: Sequence[ProjectPageTemplatesListField] | None = None,
        order_by: ProjectPageTemplatesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[ProjectPageTemplatesListFilters],
    ) -> Iterator[PageTemplate]:
        """Every template in this project, following pages automatically."""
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
        )

    def retrieve(
        self,
        slug: str,
        project: str,
        template: str,
        *,
        fields: Sequence[ProjectPageTemplatesRetrieveField] | None = None,
    ) -> PageTemplate:
        return self._retrieve(pk=template, params={"fields": fields}, slug=slug, project_id=project)

    def create(
        self,
        slug: str,
        project: str,
        data: CreatePageTemplate,
        *,
        fields: Sequence[ProjectPageTemplatesCreateField] | None = None,
    ) -> PageTemplate:
        return self._create(data, params={"fields": fields}, slug=slug, project_id=project)

    def update(
        self,
        slug: str,
        project: str,
        template: str,
        data: UpdatePageTemplate,
        *,
        fields: Sequence[ProjectPageTemplatesPartialUpdateField] | None = None,
    ) -> PageTemplate:
        return self._update(
            data, pk=template, params={"fields": fields}, slug=slug, project_id=project
        )

    def delete(self, slug: str, project: str, template: str) -> None:
        return self._delete(pk=template, slug=slug, project_id=project)
