"""Workspace project-template responses and write payloads."""

from pydantic import BaseModel, ConfigDict

from .page_templates import PageTemplate


class ProjectTemplate(PageTemplate):
    description: dict | str | None = None
    is_verified: bool | None = None
    category_ids: list[str] | None = None


class UpdateProjectTemplate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = None
    description: dict | str | None = None
    short_description: str | None = None
    description_html: str | None = None
    is_published: bool | None = None
    template_data: dict[str, object] | None = None


class CreateProjectTemplate(UpdateProjectTemplate):
    name: str
    template_data: dict[str, object]
