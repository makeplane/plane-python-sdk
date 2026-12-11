"""Workspace-scoped project templates."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from ...models.v2.project_templates import (
    CreateProjectTemplate,
    ProjectTemplate,
    UpdateProjectTemplate,
)
from ._generated.constants import ProjectTemplatesListField, ProjectTemplatesListOrderBy
from ._kernel.pagination import Page, PaginateStyle
from ._kernel.resource import V2Resource


class WorkspaceProjectTemplates(
    V2Resource[ProjectTemplate, CreateProjectTemplate, UpdateProjectTemplate]
):
    path = "/workspaces/{slug}/project-templates/"
    model = ProjectTemplate
    patch_exclude_unset = True
    operations = {
        "list": "project_templates_list",
        "retrieve": "project_templates_retrieve",
        "create": "project_templates_create",
        "update": "project_templates_partial_update",
        "delete": "project_templates_destroy",
    }

    def list(
        self,
        slug: str,
        *,
        fields: Sequence[ProjectTemplatesListField] | None = None,
        order_by: ProjectTemplatesListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
    ) -> Page[ProjectTemplate]:
        params = {
            "fields": fields,
            "order_by": order_by,
            "per_page": per_page,
            "offset": offset,
            "paginate": paginate,
            "cursor": cursor,
            "count": count,
        }
        return self._list(params=params, slug=slug)

    def iterate(
        self,
        slug: str,
        *,
        fields: Sequence[ProjectTemplatesListField] | None = None,
        order_by: ProjectTemplatesListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
    ) -> Iterator[ProjectTemplate]:
        params = {
            "fields": fields,
            "order_by": order_by,
            "per_page": per_page,
            "paginate": paginate,
            "cursor": cursor,
        }
        return self._iter(params=params, slug=slug)

    def retrieve(self, slug: str, template: str) -> ProjectTemplate:
        return self._retrieve(pk=template, slug=slug)

    def create(self, slug: str, data: CreateProjectTemplate) -> ProjectTemplate:
        return self._create(data, slug=slug)

    def update(self, slug: str, template: str, data: UpdateProjectTemplate) -> ProjectTemplate:
        return self._update(data, pk=template, slug=slug)

    def delete(self, slug: str, template: str) -> None:
        return self._delete(pk=template, slug=slug)
