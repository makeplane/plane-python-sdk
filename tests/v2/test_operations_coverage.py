"""Every resource's `operations` mapping must point at real operationIds. Lesson: validate against
`OPERATION_IDS`, not `FIELDS` -- `FIELDS` only covers the ~316 operations with `?fields=`, so
membership there alone can't tell a fields-less operation from a typo."""

from __future__ import annotations

import importlib
import inspect
import pkgutil
from types import ModuleType

import plane.api.v2 as v2_package
import tests.v2.fixtures as fixtures_package
from plane.api.v2._generated.constants import OPERATION_IDS
from plane.api.v2._kernel.resource import V2Resource

# These operations have no resource method yet. Remove each entry when its method lands.
DEFERRED_OPERATION_IDS = {
    "audiences_activities_list",
    "audiences_activities_retrieve",
    "audiences_create",
    "audiences_destroy",
    "audiences_effective_users_list",
    "audiences_list",
    "audiences_partial_update",
    "audiences_retrieve",
    "audiences_work_item_types_list",
    "audiences_work_items_list",
    "customer_property_options_create",
    "customer_property_options_destroy",
    "customer_property_options_list",
    "customer_property_options_partial_update",
    "customer_property_options_retrieve",
    "dependencies_retrieve",
    "git_meta_actors_upsert",
    "git_meta_sync",
    "initiatives_labels_list",
    "notifications_list",
    "notifications_mark_all_read",
    "notifications_mark_read",
    "notifications_mark_unread",
    "notifications_retrieve",
    "overview_layout_retrieve",
    "overview_layout_update",
    "permission_grants_create",
    "permission_grants_destroy",
    "permission_grants_list",
    "permission_grants_partial_update",
    "permission_schemes_create",
    "permission_schemes_partial_update",
    "permissions_accessible",
    "permissions_check",
    "permissions_relation",
    "permissions_resource",
    "permissions_retrieve",
    "project_labels_create",
    "project_labels_destroy",
    "project_labels_list",
    "project_labels_partial_update",
    "project_labels_retrieve",
    "project_page_attachments_create",
    "project_page_attachments_destroy",
    "project_page_attachments_download",
    "project_page_attachments_list",
    "project_page_attachments_partial_update",
    "project_page_attachments_retrieve",
    "project_page_comments_create",
    "project_page_comments_destroy",
    "project_page_comments_list",
    "project_page_comments_partial_update",
    "project_page_comments_retrieve",
    "project_release_comments_create",
    "project_release_comments_destroy",
    "project_release_comments_list",
    "project_release_comments_partial_update",
    "project_release_comments_retrieve",
    "project_release_links_create",
    "project_release_links_destroy",
    "project_release_links_list",
    "project_release_links_partial_update",
    "project_release_links_retrieve",
    "project_releases_create",
    "project_releases_destroy",
    "project_releases_list",
    "project_releases_partial_update",
    "project_releases_retrieve",
    "project_states_create",
    "project_states_destroy",
    "project_states_list",
    "project_states_mark_default",
    "project_states_partial_update",
    "project_states_retrieve",
    "project_type_workflow_partial_update",
    "project_type_workflow_retrieve",
    "project_type_workflows_list",
    "project_workflow_fallback_preview",
    "project_worklogs_list",
    "published_pages_retrieve",
    "recurring_work_items_create",
    "recurring_work_items_destroy",
    "recurring_work_items_list",
    "recurring_work_items_partial_update",
    "recurring_work_items_retrieve",
    "roles_create",
    "roles_partial_update",
    "template_categories_list",
    "template_categories_retrieve",
    "updates_create",
    "updates_destroy",
    "updates_list",
    "updates_retrieve",
    "updates_update",
    "work_item_type_governance_partial_update",
    "work_item_type_governance_preview",
    "work_item_type_governance_retrieve",
    "work_item_type_workflow_pins_create",
    "work_item_type_workflow_pins_destroy",
    "work_item_type_workflow_pins_list",
    "work_item_type_workflow_pins_retrieve",
    "work_item_types_audiences_partial_update",
    "work_item_types_audiences_retrieve",
    "work_items_audiences_partial_update",
    "work_items_audiences_retrieve",
    "work_items_reorder",
    "work_items_votes_cast",
    "work_items_votes_list",
    "work_items_votes_retract",
    "workflow_activities_list",
    "workflow_activities_retrieve",
    "workflow_hooks_create",
    "workflow_hooks_destroy",
    "workflow_hooks_executions",
    "workflow_hooks_list",
    "workflow_hooks_partial_update",
    "workflow_hooks_regenerate_webhook_secret",
    "workflow_hooks_retrieve",
    "workflows_ensure_default",
    "workspace_labels_bulk_create",
    "workspace_labels_bulk_delete",
    "workspace_labels_bulk_update",
    "workspace_labels_create",
    "workspace_labels_destroy",
    "workspace_labels_list",
    "workspace_labels_partial_update",
    "workspace_labels_retrieve",
    "workspace_labels_upsert",
    "workspace_page_attachments_create",
    "workspace_page_attachments_destroy",
    "workspace_page_attachments_download",
    "workspace_page_attachments_list",
    "workspace_page_attachments_partial_update",
    "workspace_page_attachments_retrieve",
    "workspace_page_comments_create",
    "workspace_page_comments_destroy",
    "workspace_page_comments_list",
    "workspace_page_comments_partial_update",
    "workspace_page_comments_retrieve",
    "workspace_work_item_types_audiences_partial_update",
    "workspace_work_item_types_audiences_retrieve",
    "workspace_workflow_activities_list",
    "workspace_workflow_activities_retrieve",
    "workspace_workflow_hooks_create",
    "workspace_workflow_hooks_destroy",
    "workspace_workflow_hooks_executions",
    "workspace_workflow_hooks_list",
    "workspace_workflow_hooks_partial_update",
    "workspace_workflow_hooks_regenerate_webhook_secret",
    "workspace_workflow_hooks_retrieve",
    "workspace_workflow_states_create",
    "workspace_workflow_states_destroy",
    "workspace_workflow_states_list",
    "workspace_workflow_states_mark_default",
    "workspace_workflow_states_partial_update",
    "workspace_workflow_states_retrieve",
    "workspace_workflow_transitions_create",
    "workspace_workflow_transitions_destroy",
    "workspace_workflow_transitions_list",
    "workspace_workflow_transitions_partial_update",
    "workspace_workflow_transitions_retrieve",
    "workspace_workflows_create",
    "workspace_workflows_destroy",
    "workspace_workflows_list",
    "workspace_workflows_partial_update",
    "workspace_workflows_retrieve",
    "workspace_workflows_usage",
    "workspace_worklogs_list",
}


def _iter_resource_classes(package: ModuleType) -> list[type[V2Resource]]:  # type: ignore[type-arg]
    """Every `V2Resource` subclass under `package` (recursing via `pkgutil.walk_packages`);
    anything under an underscore-prefixed module/subpackage is excluded."""
    found: list[type[V2Resource]] = []  # type: ignore[type-arg]
    prefix = f"{package.__name__}."
    for module_info in pkgutil.walk_packages(package.__path__, prefix=prefix):
        relative_parts = module_info.name[len(prefix) :].split(".")
        if any(part.startswith("_") for part in relative_parts):
            continue
        module = importlib.import_module(module_info.name)
        for _, obj in inspect.getmembers(module, inspect.isclass):
            if (
                issubclass(obj, V2Resource)
                and obj is not V2Resource
                and obj.__module__ == module.__name__
            ):
                found.append(obj)
    return found


def test_every_resource_class_is_discovered() -> None:
    # Sanity check on discovery itself; not pinned to today's exact resource set.
    names = {cls.__name__ for cls in _iter_resource_classes(v2_package)}
    assert {"States", "Labels"}.issubset(names)


def test_every_declared_operation_id_exists_in_the_golden() -> None:
    for resource_class in _iter_resource_classes(v2_package):
        for action, operation_id in resource_class.operations.items():
            assert operation_id in OPERATION_IDS, (
                f"{resource_class.__name__}.operations[{action!r}] = {operation_id!r} is not "
                "a real operationId in the golden (OPERATION_IDS) -- check for a typo. Note: "
                "this does NOT mean the operation lacks a `fields`/`order_by`/`expand` enum -- "
                "plenty of real operations legitimately have none of those; that case is fine "
                "and is exactly why this checks OPERATION_IDS, not FIELDS."
            )


def test_every_resource_class_discovery_finds_at_least_70() -> None:
    # Floor, not a pin: below 70 means discovery broke or resources were mass-removed.
    count = len(_iter_resource_classes(v2_package))
    assert count >= 70, (
        f"Only {count} V2Resource subclasses were discovered under {v2_package.__name__} "
        "(expected at least 70) -- either resource discovery is broken, or a large "
        "number of resources were removed. Either way, the coverage tests in this "
        "file would otherwise be silently checking far fewer classes than intended."
    )


def test_only_explicitly_deferred_operations_are_missing() -> None:
    """Require a resource declaration for every golden operation outside the deferred set."""
    declared_ids = {
        operation_id
        for resource_class in _iter_resource_classes(v2_package)
        for operation_id in resource_class.operations.values()
    }
    golden_ids = set(OPERATION_IDS)
    missing = golden_ids - declared_ids
    extra = declared_ids - golden_ids

    assert missing == DEFERRED_OPERATION_IDS, (
        f"Unexpected missing operationIds: {sorted(missing - DEFERRED_OPERATION_IDS)}. "
        f"Deferred operationIds now implemented: {sorted(DEFERRED_OPERATION_IDS & declared_ids)}. "
        f"Deferred operationIds no longer in the golden: {sorted(DEFERRED_OPERATION_IDS - golden_ids)}."
    )
    assert not extra, f"Declared operationIds not in the golden: {sorted(extra)}"


def test_no_operation_id_is_declared_by_two_resources() -> None:
    """Each operationId must be declared by exactly one resource; a duplicate would make `_query`'s
    `fields`/`expand`/`order_by` validation nondeterministic."""
    owner_by_id: dict[str, str] = {}
    duplicates: list[tuple[str, str, str]] = []
    for resource_class in _iter_resource_classes(v2_package):
        for operation_id in resource_class.operations.values():
            owner = owner_by_id.get(operation_id)
            if owner is not None and owner != resource_class.__name__:
                duplicates.append((operation_id, owner, resource_class.__name__))
            else:
                owner_by_id[operation_id] = resource_class.__name__

    assert not duplicates, (
        "The following operationId(s) are declared by more than one resource class "
        f"(operationId, first owner, duplicate owner): {duplicates}"
    )


def test_discovery_recurses_into_subpackages() -> None:
    """Regression check using `tests/v2/fixtures/`: a subclass two packages deep must be found, one
    under an underscore-prefixed subpackage must stay excluded."""
    names = {cls.__name__ for cls in _iter_resource_classes(fixtures_package)}
    assert "DummyNestedResource" in names
    assert "ShouldNotBeDiscovered" not in names
