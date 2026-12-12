"""Cycle models for api_v2; every read field but `id` is optional."""

from __future__ import annotations

import re
from datetime import date, datetime
from typing import Annotated

from pydantic import BaseModel, BeforeValidator, ConfigDict


class Cycle(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str | None = None
    description: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    owned_by_id: str | None = None
    sort_order: float | None = None
    timezone: str | None = None
    logo_props: dict[str, object] | None = None
    external_id: str | None = None
    external_source: str | None = None
    created_at: datetime | None = None
    created_by_id: str | None = None


def _parse_cycle_date(value: object) -> object:
    # Pydantic also accepts YYYY-MM-DD as a datetime at midnight. Disambiguate
    # the calendar form before it reaches the union so it stays a JSON date.
    if isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return date.fromisoformat(value)
    return value


CycleDate = Annotated[datetime | date, BeforeValidator(_parse_cycle_date)]


class CreateCycle(BaseModel):
    """POST body. `name` is required by the API."""

    model_config = ConfigDict(extra="ignore")

    name: str
    description: str | None = None
    start_date: CycleDate | None = None
    end_date: CycleDate | None = None
    """Must not be earlier than `start_date`."""
    owned_by_id: str | None = None
    sort_order: float | None = None
    timezone: str | None = None
    logo_props: dict[str, object] | None = None
    external_id: str | None = None
    external_source: str | None = None


class UpdateCycle(BaseModel):
    """PATCH body -- every field optional. v2 has no PUT."""

    model_config = ConfigDict(extra="ignore")

    name: str | None = None
    description: str | None = None
    start_date: CycleDate | None = None
    end_date: CycleDate | None = None
    owned_by_id: str | None = None
    sort_order: float | None = None
    timezone: str | None = None
    logo_props: dict[str, object] | None = None
    external_id: str | None = None
    external_source: str | None = None
