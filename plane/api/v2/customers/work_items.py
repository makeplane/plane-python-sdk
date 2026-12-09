"""Customer work-item membership bridge (api_v2)."""

from __future__ import annotations

import builtins
from collections.abc import Sequence

from ....models.v2.customers import CustomerWorkItemManageRequest, CustomerWorkItemManageResponse
from .._kernel.resource import V2Resource


class CustomerWorkItems(
    V2Resource[
        CustomerWorkItemManageResponse, CustomerWorkItemManageRequest, CustomerWorkItemManageRequest
    ]
):
    """Manage direct customer/work-item links through the v2 membership bridge."""

    path = "/workspaces/{slug}/customers/{customer_id}/work-items/"
    model = CustomerWorkItemManageResponse
    operations = {
        "bridge": "customers_work_items",
    }

    def manage(
        self, slug: str, customer: str, data: CustomerWorkItemManageRequest
    ) -> CustomerWorkItemManageResponse:
        """Add and remove direct links in one POST, returning the affected IDs."""
        payload = self.transport.request(
            "POST",
            self.url_for("bridge", slug=slug, customer_id=customer),
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return CustomerWorkItemManageResponse.model_validate(payload)

    def add(self, slug: str, customer: str, work_item_ids: Sequence[str]) -> builtins.list[str]:
        """Link 1..100 work items to this customer; returns the ids actually
        added."""
        return self._bridge(key="add", ids=work_item_ids, slug=slug, customer_id=customer)

    def remove(self, slug: str, customer: str, work_item_ids: Sequence[str]) -> builtins.list[str]:
        """Unlink 1..100 work items from this customer; returns the ids
        actually removed."""
        return self._bridge(key="remove", ids=work_item_ids, slug=slug, customer_id=customer)
