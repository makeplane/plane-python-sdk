"""Customer work-item membership bridge (api_v2)."""

from __future__ import annotations

import builtins
from collections.abc import Sequence

from ....models.v2.customers import CustomerWorkItemManageRequest, CustomerWorkItemManageResponse
from ....models.v2.work_items import WorkItem
from .._generated.constants import CustomersWorkItemsListField
from .._kernel.pagination import Page, PaginateStyle, parse_page
from .._kernel.resource import BRIDGE_MAX_IDS, V2Resource
from .._kernel.transport import V2Transport


def _manage_customer_work_items(
    transport: V2Transport, url: str, data: CustomerWorkItemManageRequest
) -> CustomerWorkItemManageResponse:
    for side, ids in (("add", data.add), ("remove", data.remove)):
        if ids is not None and len(ids) > BRIDGE_MAX_IDS:
            raise ValueError(f"At most {BRIDGE_MAX_IDS} ids for {side} (received {len(ids)}).")
    payload = transport.request("POST", url, json=data.model_dump(mode="json", exclude_none=True))
    return CustomerWorkItemManageResponse.model_validate(payload)


class CustomerWorkItems(
    V2Resource[
        CustomerWorkItemManageResponse, CustomerWorkItemManageRequest, CustomerWorkItemManageRequest
    ]
):
    """Manage direct customer/work-item links through the v2 membership bridge."""

    path = "/workspaces/{slug}/customers/{customer_id}/work-items/"
    model = CustomerWorkItemManageResponse
    extra_paths = {"manage_all_links": f"{path}all-links/"}
    operations = {
        "list": "customers_work_items_list",
        "bridge": "customers_work_items",
        "manage_all_links": "customers_work_items_manage_all_links",
    }

    def list(
        self,
        slug: str,
        customer: str,
        *,
        customer_request_id: str | None = None,
        work_item_search: str | None = None,
        fields: Sequence[CustomersWorkItemsListField] | None = None,
        expand: Sequence[str] | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        offset: int | None = None,
        count: bool | None = None,
    ) -> Page[WorkItem]:
        """List one page of visible work items linked to the customer or a customer request."""
        payload = self._custom_request(
            "list",
            method="GET",
            params={
                "customer_request_id": customer_request_id,
                "work_item_search": work_item_search,
                "fields": fields,
                "expand": expand,
                "per_page": per_page,
                "paginate": paginate,
                "cursor": cursor,
                "offset": offset,
                "count": count,
            },
            slug=slug,
            customer_id=customer,
        )
        return parse_page(payload, WorkItem)

    def manage(
        self, slug: str, customer: str, data: CustomerWorkItemManageRequest
    ) -> CustomerWorkItemManageResponse:
        """Add and remove direct links in one POST, returning the affected IDs."""
        return _manage_customer_work_items(
            self.transport, self.url_for("bridge", slug=slug, customer_id=customer), data
        )

    def manage_all_links(
        self, slug: str, customer: str, data: CustomerWorkItemManageRequest
    ) -> CustomerWorkItemManageResponse:
        """Remove direct and request-backed links. Optional adds are direct."""
        if not data.remove:
            raise ValueError("At least one ID is required to remove all customer links.")
        return _manage_customer_work_items(
            self.transport, self.url_for("manage_all_links", slug=slug, customer_id=customer), data
        )

    def add(self, slug: str, customer: str, work_item_ids: Sequence[str]) -> builtins.list[str]:
        """Link 1..100 work items to this customer; returns the ids actually
        added."""
        return self._bridge(key="add", ids=work_item_ids, slug=slug, customer_id=customer)

    def remove(self, slug: str, customer: str, work_item_ids: Sequence[str]) -> builtins.list[str]:
        """Unlink 1..100 work items from this customer; returns the ids
        actually removed."""
        return self._bridge(key="remove", ids=work_item_ids, slug=slug, customer_id=customer)
