"""Pages attached to a work item (api_v2)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from pydantic import BaseModel
from typing_extensions import TypedDict, Unpack

from ....models.v2.work_item_pages import CreateWorkItemPage, WorkItemPage
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource


class WorkItemPageFilters(TypedDict, total=False):
    page_id: str


class WorkItemPages(V2Resource[WorkItemPage, CreateWorkItemPage, BaseModel]):
    path = "/workspaces/{slug}/projects/{project_id}/work-items/{work_item_id}/pages/"
    model = WorkItemPage
    operations = {
        "list": "work_item_pages_list",
        "create": "work_item_pages_create",
        "retrieve": "work_item_pages_retrieve",
        "delete": "work_item_pages_destroy",
    }

    def list(
        self,
        slug: str,
        project: str,
        work_item: str,
        *,
        expand: tuple[Literal["page"], ...] | None = None,
        fields: Sequence[str] | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[WorkItemPageFilters],
    ) -> Page[WorkItemPage]:
        return self._list(
            params={
                "expand": expand,
                "fields": fields,
                **filters,
                "per_page": per_page,
                "offset": offset,
                "paginate": paginate,
                "cursor": cursor,
                "count": count,
            },
            slug=slug,
            project_id=project,
            work_item_id=work_item,
        )

    def create(
        self,
        slug: str,
        project: str,
        work_item: str,
        data: CreateWorkItemPage,
        *,
        expand: tuple[Literal["page"], ...] | None = None,
        fields: Sequence[str] | None = None,
    ) -> WorkItemPage:
        return self._create(
            data,
            params={"fields": fields, "expand": expand},
            slug=slug,
            project_id=project,
            work_item_id=work_item,
        )

    def retrieve(
        self,
        slug: str,
        project: str,
        work_item: str,
        link: str,
        *,
        expand: tuple[Literal["page"], ...] | None = None,
        fields: Sequence[str] | None = None,
    ) -> WorkItemPage:
        return self._retrieve(
            pk=link,
            params={"fields": fields, "expand": expand},
            slug=slug,
            project_id=project,
            work_item_id=work_item,
        )

    def delete(self, slug: str, project: str, work_item: str, link: str) -> None:
        self._delete(pk=link, slug=slug, project_id=project, work_item_id=work_item)
