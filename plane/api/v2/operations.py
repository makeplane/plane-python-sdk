# Generated from v2 OpenAPI by scripts/generate_v2_operations.py.

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from pydantic import BaseModel, JsonValue

from ._kernel.resource import V2Resource
from ._generated.operation_types import (
    SchemaAccessibleResources,
    SchemaAudience,
    SchemaAudienceActivity,
    SchemaAudienceActivityCursorPage,
    SchemaAudienceActivityOffsetPage,
    SchemaAudienceCursorPage,
    SchemaAudienceOffsetPage,
    SchemaAudienceWorkItemTypeOffsetPage,
    SchemaAudienceWriteRequest,
    SchemaBulkDeleteRequest,
    SchemaBulkWriteResponse,
    SchemaCustomerPropertyOption,
    SchemaCustomerPropertyOptionCursorPage,
    SchemaCustomerPropertyOptionOffsetPage,
    SchemaCustomerPropertyOptionWriteRequest,
    SchemaGitMetaActor,
    SchemaGitMetaActorWriteRequest,
    SchemaGitMetaGraphWriteRequest,
    SchemaGovernancePreview,
    SchemaGovernancePreviewRequestRequest,
    SchemaInitiativeLabelOffsetPage,
    SchemaLabel,
    SchemaLabelCursorPage,
    SchemaLabelOffsetPage,
    SchemaLabelWriteRequest,
    SchemaNotification,
    SchemaNotificationCursorPage,
    SchemaNotificationMarkAllReadResponse,
    SchemaNotificationOffsetPage,
    SchemaOverviewLayout,
    SchemaOverviewLayoutWriteRequest,
    SchemaPage,
    SchemaPageAttachment,
    SchemaPageAttachmentCursorPage,
    SchemaPageAttachmentOffsetPage,
    SchemaPageAttachmentUploadRequest,
    SchemaPageComment,
    SchemaPageCommentCursorPage,
    SchemaPageCommentOffsetPage,
    SchemaPageCommentWriteRequest,
    SchemaPatchedAudienceAttachmentChangeRequest,
    SchemaPatchedAudienceWriteRequest,
    SchemaPatchedCustomerPropertyOptionWriteRequest,
    SchemaPatchedLabelWriteRequest,
    SchemaPatchedPageAttachmentConfirmRequest,
    SchemaPatchedPageCommentWriteRequest,
    SchemaPatchedPermissionGrantPatchRequest,
    SchemaPatchedPermissionSchemeWriteRequest,
    SchemaPatchedProjectLabelWriteRequest,
    SchemaPatchedProjectStateWriteRequest,
    SchemaPatchedProjectTypeWorkflowPickRequest,
    SchemaPatchedProjectUpdateWriteRequest,
    SchemaPatchedRecurringWorkItemWriteRequest,
    SchemaPatchedReleaseCommentWriteRequest,
    SchemaPatchedReleaseLinkWriteRequest,
    SchemaPatchedReleaseWriteRequest,
    SchemaPatchedRoleWriteRequest,
    SchemaPatchedTypeGovernanceWriteRequest,
    SchemaPatchedWorkflowTransitionHookAPIWriteRequest,
    SchemaPatchedWorkspaceWorkflowChainStateWriteRequest,
    SchemaPatchedWorkspaceWorkflowTransitionWriteRequest,
    SchemaPatchedWorkspaceWorkflowWriteRequest,
    SchemaPermissionCheck,
    SchemaPermissionGrant,
    SchemaPermissionGrantCursorPage,
    SchemaPermissionGrantOffsetPage,
    SchemaPermissionGrantWriteRequest,
    SchemaPermissionScheme,
    SchemaPermissionSchemeWriteRequest,
    SchemaProjectDependencies,
    SchemaProjectFallbackPreviewRequestRequest,
    SchemaProjectLabel,
    SchemaProjectLabelCursorPage,
    SchemaProjectLabelOffsetPage,
    SchemaProjectLabelWriteRequest,
    SchemaProjectState,
    SchemaProjectStateCursorPage,
    SchemaProjectStateOffsetPage,
    SchemaProjectStateWriteRequest,
    SchemaProjectTypeWorkflow,
    SchemaProjectUpdate,
    SchemaProjectUpdateCursorPage,
    SchemaProjectUpdateOffsetPage,
    SchemaProjectUpdateWriteRequest,
    SchemaRecurringWorkItem,
    SchemaRecurringWorkItemCursorPage,
    SchemaRecurringWorkItemOffsetPage,
    SchemaRecurringWorkItemWriteRequest,
    SchemaRelease,
    SchemaReleaseComment,
    SchemaReleaseCommentCursorPage,
    SchemaReleaseCommentOffsetPage,
    SchemaReleaseCommentWriteRequest,
    SchemaReleaseCursorPage,
    SchemaReleaseLink,
    SchemaReleaseLinkCursorPage,
    SchemaReleaseLinkOffsetPage,
    SchemaReleaseLinkWriteRequest,
    SchemaReleaseOffsetPage,
    SchemaReleaseWriteRequest,
    SchemaResourcePermissions,
    SchemaRole,
    SchemaRoleWriteRequest,
    SchemaTemplateCategory,
    SchemaTemplateCategoryCursorPage,
    SchemaTemplateCategoryOffsetPage,
    SchemaTypeGovernance,
    SchemaUserRelation,
    SchemaWorkItemAudiences,
    SchemaWorkItemOffsetPage,
    SchemaWorkItemReorderRequest,
    SchemaWorkItemReorderResponse,
    SchemaWorkItemTypeAudiences,
    SchemaWorkItemVote,
    SchemaWorkItemVoteOffsetPage,
    SchemaWorkItemVoteWriteRequest,
    SchemaWorkItemWorklogCursorPage,
    SchemaWorkItemWorklogOffsetPage,
    SchemaWorkflow,
    SchemaWorkflowActivity,
    SchemaWorkflowActivityCursorPage,
    SchemaWorkflowActivityOffsetPage,
    SchemaWorkflowHookExecutionOffsetPage,
    SchemaWorkflowHookSecret,
    SchemaWorkflowPin,
    SchemaWorkflowPinCreateRequest,
    SchemaWorkflowPinCursorPage,
    SchemaWorkflowPinOffsetPage,
    SchemaWorkflowTransitionHook,
    SchemaWorkflowTransitionHookAPIWriteRequest,
    SchemaWorkflowTransitionHookCursorPage,
    SchemaWorkflowTransitionHookOffsetPage,
    SchemaWorkflowUsageAPI,
    SchemaWorkspaceLabelBulkCreateRequest,
    SchemaWorkspaceLabelBulkUpdateRequest,
    SchemaWorkspaceMemberOffsetPage,
    SchemaWorkspaceWorkflow,
    SchemaWorkspaceWorkflowActivity,
    SchemaWorkspaceWorkflowActivityCursorPage,
    SchemaWorkspaceWorkflowActivityOffsetPage,
    SchemaWorkspaceWorkflowChainAttachRequest,
    SchemaWorkspaceWorkflowChainState,
    SchemaWorkspaceWorkflowChainStateCursorPage,
    SchemaWorkspaceWorkflowChainStateOffsetPage,
    SchemaWorkspaceWorkflowCursorPage,
    SchemaWorkspaceWorkflowOffsetPage,
    SchemaWorkspaceWorkflowTransition,
    SchemaWorkspaceWorkflowTransitionCursorPage,
    SchemaWorkspaceWorkflowTransitionOffsetPage,
    SchemaWorkspaceWorkflowTransitionWriteRequest,
    SchemaWorkspaceWorkflowWriteRequest,
)


class Operations(V2Resource[BaseModel, BaseModel, BaseModel]):
    """Documented v2 operations with no hand-written resource method."""

    def url_for(self, method: str, **path_params: str) -> str:
        return self._format_path(self.extra_paths[method], method, **path_params)

    operations = {
        "audiences_activities_list": "audiences_activities_list",
        "audiences_activities_retrieve": "audiences_activities_retrieve",
        "audiences_create": "audiences_create",
        "audiences_destroy": "audiences_destroy",
        "audiences_effective_users_list": "audiences_effective_users_list",
        "audiences_list": "audiences_list",
        "audiences_partial_update": "audiences_partial_update",
        "audiences_retrieve": "audiences_retrieve",
        "audiences_work_item_types_list": "audiences_work_item_types_list",
        "audiences_work_items_list": "audiences_work_items_list",
        "customer_property_options_create": "customer_property_options_create",
        "customer_property_options_destroy": "customer_property_options_destroy",
        "customer_property_options_list": "customer_property_options_list",
        "customer_property_options_partial_update": "customer_property_options_partial_update",
        "customer_property_options_retrieve": "customer_property_options_retrieve",
        "dependencies_retrieve": "dependencies_retrieve",
        "git_meta_actors_upsert": "git_meta_actors_upsert",
        "git_meta_sync": "git_meta_sync",
        "initiatives_labels_list": "initiatives_labels_list",
        "notifications_list": "notifications_list",
        "notifications_mark_all_read": "notifications_mark_all_read",
        "notifications_mark_read": "notifications_mark_read",
        "notifications_mark_unread": "notifications_mark_unread",
        "notifications_retrieve": "notifications_retrieve",
        "overview_layout_retrieve": "overview_layout_retrieve",
        "overview_layout_update": "overview_layout_update",
        "permission_grants_create": "permission_grants_create",
        "permission_grants_destroy": "permission_grants_destroy",
        "permission_grants_list": "permission_grants_list",
        "permission_grants_partial_update": "permission_grants_partial_update",
        "permission_schemes_create": "permission_schemes_create",
        "permission_schemes_partial_update": "permission_schemes_partial_update",
        "permissions_accessible": "permissions_accessible",
        "permissions_check": "permissions_check",
        "permissions_relation": "permissions_relation",
        "permissions_resource": "permissions_resource",
        "permissions_retrieve": "permissions_retrieve",
        "project_labels_create": "project_labels_create",
        "project_labels_destroy": "project_labels_destroy",
        "project_labels_list": "project_labels_list",
        "project_labels_partial_update": "project_labels_partial_update",
        "project_labels_retrieve": "project_labels_retrieve",
        "project_page_attachments_create": "project_page_attachments_create",
        "project_page_attachments_destroy": "project_page_attachments_destroy",
        "project_page_attachments_download": "project_page_attachments_download",
        "project_page_attachments_list": "project_page_attachments_list",
        "project_page_attachments_partial_update": "project_page_attachments_partial_update",
        "project_page_attachments_retrieve": "project_page_attachments_retrieve",
        "project_page_comments_create": "project_page_comments_create",
        "project_page_comments_destroy": "project_page_comments_destroy",
        "project_page_comments_list": "project_page_comments_list",
        "project_page_comments_partial_update": "project_page_comments_partial_update",
        "project_page_comments_retrieve": "project_page_comments_retrieve",
        "project_release_comments_create": "project_release_comments_create",
        "project_release_comments_destroy": "project_release_comments_destroy",
        "project_release_comments_list": "project_release_comments_list",
        "project_release_comments_partial_update": "project_release_comments_partial_update",
        "project_release_comments_retrieve": "project_release_comments_retrieve",
        "project_release_links_create": "project_release_links_create",
        "project_release_links_destroy": "project_release_links_destroy",
        "project_release_links_list": "project_release_links_list",
        "project_release_links_partial_update": "project_release_links_partial_update",
        "project_release_links_retrieve": "project_release_links_retrieve",
        "project_releases_create": "project_releases_create",
        "project_releases_destroy": "project_releases_destroy",
        "project_releases_list": "project_releases_list",
        "project_releases_partial_update": "project_releases_partial_update",
        "project_releases_retrieve": "project_releases_retrieve",
        "project_states_create": "project_states_create",
        "project_states_destroy": "project_states_destroy",
        "project_states_list": "project_states_list",
        "project_states_mark_default": "project_states_mark_default",
        "project_states_partial_update": "project_states_partial_update",
        "project_states_retrieve": "project_states_retrieve",
        "project_type_workflow_partial_update": "project_type_workflow_partial_update",
        "project_type_workflow_retrieve": "project_type_workflow_retrieve",
        "project_type_workflows_list": "project_type_workflows_list",
        "project_workflow_fallback_preview": "project_workflow_fallback_preview",
        "project_worklogs_list": "project_worklogs_list",
        "published_pages_retrieve": "published_pages_retrieve",
        "recurring_work_items_create": "recurring_work_items_create",
        "recurring_work_items_destroy": "recurring_work_items_destroy",
        "recurring_work_items_list": "recurring_work_items_list",
        "recurring_work_items_partial_update": "recurring_work_items_partial_update",
        "recurring_work_items_retrieve": "recurring_work_items_retrieve",
        "roles_create": "roles_create",
        "roles_partial_update": "roles_partial_update",
        "template_categories_list": "template_categories_list",
        "template_categories_retrieve": "template_categories_retrieve",
        "updates_create": "updates_create",
        "updates_destroy": "updates_destroy",
        "updates_list": "updates_list",
        "updates_retrieve": "updates_retrieve",
        "updates_update": "updates_update",
        "work_item_type_governance_partial_update": "work_item_type_governance_partial_update",
        "work_item_type_governance_preview": "work_item_type_governance_preview",
        "work_item_type_governance_retrieve": "work_item_type_governance_retrieve",
        "work_item_type_workflow_pins_create": "work_item_type_workflow_pins_create",
        "work_item_type_workflow_pins_destroy": "work_item_type_workflow_pins_destroy",
        "work_item_type_workflow_pins_list": "work_item_type_workflow_pins_list",
        "work_item_type_workflow_pins_retrieve": "work_item_type_workflow_pins_retrieve",
        "work_item_types_audiences_partial_update": "work_item_types_audiences_partial_update",
        "work_item_types_audiences_retrieve": "work_item_types_audiences_retrieve",
        "work_items_audiences_partial_update": "work_items_audiences_partial_update",
        "work_items_audiences_retrieve": "work_items_audiences_retrieve",
        "work_items_reorder": "work_items_reorder",
        "work_items_votes_cast": "work_items_votes_cast",
        "work_items_votes_list": "work_items_votes_list",
        "work_items_votes_retract": "work_items_votes_retract",
        "workflow_activities_list": "workflow_activities_list",
        "workflow_activities_retrieve": "workflow_activities_retrieve",
        "workflow_hooks_create": "workflow_hooks_create",
        "workflow_hooks_destroy": "workflow_hooks_destroy",
        "workflow_hooks_executions": "workflow_hooks_executions",
        "workflow_hooks_list": "workflow_hooks_list",
        "workflow_hooks_partial_update": "workflow_hooks_partial_update",
        "workflow_hooks_regenerate_webhook_secret": "workflow_hooks_regenerate_webhook_secret",
        "workflow_hooks_retrieve": "workflow_hooks_retrieve",
        "workflows_ensure_default": "workflows_ensure_default",
        "workspace_labels_bulk_create": "workspace_labels_bulk_create",
        "workspace_labels_bulk_delete": "workspace_labels_bulk_delete",
        "workspace_labels_bulk_update": "workspace_labels_bulk_update",
        "workspace_labels_create": "workspace_labels_create",
        "workspace_labels_destroy": "workspace_labels_destroy",
        "workspace_labels_list": "workspace_labels_list",
        "workspace_labels_partial_update": "workspace_labels_partial_update",
        "workspace_labels_retrieve": "workspace_labels_retrieve",
        "workspace_labels_upsert": "workspace_labels_upsert",
        "workspace_page_attachments_create": "workspace_page_attachments_create",
        "workspace_page_attachments_destroy": "workspace_page_attachments_destroy",
        "workspace_page_attachments_download": "workspace_page_attachments_download",
        "workspace_page_attachments_list": "workspace_page_attachments_list",
        "workspace_page_attachments_partial_update": "workspace_page_attachments_partial_update",
        "workspace_page_attachments_retrieve": "workspace_page_attachments_retrieve",
        "workspace_page_comments_create": "workspace_page_comments_create",
        "workspace_page_comments_destroy": "workspace_page_comments_destroy",
        "workspace_page_comments_list": "workspace_page_comments_list",
        "workspace_page_comments_partial_update": "workspace_page_comments_partial_update",
        "workspace_page_comments_retrieve": "workspace_page_comments_retrieve",
        "workspace_work_item_types_audiences_partial_update": "workspace_work_item_types_audiences_partial_update",
        "workspace_work_item_types_audiences_retrieve": "workspace_work_item_types_audiences_retrieve",
        "workspace_workflow_activities_list": "workspace_workflow_activities_list",
        "workspace_workflow_activities_retrieve": "workspace_workflow_activities_retrieve",
        "workspace_workflow_hooks_create": "workspace_workflow_hooks_create",
        "workspace_workflow_hooks_destroy": "workspace_workflow_hooks_destroy",
        "workspace_workflow_hooks_executions": "workspace_workflow_hooks_executions",
        "workspace_workflow_hooks_list": "workspace_workflow_hooks_list",
        "workspace_workflow_hooks_partial_update": "workspace_workflow_hooks_partial_update",
        "workspace_workflow_hooks_regenerate_webhook_secret": "workspace_workflow_hooks_regenerate_webhook_secret",
        "workspace_workflow_hooks_retrieve": "workspace_workflow_hooks_retrieve",
        "workspace_workflow_states_create": "workspace_workflow_states_create",
        "workspace_workflow_states_destroy": "workspace_workflow_states_destroy",
        "workspace_workflow_states_list": "workspace_workflow_states_list",
        "workspace_workflow_states_mark_default": "workspace_workflow_states_mark_default",
        "workspace_workflow_states_partial_update": "workspace_workflow_states_partial_update",
        "workspace_workflow_states_retrieve": "workspace_workflow_states_retrieve",
        "workspace_workflow_transitions_create": "workspace_workflow_transitions_create",
        "workspace_workflow_transitions_destroy": "workspace_workflow_transitions_destroy",
        "workspace_workflow_transitions_list": "workspace_workflow_transitions_list",
        "workspace_workflow_transitions_partial_update": "workspace_workflow_transitions_partial_update",
        "workspace_workflow_transitions_retrieve": "workspace_workflow_transitions_retrieve",
        "workspace_workflows_create": "workspace_workflows_create",
        "workspace_workflows_destroy": "workspace_workflows_destroy",
        "workspace_workflows_list": "workspace_workflows_list",
        "workspace_workflows_partial_update": "workspace_workflows_partial_update",
        "workspace_workflows_retrieve": "workspace_workflows_retrieve",
        "workspace_workflows_usage": "workspace_workflows_usage",
        "workspace_worklogs_list": "workspace_worklogs_list",
    }
    extra_paths = {
        "audiences_activities_list": "/workspaces/{slug}/audiences/{audience_id}/activities/",
        "audiences_activities_retrieve": "/workspaces/{slug}/audiences/{audience_id}/activities/{pk}/",
        "audiences_create": "/workspaces/{slug}/audiences/",
        "audiences_destroy": "/workspaces/{slug}/audiences/{pk}/",
        "audiences_effective_users_list": "/workspaces/{slug}/audiences/{pk}/effective-users/",
        "audiences_list": "/workspaces/{slug}/audiences/",
        "audiences_partial_update": "/workspaces/{slug}/audiences/{pk}/",
        "audiences_retrieve": "/workspaces/{slug}/audiences/{pk}/",
        "audiences_work_item_types_list": "/workspaces/{slug}/audiences/{pk}/work-item-types/",
        "audiences_work_items_list": "/workspaces/{slug}/audiences/{pk}/work-items/",
        "customer_property_options_create": "/workspaces/{slug}/customer-properties/{property_id}/options/",
        "customer_property_options_destroy": "/workspaces/{slug}/customer-properties/{property_id}/options/{pk}/",
        "customer_property_options_list": "/workspaces/{slug}/customer-properties/{property_id}/options/",
        "customer_property_options_partial_update": "/workspaces/{slug}/customer-properties/{property_id}/options/{pk}/",
        "customer_property_options_retrieve": "/workspaces/{slug}/customer-properties/{property_id}/options/{pk}/",
        "dependencies_retrieve": "/workspaces/{slug}/projects/{project_id}/dependencies/",
        "git_meta_actors_upsert": "/workspaces/{slug}/git-meta/actors/",
        "git_meta_sync": "/workspaces/{slug}/git-meta/",
        "initiatives_labels_list": "/workspaces/{slug}/initiatives/{pk}/labels/",
        "notifications_list": "/workspaces/{slug}/notifications/",
        "notifications_mark_all_read": "/workspaces/{slug}/notifications/read/",
        "notifications_mark_read": "/workspaces/{slug}/notifications/{pk}/read/",
        "notifications_mark_unread": "/workspaces/{slug}/notifications/{pk}/read/",
        "notifications_retrieve": "/workspaces/{slug}/notifications/{pk}/",
        "overview_layout_retrieve": "/workspaces/{slug}/projects/{project_id}/overview-layout/",
        "overview_layout_update": "/workspaces/{slug}/projects/{project_id}/overview-layout/",
        "permission_grants_create": "/workspaces/{slug}/permissions/grants/",
        "permission_grants_destroy": "/workspaces/{slug}/permissions/grants/{pk}/",
        "permission_grants_list": "/workspaces/{slug}/permissions/grants/",
        "permission_grants_partial_update": "/workspaces/{slug}/permissions/grants/{pk}/",
        "permission_schemes_create": "/workspaces/{slug}/permission-schemes/",
        "permission_schemes_partial_update": "/workspaces/{slug}/permission-schemes/{pk}/",
        "permissions_accessible": "/workspaces/{slug}/permissions/accessible/",
        "permissions_check": "/workspaces/{slug}/permissions/check/",
        "permissions_relation": "/workspaces/{slug}/permissions/relation/",
        "permissions_resource": "/workspaces/{slug}/permissions/resource/",
        "permissions_retrieve": "/workspaces/{slug}/permissions/grants/{pk}/",
        "project_labels_create": "/workspaces/{slug}/project-labels/",
        "project_labels_destroy": "/workspaces/{slug}/project-labels/{pk}/",
        "project_labels_list": "/workspaces/{slug}/project-labels/",
        "project_labels_partial_update": "/workspaces/{slug}/project-labels/{pk}/",
        "project_labels_retrieve": "/workspaces/{slug}/project-labels/{pk}/",
        "project_page_attachments_create": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/",
        "project_page_attachments_destroy": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/{pk}/",
        "project_page_attachments_download": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/{pk}/download/",
        "project_page_attachments_list": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/",
        "project_page_attachments_partial_update": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/{pk}/",
        "project_page_attachments_retrieve": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/{pk}/",
        "project_page_comments_create": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/",
        "project_page_comments_destroy": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/{pk}/",
        "project_page_comments_list": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/",
        "project_page_comments_partial_update": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/{pk}/",
        "project_page_comments_retrieve": "/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/{pk}/",
        "project_release_comments_create": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/",
        "project_release_comments_destroy": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/{pk}/",
        "project_release_comments_list": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/",
        "project_release_comments_partial_update": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/{pk}/",
        "project_release_comments_retrieve": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/{pk}/",
        "project_release_links_create": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/",
        "project_release_links_destroy": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/{pk}/",
        "project_release_links_list": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/",
        "project_release_links_partial_update": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/{pk}/",
        "project_release_links_retrieve": "/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/{pk}/",
        "project_releases_create": "/workspaces/{slug}/projects/{project_id}/releases/",
        "project_releases_destroy": "/workspaces/{slug}/projects/{project_id}/releases/{pk}/",
        "project_releases_list": "/workspaces/{slug}/projects/{project_id}/releases/",
        "project_releases_partial_update": "/workspaces/{slug}/projects/{project_id}/releases/{pk}/",
        "project_releases_retrieve": "/workspaces/{slug}/projects/{project_id}/releases/{pk}/",
        "project_states_create": "/workspaces/{slug}/project-states/",
        "project_states_destroy": "/workspaces/{slug}/project-states/{pk}/",
        "project_states_list": "/workspaces/{slug}/project-states/",
        "project_states_mark_default": "/workspaces/{slug}/project-states/{pk}/mark-default/",
        "project_states_partial_update": "/workspaces/{slug}/project-states/{pk}/",
        "project_states_retrieve": "/workspaces/{slug}/project-states/{pk}/",
        "project_type_workflow_partial_update": "/workspaces/{slug}/projects/{project_id}/work-item-types/{type_id}/workflow/",
        "project_type_workflow_retrieve": "/workspaces/{slug}/projects/{project_id}/work-item-types/{type_id}/workflow/",
        "project_type_workflows_list": "/workspaces/{slug}/projects/{project_id}/work-item-types/workflows/",
        "project_workflow_fallback_preview": "/workspaces/{slug}/projects/{project_id}/workflow-fallback-preview/",
        "project_worklogs_list": "/workspaces/{slug}/projects/{project_id}/worklogs/",
        "published_pages_retrieve": "/workspaces/{slug}/published-pages/{anchor}/",
        "recurring_work_items_create": "/workspaces/{slug}/projects/{project_id}/recurring-work-items/",
        "recurring_work_items_destroy": "/workspaces/{slug}/projects/{project_id}/recurring-work-items/{pk}/",
        "recurring_work_items_list": "/workspaces/{slug}/projects/{project_id}/recurring-work-items/",
        "recurring_work_items_partial_update": "/workspaces/{slug}/projects/{project_id}/recurring-work-items/{pk}/",
        "recurring_work_items_retrieve": "/workspaces/{slug}/projects/{project_id}/recurring-work-items/{pk}/",
        "roles_create": "/workspaces/{slug}/roles/",
        "roles_partial_update": "/workspaces/{slug}/roles/{pk}/",
        "template_categories_list": "/template-categories/",
        "template_categories_retrieve": "/template-categories/{pk}/",
        "updates_create": "/workspaces/{slug}/projects/{project_id}/updates/",
        "updates_destroy": "/workspaces/{slug}/projects/{project_id}/updates/{pk}/",
        "updates_list": "/workspaces/{slug}/projects/{project_id}/updates/",
        "updates_retrieve": "/workspaces/{slug}/projects/{project_id}/updates/{pk}/",
        "updates_update": "/workspaces/{slug}/projects/{project_id}/updates/{pk}/",
        "work_item_type_governance_partial_update": "/workspaces/{slug}/work-item-types/{type_id}/governance/",
        "work_item_type_governance_preview": "/workspaces/{slug}/work-item-types/{type_id}/governance/preview/",
        "work_item_type_governance_retrieve": "/workspaces/{slug}/work-item-types/{type_id}/governance/",
        "work_item_type_workflow_pins_create": "/workspaces/{slug}/work-item-types/{type_id}/governance/pins/",
        "work_item_type_workflow_pins_destroy": "/workspaces/{slug}/work-item-types/{type_id}/governance/pins/{pk}/",
        "work_item_type_workflow_pins_list": "/workspaces/{slug}/work-item-types/{type_id}/governance/pins/",
        "work_item_type_workflow_pins_retrieve": "/workspaces/{slug}/work-item-types/{type_id}/governance/pins/{pk}/",
        "work_item_types_audiences_partial_update": "/workspaces/{slug}/projects/{project_id}/work-item-types/{pk}/audiences/",
        "work_item_types_audiences_retrieve": "/workspaces/{slug}/projects/{project_id}/work-item-types/{pk}/audiences/",
        "work_items_audiences_partial_update": "/workspaces/{slug}/projects/{project_id}/work-items/{pk}/audiences/",
        "work_items_audiences_retrieve": "/workspaces/{slug}/projects/{project_id}/work-items/{pk}/audiences/",
        "work_items_reorder": "/workspaces/{slug}/projects/{project_id}/work-items/{pk}/reorder/",
        "work_items_votes_cast": "/workspaces/{slug}/projects/{project_id}/work-items/{pk}/votes/",
        "work_items_votes_list": "/workspaces/{slug}/projects/{project_id}/work-items/{pk}/votes/",
        "work_items_votes_retract": "/workspaces/{slug}/projects/{project_id}/work-items/{pk}/votes/",
        "workflow_activities_list": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/activities/",
        "workflow_activities_retrieve": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/activities/{pk}/",
        "workflow_hooks_create": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/",
        "workflow_hooks_destroy": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/",
        "workflow_hooks_executions": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/executions/",
        "workflow_hooks_list": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/",
        "workflow_hooks_partial_update": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/",
        "workflow_hooks_regenerate_webhook_secret": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/regenerate-webhook-secret/",
        "workflow_hooks_retrieve": "/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/",
        "workflows_ensure_default": "/workspaces/{slug}/projects/{project_id}/workflows/ensure-default/",
        "workspace_labels_bulk_create": "/workspaces/{slug}/labels/bulk-create/",
        "workspace_labels_bulk_delete": "/workspaces/{slug}/labels/bulk-delete/",
        "workspace_labels_bulk_update": "/workspaces/{slug}/labels/bulk-update/",
        "workspace_labels_create": "/workspaces/{slug}/labels/",
        "workspace_labels_destroy": "/workspaces/{slug}/labels/{pk}/",
        "workspace_labels_list": "/workspaces/{slug}/labels/",
        "workspace_labels_partial_update": "/workspaces/{slug}/labels/{pk}/",
        "workspace_labels_retrieve": "/workspaces/{slug}/labels/{pk}/",
        "workspace_labels_upsert": "/workspaces/{slug}/labels/upsert/",
        "workspace_page_attachments_create": "/workspaces/{slug}/pages/{page_id}/attachments/",
        "workspace_page_attachments_destroy": "/workspaces/{slug}/pages/{page_id}/attachments/{pk}/",
        "workspace_page_attachments_download": "/workspaces/{slug}/pages/{page_id}/attachments/{pk}/download/",
        "workspace_page_attachments_list": "/workspaces/{slug}/pages/{page_id}/attachments/",
        "workspace_page_attachments_partial_update": "/workspaces/{slug}/pages/{page_id}/attachments/{pk}/",
        "workspace_page_attachments_retrieve": "/workspaces/{slug}/pages/{page_id}/attachments/{pk}/",
        "workspace_page_comments_create": "/workspaces/{slug}/pages/{page_id}/comments/",
        "workspace_page_comments_destroy": "/workspaces/{slug}/pages/{page_id}/comments/{pk}/",
        "workspace_page_comments_list": "/workspaces/{slug}/pages/{page_id}/comments/",
        "workspace_page_comments_partial_update": "/workspaces/{slug}/pages/{page_id}/comments/{pk}/",
        "workspace_page_comments_retrieve": "/workspaces/{slug}/pages/{page_id}/comments/{pk}/",
        "workspace_work_item_types_audiences_partial_update": "/workspaces/{slug}/work-item-types/{pk}/audiences/",
        "workspace_work_item_types_audiences_retrieve": "/workspaces/{slug}/work-item-types/{pk}/audiences/",
        "workspace_workflow_activities_list": "/workspaces/{slug}/workflows/{workflow_id}/activities/",
        "workspace_workflow_activities_retrieve": "/workspaces/{slug}/workflows/{workflow_id}/activities/{pk}/",
        "workspace_workflow_hooks_create": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/",
        "workspace_workflow_hooks_destroy": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/",
        "workspace_workflow_hooks_executions": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/executions/",
        "workspace_workflow_hooks_list": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/",
        "workspace_workflow_hooks_partial_update": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/",
        "workspace_workflow_hooks_regenerate_webhook_secret": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/regenerate-webhook-secret/",
        "workspace_workflow_hooks_retrieve": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/",
        "workspace_workflow_states_create": "/workspaces/{slug}/workflows/{workflow_id}/states/",
        "workspace_workflow_states_destroy": "/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/",
        "workspace_workflow_states_list": "/workspaces/{slug}/workflows/{workflow_id}/states/",
        "workspace_workflow_states_mark_default": "/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/mark-default/",
        "workspace_workflow_states_partial_update": "/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/",
        "workspace_workflow_states_retrieve": "/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/",
        "workspace_workflow_transitions_create": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/",
        "workspace_workflow_transitions_destroy": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{pk}/",
        "workspace_workflow_transitions_list": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/",
        "workspace_workflow_transitions_partial_update": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{pk}/",
        "workspace_workflow_transitions_retrieve": "/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{pk}/",
        "workspace_workflows_create": "/workspaces/{slug}/workflows/",
        "workspace_workflows_destroy": "/workspaces/{slug}/workflows/{pk}/",
        "workspace_workflows_list": "/workspaces/{slug}/workflows/",
        "workspace_workflows_partial_update": "/workspaces/{slug}/workflows/{pk}/",
        "workspace_workflows_retrieve": "/workspaces/{slug}/workflows/{pk}/",
        "workspace_workflows_usage": "/workspaces/{slug}/workflows/{pk}/usage/",
        "workspace_worklogs_list": "/workspaces/{slug}/worklogs/",
    }

    def audiences_activities_list(
        self,
        slug: str,
        audience_id: str,
        *,
        actor_id: str | None = None,
        count: bool | None = None,
        created_at__gt: str | None = None,
        expand: Sequence[Literal["actor"]] | None = None,
        field: str | None = None,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "audience_id",
                    "created_at",
                    "epoch",
                    "field",
                    "id",
                    "new_identifier",
                    "new_value",
                    "old_identifier",
                    "old_value",
                    "verb",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        verb: (
            Literal[
                "attached",
                "created",
                "deleted",
                "detached",
                "member_added",
                "member_removed",
                "role_added",
                "role_removed",
                "updated",
            ]
            | None
        ) = None,
        verb__in: (
            Sequence[
                Literal[
                    "attached",
                    "created",
                    "deleted",
                    "detached",
                    "member_added",
                    "member_removed",
                    "role_added",
                    "role_removed",
                    "updated",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaAudienceActivityOffsetPage | SchemaAudienceActivityCursorPage:
        """Send GET /api/v2/workspaces/{slug}/audiences/{audience_id}/activities/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("audiences_activities_list", slug=slug, audience_id=audience_id),
            params=self._query(
                {
                    "actor_id": actor_id,
                    "count": str(count).lower() if count is not None else None,
                    "created_at__gt": created_at__gt,
                    "expand": expand,
                    "field": field,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "verb": verb,
                    "verb__in": verb__in,
                },
                action="audiences_activities_list",
            ),
        )

    def audiences_activities_retrieve(
        self,
        slug: str,
        audience_id: str,
        pk: str,
        *,
        expand: Sequence[Literal["actor"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "audience_id",
                    "created_at",
                    "epoch",
                    "field",
                    "id",
                    "new_identifier",
                    "new_value",
                    "old_identifier",
                    "old_value",
                    "verb",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaAudienceActivity:
        """Send GET /api/v2/workspaces/{slug}/audiences/{audience_id}/activities/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "audiences_activities_retrieve", slug=slug, audience_id=audience_id, pk=pk
            ),
            params=self._query(
                {"expand": expand, "fields": fields}, action="audiences_activities_retrieve"
            ),
        )

    def audiences_create(
        self,
        slug: str,
        *,
        data: SchemaAudienceWriteRequest,
        expand: Sequence[Literal["members"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "logo_props",
                    "member_ids",
                    "name",
                    "project_role_ids",
                    "updated_at",
                    "updated_by_id",
                    "usage_count",
                    "workspace_role_ids",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaAudience:
        """Send POST /api/v2/workspaces/{slug}/audiences/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("audiences_create", slug=slug),
            params=self._query({"expand": expand, "fields": fields}, action="audiences_create"),
            json=data,
        )

    def audiences_destroy(
        self,
        slug: str,
        pk: str,
        *,
        expand: Sequence[Literal["members"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "logo_props",
                    "member_ids",
                    "name",
                    "project_role_ids",
                    "updated_at",
                    "updated_by_id",
                    "usage_count",
                    "workspace_role_ids",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/audiences/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("audiences_destroy", slug=slug, pk=pk),
            params=self._query({"expand": expand, "fields": fields}, action="audiences_destroy"),
        )

    def audiences_effective_users_list(
        self,
        slug: str,
        pk: str,
        *,
        count: bool | None = None,
        expand: Sequence[Literal["member"]] | None = None,
        fields: (
            Sequence[Literal["all", "id", "is_active", "member_id", "role", "role_id"]] | None
        ) = None,
        offset: int | None = None,
        per_page: int | None = None,
        project_id: str | None = None,
    ) -> SchemaWorkspaceMemberOffsetPage:
        """Send GET /api/v2/workspaces/{slug}/audiences/{pk}/effective-users/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("audiences_effective_users_list", slug=slug, pk=pk),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "expand": expand,
                    "fields": fields,
                    "offset": offset,
                    "per_page": per_page,
                    "project_id": project_id,
                },
                action="audiences_effective_users_list",
            ),
        )

    def audiences_list(
        self,
        slug: str,
        *,
        count: bool | None = None,
        expand: Sequence[Literal["members"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "logo_props",
                    "member_ids",
                    "name",
                    "project_role_ids",
                    "updated_at",
                    "updated_by_id",
                    "usage_count",
                    "workspace_role_ids",
                ]
            ]
            | None
        ) = None,
        id__in: Sequence[str] | None = None,
        is_active: bool | None = None,
        name: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at",
                "-id",
                "-name",
                "-updated_at",
                "created_at",
                "id",
                "name",
                "updated_at",
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaAudienceOffsetPage | SchemaAudienceCursorPage:
        """Send GET /api/v2/workspaces/{slug}/audiences/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("audiences_list", slug=slug),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "expand": expand,
                    "fields": fields,
                    "id__in": id__in,
                    "is_active": str(is_active).lower() if is_active is not None else None,
                    "name": name,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                },
                action="audiences_list",
            ),
        )

    def audiences_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedAudienceWriteRequest | None = None,
        expand: Sequence[Literal["members"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "logo_props",
                    "member_ids",
                    "name",
                    "project_role_ids",
                    "updated_at",
                    "updated_by_id",
                    "usage_count",
                    "workspace_role_ids",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaAudience:
        """Send PATCH /api/v2/workspaces/{slug}/audiences/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("audiences_partial_update", slug=slug, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="audiences_partial_update"
            ),
            json=data,
        )

    def audiences_retrieve(
        self,
        slug: str,
        pk: str,
        *,
        expand: Sequence[Literal["members"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "logo_props",
                    "member_ids",
                    "name",
                    "project_role_ids",
                    "updated_at",
                    "updated_by_id",
                    "usage_count",
                    "workspace_role_ids",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaAudience:
        """Send GET /api/v2/workspaces/{slug}/audiences/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("audiences_retrieve", slug=slug, pk=pk),
            params=self._query({"expand": expand, "fields": fields}, action="audiences_retrieve"),
        )

    def audiences_work_item_types_list(
        self,
        slug: str,
        pk: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "description",
                    "external_id",
                    "external_source",
                    "governance_mode",
                    "id",
                    "is_active",
                    "is_active_in_project",
                    "is_default",
                    "is_default_in_project",
                    "is_epic",
                    "level",
                    "logo_props",
                    "name",
                    "project_ids",
                    "rollout",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        per_page: int | None = None,
    ) -> SchemaAudienceWorkItemTypeOffsetPage:
        """Send GET /api/v2/workspaces/{slug}/audiences/{pk}/work-item-types/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("audiences_work_item_types_list", slug=slug, pk=pk),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "per_page": per_page,
                },
                action="audiences_work_item_types_list",
            ),
        )

    def audiences_work_items_list(
        self,
        slug: str,
        pk: str,
        *,
        count: bool | None = None,
        expand: (
            Sequence[
                Literal[
                    "assignees",
                    "cycle",
                    "estimate_point",
                    "labels",
                    "milestone",
                    "modules",
                    "parent",
                    "project",
                    "state",
                    "type",
                ]
            ]
            | None
        ) = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "archived_at",
                    "assignee_ids",
                    "completed_at",
                    "created_at",
                    "created_by_id",
                    "cycle_id",
                    "description_html",
                    "estimate_point_id",
                    "external_id",
                    "external_source",
                    "id",
                    "identifier",
                    "is_draft",
                    "label_ids",
                    "milestone_id",
                    "milestone_membership_id",
                    "module_ids",
                    "name",
                    "parent_id",
                    "point",
                    "priority",
                    "project_id",
                    "sequence_id",
                    "sort_order",
                    "start_date",
                    "state_id",
                    "target_date",
                    "type_id",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        per_page: int | None = None,
    ) -> SchemaWorkItemOffsetPage:
        """Send GET /api/v2/workspaces/{slug}/audiences/{pk}/work-items/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("audiences_work_items_list", slug=slug, pk=pk),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "expand": expand,
                    "fields": fields,
                    "offset": offset,
                    "per_page": per_page,
                },
                action="audiences_work_items_list",
            ),
        )

    def customer_property_options_create(
        self,
        slug: str,
        property_id: str,
        *,
        data: SchemaCustomerPropertyOptionWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "is_active",
                    "is_default",
                    "logo_props",
                    "name",
                    "parent_id",
                    "property_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaCustomerPropertyOption:
        """Send POST /api/v2/workspaces/{slug}/customer-properties/{property_id}/options/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("customer_property_options_create", slug=slug, property_id=property_id),
            params=self._query({"fields": fields}, action="customer_property_options_create"),
            json=data,
        )

    def customer_property_options_destroy(
        self,
        slug: str,
        property_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "is_active",
                    "is_default",
                    "logo_props",
                    "name",
                    "parent_id",
                    "property_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/customer-properties/{property_id}/options/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "customer_property_options_destroy", slug=slug, property_id=property_id, pk=pk
            ),
            params=self._query({"fields": fields}, action="customer_property_options_destroy"),
        )

    def customer_property_options_list(
        self,
        slug: str,
        property_id: str,
        *,
        count: bool | None = None,
        external_id: str | None = None,
        external_source: str | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "is_active",
                    "is_default",
                    "logo_props",
                    "name",
                    "parent_id",
                    "property_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
        is_active: bool | None = None,
        is_default: bool | None = None,
        name: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-id", "-sort_order", "created_at", "id", "sort_order"] | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaCustomerPropertyOptionOffsetPage | SchemaCustomerPropertyOptionCursorPage:
        """Send GET /api/v2/workspaces/{slug}/customer-properties/{property_id}/options/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("customer_property_options_list", slug=slug, property_id=property_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "external_id": external_id,
                    "external_source": external_source,
                    "fields": fields,
                    "is_active": str(is_active).lower() if is_active is not None else None,
                    "is_default": str(is_default).lower() if is_default is not None else None,
                    "name": name,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                },
                action="customer_property_options_list",
            ),
        )

    def customer_property_options_partial_update(
        self,
        slug: str,
        property_id: str,
        pk: str,
        *,
        data: SchemaPatchedCustomerPropertyOptionWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "is_active",
                    "is_default",
                    "logo_props",
                    "name",
                    "parent_id",
                    "property_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaCustomerPropertyOption:
        """Send PATCH /api/v2/workspaces/{slug}/customer-properties/{property_id}/options/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "customer_property_options_partial_update",
                slug=slug,
                property_id=property_id,
                pk=pk,
            ),
            params=self._query(
                {"fields": fields}, action="customer_property_options_partial_update"
            ),
            json=data,
        )

    def customer_property_options_retrieve(
        self,
        slug: str,
        property_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "is_active",
                    "is_default",
                    "logo_props",
                    "name",
                    "parent_id",
                    "property_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaCustomerPropertyOption:
        """Send GET /api/v2/workspaces/{slug}/customer-properties/{property_id}/options/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "customer_property_options_retrieve", slug=slug, property_id=property_id, pk=pk
            ),
            params=self._query({"fields": fields}, action="customer_property_options_retrieve"),
        )

    def dependencies_retrieve(self, slug: str, project_id: str) -> SchemaProjectDependencies:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/dependencies/ and return the API response."""
        return self.transport.request(
            "GET", self.url_for("dependencies_retrieve", slug=slug, project_id=project_id)
        )

    def git_meta_actors_upsert(
        self, slug: str, *, data: SchemaGitMetaActorWriteRequest
    ) -> SchemaGitMetaActor:
        """Send POST /api/v2/workspaces/{slug}/git-meta/actors/ and return the API response."""
        return self.transport.request(
            "POST", self.url_for("git_meta_actors_upsert", slug=slug), json=data
        )

    def git_meta_sync(self, slug: str, *, data: SchemaGitMetaGraphWriteRequest) -> None:
        """Send POST /api/v2/workspaces/{slug}/git-meta/ and return the API response."""
        self.transport.request("POST", self.url_for("git_meta_sync", slug=slug), json=data)

    def initiatives_labels_list(
        self,
        slug: str,
        pk: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "name",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        per_page: int | None = None,
    ) -> SchemaInitiativeLabelOffsetPage:
        """Send GET /api/v2/workspaces/{slug}/initiatives/{pk}/labels/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("initiatives_labels_list", slug=slug, pk=pk),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "per_page": per_page,
                },
                action="initiatives_labels_list",
            ),
        )

    def notifications_list(
        self,
        slug: str,
        *,
        archived: bool | None = None,
        count: bool | None = None,
        created_at__gte: str | None = None,
        created_at__lte: str | None = None,
        entity_id: str | None = None,
        entity_name: str | None = None,
        entity_name__in: Sequence[str] | None = None,
        expand: Sequence[Literal["triggered_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "archived_at",
                    "created_at",
                    "data",
                    "entity_id",
                    "entity_name",
                    "id",
                    "is_mention",
                    "message",
                    "message_html",
                    "project_id",
                    "read_at",
                    "sender",
                    "snoozed_till",
                    "title",
                    "triggered_by_id",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
        is_mention: bool | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at",
                "-id",
                "-read_at",
                "-updated_at",
                "created_at",
                "id",
                "read_at",
                "updated_at",
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        project_id: str | None = None,
        project_identifier: str | None = None,
        read: bool | None = None,
        search: str | None = None,
        snoozed: bool | None = None,
        trigger_type: Literal["assigned", "created", "mention", "subscribed"] | None = None,
        triggered_by_id: str | None = None,
    ) -> SchemaNotificationOffsetPage | SchemaNotificationCursorPage:
        """Send GET /api/v2/workspaces/{slug}/notifications/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("notifications_list", slug=slug),
            params=self._query(
                {
                    "archived": str(archived).lower() if archived is not None else None,
                    "count": str(count).lower() if count is not None else None,
                    "created_at__gte": created_at__gte,
                    "created_at__lte": created_at__lte,
                    "entity_id": entity_id,
                    "entity_name": entity_name,
                    "entity_name__in": entity_name__in,
                    "expand": expand,
                    "fields": fields,
                    "is_mention": str(is_mention).lower() if is_mention is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "project_id": project_id,
                    "project_identifier": project_identifier,
                    "read": str(read).lower() if read is not None else None,
                    "search": search,
                    "snoozed": str(snoozed).lower() if snoozed is not None else None,
                    "trigger_type": trigger_type,
                    "triggered_by_id": triggered_by_id,
                },
                action="notifications_list",
            ),
        )

    def notifications_mark_all_read(
        self,
        slug: str,
        *,
        archived: bool | None = None,
        created_at__gte: str | None = None,
        created_at__lte: str | None = None,
        entity_id: str | None = None,
        entity_name: str | None = None,
        entity_name__in: Sequence[str] | None = None,
        is_mention: bool | None = None,
        order_by: str | None = None,
        project_id: str | None = None,
        project_identifier: str | None = None,
        read: bool | None = None,
        search: str | None = None,
        snoozed: bool | None = None,
        trigger_type: Literal["assigned", "created", "mention", "subscribed"] | None = None,
        triggered_by_id: str | None = None,
    ) -> SchemaNotificationMarkAllReadResponse:
        """Send POST /api/v2/workspaces/{slug}/notifications/read/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("notifications_mark_all_read", slug=slug),
            params=self._query(
                {
                    "archived": str(archived).lower() if archived is not None else None,
                    "created_at__gte": created_at__gte,
                    "created_at__lte": created_at__lte,
                    "entity_id": entity_id,
                    "entity_name": entity_name,
                    "entity_name__in": entity_name__in,
                    "is_mention": str(is_mention).lower() if is_mention is not None else None,
                    "order_by": order_by,
                    "project_id": project_id,
                    "project_identifier": project_identifier,
                    "read": str(read).lower() if read is not None else None,
                    "search": search,
                    "snoozed": str(snoozed).lower() if snoozed is not None else None,
                    "trigger_type": trigger_type,
                    "triggered_by_id": triggered_by_id,
                },
                action="notifications_mark_all_read",
            ),
        )

    def notifications_mark_read(
        self,
        slug: str,
        pk: str,
        *,
        expand: Sequence[Literal["triggered_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "archived_at",
                    "created_at",
                    "data",
                    "entity_id",
                    "entity_name",
                    "id",
                    "is_mention",
                    "message",
                    "message_html",
                    "project_id",
                    "read_at",
                    "sender",
                    "snoozed_till",
                    "title",
                    "triggered_by_id",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaNotification:
        """Send POST /api/v2/workspaces/{slug}/notifications/{pk}/read/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("notifications_mark_read", slug=slug, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="notifications_mark_read"
            ),
        )

    def notifications_mark_unread(
        self,
        slug: str,
        pk: str,
        *,
        expand: Sequence[Literal["triggered_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "archived_at",
                    "created_at",
                    "data",
                    "entity_id",
                    "entity_name",
                    "id",
                    "is_mention",
                    "message",
                    "message_html",
                    "project_id",
                    "read_at",
                    "sender",
                    "snoozed_till",
                    "title",
                    "triggered_by_id",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaNotification:
        """Send DELETE /api/v2/workspaces/{slug}/notifications/{pk}/read/ and return the API response."""
        return self.transport.request(
            "DELETE",
            self.url_for("notifications_mark_unread", slug=slug, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="notifications_mark_unread"
            ),
        )

    def notifications_retrieve(
        self,
        slug: str,
        pk: str,
        *,
        expand: Sequence[Literal["triggered_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "archived_at",
                    "created_at",
                    "data",
                    "entity_id",
                    "entity_name",
                    "id",
                    "is_mention",
                    "message",
                    "message_html",
                    "project_id",
                    "read_at",
                    "sender",
                    "snoozed_till",
                    "title",
                    "triggered_by_id",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaNotification:
        """Send GET /api/v2/workspaces/{slug}/notifications/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("notifications_retrieve", slug=slug, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="notifications_retrieve"
            ),
        )

    def overview_layout_retrieve(self, slug: str, project_id: str) -> SchemaOverviewLayout:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/overview-layout/ and return the API response."""
        return self.transport.request(
            "GET", self.url_for("overview_layout_retrieve", slug=slug, project_id=project_id)
        )

    def overview_layout_update(
        self, slug: str, project_id: str, *, data: SchemaOverviewLayoutWriteRequest
    ) -> SchemaOverviewLayout:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/overview-layout/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("overview_layout_update", slug=slug, project_id=project_id),
            json=data,
        )

    def permission_grants_create(
        self,
        slug: str,
        *,
        data: SchemaPermissionGrantWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "expires_at",
                    "id",
                    "permissions_deny",
                    "permissions_grant",
                    "relation",
                    "resource_id",
                    "resource_type",
                    "subject_id",
                    "subject_type",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPermissionGrant:
        """Send POST /api/v2/workspaces/{slug}/permissions/grants/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("permission_grants_create", slug=slug),
            params=self._query({"fields": fields}, action="permission_grants_create"),
            json=data,
        )

    def permission_grants_destroy(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "expires_at",
                    "id",
                    "permissions_deny",
                    "permissions_grant",
                    "relation",
                    "resource_id",
                    "resource_type",
                    "subject_id",
                    "subject_type",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/permissions/grants/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("permission_grants_destroy", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="permission_grants_destroy"),
        )

    def permission_grants_list(
        self,
        slug: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "expires_at",
                    "id",
                    "permissions_deny",
                    "permissions_grant",
                    "relation",
                    "resource_id",
                    "resource_type",
                    "subject_id",
                    "subject_type",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        resource_id: str,
        resource_type: str,
    ) -> SchemaPermissionGrantOffsetPage | SchemaPermissionGrantCursorPage:
        """Send GET /api/v2/workspaces/{slug}/permissions/grants/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("permission_grants_list", slug=slug),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "resource_id": resource_id,
                    "resource_type": resource_type,
                },
                action="permission_grants_list",
            ),
        )

    def permission_grants_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedPermissionGrantPatchRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "expires_at",
                    "id",
                    "permissions_deny",
                    "permissions_grant",
                    "relation",
                    "resource_id",
                    "resource_type",
                    "subject_id",
                    "subject_type",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPermissionGrant:
        """Send PATCH /api/v2/workspaces/{slug}/permissions/grants/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("permission_grants_partial_update", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="permission_grants_partial_update"),
            json=data,
        )

    def permission_schemes_create(
        self,
        slug: str,
        *,
        data: SchemaPermissionSchemeWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "description",
                    "id",
                    "is_system",
                    "name",
                    "namespace",
                    "permissions",
                    "slug",
                    "sort_order",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPermissionScheme:
        """Send POST /api/v2/workspaces/{slug}/permission-schemes/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("permission_schemes_create", slug=slug),
            params=self._query({"fields": fields}, action="permission_schemes_create"),
            json=data,
        )

    def permission_schemes_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedPermissionSchemeWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "description",
                    "id",
                    "is_system",
                    "name",
                    "namespace",
                    "permissions",
                    "slug",
                    "sort_order",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPermissionScheme:
        """Send PATCH /api/v2/workspaces/{slug}/permission-schemes/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("permission_schemes_partial_update", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="permission_schemes_partial_update"),
            json=data,
        )

    def permissions_accessible(
        self, slug: str, *, action: str | None = None, resource_type: str
    ) -> SchemaAccessibleResources:
        """Send GET /api/v2/workspaces/{slug}/permissions/accessible/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("permissions_accessible", slug=slug),
            params=self._query(
                {"action": action, "resource_type": resource_type}, action="permissions_accessible"
            ),
        )

    def permissions_check(
        self, slug: str, *, action: str, resource_id: str, resource_type: str
    ) -> SchemaPermissionCheck:
        """Send GET /api/v2/workspaces/{slug}/permissions/check/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("permissions_check", slug=slug),
            params=self._query(
                {"action": action, "resource_id": resource_id, "resource_type": resource_type},
                action="permissions_check",
            ),
        )

    def permissions_relation(
        self, slug: str, *, resource_id: str, resource_type: str
    ) -> SchemaUserRelation:
        """Send GET /api/v2/workspaces/{slug}/permissions/relation/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("permissions_relation", slug=slug),
            params=self._query(
                {"resource_id": resource_id, "resource_type": resource_type},
                action="permissions_relation",
            ),
        )

    def permissions_resource(
        self, slug: str, *, resource_id: str, resource_type: str
    ) -> SchemaResourcePermissions:
        """Send GET /api/v2/workspaces/{slug}/permissions/resource/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("permissions_resource", slug=slug),
            params=self._query(
                {"resource_id": resource_id, "resource_type": resource_type},
                action="permissions_resource",
            ),
        )

    def permissions_retrieve(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "expires_at",
                    "id",
                    "permissions_deny",
                    "permissions_grant",
                    "relation",
                    "resource_id",
                    "resource_type",
                    "subject_id",
                    "subject_type",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPermissionGrant:
        """Send GET /api/v2/workspaces/{slug}/permissions/grants/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("permissions_retrieve", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="permissions_retrieve"),
        )

    def project_labels_create(
        self,
        slug: str,
        *,
        data: SchemaProjectLabelWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "name",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectLabel:
        """Send POST /api/v2/workspaces/{slug}/project-labels/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("project_labels_create", slug=slug),
            params=self._query({"fields": fields}, action="project_labels_create"),
            json=data,
        )

    def project_labels_destroy(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "name",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/project-labels/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("project_labels_destroy", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="project_labels_destroy"),
        )

    def project_labels_list(
        self,
        slug: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "name",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        name: str | None = None,
        name__in: Sequence[str] | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at",
                "-id",
                "-name",
                "-sort_order",
                "created_at",
                "id",
                "name",
                "sort_order",
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaProjectLabelOffsetPage | SchemaProjectLabelCursorPage:
        """Send GET /api/v2/workspaces/{slug}/project-labels/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("project_labels_list", slug=slug),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "name": name,
                    "name__in": name__in,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                },
                action="project_labels_list",
            ),
        )

    def project_labels_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedProjectLabelWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "name",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectLabel:
        """Send PATCH /api/v2/workspaces/{slug}/project-labels/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("project_labels_partial_update", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="project_labels_partial_update"),
            json=data,
        )

    def project_labels_retrieve(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "name",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectLabel:
        """Send GET /api/v2/workspaces/{slug}/project-labels/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("project_labels_retrieve", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="project_labels_retrieve"),
        )

    def project_page_attachments_create(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        *,
        data: SchemaPageAttachmentUploadRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageAttachment:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "project_page_attachments_create", slug=slug, project_id=project_id, page_id=page_id
            ),
            params=self._query({"fields": fields}, action="project_page_attachments_create"),
            json=data,
        )

    def project_page_attachments_destroy(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "project_page_attachments_destroy",
                slug=slug,
                project_id=project_id,
                page_id=page_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="project_page_attachments_destroy"),
        )

    def project_page_attachments_download(
        self, slug: str, project_id: str, page_id: str, pk: str
    ) -> str:
        """Return the signed redirect URL without following it."""
        return self.transport.get_redirect_location(
            self.url_for(
                "project_page_attachments_download",
                slug=slug,
                project_id=project_id,
                page_id=page_id,
                pk=pk,
            )
        )

    def project_page_attachments_list(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        is_uploaded: bool | None = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
    ) -> SchemaPageAttachmentOffsetPage | SchemaPageAttachmentCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_page_attachments_list", slug=slug, project_id=project_id, page_id=page_id
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "is_uploaded": str(is_uploaded).lower() if is_uploaded is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                },
                action="project_page_attachments_list",
            ),
        )

    def project_page_attachments_partial_update(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        pk: str,
        *,
        data: SchemaPatchedPageAttachmentConfirmRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageAttachment:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "project_page_attachments_partial_update",
                slug=slug,
                project_id=project_id,
                page_id=page_id,
                pk=pk,
            ),
            params=self._query(
                {"fields": fields}, action="project_page_attachments_partial_update"
            ),
            json=data,
        )

    def project_page_attachments_retrieve(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageAttachment:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/attachments/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_page_attachments_retrieve",
                slug=slug,
                project_id=project_id,
                page_id=page_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="project_page_attachments_retrieve"),
        )

    def project_page_comments_create(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        *,
        data: SchemaPageCommentWriteRequest,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageComment:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "project_page_comments_create", slug=slug, project_id=project_id, page_id=page_id
            ),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_page_comments_create"
            ),
            json=data,
        )

    def project_page_comments_destroy(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        pk: str,
        *,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "project_page_comments_destroy",
                slug=slug,
                project_id=project_id,
                page_id=page_id,
                pk=pk,
            ),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_page_comments_destroy"
            ),
        )

    def project_page_comments_list(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        *,
        count: bool | None = None,
        created_by_id: str | None = None,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
        is_resolved: bool | None = None,
        is_root: bool | None = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        parent_id: str | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaPageCommentOffsetPage | SchemaPageCommentCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_page_comments_list", slug=slug, project_id=project_id, page_id=page_id
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "created_by_id": created_by_id,
                    "expand": expand,
                    "fields": fields,
                    "is_resolved": str(is_resolved).lower() if is_resolved is not None else None,
                    "is_root": str(is_root).lower() if is_root is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "parent_id": parent_id,
                    "per_page": per_page,
                    "search": search,
                },
                action="project_page_comments_list",
            ),
        )

    def project_page_comments_partial_update(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        pk: str,
        *,
        data: SchemaPatchedPageCommentWriteRequest | None = None,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageComment:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "project_page_comments_partial_update",
                slug=slug,
                project_id=project_id,
                page_id=page_id,
                pk=pk,
            ),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_page_comments_partial_update"
            ),
            json=data,
        )

    def project_page_comments_retrieve(
        self,
        slug: str,
        project_id: str,
        page_id: str,
        pk: str,
        *,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageComment:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/pages/{page_id}/comments/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_page_comments_retrieve",
                slug=slug,
                project_id=project_id,
                page_id=page_id,
                pk=pk,
            ),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_page_comments_retrieve"
            ),
        )

    def project_release_comments_create(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        *,
        data: SchemaReleaseCommentWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_id",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "parent_id",
                    "release_id",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaReleaseComment:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "project_release_comments_create",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
            ),
            params=self._query({"fields": fields}, action="project_release_comments_create"),
            json=data,
        )

    def project_release_comments_destroy(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_id",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "parent_id",
                    "release_id",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "project_release_comments_destroy",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="project_release_comments_destroy"),
        )

    def project_release_comments_list(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_id",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "parent_id",
                    "release_id",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        is_resolved: bool | None = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        parent_id: str | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaReleaseCommentOffsetPage | SchemaReleaseCommentCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_release_comments_list",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "is_resolved": str(is_resolved).lower() if is_resolved is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "parent_id": parent_id,
                    "per_page": per_page,
                    "search": search,
                },
                action="project_release_comments_list",
            ),
        )

    def project_release_comments_partial_update(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        pk: str,
        *,
        data: SchemaPatchedReleaseCommentWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_id",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "parent_id",
                    "release_id",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaReleaseComment:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "project_release_comments_partial_update",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
                pk=pk,
            ),
            params=self._query(
                {"fields": fields}, action="project_release_comments_partial_update"
            ),
            json=data,
        )

    def project_release_comments_retrieve(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_id",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "parent_id",
                    "release_id",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaReleaseComment:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/comments/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_release_comments_retrieve",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="project_release_comments_retrieve"),
        )

    def project_release_links_create(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        *,
        data: SchemaReleaseLinkWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "id",
                    "metadata",
                    "release_id",
                    "title",
                    "updated_at",
                    "updated_by_id",
                    "url",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaReleaseLink:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "project_release_links_create",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
            ),
            params=self._query({"fields": fields}, action="project_release_links_create"),
            json=data,
        )

    def project_release_links_destroy(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "id",
                    "metadata",
                    "release_id",
                    "title",
                    "updated_at",
                    "updated_by_id",
                    "url",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "project_release_links_destroy",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="project_release_links_destroy"),
        )

    def project_release_links_list(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "id",
                    "metadata",
                    "release_id",
                    "title",
                    "updated_at",
                    "updated_by_id",
                    "url",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaReleaseLinkOffsetPage | SchemaReleaseLinkCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_release_links_list",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                },
                action="project_release_links_list",
            ),
        )

    def project_release_links_partial_update(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        pk: str,
        *,
        data: SchemaPatchedReleaseLinkWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "id",
                    "metadata",
                    "release_id",
                    "title",
                    "updated_at",
                    "updated_by_id",
                    "url",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaReleaseLink:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "project_release_links_partial_update",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="project_release_links_partial_update"),
            json=data,
        )

    def project_release_links_retrieve(
        self,
        slug: str,
        project_id: str,
        release_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "id",
                    "metadata",
                    "release_id",
                    "title",
                    "updated_at",
                    "updated_by_id",
                    "url",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaReleaseLink:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/releases/{release_id}/links/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_release_links_retrieve",
                slug=slug,
                project_id=project_id,
                release_id=release_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="project_release_links_retrieve"),
        )

    def project_releases_create(
        self,
        slug: str,
        project_id: str,
        *,
        data: SchemaReleaseWriteRequest,
        expand: Sequence[Literal["lead", "tag"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "description_id",
                    "description_json",
                    "external_id",
                    "external_source",
                    "id",
                    "is_latest",
                    "is_prerelease",
                    "label_ids",
                    "lead_id",
                    "name",
                    "project_id",
                    "release_date",
                    "status",
                    "tag_id",
                    "target_date",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRelease:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/releases/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("project_releases_create", slug=slug, project_id=project_id),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_releases_create"
            ),
            json=data,
        )

    def project_releases_destroy(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        expand: Sequence[Literal["lead", "tag"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "description_id",
                    "description_json",
                    "external_id",
                    "external_source",
                    "id",
                    "is_latest",
                    "is_prerelease",
                    "label_ids",
                    "lead_id",
                    "name",
                    "project_id",
                    "release_date",
                    "status",
                    "tag_id",
                    "target_date",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/releases/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("project_releases_destroy", slug=slug, project_id=project_id, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_releases_destroy"
            ),
        )

    def project_releases_list(
        self,
        slug: str,
        project_id: str,
        *,
        count: bool | None = None,
        expand: Sequence[Literal["lead", "tag"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "description_id",
                    "description_json",
                    "external_id",
                    "external_source",
                    "id",
                    "is_latest",
                    "is_prerelease",
                    "label_ids",
                    "lead_id",
                    "name",
                    "project_id",
                    "release_date",
                    "status",
                    "tag_id",
                    "target_date",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
        is_latest: bool | None = None,
        is_prerelease: bool | None = None,
        lead_id: str | None = None,
        name: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at",
                "-id",
                "-name",
                "-release_date",
                "-target_date",
                "created_at",
                "id",
                "name",
                "release_date",
                "target_date",
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        release_date: str | None = None,
        search: str | None = None,
        status: Literal["cancelled", "released", "unreleased"] | None = None,
        status__in: Sequence[Literal["cancelled", "released", "unreleased"]] | None = None,
        tag_id: str | None = None,
        target_date: str | None = None,
    ) -> SchemaReleaseOffsetPage | SchemaReleaseCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/releases/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("project_releases_list", slug=slug, project_id=project_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "expand": expand,
                    "fields": fields,
                    "is_latest": str(is_latest).lower() if is_latest is not None else None,
                    "is_prerelease": (
                        str(is_prerelease).lower() if is_prerelease is not None else None
                    ),
                    "lead_id": lead_id,
                    "name": name,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "release_date": release_date,
                    "search": search,
                    "status": status,
                    "status__in": status__in,
                    "tag_id": tag_id,
                    "target_date": target_date,
                },
                action="project_releases_list",
            ),
        )

    def project_releases_partial_update(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        data: SchemaPatchedReleaseWriteRequest | None = None,
        expand: Sequence[Literal["lead", "tag"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "description_id",
                    "description_json",
                    "external_id",
                    "external_source",
                    "id",
                    "is_latest",
                    "is_prerelease",
                    "label_ids",
                    "lead_id",
                    "name",
                    "project_id",
                    "release_date",
                    "status",
                    "tag_id",
                    "target_date",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRelease:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/releases/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "project_releases_partial_update", slug=slug, project_id=project_id, pk=pk
            ),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_releases_partial_update"
            ),
            json=data,
        )

    def project_releases_retrieve(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        expand: Sequence[Literal["lead", "tag"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "description_id",
                    "description_json",
                    "external_id",
                    "external_source",
                    "id",
                    "is_latest",
                    "is_prerelease",
                    "label_ids",
                    "lead_id",
                    "name",
                    "project_id",
                    "release_date",
                    "status",
                    "tag_id",
                    "target_date",
                    "updated_at",
                    "updated_by_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRelease:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/releases/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("project_releases_retrieve", slug=slug, project_id=project_id, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="project_releases_retrieve"
            ),
        )

    def project_states_create(
        self,
        slug: str,
        *,
        data: SchemaProjectStateWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "group",
                    "id",
                    "is_default",
                    "name",
                    "sequence",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectState:
        """Send POST /api/v2/workspaces/{slug}/project-states/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("project_states_create", slug=slug),
            params=self._query({"fields": fields}, action="project_states_create"),
            json=data,
        )

    def project_states_destroy(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "group",
                    "id",
                    "is_default",
                    "name",
                    "sequence",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/project-states/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("project_states_destroy", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="project_states_destroy"),
        )

    def project_states_list(
        self,
        slug: str,
        *,
        count: bool | None = None,
        external_id: str | None = None,
        external_source: str | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "group",
                    "id",
                    "is_default",
                    "name",
                    "sequence",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        group: (
            Literal["cancelled", "completed", "draft", "execution", "monitoring", "planning"] | None
        ) = None,
        group__in: (
            Sequence[
                Literal["cancelled", "completed", "draft", "execution", "monitoring", "planning"]
            ]
            | None
        ) = None,
        is_default: bool | None = None,
        name: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at", "-id", "-name", "-sequence", "created_at", "id", "name", "sequence"
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaProjectStateOffsetPage | SchemaProjectStateCursorPage:
        """Send GET /api/v2/workspaces/{slug}/project-states/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("project_states_list", slug=slug),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "external_id": external_id,
                    "external_source": external_source,
                    "fields": fields,
                    "group": group,
                    "group__in": group__in,
                    "is_default": str(is_default).lower() if is_default is not None else None,
                    "name": name,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                },
                action="project_states_list",
            ),
        )

    def project_states_mark_default(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "group",
                    "id",
                    "is_default",
                    "name",
                    "sequence",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectState:
        """Send POST /api/v2/workspaces/{slug}/project-states/{pk}/mark-default/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("project_states_mark_default", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="project_states_mark_default"),
        )

    def project_states_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedProjectStateWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "group",
                    "id",
                    "is_default",
                    "name",
                    "sequence",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectState:
        """Send PATCH /api/v2/workspaces/{slug}/project-states/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("project_states_partial_update", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="project_states_partial_update"),
            json=data,
        )

    def project_states_retrieve(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "group",
                    "id",
                    "is_default",
                    "name",
                    "sequence",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectState:
        """Send GET /api/v2/workspaces/{slug}/project-states/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("project_states_retrieve", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="project_states_retrieve"),
        )

    def project_type_workflow_partial_update(
        self,
        slug: str,
        project_id: str,
        type_id: str,
        *,
        data: SchemaPatchedProjectTypeWorkflowPickRequest | None = None,
    ) -> SchemaProjectTypeWorkflow:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/work-item-types/{type_id}/workflow/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "project_type_workflow_partial_update",
                slug=slug,
                project_id=project_id,
                type_id=type_id,
            ),
            json=data,
        )

    def project_type_workflow_retrieve(
        self, slug: str, project_id: str, type_id: str
    ) -> SchemaProjectTypeWorkflow:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/work-item-types/{type_id}/workflow/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "project_type_workflow_retrieve", slug=slug, project_id=project_id, type_id=type_id
            ),
        )

    def project_type_workflows_list(
        self, slug: str, project_id: str
    ) -> list[SchemaProjectTypeWorkflow]:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/work-item-types/workflows/ and return the API response."""
        return self.transport.request(
            "GET", self.url_for("project_type_workflows_list", slug=slug, project_id=project_id)
        )

    def project_workflow_fallback_preview(
        self,
        slug: str,
        project_id: str,
        *,
        data: SchemaProjectFallbackPreviewRequestRequest | None = None,
    ) -> SchemaGovernancePreview:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/workflow-fallback-preview/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("project_workflow_fallback_preview", slug=slug, project_id=project_id),
            json=data,
        )

    def project_worklogs_list(
        self,
        slug: str,
        project_id: str,
        *,
        count: bool | None = None,
        duration__gte: int | None = None,
        duration__lte: int | None = None,
        expand: Sequence[Literal["logged_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "duration",
                    "id",
                    "logged_at",
                    "logged_by_id",
                    "project_id",
                    "updated_at",
                    "updated_by_id",
                    "work_item_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
        logged_at__gte: str | None = None,
        logged_at__lte: str | None = None,
        logged_by_id: str | None = None,
        logged_by_id__in: Sequence[str] | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-id", "-logged_at", "created_at", "id", "logged_at"] | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
        work_item_id: str | None = None,
        work_item_id__in: Sequence[str] | None = None,
    ) -> SchemaWorkItemWorklogOffsetPage | SchemaWorkItemWorklogCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/worklogs/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("project_worklogs_list", slug=slug, project_id=project_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "duration__gte": duration__gte,
                    "duration__lte": duration__lte,
                    "expand": expand,
                    "fields": fields,
                    "logged_at__gte": logged_at__gte,
                    "logged_at__lte": logged_at__lte,
                    "logged_by_id": logged_by_id,
                    "logged_by_id__in": logged_by_id__in,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                    "work_item_id": work_item_id,
                    "work_item_id__in": work_item_id__in,
                },
                action="project_worklogs_list",
            ),
        )

    def published_pages_retrieve(
        self,
        slug: str,
        anchor: str,
        *,
        expand: Sequence[Literal["owned_by", "parent"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "access",
                    "all",
                    "archived_at",
                    "collection_id",
                    "collection_sort_order",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "description_json",
                    "description_stripped",
                    "external_id",
                    "external_source",
                    "id",
                    "is_global",
                    "is_locked",
                    "logo_props",
                    "name",
                    "owned_by_id",
                    "page_collection_id",
                    "parent_id",
                    "project_ids",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                    "view_props",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPage:
        """Send GET /api/v2/workspaces/{slug}/published-pages/{anchor}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("published_pages_retrieve", slug=slug, anchor=anchor),
            params=self._query(
                {"expand": expand, "fields": fields}, action="published_pages_retrieve"
            ),
        )

    def recurring_work_items_create(
        self,
        slug: str,
        project_id: str,
        *,
        data: SchemaRecurringWorkItemWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "assignee_ids",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "enabled",
                    "end_at",
                    "id",
                    "interval_count",
                    "interval_type",
                    "label_ids",
                    "last_run_at",
                    "module_ids",
                    "name",
                    "next_scheduled_at",
                    "priority",
                    "schedule_description",
                    "start_at",
                    "state_id",
                    "type_id",
                    "updated_at",
                    "updated_by_id",
                    "work_item_blueprint_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRecurringWorkItem:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/recurring-work-items/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("recurring_work_items_create", slug=slug, project_id=project_id),
            params=self._query({"fields": fields}, action="recurring_work_items_create"),
            json=data,
        )

    def recurring_work_items_destroy(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "assignee_ids",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "enabled",
                    "end_at",
                    "id",
                    "interval_count",
                    "interval_type",
                    "label_ids",
                    "last_run_at",
                    "module_ids",
                    "name",
                    "next_scheduled_at",
                    "priority",
                    "schedule_description",
                    "start_at",
                    "state_id",
                    "type_id",
                    "updated_at",
                    "updated_by_id",
                    "work_item_blueprint_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/recurring-work-items/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("recurring_work_items_destroy", slug=slug, project_id=project_id, pk=pk),
            params=self._query({"fields": fields}, action="recurring_work_items_destroy"),
        )

    def recurring_work_items_list(
        self,
        slug: str,
        project_id: str,
        *,
        count: bool | None = None,
        enabled: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "assignee_ids",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "enabled",
                    "end_at",
                    "id",
                    "interval_count",
                    "interval_type",
                    "label_ids",
                    "last_run_at",
                    "module_ids",
                    "name",
                    "next_scheduled_at",
                    "priority",
                    "schedule_description",
                    "start_at",
                    "state_id",
                    "type_id",
                    "updated_at",
                    "updated_by_id",
                    "work_item_blueprint_id",
                ]
            ]
            | None
        ) = None,
        interval_count: int | None = None,
        interval_type: Literal["daily", "monthly", "weekly", "yearly"] | None = None,
        interval_type__in: Sequence[Literal["daily", "monthly", "weekly", "yearly"]] | None = None,
        name: str | None = None,
        next_scheduled_at__gte: str | None = None,
        next_scheduled_at__lte: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at",
                "-id",
                "-next_scheduled_at",
                "-start_at",
                "created_at",
                "id",
                "next_scheduled_at",
                "start_at",
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
        start_at__gte: str | None = None,
        start_at__lte: str | None = None,
    ) -> SchemaRecurringWorkItemOffsetPage | SchemaRecurringWorkItemCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/recurring-work-items/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("recurring_work_items_list", slug=slug, project_id=project_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "enabled": str(enabled).lower() if enabled is not None else None,
                    "fields": fields,
                    "interval_count": interval_count,
                    "interval_type": interval_type,
                    "interval_type__in": interval_type__in,
                    "name": name,
                    "next_scheduled_at__gte": next_scheduled_at__gte,
                    "next_scheduled_at__lte": next_scheduled_at__lte,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                    "start_at__gte": start_at__gte,
                    "start_at__lte": start_at__lte,
                },
                action="recurring_work_items_list",
            ),
        )

    def recurring_work_items_partial_update(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        data: SchemaPatchedRecurringWorkItemWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "assignee_ids",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "enabled",
                    "end_at",
                    "id",
                    "interval_count",
                    "interval_type",
                    "label_ids",
                    "last_run_at",
                    "module_ids",
                    "name",
                    "next_scheduled_at",
                    "priority",
                    "schedule_description",
                    "start_at",
                    "state_id",
                    "type_id",
                    "updated_at",
                    "updated_by_id",
                    "work_item_blueprint_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRecurringWorkItem:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/recurring-work-items/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "recurring_work_items_partial_update", slug=slug, project_id=project_id, pk=pk
            ),
            params=self._query({"fields": fields}, action="recurring_work_items_partial_update"),
            json=data,
        )

    def recurring_work_items_retrieve(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "assignee_ids",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "enabled",
                    "end_at",
                    "id",
                    "interval_count",
                    "interval_type",
                    "label_ids",
                    "last_run_at",
                    "module_ids",
                    "name",
                    "next_scheduled_at",
                    "priority",
                    "schedule_description",
                    "start_at",
                    "state_id",
                    "type_id",
                    "updated_at",
                    "updated_by_id",
                    "work_item_blueprint_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRecurringWorkItem:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/recurring-work-items/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("recurring_work_items_retrieve", slug=slug, project_id=project_id, pk=pk),
            params=self._query({"fields": fields}, action="recurring_work_items_retrieve"),
        )

    def roles_create(
        self,
        slug: str,
        *,
        data: SchemaRoleWriteRequest,
        expand: Sequence[Literal["permission_schemes"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "based_on_id",
                    "created_at",
                    "description",
                    "id",
                    "is_system",
                    "level",
                    "name",
                    "namespace",
                    "permission_scheme_ids",
                    "permissions",
                    "slug",
                    "sort_order",
                    "status",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRole:
        """Send POST /api/v2/workspaces/{slug}/roles/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("roles_create", slug=slug),
            params=self._query({"expand": expand, "fields": fields}, action="roles_create"),
            json=data,
        )

    def roles_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedRoleWriteRequest | None = None,
        expand: Sequence[Literal["permission_schemes"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "based_on_id",
                    "created_at",
                    "description",
                    "id",
                    "is_system",
                    "level",
                    "name",
                    "namespace",
                    "permission_scheme_ids",
                    "permissions",
                    "slug",
                    "sort_order",
                    "status",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaRole:
        """Send PATCH /api/v2/workspaces/{slug}/roles/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("roles_partial_update", slug=slug, pk=pk),
            params=self._query({"expand": expand, "fields": fields}, action="roles_partial_update"),
            json=data,
        )

    def template_categories_list(
        self,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "description",
                    "id",
                    "is_active",
                    "logo_props",
                    "name",
                    "slug",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        is_active: bool | None = None,
        name: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at",
                "-id",
                "-name",
                "-sort_order",
                "created_at",
                "id",
                "name",
                "sort_order",
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
        slug: str | None = None,
    ) -> SchemaTemplateCategoryOffsetPage | SchemaTemplateCategoryCursorPage:
        """Send GET /api/v2/template-categories/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("template_categories_list"),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "is_active": str(is_active).lower() if is_active is not None else None,
                    "name": name,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                    "slug": slug,
                },
                action="template_categories_list",
            ),
        )

    def template_categories_retrieve(
        self,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "description",
                    "id",
                    "is_active",
                    "logo_props",
                    "name",
                    "slug",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaTemplateCategory:
        """Send GET /api/v2/template-categories/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("template_categories_retrieve", pk=pk),
            params=self._query({"fields": fields}, action="template_categories_retrieve"),
        )

    def updates_create(
        self,
        slug: str,
        project_id: str,
        *,
        data: SchemaProjectUpdateWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "completed_issues",
                    "completed_since_last",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "id",
                    "previous_completed_issues",
                    "previous_status",
                    "previous_total_issues",
                    "scope_change",
                    "status",
                    "total_issues",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectUpdate:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/updates/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("updates_create", slug=slug, project_id=project_id),
            params=self._query({"fields": fields}, action="updates_create"),
            json=data,
        )

    def updates_destroy(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "completed_issues",
                    "completed_since_last",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "id",
                    "previous_completed_issues",
                    "previous_status",
                    "previous_total_issues",
                    "scope_change",
                    "status",
                    "total_issues",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/updates/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("updates_destroy", slug=slug, project_id=project_id, pk=pk),
            params=self._query({"fields": fields}, action="updates_destroy"),
        )

    def updates_list(
        self,
        slug: str,
        project_id: str,
        *,
        count: bool | None = None,
        created_at__gte: str | None = None,
        created_at__lte: str | None = None,
        created_by_id: str | None = None,
        created_by_id__in: Sequence[str] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "completed_issues",
                    "completed_since_last",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "id",
                    "previous_completed_issues",
                    "previous_status",
                    "previous_total_issues",
                    "scope_change",
                    "status",
                    "total_issues",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        status: Literal["AT-RISK", "OFF-TRACK", "ON-TRACK"] | None = None,
        status__in: Sequence[Literal["AT-RISK", "OFF-TRACK", "ON-TRACK"]] | None = None,
    ) -> SchemaProjectUpdateOffsetPage | SchemaProjectUpdateCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/updates/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("updates_list", slug=slug, project_id=project_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "created_at__gte": created_at__gte,
                    "created_at__lte": created_at__lte,
                    "created_by_id": created_by_id,
                    "created_by_id__in": created_by_id__in,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "status": status,
                    "status__in": status__in,
                },
                action="updates_list",
            ),
        )

    def updates_retrieve(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "completed_issues",
                    "completed_since_last",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "id",
                    "previous_completed_issues",
                    "previous_status",
                    "previous_total_issues",
                    "scope_change",
                    "status",
                    "total_issues",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectUpdate:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/updates/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("updates_retrieve", slug=slug, project_id=project_id, pk=pk),
            params=self._query({"fields": fields}, action="updates_retrieve"),
        )

    def updates_update(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        data: SchemaPatchedProjectUpdateWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "completed_issues",
                    "completed_since_last",
                    "created_at",
                    "created_by_id",
                    "description_html",
                    "id",
                    "previous_completed_issues",
                    "previous_status",
                    "previous_total_issues",
                    "scope_change",
                    "status",
                    "total_issues",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaProjectUpdate:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/updates/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("updates_update", slug=slug, project_id=project_id, pk=pk),
            params=self._query({"fields": fields}, action="updates_update"),
            json=data,
        )

    def work_item_type_governance_partial_update(
        self,
        slug: str,
        type_id: str,
        *,
        data: SchemaPatchedTypeGovernanceWriteRequest | None = None,
    ) -> SchemaTypeGovernance:
        """Send PATCH /api/v2/workspaces/{slug}/work-item-types/{type_id}/governance/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("work_item_type_governance_partial_update", slug=slug, type_id=type_id),
            json=data,
        )

    def work_item_type_governance_preview(
        self, slug: str, type_id: str, *, data: SchemaGovernancePreviewRequestRequest
    ) -> SchemaGovernancePreview:
        """Send POST /api/v2/workspaces/{slug}/work-item-types/{type_id}/governance/preview/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("work_item_type_governance_preview", slug=slug, type_id=type_id),
            json=data,
        )

    def work_item_type_governance_retrieve(self, slug: str, type_id: str) -> SchemaTypeGovernance:
        """Send GET /api/v2/workspaces/{slug}/work-item-types/{type_id}/governance/ and return the API response."""
        return self.transport.request(
            "GET", self.url_for("work_item_type_governance_retrieve", slug=slug, type_id=type_id)
        )

    def work_item_type_workflow_pins_create(
        self,
        slug: str,
        type_id: str,
        *,
        data: SchemaWorkflowPinCreateRequest,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "project_id",
                    "updated_at",
                    "work_item_type_id",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
    ) -> SchemaWorkflowPinOffsetPage:
        """Send POST /api/v2/workspaces/{slug}/work-item-types/{type_id}/governance/pins/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("work_item_type_workflow_pins_create", slug=slug, type_id=type_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                },
                action="work_item_type_workflow_pins_create",
            ),
            json=data,
        )

    def work_item_type_workflow_pins_destroy(
        self,
        slug: str,
        type_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "project_id",
                    "updated_at",
                    "work_item_type_id",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/work-item-types/{type_id}/governance/pins/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("work_item_type_workflow_pins_destroy", slug=slug, type_id=type_id, pk=pk),
            params=self._query({"fields": fields}, action="work_item_type_workflow_pins_destroy"),
        )

    def work_item_type_workflow_pins_list(
        self,
        slug: str,
        type_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "project_id",
                    "updated_at",
                    "work_item_type_id",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
    ) -> SchemaWorkflowPinOffsetPage | SchemaWorkflowPinCursorPage:
        """Send GET /api/v2/workspaces/{slug}/work-item-types/{type_id}/governance/pins/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("work_item_type_workflow_pins_list", slug=slug, type_id=type_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                },
                action="work_item_type_workflow_pins_list",
            ),
        )

    def work_item_type_workflow_pins_retrieve(
        self,
        slug: str,
        type_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "project_id",
                    "updated_at",
                    "work_item_type_id",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowPin:
        """Send GET /api/v2/workspaces/{slug}/work-item-types/{type_id}/governance/pins/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "work_item_type_workflow_pins_retrieve", slug=slug, type_id=type_id, pk=pk
            ),
            params=self._query({"fields": fields}, action="work_item_type_workflow_pins_retrieve"),
        )

    def work_item_types_audiences_partial_update(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        data: SchemaPatchedAudienceAttachmentChangeRequest | None = None,
    ) -> SchemaWorkItemTypeAudiences:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/work-item-types/{pk}/audiences/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "work_item_types_audiences_partial_update", slug=slug, project_id=project_id, pk=pk
            ),
            json=data,
        )

    def work_item_types_audiences_retrieve(
        self, slug: str, project_id: str, pk: str
    ) -> SchemaWorkItemTypeAudiences:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/work-item-types/{pk}/audiences/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "work_item_types_audiences_retrieve", slug=slug, project_id=project_id, pk=pk
            ),
        )

    def work_items_audiences_partial_update(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        data: SchemaPatchedAudienceAttachmentChangeRequest | None = None,
    ) -> SchemaWorkItemAudiences:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/work-items/{pk}/audiences/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "work_items_audiences_partial_update", slug=slug, project_id=project_id, pk=pk
            ),
            json=data,
        )

    def work_items_audiences_retrieve(
        self, slug: str, project_id: str, pk: str
    ) -> SchemaWorkItemAudiences:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/work-items/{pk}/audiences/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("work_items_audiences_retrieve", slug=slug, project_id=project_id, pk=pk),
        )

    def work_items_reorder(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        data: SchemaWorkItemReorderRequest | None = None,
    ) -> SchemaWorkItemReorderResponse:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/work-items/{pk}/reorder/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("work_items_reorder", slug=slug, project_id=project_id, pk=pk),
            json=data,
        )

    def work_items_votes_cast(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        data: SchemaWorkItemVoteWriteRequest,
        expand: Sequence[Literal["actor"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "created_at",
                    "id",
                    "project_id",
                    "updated_at",
                    "vote",
                    "work_item_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkItemVote:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/work-items/{pk}/votes/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("work_items_votes_cast", slug=slug, project_id=project_id, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="work_items_votes_cast"
            ),
            json=data,
        )

    def work_items_votes_list(
        self,
        slug: str,
        project_id: str,
        pk: str,
        *,
        count: bool | None = None,
        expand: Sequence[Literal["actor"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "created_at",
                    "id",
                    "project_id",
                    "updated_at",
                    "vote",
                    "work_item_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        per_page: int | None = None,
    ) -> SchemaWorkItemVoteOffsetPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/work-items/{pk}/votes/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("work_items_votes_list", slug=slug, project_id=project_id, pk=pk),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "expand": expand,
                    "fields": fields,
                    "offset": offset,
                    "per_page": per_page,
                },
                action="work_items_votes_list",
            ),
        )

    def work_items_votes_retract(self, slug: str, project_id: str, pk: str) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/work-items/{pk}/votes/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("work_items_votes_retract", slug=slug, project_id=project_id, pk=pk),
        )

    def workflow_activities_list(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        *,
        actor_id: str | None = None,
        count: bool | None = None,
        created_at__gt: str | None = None,
        field: str | None = None,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "created_at",
                    "epoch",
                    "field",
                    "id",
                    "new_identifier",
                    "new_value",
                    "old_identifier",
                    "old_value",
                    "state_id",
                    "verb",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        verb: str | None = None,
    ) -> SchemaWorkflowActivityOffsetPage | SchemaWorkflowActivityCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/activities/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workflow_activities_list",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
            ),
            params=self._query(
                {
                    "actor_id": actor_id,
                    "count": str(count).lower() if count is not None else None,
                    "created_at__gt": created_at__gt,
                    "field": field,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "verb": verb,
                },
                action="workflow_activities_list",
            ),
        )

    def workflow_activities_retrieve(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "created_at",
                    "epoch",
                    "field",
                    "id",
                    "new_identifier",
                    "new_value",
                    "old_identifier",
                    "old_value",
                    "state_id",
                    "verb",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowActivity:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/activities/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workflow_activities_retrieve",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="workflow_activities_retrieve"),
        )

    def workflow_hooks_create(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        transition_id: str,
        *,
        data: SchemaWorkflowTransitionHookAPIWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowTransitionHook:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "workflow_hooks_create",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                transition_id=transition_id,
            ),
            params=self._query({"fields": fields}, action="workflow_hooks_create"),
            json=data,
        )

    def workflow_hooks_destroy(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "workflow_hooks_destroy",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="workflow_hooks_destroy"),
        )

    def workflow_hooks_executions(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "completed_at",
                    "error_message",
                    "id",
                    "input_data",
                    "output_data",
                    "started_at",
                    "status",
                    "work_item_id",
                ]
            ]
            | None
        ) = None,
        handler_name: str | None = None,
        is_enabled: bool | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-execution_order", "-id", "created_at", "execution_order", "id"]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        phase: Literal["post", "pre"] | None = None,
    ) -> SchemaWorkflowHookExecutionOffsetPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/executions/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workflow_hooks_executions",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "handler_name": handler_name,
                    "is_enabled": str(is_enabled).lower() if is_enabled is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "phase": phase,
                },
                action="workflow_hooks_executions",
            ),
        )

    def workflow_hooks_list(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        transition_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
        handler_name: str | None = None,
        is_enabled: bool | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-execution_order", "-id", "created_at", "execution_order", "id"]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        phase: Literal["post", "pre"] | None = None,
    ) -> SchemaWorkflowTransitionHookOffsetPage | SchemaWorkflowTransitionHookCursorPage:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workflow_hooks_list",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                transition_id=transition_id,
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "handler_name": handler_name,
                    "is_enabled": str(is_enabled).lower() if is_enabled is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "phase": phase,
                },
                action="workflow_hooks_list",
            ),
        )

    def workflow_hooks_partial_update(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        data: SchemaPatchedWorkflowTransitionHookAPIWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowTransitionHook:
        """Send PATCH /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "workflow_hooks_partial_update",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="workflow_hooks_partial_update"),
            json=data,
        )

    def workflow_hooks_regenerate_webhook_secret(
        self, slug: str, project_id: str, workflow_id: str, transition_id: str, pk: str
    ) -> SchemaWorkflowHookSecret:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/regenerate-webhook-secret/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "workflow_hooks_regenerate_webhook_secret",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
        )

    def workflow_hooks_retrieve(
        self,
        slug: str,
        project_id: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowTransitionHook:
        """Send GET /api/v2/workspaces/{slug}/projects/{project_id}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workflow_hooks_retrieve",
                slug=slug,
                project_id=project_id,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="workflow_hooks_retrieve"),
        )

    def workflows_ensure_default(
        self,
        slug: str,
        project_id: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "is_default",
                    "name",
                    "updated_at",
                    "updated_by_id",
                    "work_item_type_ids",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflow:
        """Send POST /api/v2/workspaces/{slug}/projects/{project_id}/workflows/ensure-default/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("workflows_ensure_default", slug=slug, project_id=project_id),
            params=self._query({"fields": fields}, action="workflows_ensure_default"),
        )

    def workspace_labels_bulk_create(
        self, slug: str, *, data: SchemaWorkspaceLabelBulkCreateRequest
    ) -> SchemaBulkWriteResponse:
        """Send POST /api/v2/workspaces/{slug}/labels/bulk-create/ and return the API response."""
        return self.transport.request(
            "POST", self.url_for("workspace_labels_bulk_create", slug=slug), json=data
        )

    def workspace_labels_bulk_delete(
        self, slug: str, *, data: SchemaBulkDeleteRequest
    ) -> SchemaBulkWriteResponse:
        """Send POST /api/v2/workspaces/{slug}/labels/bulk-delete/ and return the API response."""
        return self.transport.request(
            "POST", self.url_for("workspace_labels_bulk_delete", slug=slug), json=data
        )

    def workspace_labels_bulk_update(
        self, slug: str, *, data: SchemaWorkspaceLabelBulkUpdateRequest
    ) -> SchemaBulkWriteResponse:
        """Send POST /api/v2/workspaces/{slug}/labels/bulk-update/ and return the API response."""
        return self.transport.request(
            "POST", self.url_for("workspace_labels_bulk_update", slug=slug), json=data
        )

    def workspace_labels_create(
        self,
        slug: str,
        *,
        data: SchemaLabelWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "name",
                    "parent_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaLabel:
        """Send POST /api/v2/workspaces/{slug}/labels/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("workspace_labels_create", slug=slug),
            params=self._query({"fields": fields}, action="workspace_labels_create"),
            json=data,
        )

    def workspace_labels_destroy(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "name",
                    "parent_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/labels/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("workspace_labels_destroy", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="workspace_labels_destroy"),
        )

    def workspace_labels_list(
        self,
        slug: str,
        *,
        count: bool | None = None,
        external_id: str | None = None,
        external_source: str | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "name",
                    "parent_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        name: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-id", "-sort_order", "created_at", "id", "sort_order"] | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        parent_id: str | None = None,
        parent_id__isnull: bool | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaLabelOffsetPage | SchemaLabelCursorPage:
        """Send GET /api/v2/workspaces/{slug}/labels/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_labels_list", slug=slug),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "external_id": external_id,
                    "external_source": external_source,
                    "fields": fields,
                    "name": name,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "parent_id": parent_id,
                    "parent_id__isnull": (
                        str(parent_id__isnull).lower() if parent_id__isnull is not None else None
                    ),
                    "per_page": per_page,
                    "search": search,
                },
                action="workspace_labels_list",
            ),
        )

    def workspace_labels_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedLabelWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "name",
                    "parent_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaLabel:
        """Send PATCH /api/v2/workspaces/{slug}/labels/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("workspace_labels_partial_update", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="workspace_labels_partial_update"),
            json=data,
        )

    def workspace_labels_retrieve(
        self,
        slug: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "name",
                    "parent_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaLabel:
        """Send GET /api/v2/workspaces/{slug}/labels/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_labels_retrieve", slug=slug, pk=pk),
            params=self._query({"fields": fields}, action="workspace_labels_retrieve"),
        )

    def workspace_labels_upsert(
        self,
        slug: str,
        *,
        data: SchemaLabelWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "color",
                    "created_at",
                    "created_by_id",
                    "description",
                    "external_id",
                    "external_source",
                    "id",
                    "name",
                    "parent_id",
                    "sort_order",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaLabel:
        """Send POST /api/v2/workspaces/{slug}/labels/upsert/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("workspace_labels_upsert", slug=slug),
            params=self._query({"fields": fields}, action="workspace_labels_upsert"),
            json=data,
        )

    def workspace_page_attachments_create(
        self,
        slug: str,
        page_id: str,
        *,
        data: SchemaPageAttachmentUploadRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageAttachment:
        """Send POST /api/v2/workspaces/{slug}/pages/{page_id}/attachments/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("workspace_page_attachments_create", slug=slug, page_id=page_id),
            params=self._query({"fields": fields}, action="workspace_page_attachments_create"),
            json=data,
        )

    def workspace_page_attachments_destroy(
        self,
        slug: str,
        page_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/pages/{page_id}/attachments/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("workspace_page_attachments_destroy", slug=slug, page_id=page_id, pk=pk),
            params=self._query({"fields": fields}, action="workspace_page_attachments_destroy"),
        )

    def workspace_page_attachments_download(self, slug: str, page_id: str, pk: str) -> str:
        """Return the signed redirect URL without following it."""
        return self.transport.get_redirect_location(
            self.url_for("workspace_page_attachments_download", slug=slug, page_id=page_id, pk=pk)
        )

    def workspace_page_attachments_list(
        self,
        slug: str,
        page_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
        is_uploaded: bool | None = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
    ) -> SchemaPageAttachmentOffsetPage | SchemaPageAttachmentCursorPage:
        """Send GET /api/v2/workspaces/{slug}/pages/{page_id}/attachments/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_page_attachments_list", slug=slug, page_id=page_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "is_uploaded": str(is_uploaded).lower() if is_uploaded is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                },
                action="workspace_page_attachments_list",
            ),
        )

    def workspace_page_attachments_partial_update(
        self,
        slug: str,
        page_id: str,
        pk: str,
        *,
        data: SchemaPatchedPageAttachmentConfirmRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageAttachment:
        """Send PATCH /api/v2/workspaces/{slug}/pages/{page_id}/attachments/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "workspace_page_attachments_partial_update", slug=slug, page_id=page_id, pk=pk
            ),
            params=self._query(
                {"fields": fields}, action="workspace_page_attachments_partial_update"
            ),
            json=data,
        )

    def workspace_page_attachments_retrieve(
        self,
        slug: str,
        page_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "asset_url",
                    "attributes",
                    "content_type",
                    "created_at",
                    "created_by_id",
                    "id",
                    "is_uploaded",
                    "name",
                    "page_id",
                    "size",
                    "updated_at",
                    "updated_by_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageAttachment:
        """Send GET /api/v2/workspaces/{slug}/pages/{page_id}/attachments/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_page_attachments_retrieve", slug=slug, page_id=page_id, pk=pk),
            params=self._query({"fields": fields}, action="workspace_page_attachments_retrieve"),
        )

    def workspace_page_comments_create(
        self,
        slug: str,
        page_id: str,
        *,
        data: SchemaPageCommentWriteRequest,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageComment:
        """Send POST /api/v2/workspaces/{slug}/pages/{page_id}/comments/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("workspace_page_comments_create", slug=slug, page_id=page_id),
            params=self._query(
                {"expand": expand, "fields": fields}, action="workspace_page_comments_create"
            ),
            json=data,
        )

    def workspace_page_comments_destroy(
        self,
        slug: str,
        page_id: str,
        pk: str,
        *,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/pages/{page_id}/comments/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("workspace_page_comments_destroy", slug=slug, page_id=page_id, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="workspace_page_comments_destroy"
            ),
        )

    def workspace_page_comments_list(
        self,
        slug: str,
        page_id: str,
        *,
        count: bool | None = None,
        created_by_id: str | None = None,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
        is_resolved: bool | None = None,
        is_root: bool | None = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        parent_id: str | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaPageCommentOffsetPage | SchemaPageCommentCursorPage:
        """Send GET /api/v2/workspaces/{slug}/pages/{page_id}/comments/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_page_comments_list", slug=slug, page_id=page_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "created_by_id": created_by_id,
                    "expand": expand,
                    "fields": fields,
                    "is_resolved": str(is_resolved).lower() if is_resolved is not None else None,
                    "is_root": str(is_root).lower() if is_root is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "parent_id": parent_id,
                    "per_page": per_page,
                    "search": search,
                },
                action="workspace_page_comments_list",
            ),
        )

    def workspace_page_comments_partial_update(
        self,
        slug: str,
        page_id: str,
        pk: str,
        *,
        data: SchemaPatchedPageCommentWriteRequest | None = None,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageComment:
        """Send PATCH /api/v2/workspaces/{slug}/pages/{page_id}/comments/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "workspace_page_comments_partial_update", slug=slug, page_id=page_id, pk=pk
            ),
            params=self._query(
                {"expand": expand, "fields": fields},
                action="workspace_page_comments_partial_update",
            ),
            json=data,
        )

    def workspace_page_comments_retrieve(
        self,
        slug: str,
        page_id: str,
        pk: str,
        *,
        expand: Sequence[Literal["created_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "comment_html",
                    "comment_stripped",
                    "created_at",
                    "created_by_id",
                    "edited_at",
                    "id",
                    "is_hidden",
                    "is_resolved",
                    "page_id",
                    "parent_id",
                    "reference_stripped",
                    "updated_at",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaPageComment:
        """Send GET /api/v2/workspaces/{slug}/pages/{page_id}/comments/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_page_comments_retrieve", slug=slug, page_id=page_id, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="workspace_page_comments_retrieve"
            ),
        )

    def workspace_work_item_types_audiences_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedAudienceAttachmentChangeRequest | None = None,
    ) -> SchemaWorkItemTypeAudiences:
        """Send PATCH /api/v2/workspaces/{slug}/work-item-types/{pk}/audiences/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("workspace_work_item_types_audiences_partial_update", slug=slug, pk=pk),
            json=data,
        )

    def workspace_work_item_types_audiences_retrieve(
        self, slug: str, pk: str
    ) -> SchemaWorkItemTypeAudiences:
        """Send GET /api/v2/workspaces/{slug}/work-item-types/{pk}/audiences/ and return the API response."""
        return self.transport.request(
            "GET", self.url_for("workspace_work_item_types_audiences_retrieve", slug=slug, pk=pk)
        )

    def workspace_workflow_activities_list(
        self,
        slug: str,
        workflow_id: str,
        *,
        actor_id: str | None = None,
        count: bool | None = None,
        created_at__gt: str | None = None,
        field: str | None = None,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "created_at",
                    "epoch",
                    "field",
                    "id",
                    "new_identifier",
                    "new_value",
                    "old_identifier",
                    "old_value",
                    "state_id",
                    "verb",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        verb: str | None = None,
    ) -> SchemaWorkspaceWorkflowActivityOffsetPage | SchemaWorkspaceWorkflowActivityCursorPage:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/activities/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_workflow_activities_list", slug=slug, workflow_id=workflow_id),
            params=self._query(
                {
                    "actor_id": actor_id,
                    "count": str(count).lower() if count is not None else None,
                    "created_at__gt": created_at__gt,
                    "field": field,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "verb": verb,
                },
                action="workspace_workflow_activities_list",
            ),
        )

    def workspace_workflow_activities_retrieve(
        self,
        slug: str,
        workflow_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "actor_id",
                    "all",
                    "created_at",
                    "epoch",
                    "field",
                    "id",
                    "new_identifier",
                    "new_value",
                    "old_identifier",
                    "old_value",
                    "state_id",
                    "verb",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflowActivity:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/activities/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workspace_workflow_activities_retrieve", slug=slug, workflow_id=workflow_id, pk=pk
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_activities_retrieve"),
        )

    def workspace_workflow_hooks_create(
        self,
        slug: str,
        workflow_id: str,
        transition_id: str,
        *,
        data: SchemaWorkflowTransitionHookAPIWriteRequest,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowTransitionHook:
        """Send POST /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "workspace_workflow_hooks_create",
                slug=slug,
                workflow_id=workflow_id,
                transition_id=transition_id,
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_hooks_create"),
            json=data,
        )

    def workspace_workflow_hooks_destroy(
        self,
        slug: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "workspace_workflow_hooks_destroy",
                slug=slug,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_hooks_destroy"),
        )

    def workspace_workflow_hooks_executions(
        self,
        slug: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "completed_at",
                    "error_message",
                    "id",
                    "input_data",
                    "output_data",
                    "started_at",
                    "status",
                    "work_item_id",
                ]
            ]
            | None
        ) = None,
        handler_name: str | None = None,
        is_enabled: bool | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-execution_order", "-id", "created_at", "execution_order", "id"]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        phase: Literal["post", "pre"] | None = None,
    ) -> SchemaWorkflowHookExecutionOffsetPage:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/executions/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workspace_workflow_hooks_executions",
                slug=slug,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "handler_name": handler_name,
                    "is_enabled": str(is_enabled).lower() if is_enabled is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "phase": phase,
                },
                action="workspace_workflow_hooks_executions",
            ),
        )

    def workspace_workflow_hooks_list(
        self,
        slug: str,
        workflow_id: str,
        transition_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
        handler_name: str | None = None,
        is_enabled: bool | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-execution_order", "-id", "created_at", "execution_order", "id"]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        phase: Literal["post", "pre"] | None = None,
    ) -> SchemaWorkflowTransitionHookOffsetPage | SchemaWorkflowTransitionHookCursorPage:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workspace_workflow_hooks_list",
                slug=slug,
                workflow_id=workflow_id,
                transition_id=transition_id,
            ),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "handler_name": handler_name,
                    "is_enabled": str(is_enabled).lower() if is_enabled is not None else None,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "phase": phase,
                },
                action="workspace_workflow_hooks_list",
            ),
        )

    def workspace_workflow_hooks_partial_update(
        self,
        slug: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        data: SchemaPatchedWorkflowTransitionHookAPIWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowTransitionHook:
        """Send PATCH /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "workspace_workflow_hooks_partial_update",
                slug=slug,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query(
                {"fields": fields}, action="workspace_workflow_hooks_partial_update"
            ),
            json=data,
        )

    def workspace_workflow_hooks_regenerate_webhook_secret(
        self, slug: str, workflow_id: str, transition_id: str, pk: str
    ) -> SchemaWorkflowHookSecret:
        """Send POST /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/regenerate-webhook-secret/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "workspace_workflow_hooks_regenerate_webhook_secret",
                slug=slug,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
        )

    def workspace_workflow_hooks_retrieve(
        self,
        slug: str,
        workflow_id: str,
        transition_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "config",
                    "created_at",
                    "execution_order",
                    "handler_name",
                    "id",
                    "is_enabled",
                    "phase",
                    "project_id",
                    "updated_at",
                    "workflow_transition_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkflowTransitionHook:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{transition_id}/hooks/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workspace_workflow_hooks_retrieve",
                slug=slug,
                workflow_id=workflow_id,
                transition_id=transition_id,
                pk=pk,
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_hooks_retrieve"),
        )

    def workspace_workflow_states_create(
        self,
        slug: str,
        workflow_id: str,
        *,
        data: SchemaWorkspaceWorkflowChainAttachRequest,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "allow_issue_creation",
                    "id",
                    "is_default",
                    "sequence",
                    "state_id",
                    "type",
                    "updated_at",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-id", "-sequence", "created_at", "id", "sequence"] | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
    ) -> SchemaWorkspaceWorkflowChainStateOffsetPage:
        """Send POST /api/v2/workspaces/{slug}/workflows/{workflow_id}/states/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("workspace_workflow_states_create", slug=slug, workflow_id=workflow_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                },
                action="workspace_workflow_states_create",
            ),
            json=data,
        )

    def workspace_workflow_states_destroy(
        self,
        slug: str,
        workflow_id: str,
        state_id: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "allow_issue_creation",
                    "id",
                    "is_default",
                    "sequence",
                    "state_id",
                    "type",
                    "updated_at",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "workspace_workflow_states_destroy",
                slug=slug,
                workflow_id=workflow_id,
                state_id=state_id,
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_states_destroy"),
        )

    def workspace_workflow_states_list(
        self,
        slug: str,
        workflow_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "allow_issue_creation",
                    "id",
                    "is_default",
                    "sequence",
                    "state_id",
                    "type",
                    "updated_at",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-id", "-sequence", "created_at", "id", "sequence"] | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
    ) -> SchemaWorkspaceWorkflowChainStateOffsetPage | SchemaWorkspaceWorkflowChainStateCursorPage:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/states/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_workflow_states_list", slug=slug, workflow_id=workflow_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                },
                action="workspace_workflow_states_list",
            ),
        )

    def workspace_workflow_states_mark_default(
        self,
        slug: str,
        workflow_id: str,
        state_id: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "allow_issue_creation",
                    "id",
                    "is_default",
                    "sequence",
                    "state_id",
                    "type",
                    "updated_at",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflowChainState:
        """Send POST /api/v2/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/mark-default/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "workspace_workflow_states_mark_default",
                slug=slug,
                workflow_id=workflow_id,
                state_id=state_id,
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_states_mark_default"),
        )

    def workspace_workflow_states_partial_update(
        self,
        slug: str,
        workflow_id: str,
        state_id: str,
        *,
        data: SchemaPatchedWorkspaceWorkflowChainStateWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "allow_issue_creation",
                    "id",
                    "is_default",
                    "sequence",
                    "state_id",
                    "type",
                    "updated_at",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflowChainState:
        """Send PATCH /api/v2/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "workspace_workflow_states_partial_update",
                slug=slug,
                workflow_id=workflow_id,
                state_id=state_id,
            ),
            params=self._query(
                {"fields": fields}, action="workspace_workflow_states_partial_update"
            ),
            json=data,
        )

    def workspace_workflow_states_retrieve(
        self,
        slug: str,
        workflow_id: str,
        state_id: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "allow_issue_creation",
                    "id",
                    "is_default",
                    "sequence",
                    "state_id",
                    "type",
                    "updated_at",
                    "workflow_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflowChainState:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/states/{state_id}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workspace_workflow_states_retrieve",
                slug=slug,
                workflow_id=workflow_id,
                state_id=state_id,
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_states_retrieve"),
        )

    def workspace_workflow_transitions_create(
        self,
        slug: str,
        workflow_id: str,
        *,
        data: SchemaWorkspaceWorkflowTransitionWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "member_ids",
                    "rejection_state_id",
                    "required_approvals",
                    "transition_state_id",
                    "updated_at",
                    "workflow_state_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflowTransition:
        """Send POST /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for(
                "workspace_workflow_transitions_create", slug=slug, workflow_id=workflow_id
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_transitions_create"),
            json=data,
        )

    def workspace_workflow_transitions_destroy(
        self,
        slug: str,
        workflow_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "member_ids",
                    "rejection_state_id",
                    "required_approvals",
                    "transition_state_id",
                    "updated_at",
                    "workflow_state_id",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for(
                "workspace_workflow_transitions_destroy", slug=slug, workflow_id=workflow_id, pk=pk
            ),
            params=self._query({"fields": fields}, action="workspace_workflow_transitions_destroy"),
        )

    def workspace_workflow_transitions_list(
        self,
        slug: str,
        workflow_id: str,
        *,
        count: bool | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "member_ids",
                    "rejection_state_id",
                    "required_approvals",
                    "transition_state_id",
                    "updated_at",
                    "workflow_state_id",
                ]
            ]
            | None
        ) = None,
        offset: int | None = None,
        order_by: Literal["-created_at", "-id", "created_at", "id"] | None = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
    ) -> SchemaWorkspaceWorkflowTransitionOffsetPage | SchemaWorkspaceWorkflowTransitionCursorPage:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_workflow_transitions_list", slug=slug, workflow_id=workflow_id),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "fields": fields,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                },
                action="workspace_workflow_transitions_list",
            ),
        )

    def workspace_workflow_transitions_partial_update(
        self,
        slug: str,
        workflow_id: str,
        pk: str,
        *,
        data: SchemaPatchedWorkspaceWorkflowTransitionWriteRequest | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "member_ids",
                    "rejection_state_id",
                    "required_approvals",
                    "transition_state_id",
                    "updated_at",
                    "workflow_state_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflowTransition:
        """Send PATCH /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for(
                "workspace_workflow_transitions_partial_update",
                slug=slug,
                workflow_id=workflow_id,
                pk=pk,
            ),
            params=self._query(
                {"fields": fields}, action="workspace_workflow_transitions_partial_update"
            ),
            json=data,
        )

    def workspace_workflow_transitions_retrieve(
        self,
        slug: str,
        workflow_id: str,
        pk: str,
        *,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "id",
                    "member_ids",
                    "rejection_state_id",
                    "required_approvals",
                    "transition_state_id",
                    "updated_at",
                    "workflow_state_id",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflowTransition:
        """Send GET /api/v2/workspaces/{slug}/workflows/{workflow_id}/state-transitions/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for(
                "workspace_workflow_transitions_retrieve", slug=slug, workflow_id=workflow_id, pk=pk
            ),
            params=self._query(
                {"fields": fields}, action="workspace_workflow_transitions_retrieve"
            ),
        )

    def workspace_workflows_create(
        self,
        slug: str,
        *,
        data: SchemaWorkspaceWorkflowWriteRequest | None = None,
        expand: Sequence[Literal["chain_states", "chain_transitions"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "is_default",
                    "name",
                    "project_ids",
                    "projects_count",
                    "referenced_resources",
                    "states",
                    "states_count",
                    "updated_at",
                    "updated_by_id",
                    "work_item_type_ids",
                    "work_item_types_count",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflow:
        """Send POST /api/v2/workspaces/{slug}/workflows/ and return the API response."""
        return self.transport.request(
            "POST",
            self.url_for("workspace_workflows_create", slug=slug),
            params=self._query(
                {"expand": expand, "fields": fields}, action="workspace_workflows_create"
            ),
            json=data,
        )

    def workspace_workflows_destroy(
        self,
        slug: str,
        pk: str,
        *,
        expand: Sequence[Literal["chain_states", "chain_transitions"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "is_default",
                    "name",
                    "project_ids",
                    "projects_count",
                    "referenced_resources",
                    "states",
                    "states_count",
                    "updated_at",
                    "updated_by_id",
                    "work_item_type_ids",
                    "work_item_types_count",
                ]
            ]
            | None
        ) = None,
    ) -> None:
        """Send DELETE /api/v2/workspaces/{slug}/workflows/{pk}/ and return the API response."""
        self.transport.request(
            "DELETE",
            self.url_for("workspace_workflows_destroy", slug=slug, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="workspace_workflows_destroy"
            ),
        )

    def workspace_workflows_list(
        self,
        slug: str,
        *,
        count: bool | None = None,
        expand: Sequence[Literal["chain_states", "chain_transitions"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "is_default",
                    "name",
                    "projects_count",
                    "states_count",
                    "updated_at",
                    "updated_by_id",
                    "work_item_types_count",
                ]
            ]
            | None
        ) = None,
        is_active: bool | None = None,
        is_default: bool | None = None,
        name: str | None = None,
        offset: int | None = None,
        order_by: (
            Literal[
                "-created_at",
                "-id",
                "-name",
                "-updated_at",
                "created_at",
                "id",
                "name",
                "updated_at",
            ]
            | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        search: str | None = None,
    ) -> SchemaWorkspaceWorkflowOffsetPage | SchemaWorkspaceWorkflowCursorPage:
        """Send GET /api/v2/workspaces/{slug}/workflows/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_workflows_list", slug=slug),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "expand": expand,
                    "fields": fields,
                    "is_active": str(is_active).lower() if is_active is not None else None,
                    "is_default": str(is_default).lower() if is_default is not None else None,
                    "name": name,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "search": search,
                },
                action="workspace_workflows_list",
            ),
        )

    def workspace_workflows_partial_update(
        self,
        slug: str,
        pk: str,
        *,
        data: SchemaPatchedWorkspaceWorkflowWriteRequest | None = None,
        expand: Sequence[Literal["chain_states", "chain_transitions"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "is_default",
                    "name",
                    "project_ids",
                    "projects_count",
                    "referenced_resources",
                    "states",
                    "states_count",
                    "updated_at",
                    "updated_by_id",
                    "work_item_type_ids",
                    "work_item_types_count",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflow:
        """Send PATCH /api/v2/workspaces/{slug}/workflows/{pk}/ and return the API response."""
        return self.transport.request(
            "PATCH",
            self.url_for("workspace_workflows_partial_update", slug=slug, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="workspace_workflows_partial_update"
            ),
            json=data,
        )

    def workspace_workflows_retrieve(
        self,
        slug: str,
        pk: str,
        *,
        expand: Sequence[Literal["chain_states", "chain_transitions"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "id",
                    "is_active",
                    "is_default",
                    "name",
                    "project_ids",
                    "projects_count",
                    "referenced_resources",
                    "states",
                    "states_count",
                    "updated_at",
                    "updated_by_id",
                    "work_item_type_ids",
                    "work_item_types_count",
                ]
            ]
            | None
        ) = None,
    ) -> SchemaWorkspaceWorkflow:
        """Send GET /api/v2/workspaces/{slug}/workflows/{pk}/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_workflows_retrieve", slug=slug, pk=pk),
            params=self._query(
                {"expand": expand, "fields": fields}, action="workspace_workflows_retrieve"
            ),
        )

    def workspace_workflows_usage(self, slug: str, pk: str) -> SchemaWorkflowUsageAPI:
        """Send GET /api/v2/workspaces/{slug}/workflows/{pk}/usage/ and return the API response."""
        return self.transport.request(
            "GET", self.url_for("workspace_workflows_usage", slug=slug, pk=pk)
        )

    def workspace_worklogs_list(
        self,
        slug: str,
        *,
        count: bool | None = None,
        duration__gte: int | None = None,
        duration__lte: int | None = None,
        expand: Sequence[Literal["logged_by"]] | None = None,
        fields: (
            Sequence[
                Literal[
                    "all",
                    "created_at",
                    "created_by_id",
                    "description",
                    "duration",
                    "id",
                    "logged_at",
                    "logged_by_id",
                    "project_id",
                    "updated_at",
                    "updated_by_id",
                    "work_item_id",
                    "workspace_id",
                ]
            ]
            | None
        ) = None,
        logged_at__gte: str | None = None,
        logged_at__lte: str | None = None,
        logged_by_id: str | None = None,
        logged_by_id__in: Sequence[str] | None = None,
        offset: int | None = None,
        order_by: (
            Literal["-created_at", "-id", "-logged_at", "created_at", "id", "logged_at"] | None
        ) = None,
        paginate: Literal["cursor"] | None = None,
        per_page: int | None = None,
        project_id: str | None = None,
        project_id__in: Sequence[str] | None = None,
        search: str | None = None,
        work_item_id: str | None = None,
        work_item_id__in: Sequence[str] | None = None,
    ) -> SchemaWorkItemWorklogOffsetPage | SchemaWorkItemWorklogCursorPage:
        """Send GET /api/v2/workspaces/{slug}/worklogs/ and return the API response."""
        return self.transport.request(
            "GET",
            self.url_for("workspace_worklogs_list", slug=slug),
            params=self._query(
                {
                    "count": str(count).lower() if count is not None else None,
                    "duration__gte": duration__gte,
                    "duration__lte": duration__lte,
                    "expand": expand,
                    "fields": fields,
                    "logged_at__gte": logged_at__gte,
                    "logged_at__lte": logged_at__lte,
                    "logged_by_id": logged_by_id,
                    "logged_by_id__in": logged_by_id__in,
                    "offset": offset,
                    "order_by": order_by,
                    "paginate": paginate,
                    "per_page": per_page,
                    "project_id": project_id,
                    "project_id__in": project_id__in,
                    "search": search,
                    "work_item_id": work_item_id,
                    "work_item_id__in": work_item_id__in,
                },
                action="workspace_worklogs_list",
            ),
        )
