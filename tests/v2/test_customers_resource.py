"""Offline coverage for `Customers`: CRUD, `upsert`, the `requests` sub-resource, dict-shaped
`property_values`, and the `.work_items` membership bridge (`add`/`remove`)."""

from __future__ import annotations

import json

import pytest
import responses
from pydantic import ValidationError

from plane.api.v2 import PlaneAPIError
from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.customers import Customers
from plane.config import Configuration
from plane.models.v2.customers import (
    CreateCustomer,
    CreateCustomerPropertyValues,
    CreateCustomerRequest,
    CustomerWorkItemManageRequest,
    UpdateCustomer,
    UpdateCustomerRequest,
)

BASE = "https://api.example.com/api/v2/workspaces/acme/customers"


@pytest.fixture
def customers(config: Configuration) -> Customers:
    return Customers(V2Transport(config))


@responses.activate
def test_list_customers_is_workspace_scoped_not_project_scoped(customers: Customers) -> None:
    responses.get(
        f"{BASE}/",
        json={
            "data": [{"id": "cu1", "name": "Acme Inc"}],
            "pagination": {"style": "offset"},
            "total_count": 1,
        },
    )

    page = customers.list("acme")

    assert page.data[0].name == "Acme Inc"
    assert responses.calls[0].request.url == f"{BASE}/"


@responses.activate
def test_create_then_patch_then_delete_customer(customers: Customers) -> None:
    responses.post(f"{BASE}/", json={"id": "cu1", "name": "Acme Inc"}, status=201)
    responses.patch(f"{BASE}/cu1/", json={"id": "cu1", "stage": "onboarding"})
    responses.delete(f"{BASE}/cu1/", status=204)

    created = customers.create("acme", CreateCustomer(name="Acme Inc"))
    updated = customers.update("acme", created.id, UpdateCustomer(stage="onboarding"))

    assert updated.stage == "onboarding"
    assert customers.delete("acme", "cu1") is None
    assert responses.calls[0].request.url == f"{BASE}/"
    assert responses.calls[1].request.url == f"{BASE}/cu1/"
    assert responses.calls[2].request.url == f"{BASE}/cu1/"


@responses.activate
def test_delete_customer_by_external_reference_is_one_delete(customers: Customers) -> None:
    responses.delete(
        f"{BASE}/by-external-reference/",
        match=[
            responses.matchers.query_param_matcher(
                {"external_source": "ERP & CRM", "external_id": "12/3"}
            )
        ],
        status=204,
    )

    assert (
        customers.delete_by_external_reference(
            "acme", external_source="ERP & CRM", external_id="12/3"
        )
        is None
    )
    assert len(responses.calls) == 1


@responses.activate
def test_upsert_customer(customers: Customers) -> None:
    responses.post(f"{BASE}/upsert/", json={"id": "cu1", "name": "Acme Inc"})

    assert customers.upsert("acme", CreateCustomer(name="Acme Inc")).id == "cu1"
    assert responses.calls[0].request.url == f"{BASE}/upsert/"


@responses.activate
def test_find_customer_by_name(customers: Customers) -> None:
    responses.get(
        f"{BASE}/",
        json={"data": [{"id": "cu1", "name": "Acme Inc"}], "pagination": {"style": "offset"}},
    )

    assert customers.find_by_name("acme", "Acme Inc").id == "cu1"


@responses.activate
def test_list_customer_work_items_sends_child_search_and_parses_pages(customers: Customers) -> None:
    responses.get(
        f"{BASE}/cu1/work-items/",
        match=[
            responses.matchers.query_param_matcher(
                {"customer_request_id": "req", "work_item_search": "ENG-12", "paginate": "cursor"}
            )
        ],
        json={
            "data": [{"id": "wi-1", "identifier": "ENG-12"}],
            "pagination": {"style": "cursor"},
            "work_item_search_applied": True,
        },
    )
    page = customers.work_items.list(
        "acme", "cu1", customer_request_id="req", work_item_search="ENG-12", paginate="cursor"
    )
    assert [item.identifier for item in page.data] == ["ENG-12"]
    assert page.model_extra == {"work_item_search_applied": True}
    assert len(responses.calls) == 1


@responses.activate
def test_work_items_add_sends_add_body_and_returns_added(customers: Customers) -> None:
    responses.post(
        f"{BASE}/cu1/work-items/",
        json={"added": ["wi-1"], "removed": []},
    )

    result = customers.work_items.add("acme", "cu1", ["wi-1"])

    assert result == ["wi-1"]
    body = json.loads(responses.calls[0].request.body)
    assert body == {"add": ["wi-1"]}
    assert responses.calls[0].request.url == f"{BASE}/cu1/work-items/"


@responses.activate
def test_work_items_remove_sends_remove_body_and_returns_removed(customers: Customers) -> None:
    responses.post(
        f"{BASE}/cu1/work-items/",
        json={"added": [], "removed": ["wi-2"]},
    )

    result = customers.work_items.remove("acme", "cu1", ["wi-2"])

    assert result == ["wi-2"]
    body = json.loads(responses.calls[0].request.body)
    assert body == {"remove": ["wi-2"]}
    assert responses.calls[0].request.url == f"{BASE}/cu1/work-items/"


@responses.activate
def test_work_items_bridge_rejects_empty_ids(customers: Customers) -> None:
    with pytest.raises(ValueError):
        customers.work_items.add("acme", "cu1", [])
    with pytest.raises(ValueError):
        customers.work_items.remove("acme", "cu1", [])

    assert len(responses.calls) == 0


@responses.activate
def test_work_items_manage_posts_both_sides_and_returns_affected_ids(customers: Customers) -> None:
    url = f"{BASE}/cu1/work-items/"
    responses.post(url, json={"added": ["new"], "removed": ["direct"]})

    result = customers.work_items.manage(
        "acme",
        "cu1",
        CustomerWorkItemManageRequest(add=["new", "unknown"], remove=["direct", "request"]),
    )

    assert result.model_dump() == {"added": ["new"], "removed": ["direct"]}
    [call] = responses.calls
    assert (call.request.method, call.request.url) == ("POST", url)
    assert json.loads(call.request.body) == {
        "add": ["new", "unknown"],
        "remove": ["direct", "request"],
    }


@responses.activate
def test_customer_request_manage_work_items_posts_one_atomic_delta(customers: Customers) -> None:
    responses.get(f"{BASE}/cu1/", json={"id": "cu1", "name": "Acme Inc"})
    url = f"{BASE}/cu1/requests/cr1/work-items/"
    responses.post(url, json={"added": ["new"], "removed": ["old"]})

    customer = customers.retrieve("acme", "cu1")
    result = customer.requests.manage_work_items(
        "cr1", CustomerWorkItemManageRequest(add=["new"], remove=["old"])
    )

    assert result.model_dump() == {"added": ["new"], "removed": ["old"]}
    _, call = responses.calls
    assert (call.request.method, call.request.url) == ("POST", url)
    assert json.loads(call.request.body) == {"add": ["new"], "remove": ["old"]}


@pytest.mark.parametrize(
    "action, tail",
    [
        ("add", ""),
        ("remove", ""),
        ("manage", ""),
        ("manage_all_links", "all-links/"),
        ("manage_work_items", None),
    ],
)
@responses.activate
def test_customer_bridges_send_101_ids_in_one_post(customers, action, tail):
    ids = [f"wi-{i}" for i in range(101)]
    side = "add" if action == "add" else "remove"
    payload = {side: ids}
    url = (
        f"{BASE}/cu1/requests/cr1/work-items/" if tail is None else f"{BASE}/cu1/work-items/{tail}"
    )
    responses.post(url, json={"added": [], "removed": []})
    if action in {"add", "remove"}:
        getattr(customers.work_items, action)("acme", "cu1", ids)
    elif tail is None:
        customers.requests.manage_work_items(
            "acme", "cu1", "cr1", CustomerWorkItemManageRequest(**payload)
        )
    else:
        getattr(customers.work_items, action)(
            "acme", "cu1", CustomerWorkItemManageRequest(**payload)
        )
    (call,) = responses.calls
    assert (call.request.method, call.request.url) == ("POST", url)
    assert json.loads(call.request.body) == payload


@responses.activate
def test_work_items_manage_preserves_api_error(customers: Customers) -> None:
    responses.post(
        f"{BASE}/cu1/work-items/",
        status=403,
        json={"status": 403, "code": "forbidden", "detail": "Permission denied."},
    )

    with pytest.raises(PlaneAPIError) as error:
        customers.work_items.manage("acme", "cu1", CustomerWorkItemManageRequest(remove=["direct"]))

    assert (error.value.status, error.value.code) == (403, "forbidden")
    [call] = responses.calls
    assert json.loads(call.request.body) == {"remove": ["direct"]}


@responses.activate
def test_work_items_manage_rejects_an_incomplete_response(customers: Customers) -> None:
    responses.post(f"{BASE}/cu1/work-items/", json={"added": []})

    with pytest.raises(ValidationError, match="removed"):
        customers.work_items.manage("acme", "cu1", CustomerWorkItemManageRequest(remove=["direct"]))


# -- Nested: requests -------------------------------------------------------------


@responses.activate
def test_customer_requests_crud(customers: Customers) -> None:
    responses.get(
        f"{BASE}/cu1/requests/",
        json={"data": [{"id": "cr1", "name": "Need SSO"}], "pagination": {"style": "offset"}},
    )
    responses.post(f"{BASE}/cu1/requests/", json={"id": "cr1", "name": "Need SSO"}, status=201)
    responses.get(f"{BASE}/cu1/requests/cr1/", json={"id": "cr1", "name": "Need SSO"})
    responses.patch(f"{BASE}/cu1/requests/cr1/", json={"id": "cr1", "name": "Need SSO + SCIM"})
    responses.delete(f"{BASE}/cu1/requests/cr1/", status=204)

    page = customers.requests.list("acme", "cu1")
    assert page.data[0].name == "Need SSO"
    assert responses.calls[0].request.url == f"{BASE}/cu1/requests/"

    created = customers.requests.create(
        "acme", "cu1", CreateCustomerRequest(name="Need SSO", work_item_ids=["wi-1"])
    )
    assert created.id == "cr1"
    assert responses.calls[1].request.url == f"{BASE}/cu1/requests/"
    body = json.loads(responses.calls[1].request.body)
    assert body == {"name": "Need SSO", "work_item_ids": ["wi-1"]}

    fetched = customers.requests.retrieve("acme", "cu1", "cr1")
    assert fetched.id == "cr1"
    assert responses.calls[2].request.url == f"{BASE}/cu1/requests/cr1/"

    updated = customers.requests.update(
        "acme", "cu1", "cr1", UpdateCustomerRequest(name="Need SSO + SCIM")
    )
    assert updated.name == "Need SSO + SCIM"
    assert responses.calls[3].request.url == f"{BASE}/cu1/requests/cr1/"

    assert customers.requests.delete("acme", "cu1", "cr1") is None
    assert responses.calls[4].request.url == f"{BASE}/cu1/requests/cr1/"


@responses.activate
def test_customer_requests_iterate_follows_pages(customers: Customers) -> None:
    responses.get(
        f"{BASE}/cu1/requests/",
        json={
            "data": [{"id": "cr1", "name": "Need SSO"}],
            "pagination": {"style": "offset"},
            "next": 1,
        },
    )
    responses.get(
        f"{BASE}/cu1/requests/",
        json={
            "data": [{"id": "cr2", "name": "Need SCIM"}],
            "pagination": {"style": "offset"},
        },
    )

    names = [row.name for row in customers.requests.iterate("acme", "cu1")]

    assert names == ["Need SSO", "Need SCIM"]


# -- Nested: property_values (dict-shaped, no pagination) ------------------------


@responses.activate
def test_property_values_list_returns_dynamic_mapping(customers: Customers) -> None:
    responses.get(
        f"{BASE}/cu1/property-values/",
        json={"prop-1": ["Enterprise"], "prop-2": ["true"]},
    )

    values = customers.property_values.list("acme", "cu1")

    assert values.model_dump() == {"prop-1": ["Enterprise"], "prop-2": ["true"]}
    assert responses.calls[0].request.url == f"{BASE}/cu1/property-values/"


@responses.activate
def test_property_values_create_bulk_sets_and_returns_none(customers: Customers) -> None:
    responses.post(f"{BASE}/cu1/property-values/", json=None, status=204)

    result = customers.property_values.create(
        "acme", "cu1", CreateCustomerPropertyValues(values={"prop-1": ["Enterprise"]})
    )

    assert result is None
    body = json.loads(responses.calls[0].request.body)
    assert body == {"values": {"prop-1": ["Enterprise"]}}
    assert responses.calls[0].request.url == f"{BASE}/cu1/property-values/"


@responses.activate
def test_manage_all_customer_links_uses_one_explicit_post(customers: Customers) -> None:
    from plane.models.v2.customers import CustomerWorkItemManageRequest

    responses.post(
        f"{BASE}/cu1/work-items/all-links/",
        match=[responses.matchers.json_params_matcher({"add": ["new"], "remove": ["old"]})],
        json={"added": ["new"], "removed": ["old"]},
    )
    result = customers.work_items.manage_all_links(
        "acme", "cu1", CustomerWorkItemManageRequest(add=["new"], remove=["old"])
    )
    assert result.added == ["new"] and result.removed == ["old"]
    assert len(responses.calls) == 1


@responses.activate
def test_name_upsert_uses_dedicated_route_and_sparse_payload(customers: Customers) -> None:
    responses.post(f"{BASE}/upsert-by-name/", json={"id": "cu1", "name": "Acme Inc"}, status=201)

    assert customers.upsert_by_name("acme", CreateCustomer(name="Acme Inc")).id == "cu1"
    assert len(responses.calls) == 1
    assert json.loads(responses.calls[0].request.body) == {"name": "Acme Inc"}


@responses.activate
@pytest.mark.parametrize("style", ["offset", "cursor"])
def test_customer_list_preserves_filter_confirmation_and_html(
    customers: Customers, style: str
) -> None:
    responses.get(
        f"{BASE}/",
        match=[
            responses.matchers.query_param_matcher(
                {"paginate": style, "name__icontains": "Acme", "fields": "all"}
            )
        ],
        json={
            "data": [
                {"id": "cu1", "description_html": "<p>Acme</p>"},
                {"id": "cu2", "description_html": ""},
                {"id": "cu3"},
            ],
            "pagination": {"style": style},
            "name_filter_applied": True,
        },
    )

    page = customers.list("acme", fields=("all",), paginate=style, **{"name__icontains": "Acme"})
    assert (page.model_extra or {})["name_filter_applied"] is True
    assert page.data[0].description_html == "<p>Acme</p>"
    assert page.data[1].description_html == ""
    assert "description_html" not in page.data[2].model_fields_set


@responses.activate
def test_name_upsert_accepts_the_documented_projection(customers: Customers) -> None:
    responses.post(
        f"{BASE}/upsert-by-name/",
        match=[responses.matchers.query_param_matcher({"fields": "name"})],
        json={"id": "cu1", "name": "Acme"},
    )
    assert (
        customers.upsert_by_name("acme", CreateCustomer(name="Acme"), fields=("name",)).name
        == "Acme"
    )


@responses.activate
def test_customer_work_item_listing_can_expand_and_skip_count(customers: Customers) -> None:
    responses.get(
        f"{BASE}/cu1/work-items/",
        match=[responses.matchers.query_param_matcher({"expand": "state", "count": "False"})],
        json={"data": [{"id": "wi1"}], "pagination": {"style": "offset"}},
    )
    page = customers.work_items.list("acme", "cu1", expand=("state",), count=False)
    assert page.data[0].id == "wi1"


@responses.activate
def test_property_values_list_scopes_one_definition(customers: Customers) -> None:
    url = f"{BASE}/cu1/property-values/"
    responses.get(
        url, json={}, match=[responses.matchers.query_param_matcher({"property_id": "prop-1"})]
    )

    assert customers.property_values.list("acme", "cu1", property_id="prop-1").model_dump() == {}
    assert len(responses.calls) == 1
