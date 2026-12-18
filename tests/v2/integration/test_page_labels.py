"""`PageLabels` (`ws.wiki.pages.labels`) against a real server: the workspace catalog
at `.../pages/labels/` and the per-page `{add, remove}` bridge at
`.../pages/{page}/labels/`. Catalog writes need a workspace-admin key, and every
route answers 402 while the workspace's `PAGE_LABELS` feature is off -- that is the
server lacking the capability, so it skips through `skip_absent_capability`."""

from __future__ import annotations

import uuid
from collections.abc import Iterator
from datetime import datetime, timezone

import pytest

from plane.api.v2 import LoadedWikiPage, PlaneAPIError
from plane.api.v2.pages import WikiPages
from plane.client import PlaneClient
from plane.models.v2.pages import (
    CreatePage,
    CreatePageLabel,
    PageLabel,
    UpdatePage,
    UpdatePageLabel,
)

from ._guard import skip_absent_capability
from .helpers import unique_name


@pytest.fixture
def pages(client: PlaneClient) -> WikiPages:
    return client.v2.workspaces.wiki.pages


def _create_label(pages: WikiPages, workspace_slug: str) -> PageLabel:
    try:
        return pages.labels.create(
            workspace_slug, CreatePageLabel(name=unique_name("plabel"), color="#3b82f6")
        )
    except PlaneAPIError as exc:
        if exc.status == 402:
            skip_absent_capability("PAGE_LABELS is off for this workspace (402)")
        raise


@pytest.fixture
def label(pages: WikiPages, workspace_slug: str) -> Iterator[PageLabel]:
    created = _create_label(pages, workspace_slug)
    yield created
    pages.labels.delete(workspace_slug, created.id)


@pytest.fixture
def wiki_page(pages: WikiPages, workspace_slug: str) -> Iterator[LoadedWikiPage]:
    created = pages.create(workspace_slug, CreatePage(name=unique_name("labelled-page")))
    yield created
    # `is_locked=False` rides along: a locked page refuses any PATCH that omits it.
    pages.update(
        workspace_slug,
        created.id,
        UpdatePage(archived_at=datetime.now(timezone.utc), is_locked=False),
    )
    pages.delete(workspace_slug, created.id)


class TestCatalog:
    def test_create_retrieve_update_and_list(
        self, pages: WikiPages, workspace_slug: str, label: PageLabel
    ) -> None:
        assert label.color == "#3b82f6"
        assert label.workspace_id
        assert label.sort_order is not None  # server-assigned on create

        assert pages.labels.retrieve(workspace_slug, label.id).name == label.name

        new_name = unique_name("plabel-renamed")
        sparse = pages.labels.update(
            workspace_slug, label.id, UpdatePageLabel(name=new_name), fields=["id", "name"]
        )
        assert (sparse.id, sparse.name, sparse.color) == (label.id, new_name, None)

        listed = pages.labels.list(workspace_slug, name=new_name).data
        assert [row.id for row in listed] == [label.id]

    def test_find_by_name_is_case_insensitive(
        self, pages: WikiPages, workspace_slug: str, label: PageLabel
    ) -> None:
        assert label.name is not None
        assert pages.labels.find_by_name(workspace_slug, label.name.upper()).id == label.id

    def test_duplicate_name_is_409(
        self, pages: WikiPages, workspace_slug: str, label: PageLabel
    ) -> None:
        assert label.name is not None
        with pytest.raises(PlaneAPIError) as exc_info:
            pages.labels.create(workspace_slug, CreatePageLabel(name=label.name))
        assert exc_info.value.status == 409

    def test_delete_then_retrieve_404s(self, pages: WikiPages, workspace_slug: str) -> None:
        created = _create_label(pages, workspace_slug)
        pages.labels.delete(workspace_slug, created.id)
        with pytest.raises(PlaneAPIError) as exc_info:
            pages.labels.retrieve(workspace_slug, created.id)
        assert exc_info.value.status == 404


class TestPerPage:
    def test_add_list_attached_remove(
        self, pages: WikiPages, workspace_slug: str, label: PageLabel, wiki_page: LoadedWikiPage
    ) -> None:
        assert pages.labels.add(workspace_slug, wiki_page.id, [label.id]) == [label.id]
        # Adding again is not an error: the id is reported as on the page.
        assert pages.labels.add(workspace_slug, wiki_page.id, [label.id]) == [label.id]

        attached = pages.labels.list_attached(workspace_slug, wiki_page.id)
        assert [row.id for row in attached.data] == [label.id]
        assert attached.data[0].name == label.name

        assert pages.labels.remove(workspace_slug, wiki_page.id, [label.id]) == [label.id]
        assert pages.labels.list_attached(workspace_slug, wiki_page.id).data == []

    def test_a_fetched_page_reaches_its_labels(
        self, pages: WikiPages, workspace_slug: str, label: PageLabel, wiki_page: LoadedWikiPage
    ) -> None:
        fetched = pages.retrieve(workspace_slug, wiki_page.id)
        assert isinstance(fetched, LoadedWikiPage)

        assert fetched.labels.add([label.id]) == [label.id]
        assert [row.id for row in fetched.labels.list_attached().data] == [label.id]
        assert wiki_page.labels.remove([label.id]) == [label.id]

    def test_unknown_label_id_is_400_and_writes_nothing(
        self, pages: WikiPages, workspace_slug: str, label: PageLabel, wiki_page: LoadedWikiPage
    ) -> None:
        with pytest.raises(PlaneAPIError) as exc_info:
            wiki_page.labels.add([label.id, str(uuid.uuid4())])
        assert exc_info.value.status == 400
        assert wiki_page.labels.list_attached().data == []

    def test_locked_page_is_400(
        self, pages: WikiPages, workspace_slug: str, label: PageLabel, wiki_page: LoadedWikiPage
    ) -> None:
        pages.update(workspace_slug, wiki_page.id, UpdatePage(is_locked=True))
        with pytest.raises(PlaneAPIError) as exc_info:
            wiki_page.labels.add([label.id])
        assert exc_info.value.status == 400
