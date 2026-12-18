"""Page template catalog and root seed models for api_v2."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class UpdatePageTemplateData(BaseModel):
    """Root seed fields for PATCH. Only explicitly set fields are sent."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = None
    description_html: str | None = None
    color: str | None = None
    parent: dict[str, object] | None = None
    view_props: object | None = None
    logo_props: object | None = None

    id: str | None = None
    workspace: str | None = None
    project: str | None = None
    children: list[dict[str, object]] | None = None
    sort_order: float | None = None


class PageTemplateData(UpdatePageTemplateData):
    """Root seed for POST. The seed name is required."""

    name: str = Field()


class PageTemplate(BaseModel):
    """Catalog entry with optional root seed and project scope."""

    model_config = ConfigDict(extra="allow")

    id: str
    name: str | None = None
    description_html: str | None = None
    short_description: str | None = None
    short_id: str | None = None
    slug: str | None = None
    project_id: str | None = None
    workspace_id: str | None = None
    page_count: int | None = None
    template_type: str | None = None
    template_data: dict[str, object] | None = None
    is_published: bool | None = None
    created_at: datetime | None = None
    created_by_id: str | None = None
    updated_at: datetime | None = None
    updated_by_id: str | None = None


class CreatePageTemplate(BaseModel):
    """POST body. Both catalog and seed names are required."""

    model_config = ConfigDict(extra="ignore")

    name: str
    template_data: PageTemplateData
    description_html: str | None = None
    short_description: str | None = None
    is_published: bool | None = None


class UpdatePageTemplate(BaseModel):
    """PATCH body. All catalog and root fields are optional."""

    model_config = ConfigDict(extra="ignore")

    name: str | None = None
    template_data: UpdatePageTemplateData | None = None
    description_html: str | None = None
    short_description: str | None = None
    is_published: bool | None = None
