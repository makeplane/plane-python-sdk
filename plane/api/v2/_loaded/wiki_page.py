"""A fetched wiki page row that is also the place its labels live."""

from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar, cast

from ....models.v2.pages import Page
from .._kernel.loaded import Loaded, Owned, bind2

if TYPE_CHECKING:
    from ..page_labels import PageLabels
    from ..pages import WikiPages

    class _OwnedPageLabels(Owned["PageLabels"]):
        """Only the per-page verbs, with `slug` and `page` already supplied --
        `PageLabels`' catalog CRUD takes just `slug`, one id short of what this view
        binds. Reach the catalog through `ws.wiki.pages.labels` instead."""

        list_attached = staticmethod(bind2(PageLabels.list_attached))
        add = staticmethod(bind2(PageLabels.add))
        remove = staticmethod(bind2(PageLabels.remove))


class LoadedWikiPage(Loaded, Page):
    """A wiki page row that is also the place its labels live."""

    model_config = {**Page.model_config, "arbitrary_types_allowed": True}

    unselectable: ClassVar[frozenset[str]] = frozenset({"removed_markup"})

    if TYPE_CHECKING:
        # Type-checker-only declaration; `WikiPages._load` sets it with
        # `object.__setattr__`. A runtime annotation would become a pydantic
        # private attribute.
        _resources: WikiPages

    @property
    def labels(self) -> _OwnedPageLabels:
        return cast("_OwnedPageLabels", Owned(self._resources.labels, self._ids, self._id_names))
