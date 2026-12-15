# Generated from v2 OpenAPI by scripts/generate_v2_operations.py.
from __future__ import annotations

from typing import Literal, TypeAlias

from pydantic import JsonValue
from typing_extensions import Required, TypedDict


class SchemaAudienceActivityOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaAudienceActivity]]
    next: int | None
    pagination: Required[SchemaAudienceActivityOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaAudienceActivity(TypedDict, total=False):
    actor_id: str | None
    audience_id: str
    created_at: str
    epoch: float | None
    field: str | None
    id: Required[str]
    new_identifier: str | None
    new_value: str | None
    old_identifier: str | None
    old_value: str | None
    verb: str


class SchemaAudienceActivityOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaAudienceActivityCursorPage(TypedDict, total=False):
    data: Required[list[SchemaAudienceActivity]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaAudienceActivityCursorPagePagination]


class SchemaAudienceActivityCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaAudienceWriteRequest(TypedDict, total=False):
    description: str
    is_active: bool
    logo_props: JsonValue
    member_ids: list[str]
    name: Required[str]
    project_role_ids: list[str]
    workspace_role_ids: list[str]


class SchemaAudience(TypedDict, total=False):
    created_at: str
    created_by_id: str | None
    description: str
    id: Required[str]
    is_active: bool
    logo_props: JsonValue
    member_ids: list[str]
    name: str
    project_role_ids: list[str]
    updated_at: str
    updated_by_id: str | None
    usage_count: int
    workspace_role_ids: list[str]


class SchemaWorkspaceMemberOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceMember]]
    next: int | None
    pagination: Required[SchemaWorkspaceMemberOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkspaceMember(TypedDict, total=False):
    id: Required[str]
    is_active: bool
    member_id: str
    role: str | None
    role_id: str | None


class SchemaWorkspaceMemberOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaAudienceOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaAudience]]
    next: int | None
    pagination: Required[SchemaAudienceOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaAudienceOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaAudienceCursorPage(TypedDict, total=False):
    data: Required[list[SchemaAudience]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaAudienceCursorPagePagination]


class SchemaAudienceCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedAudienceWriteRequest(TypedDict, total=False):
    description: str
    is_active: bool
    logo_props: JsonValue
    member_ids: list[str]
    name: str
    project_role_ids: list[str]
    workspace_role_ids: list[str]


class SchemaAudienceWorkItemTypeOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaAudienceWorkItemType]]
    next: int | None
    pagination: Required[SchemaAudienceWorkItemTypeOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaAudienceWorkItemType(TypedDict, total=False):
    created_at: str
    description: str
    external_id: str | None
    external_source: str | None
    governance_mode: SchemaGovernanceModeEnum
    id: Required[str]
    is_active: bool
    is_active_in_project: bool
    is_default: bool
    is_default_in_project: bool
    is_epic: bool
    level: float
    logo_props: JsonValue
    name: str
    project_ids: list[str]
    rollout: SchemaRolloutEnum
    updated_at: str
    updated_by_id: str | None


SchemaGovernanceModeEnum: TypeAlias = "Literal['any', 'constrained', 'required']"


SchemaRolloutEnum: TypeAlias = "Literal['none', 'seed', 'mandatory']"


class SchemaAudienceWorkItemTypeOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkItemOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkItem]]
    next: int | None
    pagination: Required[SchemaWorkItemOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkItem(TypedDict, total=False):
    archived_at: str | None
    assignee_ids: list[str]
    completed_at: str | None
    created_at: str
    created_by_id: str | None
    custom_fields: dict[str, SchemaWorkItemCustomFieldsValue] | None
    cycle_id: str | None
    description_html: str
    estimate_point_id: str | None
    external_id: str | None
    external_source: str | None
    id: Required[str]
    identifier: str | None
    is_draft: bool
    label_ids: list[str]
    milestone_id: str | None
    milestone_membership_id: str | None
    module_ids: list[str]
    name: str
    parent_id: str | None
    point: int | None
    priority: SchemaPriorityEnum
    project_id: str
    sequence_id: int
    sort_order: float
    start_date: str | None
    state_id: str
    target_date: str | None
    type_id: str | None
    updated_at: str
    updated_by_id: str | None


class SchemaCustomFieldValueRow(TypedDict, total=False):
    created_at: Required[str]
    external_id: Required[str | None]
    external_source: Required[str | None]
    id: Required[str]
    updated_at: Required[str]
    value: Required[JsonValue]


class SchemaWorkItemCustomFieldsValue(TypedDict, total=False):
    id: Required[str]
    is_multi: bool
    rows: list[SchemaCustomFieldValueRow]
    value: Required[JsonValue]
    value_detail: Required[JsonValue | None]
    value_type: str


SchemaPriorityEnum: TypeAlias = "Literal['none', 'low', 'medium', 'high', 'urgent']"


class SchemaWorkItemOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaCustomerPropertyOptionWriteRequest(TypedDict, total=False):
    description: str
    external_id: str | None
    external_source: str | None
    is_active: bool
    is_default: bool
    name: Required[str]


class SchemaCustomerPropertyOption(TypedDict, total=False):
    created_at: str
    created_by_id: str | None
    description: str
    external_id: str | None
    external_source: str | None
    id: Required[str]
    is_active: bool
    is_default: bool
    logo_props: JsonValue
    name: str
    parent_id: str | None
    property_id: str
    sort_order: float
    updated_at: str
    updated_by_id: str | None
    workspace_id: str


class SchemaCustomerPropertyOptionOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaCustomerPropertyOption]]
    next: int | None
    pagination: Required[SchemaCustomerPropertyOptionOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaCustomerPropertyOptionOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaCustomerPropertyOptionCursorPage(TypedDict, total=False):
    data: Required[list[SchemaCustomerPropertyOption]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaCustomerPropertyOptionCursorPagePagination]


class SchemaCustomerPropertyOptionCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedCustomerPropertyOptionWriteRequest(TypedDict, total=False):
    description: str
    external_id: str | None
    external_source: str | None
    is_active: bool
    is_default: bool
    name: str


class SchemaProjectDependencies(TypedDict, total=False):
    waited_on_by: Required[SchemaProjectDependencyList]
    waiting_on: Required[SchemaProjectDependencyList]


class SchemaProjectDependencyList(TypedDict, total=False):
    hidden_count: Required[int]
    results: Required[list[SchemaProjectDependencyWorkItem]]
    total_count: Required[int]


class SchemaProjectDependencyWorkItem(TypedDict, total=False):
    assignee_ids: Required[list[str]]
    id: Required[str]
    name: Required[str]
    priority: Required[SchemaIntakeWorkItemPriorityEnum]
    project: Required[SchemaProjectDependencyProject]
    project_id: Required[str]
    related_work_items: Required[list[SchemaProjectDependencyRelatedWorkItem]]
    sequence_id: Required[int]
    start_date: Required[str | None]
    state_group: Required[SchemaStateGroupEnum]
    state_id: Required[str | None]
    target_date: Required[str | None]
    type_id: Required[str | None]


SchemaIntakeWorkItemPriorityEnum: TypeAlias = "Literal['none', 'low', 'medium', 'high', 'urgent']"


class SchemaProjectDependencyProject(TypedDict, total=False):
    id: Required[str]
    identifier: Required[str]
    name: Required[str]


class SchemaProjectDependencyRelatedWorkItem(TypedDict, total=False):
    sequence_id: Required[int]
    work_item_id: Required[str]


SchemaStateGroupEnum: TypeAlias = "Literal['backlog', 'unstarted', 'started']"


class SchemaGitMetaActorWriteRequest(TypedDict, total=False):
    account_type: str | None
    avatar_url: str | None
    display_name: str | None
    email: str | None
    external_id: str | None
    member_id: str | None
    profile_url: str | None
    provider: Required[SchemaProviderEnum]
    username: str | None
    workspace_connection_id: str | None


SchemaProviderEnum: TypeAlias = (
    "Literal['GITHUB', 'GITHUB_ENTERPRISE', 'GITLAB', "
    "'GITLAB_ENTERPRISE', 'BITBUCKET', 'BITBUCKET_DC']"
)


class SchemaGitMetaActor(TypedDict, total=False):
    account_type: SchemaAccountTypeEnum | None
    avatar_url: str | None
    display_name: str | None
    email: str | None
    external_id: str | None
    id: Required[str]
    member_id: str
    profile_url: str | None
    provider: str
    username: str | None
    workspace_connection_id: str


SchemaAccountTypeEnum: TypeAlias = "Literal['USER', 'BOT']"


class SchemaGitMetaGraphWriteRequest(TypedDict, total=False):
    actor: SchemaGitMetaActorWriteRequest | None
    branches: list[SchemaBranchWriteRequest]
    event_at: Required[str]
    repository: Required[SchemaGitRepositoryWriteRequest]


class SchemaBranchWriteRequest(TypedDict, total=False):
    actor: SchemaGitMetaActorWriteRequest | None
    change: Required[SchemaChangeEnum]
    commits: list[SchemaCommitWriteRequest]
    head_sha: str
    links: list[SchemaIssueLinkWriteRequest]
    name: Required[str]
    pull_request: SchemaPullRequestWriteRequest | None
    url: str | None


SchemaChangeEnum: TypeAlias = "Literal['CREATED', 'UPDATED', 'FORCED', 'DELETED', 'REFERENCED']"


class SchemaCommitWriteRequest(TypedDict, total=False):
    actor: SchemaGitMetaActorWriteRequest | None
    body: str | None
    committed_at: Required[str]
    links: list[SchemaIssueLinkWriteRequest]
    sha: Required[str]
    title: str
    url: str | None


class SchemaIssueLinkWriteRequest(TypedDict, total=False):
    is_closing: bool
    issue_id: Required[str]


class SchemaPullRequestWriteRequest(TypedDict, total=False):
    actor: SchemaGitMetaActorWriteRequest | None
    additions: int
    body: str | None
    changed_files: int
    closed_at: str | None
    commits: list[SchemaCommitWriteRequest]
    deletions: int
    head_sha: str
    links: list[SchemaIssueLinkWriteRequest]
    number: Required[str]
    opened_at: Required[str]
    status: Required[SchemaPullRequestWriteStatusEnum]
    status_metadata: JsonValue
    target_branch: Required[str]
    title: Required[str]
    url: str | None


SchemaPullRequestWriteStatusEnum: TypeAlias = "Literal['DRAFT', 'OPEN', 'MERGED', 'CLOSED']"


class SchemaGitRepositoryWriteRequest(TypedDict, total=False):
    default_branch: str | None
    external_id: Required[str]
    full_name: Required[str]
    name: Required[str]
    provider: Required[SchemaProviderEnum]
    url: Required[str]
    workspace_connection_id: Required[str]


class SchemaInitiativeLabelOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaInitiativeLabel]]
    next: int | None
    pagination: Required[SchemaInitiativeLabelOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaInitiativeLabel(TypedDict, total=False):
    color: str
    created_at: str
    created_by_id: str | None
    description: str
    id: Required[str]
    name: str
    sort_order: float
    updated_at: str
    updated_by_id: str | None


class SchemaInitiativeLabelOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaNotificationOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaNotification]]
    next: int | None
    pagination: Required[SchemaNotificationOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaNotification(TypedDict, total=False):
    archived_at: str | None
    created_at: str
    data: JsonValue | None
    entity_id: str | None
    entity_name: str
    id: Required[str]
    is_mention: bool
    message: str | None
    message_html: str
    project_id: str | None
    read_at: str | None
    sender: str
    snoozed_till: str | None
    title: str
    triggered_by_id: str | None
    updated_at: str


class SchemaNotificationOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaNotificationCursorPage(TypedDict, total=False):
    data: Required[list[SchemaNotification]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaNotificationCursorPagePagination]


class SchemaNotificationCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaNotificationMarkAllReadResponse(TypedDict, total=False):
    updated: Required[int]


class SchemaOverviewLayout(TypedDict, total=False):
    is_default: bool
    version: int
    widgets: list[SchemaProjectOverviewWidgetKeyEnum]


SchemaProjectOverviewWidgetKeyEnum: TypeAlias = (
    "Literal['status', 'update', 'chart', 'week', 'attention'"
    ", 'deps', 'hygiene', 'cycle', 'milestones', 'releases']"
)


class SchemaOverviewLayoutWriteRequest(TypedDict, total=False):
    widgets: Required[list[SchemaProjectOverviewWidgetKeyEnum]]


class SchemaPermissionGrantWriteRequest(TypedDict, total=False):
    expires_at: str | None
    permissions_deny: list[str]
    permissions_grant: list[str]
    relation: Required[str]
    resource_id: Required[str]
    resource_type: Required[str]
    subject_id: Required[str]
    subject_type: Required[SchemaSubjectTypeEnum]


SchemaSubjectTypeEnum: TypeAlias = "Literal['user', 'teamspace']"


class SchemaPermissionGrant(TypedDict, total=False):
    created_at: str
    expires_at: str | None
    id: Required[str]
    permissions_deny: list[str]
    permissions_grant: list[str]
    relation: str
    resource_id: str
    resource_type: str
    subject_id: str
    subject_type: SchemaSubjectTypeEnum
    updated_at: str


class SchemaPermissionGrantOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaPermissionGrant]]
    next: int | None
    pagination: Required[SchemaPermissionGrantOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaPermissionGrantOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaPermissionGrantCursorPage(TypedDict, total=False):
    data: Required[list[SchemaPermissionGrant]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaPermissionGrantCursorPagePagination]


class SchemaPermissionGrantCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedPermissionGrantPatchRequest(TypedDict, total=False):
    expires_at: str | None
    permissions_deny: list[str]
    permissions_grant: list[str]
    relation: str


class SchemaPermissionSchemeWriteRequest(TypedDict, total=False):
    description: str
    name: Required[str]
    namespace: SchemaWritableRoleNamespaceEnum
    permissions: list[str]


SchemaWritableRoleNamespaceEnum: TypeAlias = "Literal['workspace', 'project']"


class SchemaPermissionScheme(TypedDict, total=False):
    description: str
    id: Required[str]
    is_system: bool
    name: str
    namespace: SchemaNamespaceEnum
    permissions: list[str]
    slug: str
    sort_order: int
    updated_at: str


SchemaNamespaceEnum: TypeAlias = "Literal['instance', 'workspace', 'project']"


class SchemaPatchedPermissionSchemeWriteRequest(TypedDict, total=False):
    description: str
    name: str
    namespace: SchemaWritableRoleNamespaceEnum
    permissions: list[str]


class SchemaAccessibleResources(TypedDict, total=False):
    resource_ids: Required[list[str]]


class SchemaPermissionCheck(TypedDict, total=False):
    allowed: Required[bool]


class SchemaUserRelation(TypedDict, total=False):
    relation: Required[str | None]


class SchemaResourcePermissions(TypedDict, total=False):
    permissions: Required[list[str]]


class SchemaProjectLabelWriteRequest(TypedDict, total=False):
    color: str
    description: str
    name: Required[str]
    sort_order: float


class SchemaProjectLabel(TypedDict, total=False):
    color: str
    created_at: str
    created_by_id: str | None
    description: str
    id: Required[str]
    name: str
    sort_order: float
    updated_at: str
    updated_by_id: str | None


class SchemaProjectLabelOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaProjectLabel]]
    next: int | None
    pagination: Required[SchemaProjectLabelOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaProjectLabelOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaProjectLabelCursorPage(TypedDict, total=False):
    data: Required[list[SchemaProjectLabel]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaProjectLabelCursorPagePagination]


class SchemaProjectLabelCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedProjectLabelWriteRequest(TypedDict, total=False):
    color: str
    description: str
    name: str
    sort_order: float


class SchemaPageAttachmentUploadRequest(TypedDict, total=False):
    name: Required[str]
    size: Required[int]
    type: str


class SchemaPageAttachment(TypedDict, total=False):
    asset_url: str | None
    attributes: JsonValue
    content_type: str | None
    created_at: str
    created_by_id: str | None
    id: Required[str]
    is_uploaded: bool
    name: str | None
    page_id: str | None
    size: float
    updated_at: str
    updated_by_id: str | None


class SchemaPageAttachmentOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaPageAttachment]]
    next: int | None
    pagination: Required[SchemaPageAttachmentOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaPageAttachmentOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaPageAttachmentCursorPage(TypedDict, total=False):
    data: Required[list[SchemaPageAttachment]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaPageAttachmentCursorPagePagination]


class SchemaPageAttachmentCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedPageAttachmentConfirmRequest(TypedDict, total=False):
    is_uploaded: bool


class SchemaPageCommentWriteRequest(TypedDict, total=False):
    comment_html: Required[str]
    is_resolved: bool
    parent_id: str | None
    reference_stripped: str | None


class SchemaPageComment(TypedDict, total=False):
    comment_html: str | None
    comment_stripped: str | None
    created_at: str
    created_by_id: str | None
    edited_at: str | None
    id: Required[str]
    is_hidden: bool
    is_resolved: bool
    page_id: str
    parent_id: str | None
    reference_stripped: str | None
    updated_at: str
    updated_by_id: str | None


class SchemaPageCommentOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaPageComment]]
    next: int | None
    pagination: Required[SchemaPageCommentOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaPageCommentOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaPageCommentCursorPage(TypedDict, total=False):
    data: Required[list[SchemaPageComment]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaPageCommentCursorPagePagination]


class SchemaPageCommentCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedPageCommentWriteRequest(TypedDict, total=False):
    comment_html: str
    is_resolved: bool
    parent_id: str | None
    reference_stripped: str | None


class SchemaReleaseCommentWriteRequest(TypedDict, total=False):
    comment_html: Required[str]
    is_resolved: bool
    parent_id: str | None


class SchemaReleaseComment(TypedDict, total=False):
    comment_html: str | None
    comment_id: str
    created_at: str
    created_by_id: str | None
    edited_at: str | None
    id: Required[str]
    is_hidden: bool
    is_resolved: bool
    parent_id: str | None
    release_id: str
    updated_at: str
    updated_by_id: str | None


class SchemaReleaseCommentOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaReleaseComment]]
    next: int | None
    pagination: Required[SchemaReleaseCommentOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaReleaseCommentOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaReleaseCommentCursorPage(TypedDict, total=False):
    data: Required[list[SchemaReleaseComment]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaReleaseCommentCursorPagePagination]


class SchemaReleaseCommentCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedReleaseCommentWriteRequest(TypedDict, total=False):
    comment_html: str
    is_resolved: bool
    parent_id: str | None


class SchemaReleaseLinkWriteRequest(TypedDict, total=False):
    metadata: JsonValue
    title: Required[str]
    url: Required[str]


class SchemaReleaseLink(TypedDict, total=False):
    created_at: str
    created_by_id: str | None
    id: Required[str]
    metadata: JsonValue
    release_id: str
    title: str
    updated_at: str
    updated_by_id: str | None
    url: str


class SchemaReleaseLinkOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaReleaseLink]]
    next: int | None
    pagination: Required[SchemaReleaseLinkOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaReleaseLinkOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaReleaseLinkCursorPage(TypedDict, total=False):
    data: Required[list[SchemaReleaseLink]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaReleaseLinkCursorPagePagination]


class SchemaReleaseLinkCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedReleaseLinkWriteRequest(TypedDict, total=False):
    metadata: JsonValue
    title: str
    url: str


class SchemaReleaseWriteRequest(TypedDict, total=False):
    description_html: str
    description_json: JsonValue
    external_id: str | None
    external_source: str | None
    is_latest: bool
    is_prerelease: bool
    lead_id: str | None
    name: Required[str]
    release_date: str | None
    status: SchemaReleaseStatusEnum
    tag_id: str | None
    target_date: str | None


SchemaReleaseStatusEnum: TypeAlias = "Literal['unreleased', 'released', 'cancelled']"


class SchemaRelease(TypedDict, total=False):
    created_at: str
    created_by_id: str | None
    description_html: str | None
    description_id: str
    description_json: JsonValue
    external_id: str | None
    external_source: str | None
    id: Required[str]
    is_latest: bool
    is_prerelease: bool
    label_ids: list[str]
    lead_id: str | None
    name: str
    project_id: str | None
    release_date: str | None
    status: SchemaReleaseStatusEnum
    tag_id: str | None
    target_date: str | None
    updated_at: str
    updated_by_id: str | None
    workspace_id: str


class SchemaReleaseOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaRelease]]
    next: int | None
    pagination: Required[SchemaReleaseOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaReleaseOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaReleaseCursorPage(TypedDict, total=False):
    data: Required[list[SchemaRelease]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaReleaseCursorPagePagination]


class SchemaReleaseCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedReleaseWriteRequest(TypedDict, total=False):
    description_html: str
    description_json: JsonValue
    external_id: str | None
    external_source: str | None
    is_latest: bool
    is_prerelease: bool
    lead_id: str | None
    name: str
    release_date: str | None
    status: SchemaReleaseStatusEnum
    tag_id: str | None
    target_date: str | None


class SchemaProjectStateWriteRequest(TypedDict, total=False):
    color: Required[str]
    description: str
    external_id: str | None
    external_source: str | None
    group: SchemaProjectStateGroupEnum
    name: Required[str]
    sequence: float


SchemaProjectStateGroupEnum: TypeAlias = (
    "Literal['draft', 'planning', 'execution'," " 'monitoring', 'completed', 'cancelled']"
)


class SchemaProjectState(TypedDict, total=False):
    color: str
    created_at: str
    created_by_id: str | None
    description: str
    external_id: str | None
    external_source: str | None
    group: SchemaProjectStateGroupEnum
    id: Required[str]
    is_default: bool
    name: str
    sequence: float
    updated_at: str
    updated_by_id: str | None


class SchemaProjectStateOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaProjectState]]
    next: int | None
    pagination: Required[SchemaProjectStateOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaProjectStateOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaProjectStateCursorPage(TypedDict, total=False):
    data: Required[list[SchemaProjectState]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaProjectStateCursorPagePagination]


class SchemaProjectStateCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedProjectStateWriteRequest(TypedDict, total=False):
    color: str
    description: str
    external_id: str | None
    external_source: str | None
    group: SchemaProjectStateGroupEnum
    name: str
    sequence: float


class SchemaPatchedProjectTypeWorkflowPickRequest(TypedDict, total=False):
    state_mapping: dict[str, str]
    workflow_id: str


class SchemaProjectTypeWorkflow(TypedDict, total=False):
    allowlist_count: Required[int]
    allowlist_total: Required[int]
    effective_workflow_id: Required[str | None]
    effective_workflow_name: str | None
    governance: Required[str]
    options: list[dict[str, JsonValue]]
    source: str | None
    type_id: Required[str]


class SchemaProjectFallbackPreviewRequestRequest(TypedDict, total=False):
    new_type_id: str | None
    type_id: str | None
    workflow_id: str | None


class SchemaGovernancePreview(TypedDict, total=False):
    per_state: Required[list[SchemaFallbackPerState]]
    total: Required[int]


class SchemaFallbackPerState(TypedDict, total=False):
    count: Required[int]
    state_id: Required[str | None]


class SchemaWorkItemWorklogOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkItemWorklog]]
    next: int | None
    pagination: Required[SchemaWorkItemWorklogOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkItemWorklog(TypedDict, total=False):
    created_at: str
    created_by_id: str | None
    description: str
    duration: int
    id: Required[str]
    logged_at: str | None
    logged_by_id: str | None
    project_id: str
    updated_at: str
    updated_by_id: str | None
    work_item_id: str
    workspace_id: str


class SchemaWorkItemWorklogOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkItemWorklogCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkItemWorklog]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkItemWorklogCursorPagePagination]


class SchemaWorkItemWorklogCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPage(TypedDict, total=False):
    access: SchemaPageAccessEnum
    archived_at: str | None
    collection_id: str | None
    collection_sort_order: float
    color: str
    created_at: str
    created_by_id: str | None
    description_html: str
    description_json: JsonValue
    description_stripped: str | None
    external_id: str | None
    external_source: str | None
    id: Required[str]
    is_global: bool
    is_locked: bool
    logo_props: JsonValue
    name: str
    owned_by_id: str
    page_collection_id: str | None
    parent_id: str | None
    project_ids: list[str]
    sort_order: float
    updated_at: str
    updated_by_id: str | None
    view_props: JsonValue
    workspace_id: str


SchemaPageAccessEnum: TypeAlias = "Literal[0, 1]"


class SchemaRecurringWorkItemWriteRequest(TypedDict, total=False):
    assignee_ids: list[str]
    description_html: str
    end_at: str | None
    interval_count: int
    interval_type: SchemaIntervalTypeEnum
    label_ids: list[str]
    module_ids: list[str]
    name: Required[str]
    priority: SchemaPriorityEnum
    start_at: Required[str]
    state_id: str | None
    type_id: str | None


SchemaIntervalTypeEnum: TypeAlias = "Literal['daily', 'weekly', 'monthly', 'yearly']"


class SchemaRecurringWorkItem(TypedDict, total=False):
    assignee_ids: list[str]
    created_at: str
    created_by_id: str | None
    description_html: str
    enabled: bool
    end_at: str | None
    id: Required[str]
    interval_count: int
    interval_type: str
    label_ids: list[str]
    last_run_at: str | None
    module_ids: list[str]
    name: str
    next_scheduled_at: str | None
    priority: SchemaPriorityEnum
    schedule_description: str
    start_at: str
    state_id: str | None
    type_id: str | None
    updated_at: str
    updated_by_id: str | None
    work_item_blueprint_id: str


class SchemaRecurringWorkItemOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaRecurringWorkItem]]
    next: int | None
    pagination: Required[SchemaRecurringWorkItemOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaRecurringWorkItemOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaRecurringWorkItemCursorPage(TypedDict, total=False):
    data: Required[list[SchemaRecurringWorkItem]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaRecurringWorkItemCursorPagePagination]


class SchemaRecurringWorkItemCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedRecurringWorkItemWriteRequest(TypedDict, total=False):
    assignee_ids: list[str]
    description_html: str
    end_at: str | None
    interval_count: int
    interval_type: SchemaIntervalTypeEnum
    label_ids: list[str]
    module_ids: list[str]
    name: str
    priority: SchemaPriorityEnum
    start_at: str
    state_id: str | None
    type_id: str | None


class SchemaRoleWriteRequest(TypedDict, total=False):
    description: str
    level: int
    name: Required[str]
    namespace: SchemaWritableRoleNamespaceEnum
    permission_scheme_ids: list[str]


class SchemaRole(TypedDict, total=False):
    based_on_id: str | None
    created_at: str
    description: str
    id: Required[str]
    is_system: bool
    level: int
    name: str
    namespace: SchemaNamespaceEnum
    permission_scheme_ids: list[str]
    permissions: list[str]
    slug: str
    sort_order: int
    status: SchemaRoleStatusEnum
    updated_at: str


SchemaRoleStatusEnum: TypeAlias = "Literal['active', 'inactive']"


class SchemaPatchedRoleWriteRequest(TypedDict, total=False):
    description: str
    level: int
    name: str
    namespace: SchemaWritableRoleNamespaceEnum
    permission_scheme_ids: list[str]


class SchemaTemplateCategoryOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaTemplateCategory]]
    next: int | None
    pagination: Required[SchemaTemplateCategoryOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaTemplateCategory(TypedDict, total=False):
    created_at: str
    description: str
    id: Required[str]
    is_active: bool
    logo_props: JsonValue
    name: str
    slug: str
    sort_order: float
    updated_at: str
    updated_by_id: str | None


class SchemaTemplateCategoryOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaTemplateCategoryCursorPage(TypedDict, total=False):
    data: Required[list[SchemaTemplateCategory]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaTemplateCategoryCursorPagePagination]


class SchemaTemplateCategoryCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaProjectUpdateWriteRequest(TypedDict, total=False):
    description_html: str
    status: Required[SchemaProjectUpdateWriteStatusEnum]


SchemaProjectUpdateWriteStatusEnum: TypeAlias = "Literal['ON-TRACK', 'AT-RISK', 'OFF-TRACK']"


class SchemaProjectUpdate(TypedDict, total=False):
    completed_issues: int
    completed_since_last: int | None
    created_at: str
    created_by_id: str | None
    description_html: str
    id: Required[str]
    previous_completed_issues: int | None
    previous_status: str | None
    previous_total_issues: int | None
    scope_change: float
    status: str
    total_issues: int
    updated_at: str
    updated_by_id: str | None


class SchemaProjectUpdateOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaProjectUpdate]]
    next: int | None
    pagination: Required[SchemaProjectUpdateOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaProjectUpdateOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaProjectUpdateCursorPage(TypedDict, total=False):
    data: Required[list[SchemaProjectUpdate]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaProjectUpdateCursorPagePagination]


class SchemaProjectUpdateCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedProjectUpdateWriteRequest(TypedDict, total=False):
    description_html: str
    status: SchemaProjectUpdateWriteStatusEnum


class SchemaPatchedTypeGovernanceWriteRequest(TypedDict, total=False):
    acknowledge: bool
    mode: SchemaGovernanceModeEnum
    required_workflow_id: str
    state_mapping: dict[str, str]
    workflow_ids: list[str]


class SchemaTypeGovernance(TypedDict, total=False):
    allowlist: Required[list[SchemaGovernanceAllowlistEntry]]
    mode: Required[SchemaGovernanceModeEnum]
    required_workflow_id: Required[str | None]


class SchemaGovernanceAllowlistEntry(TypedDict, total=False):
    in_use_by_project_ids: Required[list[str]]
    locked: Required[bool]
    name: Required[str | None]
    workflow_id: Required[str]


class SchemaGovernancePreviewRequestRequest(TypedDict, total=False):
    mode: Required[SchemaGovernanceModeEnum]
    required_workflow_id: str
    workflow_ids: list[str]


class SchemaWorkflowPinCreateRequest(TypedDict, total=False):
    project_ids: Required[list[str]]
    workflow_id: Required[str]


class SchemaWorkflowPinOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkflowPin]]
    next: int | None
    pagination: Required[SchemaWorkflowPinOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkflowPin(TypedDict, total=False):
    created_at: str
    id: Required[str]
    project_id: str
    updated_at: str
    work_item_type_id: str
    workflow_id: str


class SchemaWorkflowPinOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkflowPinCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkflowPin]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkflowPinCursorPagePagination]


class SchemaWorkflowPinCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedAudienceAttachmentChangeRequest(TypedDict, total=False):
    add: list[str]
    remove: list[str]


class SchemaWorkItemTypeAudiences(TypedDict, total=False):
    audiences: Required[list[SchemaAudienceLite]]


class SchemaAudienceLite(TypedDict, total=False):
    id: Required[str]
    is_active: bool
    logo_props: JsonValue
    name: str


class SchemaWorkItemAudiences(TypedDict, total=False):
    audiences: Required[list[SchemaAudienceLite]]
    enforced_source: Required[SchemaAudienceSourceEnum | None]
    source: Required[SchemaAudienceSourceEnum]


SchemaAudienceSourceEnum: TypeAlias = "Literal['work_item', 'work_item_type']"


class SchemaWorkItemReorderRequest(TypedDict, total=False):
    next_id: str | None
    prev_id: str | None


class SchemaWorkItemReorderResponse(TypedDict, total=False):
    rank_version: Required[int]
    updated: Required[list[SchemaWorkItemReordered]]


class SchemaWorkItemReordered(TypedDict, total=False):
    id: Required[str]
    sort_order: Required[float]


class SchemaWorkItemVoteWriteRequest(TypedDict, total=False):
    vote: Required[SchemaVoteEnum]


SchemaVoteEnum: TypeAlias = "Literal[-1, 1]"


class SchemaWorkItemVote(TypedDict, total=False):
    actor_id: str
    created_at: str
    id: Required[str]
    project_id: str
    updated_at: str
    vote: SchemaVoteEnum
    work_item_id: str


class SchemaWorkItemVoteOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkItemVote]]
    next: int | None
    pagination: Required[SchemaWorkItemVoteOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkItemVoteOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkflowActivityOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkflowActivity]]
    next: int | None
    pagination: Required[SchemaWorkflowActivityOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkflowActivity(TypedDict, total=False):
    actor_id: str | None
    created_at: str
    epoch: float | None
    field: str | None
    id: Required[str]
    new_identifier: str | None
    new_value: str | None
    old_identifier: str | None
    old_value: str | None
    state_id: str | None
    verb: str
    workflow_id: str | None


class SchemaWorkflowActivityOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkflowActivityCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkflowActivity]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkflowActivityCursorPagePagination]


class SchemaWorkflowActivityCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaWorkflowTransitionHookAPIWriteRequest(TypedDict, total=False):
    config: Required[JsonValue]
    handler_name: Required[SchemaHandlerNameEnum]
    is_enabled: bool
    phase: Required[SchemaPhaseEnum]


SchemaHandlerNameEnum: TypeAlias = "Literal['run_script', 'send_webhook']"


SchemaPhaseEnum: TypeAlias = "Literal['pre', 'post']"


class SchemaWorkflowTransitionHook(TypedDict, total=False):
    config: dict[str, JsonValue]
    created_at: str
    execution_order: int
    handler_name: str
    id: Required[str]
    is_enabled: bool
    phase: SchemaPhaseEnum
    project_id: str | None
    updated_at: str
    workflow_transition_id: str


class SchemaWorkflowHookExecutionOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkflowHookExecution]]
    next: int | None
    pagination: Required[SchemaWorkflowHookExecutionOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkflowHookExecution(TypedDict, total=False):
    completed_at: str | None
    error_message: str
    id: Required[str]
    input_data: JsonValue
    output_data: JsonValue
    started_at: str | None
    status: SchemaWorkflowHookExecutionStatusEnum
    work_item_id: str | None


SchemaWorkflowHookExecutionStatusEnum: TypeAlias = (
    "Literal['pending', 'runni" "ng', 'success', 'failed']"
)


class SchemaWorkflowHookExecutionOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkflowTransitionHookOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkflowTransitionHook]]
    next: int | None
    pagination: Required[SchemaWorkflowTransitionHookOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkflowTransitionHookOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkflowTransitionHookCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkflowTransitionHook]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkflowTransitionHookCursorPagePagination]


class SchemaWorkflowTransitionHookCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedWorkflowTransitionHookAPIWriteRequest(TypedDict, total=False):
    config: JsonValue
    handler_name: SchemaHandlerNameEnum
    is_enabled: bool
    phase: SchemaPhaseEnum


class SchemaWorkflowHookSecret(TypedDict, total=False):
    secret: str


class SchemaWorkflow(TypedDict, total=False):
    created_at: str
    created_by_id: str | None
    description: str | None
    id: Required[str]
    is_active: bool
    is_default: bool
    name: str | None
    updated_at: str
    updated_by_id: str | None
    work_item_type_ids: list[str]


class SchemaWorkspaceLabelBulkCreateRequest(TypedDict, total=False):
    all_or_none: bool
    items: Required[list[SchemaLabelWriteRequest]]


class SchemaLabelWriteRequest(TypedDict, total=False):
    color: str
    description: str
    external_id: str | None
    external_source: str | None
    name: Required[str]
    parent_id: str | None
    sort_order: float


class SchemaBulkWriteResponse(TypedDict, total=False):
    failed: Required[int]
    results: Required[list[SchemaBulkWriteRow]]
    succeeded: Required[int]


SchemaBulkWriteRow: TypeAlias = "SchemaBulkRowSuccess | SchemaBulkRowFailure"


class SchemaBulkRowSuccess(TypedDict, total=False):
    id: Required[str]
    index: Required[int]
    result: Required[SchemaBulkRowSuccessResultEnum]


SchemaBulkRowSuccessResultEnum: TypeAlias = "Literal['created', 'updated', 'deleted']"


class SchemaBulkRowFailure(TypedDict, total=False):
    code: Required[str]
    detail: Required[str]
    errors: list[SchemaFieldError]
    id: str
    index: Required[int]
    result: Required[SchemaBulkRowFailureResultEnum]
    type: Required[SchemaErrorTypeEnum]


class SchemaFieldError(TypedDict, total=False):
    code: Required[str]
    field: Required[str]
    message: Required[str]


SchemaBulkRowFailureResultEnum: TypeAlias = "Literal['failed']"


SchemaErrorTypeEnum: TypeAlias = (
    "Literal['invalid_request', 'unauthorized', 'payment_required', '"
    "forbidden', 'not_found', 'method_not_allowed', 'not_acceptable',"
    " 'conflict', 'payload_too_large', 'unsupported_media_type', 'rat"
    "e_limited', 'server_error', 'service_unavailable']"
)


class SchemaBulkDeleteRequest(TypedDict, total=False):
    all_or_none: bool
    ids: Required[list[str]]


class SchemaWorkspaceLabelBulkUpdateRequest(TypedDict, total=False):
    all_or_none: bool
    items: Required[list[SchemaWorkspaceLabelBulkUpdateItemRequest]]


class SchemaWorkspaceLabelBulkUpdateItemRequest(TypedDict, total=False):
    color: str
    description: str
    external_id: str | None
    external_source: str | None
    id: Required[str]
    name: str
    parent_id: str | None
    sort_order: float


class SchemaLabel(TypedDict, total=False):
    color: str
    created_at: str
    created_by_id: str | None
    description: str
    external_id: str | None
    external_source: str | None
    id: Required[str]
    name: str
    parent_id: str | None
    sort_order: float
    updated_at: str
    updated_by_id: str | None


class SchemaLabelOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaLabel]]
    next: int | None
    pagination: Required[SchemaLabelOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaLabelOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaLabelCursorPage(TypedDict, total=False):
    data: Required[list[SchemaLabel]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaLabelCursorPagePagination]


class SchemaLabelCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedLabelWriteRequest(TypedDict, total=False):
    color: str
    description: str
    external_id: str | None
    external_source: str | None
    name: str
    parent_id: str | None
    sort_order: float


class SchemaWorkspaceWorkflowActivityOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflowActivity]]
    next: int | None
    pagination: Required[SchemaWorkspaceWorkflowActivityOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkspaceWorkflowActivity(TypedDict, total=False):
    actor_id: str | None
    created_at: str
    epoch: float | None
    field: str | None
    id: Required[str]
    new_identifier: str | None
    new_value: str | None
    old_identifier: str | None
    old_value: str | None
    state_id: str | None
    verb: str
    workflow_id: str | None


class SchemaWorkspaceWorkflowActivityOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkspaceWorkflowActivityCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflowActivity]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkspaceWorkflowActivityCursorPagePagination]


class SchemaWorkspaceWorkflowActivityCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaWorkspaceWorkflowChainAttachRequest(TypedDict, total=False):
    state_ids: Required[list[str]]


class SchemaWorkspaceWorkflowChainStateOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflowChainState]]
    next: int | None
    pagination: Required[SchemaWorkspaceWorkflowChainStateOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkspaceWorkflowChainState(TypedDict, total=False):
    allow_issue_creation: bool
    id: Required[str]
    is_default: bool
    sequence: float
    state_id: str
    type: str
    updated_at: str
    workflow_id: str


class SchemaWorkspaceWorkflowChainStateOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkspaceWorkflowChainStateCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflowChainState]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkspaceWorkflowChainStateCursorPagePagination]


class SchemaWorkspaceWorkflowChainStateCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedWorkspaceWorkflowChainStateWriteRequest(TypedDict, total=False):
    allow_issue_creation: bool
    type: SchemaWorkflowStateTypeEnum


SchemaWorkflowStateTypeEnum: TypeAlias = "Literal['transition', 'approval']"


class SchemaWorkspaceWorkflowTransitionWriteRequest(TypedDict, total=False):
    member_ids: list[str]
    rejection_state_id: str | None
    required_approvals: int | None
    state_id: str
    transition_state_id: str | None


class SchemaWorkspaceWorkflowTransition(TypedDict, total=False):
    created_at: str
    id: Required[str]
    member_ids: list[str]
    rejection_state_id: str | None
    required_approvals: int | None
    transition_state_id: str | None
    updated_at: str
    workflow_state_id: str


class SchemaWorkspaceWorkflowTransitionOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflowTransition]]
    next: int | None
    pagination: Required[SchemaWorkspaceWorkflowTransitionOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkspaceWorkflowTransitionOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkspaceWorkflowTransitionCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflowTransition]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkspaceWorkflowTransitionCursorPagePagination]


class SchemaWorkspaceWorkflowTransitionCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedWorkspaceWorkflowTransitionWriteRequest(TypedDict, total=False):
    member_ids: list[str]
    rejection_state_id: str | None
    required_approvals: int | None
    state_id: str
    transition_state_id: str | None


class SchemaWorkspaceWorkflowWriteRequest(TypedDict, total=False):
    description: str | None
    is_active: bool
    name: str


class SchemaWorkspaceWorkflow(TypedDict, total=False):
    created_at: str
    created_by_id: str | None
    description: str | None
    id: Required[str]
    is_active: bool
    is_default: bool
    name: str | None
    project_ids: list[str]
    projects_count: int
    referenced_resources: dict[str, JsonValue]
    states: list[JsonValue]
    states_count: int
    updated_at: str
    updated_by_id: str | None
    work_item_type_ids: list[str]
    work_item_types_count: int


class SchemaWorkspaceWorkflowOffsetPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflow]]
    next: int | None
    pagination: Required[SchemaWorkspaceWorkflowOffsetPagePagination]
    previous: int | None
    total_count: int | None


class SchemaWorkspaceWorkflowOffsetPagePagination(TypedDict, total=False):
    style: Literal["offset"]


class SchemaWorkspaceWorkflowCursorPage(TypedDict, total=False):
    data: Required[list[SchemaWorkspaceWorkflow]]
    has_more: bool
    next_cursor: str | None
    pagination: Required[SchemaWorkspaceWorkflowCursorPagePagination]


class SchemaWorkspaceWorkflowCursorPagePagination(TypedDict, total=False):
    style: Literal["cursor"]


class SchemaPatchedWorkspaceWorkflowWriteRequest(TypedDict, total=False):
    description: str | None
    is_active: bool
    name: str


class SchemaWorkflowUsageAPI(TypedDict, total=False):
    projects: Required[list[SchemaWorkflowUsageProjectAPI]]
    types_allowing: Required[list[str]]
    types_mandating: Required[list[str]]


class SchemaWorkflowUsageProjectAPI(TypedDict, total=False):
    name: Required[str | None]
    project_id: Required[str]
    types: Required[list[str | None]]
