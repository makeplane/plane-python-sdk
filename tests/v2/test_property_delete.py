"""Property-definition deletes share the same force and error contract."""

import pytest
import responses
from responses import matchers

from plane import PlaneClient
from plane.api.v2 import PlaneAPIError


@pytest.fixture(params=("project", "workspace", "customer"))
def definition(request):
    workspace = PlaneClient(api_key="secret", base_url="https://api.example.com").v2.workspaces
    base = "https://api.example.com/api/v2/workspaces/acme"
    if request.param == "project":
        return (
            workspace.projects.work_item_properties.delete,
            ("acme", "ENG", "p1"),
            f"{base}/projects/ENG/work-item-properties/p1/",
        )
    if request.param == "workspace":
        return (
            workspace.work_item_properties.delete,
            ("acme", "p1"),
            f"{base}/work-item-properties/p1/",
        )
    return workspace.customer_properties.delete, ("acme", "p1"), f"{base}/customer-properties/p1/"


@pytest.mark.parametrize(
    ("arguments", "query"),
    [({}, ""), ({"force": False}, "?force=false"), ({"force": True}, "?force=true")],
)
@responses.activate
def test_delete_serializes_exact_query(definition, arguments, query):
    delete, ids, url = definition
    request = responses.delete(
        url, status=204, match=[matchers.query_string_matcher(query.lstrip("?"))]
    )
    assert delete(*ids, **arguments) is None
    assert request.call_count == 1
    assert responses.calls[0].request.url == url + query


@pytest.mark.parametrize(("status", "code"), [(409, "conflict"), (403, "permission_denied")])
@responses.activate
def test_delete_preserves_problem_details(definition, status, code):
    delete, ids, url = definition
    problem = {
        "status": status,
        "type": f"https://api.example.com/problems/{code}",
        "code": code,
        "detail": "Definition is in use." if status == 409 else "Permission denied.",
    }
    request = responses.delete(url, status=status, json=problem)
    with pytest.raises(PlaneAPIError) as exc_info:
        delete(*ids, force=status == 403)
    assert exc_info.value.status == status
    assert exc_info.value.code == code
    assert exc_info.value.detail == problem["detail"]
    assert exc_info.value.response == problem
    assert request.call_count == 1
