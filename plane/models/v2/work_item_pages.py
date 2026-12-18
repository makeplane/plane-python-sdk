"""Models for the v2 links between work items and pages."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from .pages import Page


class WorkItemPage(BaseModel):
    """The link ID is the address for deleting the association."""

    model_config = ConfigDict(extra="allow")

    id: str
    page_id: str | None = None
    work_item_id: str | None = None
    project_id: str | None = None
    workspace_id: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    created_by_id: str | None = None
    updated_by_id: str | None = None
    page: Page | None = None


class CreateWorkItemPage(BaseModel):
    page_id: str
