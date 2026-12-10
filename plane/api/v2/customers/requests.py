"""Customer requests and request-scoped work item links (api_v2)."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from typing_extensions import Unpack

from ....models.v2.customers import (
    CreateCustomerRequest,
    CustomerRequest,
    CustomerWorkItemManageRequest,
    CustomerWorkItemManageResponse,
    UpdateCustomerRequest,
)
from .._generated.constants import (
    CustomerRequestsCreateField,
    CustomerRequestsListField,
    CustomerRequestsListFilters,
    CustomerRequestsListOrderBy,
    CustomerRequestsPartialUpdateField,
    CustomerRequestsRetrieveField,
)
from .._kernel.pagination import Page, PaginateStyle
from .._kernel.resource import V2Resource


class CustomerRequests(V2Resource[CustomerRequest, CreateCustomerRequest, UpdateCustomerRequest]):
    path = "/workspaces/{slug}/customers/{customer_id}/requests/"
    model = CustomerRequest
    extra_paths = {"manage_work_items": f"{path}{{request_id}}/work-items/"}
    operations = {
        "list": "customer_requests_list",
        "retrieve": "customer_requests_retrieve",
        "create": "customer_requests_create",
        "update": "customer_requests_partial_update",
        "delete": "customer_requests_destroy",
        "manage_work_items": "customer_requests_work_items_manage",
    }

    def list(
        self,
        slug: str,
        customer: str,
        *,
        fields: Sequence[CustomerRequestsListField] | None = None,
        order_by: CustomerRequestsListOrderBy | None = None,
        per_page: int | None = None,
        offset: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        count: bool | None = None,
        **filters: Unpack[CustomerRequestsListFilters],
    ) -> Page[CustomerRequest]:
        """One page of requests raised by a customer."""
        return self._list(
            params={
                "fields": fields,
                "order_by": order_by,
                "per_page": per_page,
                "offset": offset,
                "paginate": paginate,
                "cursor": cursor,
                "count": count,
                **filters,
            },
            slug=slug,
            customer_id=customer,
        )

    def iterate(
        self,
        slug: str,
        customer: str,
        *,
        fields: Sequence[CustomerRequestsListField] | None = None,
        order_by: CustomerRequestsListOrderBy | None = None,
        per_page: int | None = None,
        paginate: PaginateStyle | None = None,
        cursor: str | None = None,
        **filters: Unpack[CustomerRequestsListFilters],
    ) -> Iterator[CustomerRequest]:
        """Every request raised by a customer, following pages automatically."""
        return self._iter(
            params={
                "fields": fields,
                "order_by": order_by,
                "per_page": per_page,
                "paginate": paginate,
                "cursor": cursor,
                **filters,
            },
            slug=slug,
            customer_id=customer,
        )

    def retrieve(
        self,
        slug: str,
        customer: str,
        request: str,
        *,
        fields: Sequence[CustomerRequestsRetrieveField] | None = None,
    ) -> CustomerRequest:
        return self._retrieve(
            pk=request, params={"fields": fields}, slug=slug, customer_id=customer
        )

    def create(
        self,
        slug: str,
        customer: str,
        data: CreateCustomerRequest,
        *,
        fields: Sequence[CustomerRequestsCreateField] | None = None,
    ) -> CustomerRequest:
        return self._create(data, params={"fields": fields}, slug=slug, customer_id=customer)

    def update(
        self,
        slug: str,
        customer: str,
        request: str,
        data: UpdateCustomerRequest,
        *,
        fields: Sequence[CustomerRequestsPartialUpdateField] | None = None,
    ) -> CustomerRequest:
        return self._update(
            data,
            pk=request,
            params={"fields": fields},
            slug=slug,
            customer_id=customer,
        )

    def manage_work_items(
        self, slug: str, customer: str, request: str, data: CustomerWorkItemManageRequest
    ) -> CustomerWorkItemManageResponse:
        """Atomically add or remove eligible links and return the IDs that changed."""
        payload = self.transport.request(
            "POST",
            self.url_for("manage_work_items", slug=slug, customer_id=customer, request_id=request),
            json=data.model_dump(mode="json", exclude_none=True),
        )
        return CustomerWorkItemManageResponse.model_validate(payload)

    def delete(self, slug: str, customer: str, request: str) -> None:
        return self._delete(pk=request, slug=slug, customer_id=customer)
