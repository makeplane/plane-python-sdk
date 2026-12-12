"""Workspace-scoped project templates."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from pydantic import BaseModel
from typing_extensions import Unpack

from ...models.v2.project_templates import (
    CreateProjectTemplate,
    ProjectTemplate,
    UpdateProjectTemplate,
)
from ...models.v2.projects import Project
from ._generated.constants import (
    ProjectTemplatesCopyField,
    ProjectTemplatesCreateField,
    ProjectTemplatesListField,
    ProjectTemplatesListFilters,
    ProjectTemplatesListOrderBy,
    ProjectTemplatesPartialUpdateField,
    ProjectTemplatesRetrieveField,
    ProjectTemplatesUseField,
)
from ._kernel.pagination import Page, PaginateStyle
from ._kernel.resource import V2Resource
from ._loaded.project import LoadedProject
from .projects import Projects


class _CopyTemplate(BaseModel):
    template_id: str


class _UseTemplate(BaseModel):
    name: str
    identifier: str


class WorkspaceProjectTemplates(
    V2Resource[ProjectTemplate, CreateProjectTemplate, UpdateProjectTemplate]
):
    path = "/workspaces/{slug}/project-templates/"
    model = ProjectTemplate
    patch_exclude_unset = True
    extra_paths = {"copy": "/workspaces/{slug}/project-templates/copy/"}
    operations = {
        "list": "project_templates_list",
        "retrieve": "project_templates_retrieve",
        "create": "project_templates_create",
        "update": "project_templates_partial_update",
        "delete": "project_templates_destroy",
        "copy": "project_templates_copy",
        "use": "project_templates_use",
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
        **filters: Unpack[ProjectTemplatesListFilters],
    ) -> Page[ProjectTemplate]:
        params = {
            "fields": fields,
            "order_by": order_by,
            "per_page": per_page,
            "offset": offset,
            "paginate": paginate,
            "cursor": cursor,
            "count": count,
            **filters,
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
        **filters: Unpack[ProjectTemplatesListFilters],
    ) -> Iterator[ProjectTemplate]:
        params = {
            "fields": fields,
            "order_by": order_by,
            "per_page": per_page,
            "paginate": paginate,
            "cursor": cursor,
            **filters,
        }
        return self._iter(params=params, slug=slug)

    def retrieve(
        self, slug: str, template: str, *,
        fields: Sequence[ProjectTemplatesRetrieveField] | None = None,
    ) -> ProjectTemplate:
        return self._retrieve(pk=template, params={"fields": fields}, slug=slug)

    def create(
        self, slug: str, data: CreateProjectTemplate, *,
        fields: Sequence[ProjectTemplatesCreateField] | None = None,
    ) -> ProjectTemplate:
        return self._create(data, params={"fields": fields}, slug=slug)

    def update(
        self, slug: str, template: str, data: UpdateProjectTemplate, *,
        fields: Sequence[ProjectTemplatesPartialUpdateField] | None = None,
    ) -> ProjectTemplate:
        return self._update(data, pk=template, params={"fields": fields}, slug=slug)

    def copy(
        self, slug: str, template: str, *,
        fields: Sequence[ProjectTemplatesCopyField] | None = None,
    ) -> ProjectTemplate:
        return self._custom_action(
            "copy", model=ProjectTemplate, data=_CopyTemplate(template_id=template),
            params={"fields": fields}, slug=slug,
        )

    def use(
        self, slug: str, template: str, *, name: str, identifier: str,
        fields: Sequence[ProjectTemplatesUseField] | None = None,
        expand: Sequence[str] | None = None,
    ) -> LoadedProject:
        row = self._custom_action(
            "use", model=Project, pk=template, data=_UseTemplate(name=name, identifier=identifier),
            params={"fields": fields, "expand": expand}, slug=slug,
        )
        return Projects(self.transport)._load(row, slug, fields=fields)

    def delete(self, slug: str, template: str) -> None:
        return self._delete(pk=template, slug=slug)
