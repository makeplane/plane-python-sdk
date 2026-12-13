"""Customer property models for api_v2 -- custom-field definitions on Customer; every read field
but `id` is optional."""

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict

CustomerPropertyType = Literal[
    "TEXT", "DATETIME", "DECIMAL", "BOOLEAN", "OPTION", "RELATION", "URL", "EMAIL", "FILE"
]
CustomerPropertyRelationType = Literal["ISSUE", "USER"]


class CreateCustomerPropertyOption(BaseModel):
    """A new option. The API assigns its ID."""

    model_config = ConfigDict(extra="ignore")

    name: str
    description: str | None = None
    external_id: str | None = None
    external_source: str | None = None
    is_default: bool | None = None


class UpdateCustomerPropertyOption(BaseModel):
    """Edit an option by ID or append a new option by name."""

    model_config = ConfigDict(extra="ignore")

    id: str | None = None
    name: str | None = None
    description: str | None = None
    external_id: str | None = None
    external_source: str | None = None
    is_default: bool | None = None


class CustomerPropertyOption(BaseModel):
    """An option returned with its stable ID."""

    model_config = ConfigDict(extra="allow")

    id: str
    name: str
    description: str
    is_active: bool
    is_default: bool
    sort_order: float
    logo_props: Any
    external_id: str | None
    external_source: str | None
    parent_id: str | None
    property_id: str
    workspace_id: str
    created_at: datetime
    updated_at: datetime
    created_by_id: str | None
    updated_by_id: str | None


class CustomerProperty(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    name: str | None = None
    display_name: str | None = None
    description: str | None = None
    property_type: CustomerPropertyType | None = None
    relation_type: CustomerPropertyRelationType | None = None
    is_active: bool | None = None
    is_multi: bool | None = None
    is_required: bool | None = None
    default_value: list[str] | None = None
    options: list[CustomerPropertyOption] | None = None
    logo_props: Any | None = None
    settings: Any | None = None
    validation_rules: Any | None = None
    sort_order: float | None = None
    external_id: str | None = None
    external_source: str | None = None
    created_at: datetime | None = None
    created_by_id: str | None = None


class CreateCustomerProperty(BaseModel):
    """POST body. `display_name` and `property_type` are required by the API."""

    model_config = ConfigDict(extra="ignore")

    display_name: str
    property_type: CustomerPropertyType
    description: str | None = None
    is_active: bool | None = None
    is_multi: bool | None = None
    is_required: bool | None = None
    default_value: list[str] | None = None
    options: list[CreateCustomerPropertyOption] | None = None
    relation_type: CustomerPropertyRelationType | None = None
    settings: Any | None = None
    logo_props: Any | None = None
    validation_rules: Any | None = None
    external_id: str | None = None
    external_source: str | None = None


class UpdateCustomerProperty(BaseModel):
    """PATCH body -- every field optional. v2 has no PUT."""

    model_config = ConfigDict(extra="ignore")

    display_name: str | None = None
    property_type: CustomerPropertyType | None = None
    description: str | None = None
    is_active: bool | None = None
    is_multi: bool | None = None
    is_required: bool | None = None
    default_value: list[str] | None = None
    options: list[UpdateCustomerPropertyOption | CreateCustomerPropertyOption] | None = None
    relation_type: CustomerPropertyRelationType | None = None
    settings: Any | None = None
    logo_props: Any | None = None
    validation_rules: Any | None = None
    external_id: str | None = None
    external_source: str | None = None
