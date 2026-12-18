"""Initiative work items (api_v2) -- membership bridge between an initiative and
work items."""

from __future__ import annotations

import builtins
from collections.abc import Sequence
from typing import Literal

from ....models.v2.initiatives import InitiativeChildManageRequest, InitiativeChildManageResponse
from ....models.v2.work_items import WorkItem
from .._generated.constants import InitiativesWorkItemsListField
from .._kernel.pagination import Page, PaginateStyle, parse_page
from .._kernel.resource import V2Resource

InitiativeWorkItemsExpand = Literal[
    "state",
    "type",
    "parent",
    "estimate_point",
    "assignees",
    "labels",
    "cycle",
    "modules",
    "milestone",
]

__all__ = ["InitiativeWorkItems"]


class InitiativeWorkItems(
    V2Resource[
        InitiativeChildManageResponse, InitiativeChildManageRequest, InitiativeChildManageRequest
    ]
):
    """Membership bridge between an initiative and work items: `add` links work
    items to the initiative, `remove` unlinks them. Both POST to
    `.../initiatives/{initiative_id}/work-items/` and return confirmed links for
    adds and actual removals for removes."""

    path = "/workspaces/{slug}/initiatives/{initiative_id}/work-items/"
    model = InitiativeChildManageResponse
    operations = {
        "list": "initiatives_work_items_list",
        "bridge": "initiatives_work_items",
    }

    def list(
        self,
        slug: str,
        initiative: str,
        *,
        fields: Sequence[InitiativesWorkItemsListField] | None = None,
        expand: Sequence[InitiativeWorkItemsExpand] | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        count: bool | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
    ) -> Page[WorkItem]:
        """List the visible work items linked to this initiative."""
        payload = self._custom_request(
            "list",
            method="GET",
            params={
                "fields": fields,
                "expand": expand,
                "per_page": per_page,
                "offset": offset,
                "count": count,
                "paginate": paginate,
                "cursor": cursor,
            },
            slug=slug,
            initiative_id=initiative,
        )
        return parse_page(payload, WorkItem)

    def manage(
        self, slug: str, initiative: str, data: InitiativeChildManageRequest
    ) -> InitiativeChildManageResponse:
        """Remove and add links atomically, applying removals first."""
        return self._custom_action(
            "manage",
            model=InitiativeChildManageResponse,
            data=data,
            slug=slug,
            initiative_id=initiative,
        )

    def add(self, slug: str, initiative: str, work_item_ids: Sequence[str]) -> builtins.list[str]:
        """Link 1..100 work items to this initiative; returns confirmed links,
        including already-linked work items."""
        return self._bridge(key="add", ids=work_item_ids, slug=slug, initiative_id=initiative)

    def remove(
        self, slug: str, initiative: str, work_item_ids: Sequence[str]
    ) -> builtins.list[str]:
        """Unlink 1..100 work items from this initiative; returns the ids
        actually removed."""
        return self._bridge(key="remove", ids=work_item_ids, slug=slug, initiative_id=initiative)
