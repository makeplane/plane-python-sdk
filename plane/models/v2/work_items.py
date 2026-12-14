"""Work item models for api_v2; `CreateWorkItem`/`UpdateWorkItem` accept both `*_id`/`*_ids` and
readable-name forms for state/assignees/labels/parent/type -- prefer readable."""

from __future__ import annotations

from datetime import date, datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, JsonValue
from typing_extensions import TypedDict

from ..work_item_properties import RichTextValue
from .agent_runs import AgentRunLite
from .milestones import Milestone

Priority = Literal["none", "low", "medium", "high", "urgent"]
CommentAccess = Literal["INTERNAL", "EXTERNAL"]
DependencyRelationType = Literal[
    "blocked_by", "blocking", "start_before", "start_after", "finish_before", "finish_after"
]


class CustomFieldValueRow(BaseModel):
    """Stored value row, returned when include_custom_field_rows is requested."""

    id: str
    value: str | bool | int | float | None
    external_id: str | None = None
    external_source: str | None = None
    created_at: str
    updated_at: str


class WorkItemCustomField(BaseModel):
    """One entry from the name-keyed custom_fields map."""

    id: str
    value: JsonValue
    value_detail: JsonValue = None
    value_type: str | None = None
    is_multi: bool | None = None
    rows: list[CustomFieldValueRow] | None = None


class CustomFieldSyncValue(BaseModel):
    """A stored value and its paired external sync identifiers."""

    value: str | bool | int | float | list[str] | RichTextValue
    external_id: str
    external_source: str


class WorkItem(BaseModel):
    """A work item. `identifier` (e.g. `"ENG-12"`) is the human-readable key --
    see `WorkItems.retrieve_by_identifier` to fetch by it directly."""

    model_config = ConfigDict(extra="allow")

    id: str
    archived_at: datetime | None = None
    assignee_ids: list[str] | None = None
    completed_at: datetime | None = None
    created_at: datetime | None = None
    created_by_id: str | None = None
    custom_fields: dict[str, object] | None = None
    cycle_id: str | None = None
    description_html: str | None = None
    estimate_point_id: str | None = None
    identifier: str | None = None
    is_draft: bool | None = None
    label_ids: list[str] | None = None
    bridge_id: str | None = None
    milestone: Milestone | None = None
    milestone_id: str | None = None
    milestone_membership_id: str | None = None
    module_ids: list[str] | None = None
    name: str | None = None
    parent_id: str | None = None
    priority: Priority | None = None
    project_id: str | None = None
    sequence_id: int | None = None
    start_date: date | None = None
    state_id: str | None = None
    target_date: date | None = None
    type_id: str | None = None
    updated_at: datetime | None = None

    def get_custom_field(self, selector: str) -> WorkItemCustomField | None:
        """Read a typed custom field by definition UUID or API property name."""
        fields = self.custom_fields or {}
        try:
            selector = str(UUID(selector))
        except ValueError:
            entry = fields.get(selector)
            return WorkItemCustomField.model_validate(entry) if entry is not None else None
        for entry in fields.values():
            if isinstance(entry, dict) and entry.get("id") == selector:
                return WorkItemCustomField.model_validate(entry)
        return None


class CreateWorkItem(BaseModel):
    """POST body; `name` is the only required field -- prefer readable fields (`state`,
    `assignees`, `labels`, `parent`, `type`) over their id counterparts."""

    model_config = ConfigDict(extra="ignore")

    name: str
    assignee_ids: list[str] | None = None
    assignees: list[str] | None = None
    """Readable form of `assignee_ids`: member emails (or other identifying values
    the API resolves)."""
    custom_fields: dict[str, object] | None = None
    cycle_id: str | None = None
    description_html: str | None = None
    estimate: str | None = None
    estimate_point_id: str | None = None
    point: int | None = None
    external_id: str | None = None
    external_source: str | None = None
    label_ids: list[str] | None = None
    labels: list[str] | None = None
    """Readable form of `label_ids`: label names."""
    module_ids: list[str] | None = None
    parent: str | None = None
    """Readable form of `parent_id`: the parent work item's `identifier` (e.g.
    `"ENG-3"`)."""
    parent_id: str | None = None
    priority: Priority | None = None
    start_date: date | None = None
    state: str | None = None
    """Readable form of `state_id`: the state's name."""
    state_id: str | None = None
    target_date: date | None = None
    type: str | None = None
    """Readable form of `type_id`: the work item type's name."""
    type_id: str | None = None


class WorkItemRelationDelta(BaseModel):
    """Additions win on overlap. Unrelated relations are preserved."""

    add: list[str] = Field(default_factory=list, max_length=100)
    remove: list[str] = Field(default_factory=list, max_length=100)


class WorkItemSearchResponse(BaseModel):
    results: list[WorkItem]
    has_more: bool


class UpdateWorkItem(BaseModel):
    """PATCH body -- every field optional. v2 has no PUT. Same readable/`*_id`
    field pairs as `CreateWorkItem`."""

    model_config = ConfigDict(extra="ignore")

    assignee_delta: WorkItemRelationDelta | None = None
    label_delta: WorkItemRelationDelta | None = None
    name: str | None = None
    assignee_ids: list[str] | None = None
    assignees: list[str] | None = None
    custom_fields: dict[str, object] | None = None
    cycle_id: str | None = None
    description_html: str | None = None
    estimate: str | None = None
    estimate_point_id: str | None = None
    point: int | None = None
    external_id: str | None = None
    external_source: str | None = None
    label_ids: list[str] | None = None
    labels: list[str] | None = None
    module_ids: list[str] | None = None
    parent: str | None = None
    parent_id: str | None = None
    priority: Priority | None = None
    start_date: date | None = None
    state: str | None = None
    state_id: str | None = None
    target_date: date | None = None
    type: str | None = None
    type_id: str | None = None


# -- Comments -----------------------------------------------------------------


class WorkItemComment(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    access: CommentAccess | None = None
    actor_id: str | None = None
    agent_run_id: str | None = None
    """The agent run this comment is the thread root of, or null: set on the comment that
    started a run, null on the replies inside its thread. With several runs, the oldest."""
    agent_run: AgentRunLite | None = None
    """Populated only when the request set `expand=["agent_run"]`."""
    comment_html: str | None = None
    comment_stripped: str | None = None
    created_at: datetime | None = None
    created_by_id: str | None = None
    edited_at: datetime | None = None
    external_id: str | None = None
    external_source: str | None = None
    work_item_id: str | None = None


class CreateWorkItemComment(BaseModel):
    model_config = ConfigDict(extra="ignore")

    comment_html: str
    access: CommentAccess | None = None
    external_id: str | None = None
    external_source: str | None = None


class UpdateWorkItemComment(BaseModel):
    model_config = ConfigDict(extra="ignore")

    comment_html: str | None = None
    access: CommentAccess | None = None
    external_id: str | None = None
    external_source: str | None = None


# -- Attachments ----------------------------------------------------------------


class WorkItemAttachment(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    asset_url: str | None = None
    attributes: dict[str, object] | None = None
    content_type: str | None = None
    created_at: datetime | None = None
    created_by_id: str | None = None
    external_id: str | None = None
    external_source: str | None = None
    is_uploaded: bool | None = None
    name: str | None = None
    size: float | None = None
    work_item_id: str | None = None


class CreateWorkItemAttachment(BaseModel):
    """POST body. This registers the attachment's metadata (name, size, content
    type); use `upload_data` for the signed storage POST. Confirm afterward with
    `WorkItemAttachmentConfirm`."""

    model_config = ConfigDict(extra="ignore")

    name: str
    size: int
    type: str | None = None
    external_id: str | None = None
    external_source: str | None = None


class WorkItemAttachmentConfirm(BaseModel):
    """PATCH body -- confirms the out-of-band upload completed."""

    model_config = ConfigDict(extra="ignore")

    is_uploaded: bool | None = None


class WorkItemAttachmentPresignedPost(TypedDict):
    """Storage URL and signed multipart form fields."""

    url: str
    fields: dict[str, str]


class WorkItemAttachmentUploadResult(BaseModel):
    """The real response to `POST .../attachments/`: the golden documents a bare
    `WorkItemAttachment`, but the live server returns `{upload_data, attachment}`."""

    model_config = ConfigDict(extra="allow")

    asset_id: str
    asset_url: str
    upload_data: WorkItemAttachmentPresignedPost
    attachment: WorkItemAttachment


# -- Links ------------------------------------------------------------------


class WorkItemLink(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    created_at: datetime | None = None
    created_by_id: str | None = None
    metadata: dict[str, object] | None = None
    title: str | None = None
    url: str | None = None
    work_item_id: str | None = None


class CreateWorkItemLink(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    title: str | None = None
    metadata: dict[str, object] | None = None


class UpdateWorkItemLink(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str | None = None
    title: str | None = None
    metadata: dict[str, object] | None = None


# -- Worklogs -----------------------------------------------------------------


class WorkItemWorklog(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    workspace_id: str | None = None
    project_id: str | None = None
    logged_at: datetime | None = None
    updated_by_id: str | None = None
    created_at: datetime | None = None
    created_by_id: str | None = None
    description: str | None = None
    duration: int | None = None
    logged_by_id: str | None = None
    updated_at: datetime | None = None
    work_item_id: str | None = None


class CreateWorkItemWorklog(BaseModel):
    model_config = ConfigDict(extra="ignore")

    duration: int
    logged_at: date | datetime | None = None
    description: str | None = None


class UpdateWorkItemWorklog(BaseModel):
    model_config = ConfigDict(extra="ignore")

    duration: int | None = None
    logged_at: date | datetime | None = None
    description: str | None = None


# -- Activities (read-only) ------------------------------------------------------


class WorkItemActivity(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str
    attachments: list[str] | None = None
    created_via: dict[str, object] | None = None
    updated_via: dict[str, object] | None = None
    project_id: str | None = None
    workspace_id: str | None = None
    updated_at: datetime | None = None
    actor_id: str | None = None
    comment: str | None = None
    created_at: datetime | None = None
    duration: int | None = None
    epoch: float | None = None
    external_id: str | None = None
    external_source: str | None = None
    field: str | None = None
    issue_comment_id: str | None = None  # upstream field name, passed through verbatim
    new_identifier_id: str | None = None
    new_value: str | None = None
    old_identifier_id: str | None = None
    old_value: str | None = None
    verb: str | None = None
    work_item_id: str | None = None


# -- Relations ----------------------------------------------------------------


class WorkItemRelationList(BaseModel):
    """Related work item ids grouped by direction label (dynamic mapping, access via
    `.model_extra`); each value is a `list[str]` of ids."""

    model_config = ConfigDict(extra="allow")


class WorkItemRelationCreate(BaseModel):
    model_config = ConfigDict(extra="ignore")

    direction: str
    relation_definition_id: str
    work_item_ids: list[str]


# -- Dependencies ---------------------------------------------------------------


class WorkItemDependencyList(BaseModel):
    """The six fixed dependency directions. Always present in the response, each
    a (possibly empty) list of related work item ids."""

    model_config = ConfigDict(extra="allow")

    blocked_by: list[str] = []
    blocking: list[str] = []
    start_after: list[str] = []
    start_before: list[str] = []
    finish_after: list[str] = []
    finish_before: list[str] = []


class WorkItemDependencyCreate(BaseModel):
    model_config = ConfigDict(extra="ignore")

    relation_type: DependencyRelationType
    work_item_ids: list[str]


# -- Relation entries ---------------------------------------------------------


RelationDirection = Literal["outward", "inward"]


class WorkItemRelationEntry(BaseModel):
    id: str
    related_work_item_id: str
    relation_definition_id: str
    direction: RelationDirection
    direction_label: str
    created_at: datetime
    created_by_id: str | None


class WorkItemRelationEntryCreate(BaseModel):
    """Create custom links using either a direction or a label on the selected definition."""

    model_config = ConfigDict(extra="ignore")

    direction: RelationDirection | None = None
    direction_label: str | None = Field(default=None, min_length=1, max_length=255)
    relation_definition_id: str
    work_item_ids: list[str]


# -- Subscribers ----------------------------------------------------------------


class WorkItemSubscribers(BaseModel):
    """The ids of the users subscribed to a work item."""

    model_config = ConfigDict(extra="allow")

    subscriber_ids: list[str]


class UpdateWorkItemSubscribers(BaseModel):
    """Subscribe the `add` users and unsubscribe the `remove` users; both optional.
    Adding someone already subscribed, or removing someone who isn't, changes nothing."""

    model_config = ConfigDict(extra="ignore")

    add: list[str] | None = Field(default=None, max_length=100)
    remove: list[str] | None = Field(default=None, max_length=100)
