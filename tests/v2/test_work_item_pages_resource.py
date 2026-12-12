import json
from urllib.parse import parse_qs, urlsplit

import responses

from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.work_items.pages import WorkItemPages
from plane.models.v2.work_item_pages import CreateWorkItemPage


@responses.activate
def test_list_create_and_delete_address_links(config):
    links = WorkItemPages(V2Transport(config))
    url = "https://api.example.com/api/v2/workspaces/acme/projects/ENG/work-items/item-1/pages/"
    row = {
        "id": "link-1",
        "page_id": "page-1",
        "work_item_id": "item-1",
        "project_id": "project-1",
        "workspace_id": "workspace-1",
        "page": {"id": "page-1", "name": "Design"},
    }
    responses.get(url, json={"data": [row], "pagination": {"style": "offset"}})
    responses.post(url, json=row, status=201)
    responses.delete(url + "link-1/", status=204)
    listed = links.list("acme", "ENG", "item-1", expand=("page",), offset=200, per_page=200)
    attached = links.create(
        "acme", "ENG", "item-1", CreateWorkItemPage(page_id="page-1"), expand=("page",)
    )
    assert listed.data == [attached]
    assert attached.id != attached.page.id
    assert links.delete("acme", "ENG", "item-1", attached.id) is None
    assert [call.request.method for call in responses.calls] == ["GET", "POST", "DELETE"]
    assert parse_qs(urlsplit(responses.calls[0].request.url).query) == {
        "expand": ["page"],
        "offset": ["200"],
        "per_page": ["200"],
    }
    assert parse_qs(urlsplit(responses.calls[1].request.url).query) == {"expand": ["page"]}
    assert json.loads(responses.calls[1].request.body) == {"page_id": "page-1"}
