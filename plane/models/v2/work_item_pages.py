"""Models for the v2 links between work items and pages."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class LinkedPage(BaseModel):
    """The bounded page projection returned by expand=page."""

    id: str
    name: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    created_by_id: str | None = None
    is_global: bool | None = None
    logo_props: Any = None


class WorkItemPage(BaseModel):
    """The link ID is the address for deleting the association."""

    model_config = ConfigDict(extra="allow")

    id: str
    page_id: str
    work_item_id: str
    project_id: str
    workspace_id: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    created_by_id: str | None = None
    updated_by_id: str | None = None
    page: LinkedPage | None = None


class CreateWorkItemPage(BaseModel):
    page_id: str
