"""Offline coverage for `PageLabels`: the workspace catalog at `.../pages/labels/` and
the per-page verbs at `.../pages/{page}/labels/`, reached directly and from a fetched
wiki page row."""

import json

import pytest
import responses

from plane.api.v2 import LoadedWikiPage
from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.pages import WikiPages
from plane.config import Configuration
from plane.models.v2.pages import CreatePageLabel, PageLabel, UpdatePageLabel

PAGES = "https://api.example.com/api/v2/workspaces/acme/pages"
CATALOG = f"{PAGES}/labels"


@pytest.fixture
def pages(config: Configuration) -> WikiPages:
    return WikiPages(V2Transport(config))


@responses.activate
def test_catalog_crud_hits_the_workspace_catalog(pages: WikiPages) -> None:
    label = {"id": "l1", "name": "Spec", "color": "#3b82f6"}
    responses.get(f"{CATALOG}/", json={"data": [label], "pagination": {"style": "offset"}})
    responses.post(f"{CATALOG}/", json=label, status=201)
    responses.get(f"{CATALOG}/l1/", json=label)
    responses.patch(f"{CATALOG}/l1/", json={**label, "name": "Specs"})
    responses.delete(f"{CATALOG}/l1/", status=204)

    assert pages.labels.list("acme", search="sp").data[0].name == "Spec"
    created = pages.labels.create("acme", CreatePageLabel(name="Spec", color="#3b82f6"))
    assert isinstance(created, PageLabel)
    assert pages.labels.retrieve("acme", "l1").color == "#3b82f6"
    assert pages.labels.update("acme", "l1", UpdatePageLabel(name="Specs")).name == "Specs"
    assert pages.labels.delete("acme", "l1") is None

    assert "search=sp" in responses.calls[0].request.url
    assert json.loads(responses.calls[1].request.body) == {"name": "Spec", "color": "#3b82f6"}
    assert json.loads(responses.calls[3].request.body) == {"name": "Specs"}


@responses.activate
def test_find_by_name_filters_server_side(pages: WikiPages) -> None:
    responses.get(
        f"{CATALOG}/",
        json={"data": [{"id": "l1", "name": "Spec"}], "pagination": {"style": "offset"}},
    )

    assert pages.labels.find_by_name("acme", "spec").id == "l1"
    assert "name=spec" in responses.calls[0].request.url


@responses.activate
def test_add_and_remove_post_to_the_page(pages: WikiPages) -> None:
    responses.post(f"{PAGES}/p1/labels/", json={"added": ["l1"], "removed": []})
    responses.post(f"{PAGES}/p1/labels/", json={"added": [], "removed": ["l1"]})

    assert pages.labels.add("acme", "p1", ["l1"]) == ["l1"]
    assert pages.labels.remove("acme", "p1", ["l1"]) == ["l1"]
    assert json.loads(responses.calls[0].request.body) == {"add": ["l1"]}
    assert json.loads(responses.calls[1].request.body) == {"remove": ["l1"]}


def test_bridge_rejects_empty_or_oversized_ids(pages: WikiPages) -> None:
    with pytest.raises(ValueError):
        pages.labels.add("acme", "p1", [])
    with pytest.raises(ValueError):
        pages.labels.remove("acme", "p1", [f"l{i}" for i in range(101)])


@responses.activate
def test_list_attached_reads_the_pages_labels(pages: WikiPages) -> None:
    responses.get(
        f"{PAGES}/p1/labels/",
        json={"data": [{"id": "l1", "name": "Spec"}], "pagination": {"style": "offset"}},
    )

    page = pages.labels.list_attached("acme", "p1", fields=["id", "name"], per_page=10)

    assert [row.id for row in page.data] == ["l1"]
    assert "fields=id%2Cname" in responses.calls[0].request.url
    assert "per_page=10" in responses.calls[0].request.url


def test_list_attached_validates_fields_against_its_own_operation(pages: WikiPages) -> None:
    with pytest.raises(ValueError, match="bogus"):
        pages.labels.list_attached("acme", "p1", fields=["bogus"])  # type: ignore[list-item]


@responses.activate
def test_a_fetched_wiki_page_reaches_its_labels(pages: WikiPages) -> None:
    responses.get(f"{PAGES}/p1/", json={"id": "p1", "name": "Runbook"})
    responses.get(f"{PAGES}/p1/labels/", json={"data": [], "pagination": {"style": "offset"}})
    responses.post(f"{PAGES}/p1/labels/", json={"added": ["l1"], "removed": []})

    page = pages.retrieve("acme", "p1")

    assert isinstance(page, LoadedWikiPage)
    assert page.labels.list_attached().data == []
    assert page.labels.add(["l1"]) == ["l1"]
    assert responses.calls[2].request.url == f"{PAGES}/p1/labels/"
