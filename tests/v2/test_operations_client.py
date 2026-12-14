"""Transport contracts for the schema-generated operations namespace."""

from __future__ import annotations

import json
from urllib.parse import parse_qs, urlsplit

import pytest
import responses

from plane import PlaneClient
from plane.api.v2 import PlaneAPIError

BASE = "https://api.example.com/api/v2"
WORKSPACE = f"{BASE}/workspaces/acme"


@pytest.fixture
def operations():
    return PlaneClient(base_url="https://api.example.com", api_key="test-key").v2.operations


@responses.activate
def test_operations_preserve_cursor_page_and_encode_collection_query(operations):
    body = {
        "data": [{"id": "audience-1"}],
        "pagination": {"style": "cursor"},
        "next_cursor": "next",
    }
    responses.get(f"{WORKSPACE}/audiences/", json=body)

    assert (
        operations.audiences_list("acme", fields=["id"], paginate="cursor", per_page=1, count=False)
        == body
    )
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "fields": ["id"],
        "paginate": ["cursor"],
        "per_page": ["1"],
        "count": ["false"],
    }


@responses.activate
def test_operations_reject_unknown_projection_before_transport(operations):
    with pytest.raises(ValueError, match="Unknown field"):
        operations.audiences_list("acme", fields=["legacy-only"])
    assert not responses.calls


@responses.activate
def test_operations_send_one_bulk_post_with_explicit_zero_and_false(operations):
    route = f"{WORKSPACE}/labels/bulk-create/"
    payload = {
        "all_or_none": False,
        "items": [{"name": "Inbox", "sort_order": 0}, {"name": "Backlog"}],
    }
    results = {
        "succeeded": 2,
        "failed": 0,
        "results": [{"index": 0, "id": "a"}, {"index": 1, "id": "b"}],
    }
    responses.post(route, json=results)

    assert operations.workspace_labels_bulk_create("acme", data=payload) == results
    assert len(responses.calls) == 1
    assert json.loads(responses.calls[0].request.body) == payload


@responses.activate
def test_operations_encode_path_ids_and_preserve_null(operations):
    url = f"{WORKSPACE}/labels/a%2Fb/"
    responses.patch(url, json={"id": "a/b", "parent_id": None})

    assert operations.workspace_labels_partial_update("acme", "a/b", data={"parent_id": None}) == {
        "id": "a/b",
        "parent_id": None,
    }
    assert json.loads(responses.calls[0].request.body) == {"parent_id": None}


@responses.activate
def test_operations_keep_plane_refusals_and_void_responses(operations):
    url = f"{WORKSPACE}/notifications/n1/read/"
    responses.delete(url, status=403, json={"code": "forbidden", "detail": "Denied"})
    responses.delete(url, status=204)

    with pytest.raises(PlaneAPIError) as denied:
        operations.notifications_mark_unread("acme", "n1")
    assert (denied.value.status_code, denied.value.code) == (403, "forbidden")
    assert operations.notifications_mark_unread("acme", "n1") is None


@responses.activate
def test_operations_read_signed_redirect_without_contacting_storage(operations):
    url = f"{WORKSPACE}/pages/page/attachments/file/download/"
    storage = "https://storage.example.test/asset?signature=test"
    responses.get(url, status=302, headers={"Location": storage})

    assert operations.workspace_page_attachments_download("acme", "page", "file") == storage
    assert len(responses.calls) == 1
    assert responses.calls[0].request.headers["X-API-Key"] == "test-key"


def test_every_generated_operation_is_callable_and_uses_the_shared_transport(
    operations, monkeypatch
):
    import inspect
    import re
    from unittest.mock import Mock

    send = Mock()
    redirect = Mock()
    monkeypatch.setattr(operations.transport, "request", send)
    monkeypatch.setattr(operations.transport, "get_redirect_location", redirect)

    for name, template in operations.extra_paths.items():
        method = getattr(operations, name)
        ids = dict.fromkeys(re.findall(r"{(\w+)}", template), "value/one")
        kwargs = {
            param.name: {} if param.name == "data" else "value"
            for param in inspect.signature(method).parameters.values()
            if param.kind == param.KEYWORD_ONLY and param.default is param.empty
        }
        method(*ids.values(), **kwargs)
        path = template.format_map(dict.fromkeys(ids, "value%2Fone"))
        if redirect.called:
            redirect.assert_called_once_with(path)
            send.assert_not_called()
        else:
            send.assert_called_once()
            assert send.call_args.args[1] == path
        send.reset_mock()
        redirect.reset_mock()
