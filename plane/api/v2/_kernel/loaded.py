"""Rows that carry their data and know where they live (variant F)."""

from __future__ import annotations

import functools
import inspect
from collections.abc import Callable, Sequence
from typing import TYPE_CHECKING, Any, ClassVar, Concatenate, Generic, ParamSpec, TypeVar, cast

from pydantic import BaseModel

from .errors import FieldNotRequested
from .pagination import Page

TResource = TypeVar("TResource")
# Bounded by `BaseModel`, not `Loaded`: a loaded row is both, but `Page` needs the
# pydantic half and Python has no intersection type to say so.
TLoaded = TypeVar("TLoaded", bound=BaseModel)
P = ParamSpec("P")
R = TypeVar("R")


class Loaded:
    """Mixin over a pydantic row: absent fields raise instead of reading as `None`."""

    unselectable: ClassVar[frozenset[str]] = frozenset()
    """Fields the API adds to an answer on its own and refuses in `?fields=`, such as
    the `removed_markup` of a page create or update. The caller had no way to ask for
    one, so `fields=` does not hide one the server sent."""

    _ids: tuple[Any, ...]
    _id_names: tuple[str, ...]
    _present: frozenset[str]

    @classmethod
    def build(
        cls,
        row: BaseModel,
        ids: tuple[Any, ...],
        fields: Sequence[str] | str | None = None,
        names: tuple[str, ...] | None = None,
        expand: Sequence[str] | None = None,
    ) -> Any:
        # Presence is what the *server returned*, never what the caller asked for.
        # The API defers fields on collection reads even when no `fields=` was passed,
        # so deriving presence from the request would mark every field present and hand
        # back a silent `None` for one the response never carried. `model_fields_set` is
        # the response's own record of which keys actually arrived.
        returned = set(row.model_fields_set)
        if fields is not None:
            # `fields=` accepts the same two forms `encode_fields` does: a sequence of
            # names, or one comma-joined string (`"id,name"`). Left as a bare string,
            # `set(fields)` would iterate it character by character instead of
            # splitting it, marking every real field name absent.
            if isinstance(fields, str):
                requested = {part.strip() for part in fields.split(",") if part.strip()}
            else:
                requested = set(fields)
            # Expansions are additive to the sparse field selection.
            if "all" not in requested:
                expanded = expand.split(",") if isinstance(expand, str) else (expand or ())
                returned &= (
                    requested | {name.strip() for name in expanded} | {"id"} | cls.unselectable
                )
        # Read values straight off `row` rather than `row.model_dump()`: a dump
        # recursively flattens nested models (e.g. `Estimate.points:
        # list[EstimatePoint]`) into plain dicts, and `model_construct` below does
        # not re-validate, so a dumped nested value would stay a dict forever
        # instead of the model instance the caller expects.
        data = {key: getattr(row, key) for key in returned}
        obj = cls.model_construct(**data)  # type: ignore[attr-defined]
        # `model_construct` back-fills declared defaults, so a field the server never
        # sent would read as `None` and look like real data. Drop those, so reading one
        # reaches `__getattr__`.
        for absent in [key for key in obj.__dict__ if key not in data]:
            del obj.__dict__[absent]
        object.__setattr__(obj, "_ids", tuple(ids))
        # Recorded alongside the values so a child `Owned` can be built from a loaded
        # row without the caller re-stating which path id is which.
        object.__setattr__(obj, "_id_names", tuple(names) if names is not None else ())
        object.__setattr__(obj, "_present", frozenset(data))
        return obj

    if not TYPE_CHECKING:
        # Deliberately invisible to type checkers. A declared `__getattr__ -> Any`
        # would make *every* attribute on a loaded row `Any` -- which is how the
        # navigation properties lost their types in the first place. Hidden, a type
        # checker resolves reads against the row model's real fields and flags a
        # misspelling; at runtime this still turns an absent field into
        # `FieldNotRequested`.
        def __getattr__(self, name: str) -> Any:
            if name.startswith("_"):
                raise AttributeError(name)
            if name in type(self).model_fields:
                if name in type(self).unselectable:
                    raise FieldNotRequested(
                        f"{type(self).__name__}.{name} is not on this row: the API adds "
                        f"it to some answers on its own, and `fields=` cannot ask for it."
                    )
                present = object.__getattribute__(self, "_present")
                raise FieldNotRequested(
                    f"{type(self).__name__}.{name} is not available on this row: the "
                    f"server returned {sorted(present)!r}. Reading it would look like "
                    f"real data, so it raises instead -- request it with `fields=`, or "
                    f"re-fetch the row if the collection deferred it."
                )
            # Not a declared field, so it may still be one the *server* sent and the
            # model does not know about. The v2 read models are `extra="allow"`
            # precisely so a field added by the API stays readable before the SDK
            # catches up (CLAUDE.md, "Response models"), and pydantic keeps those in
            # `__pydantic_extra__` rather than in `__dict__` -- reachable only through
            # `BaseModel.__getattr__`. Shadowing that without falling through to it is
            # what made an undeclared field readable on a plain row, unreadable on a
            # loaded one, and visible in `model_dump()` and `_present` either way.
            try:
                return super().__getattr__(name)
            except AttributeError:
                # Either the mixin is used without a `BaseModel` behind it (no
                # `__getattr__` to reach), or the extras genuinely do not carry the
                # name. Both are a plain missing attribute.
                raise AttributeError(name) from None


def _is_resource(value: Any) -> bool:
    """Is this a `V2Resource` instance -- i.e. a sub-resource rather than a method?

    Imported lazily: `_kernel/resource.py` mixes in `LoadsNavigableRows` from this
    module, so a module-level import would close the cycle."""
    from .resource import V2Resource

    return isinstance(value, V2Resource)


class Owned(Generic[TResource]):
    """A child resource with its parent's path ids already supplied.

    `ids` is a tuple in URL order; a call prepends them *positionally* to the
    wrapped method, since every kernel resource takes its path ids as leading
    positional-or-keyword parameters. Passing them as keywords instead would
    collide with a caller's own positional argument for the same parameter
    (e.g. `project.work_items.retrieve("ENG-12")` sending `"ENG-12"`
    positionally into `slug` while `slug=` also arrived as a keyword).

    `names` is the parameter name each entry of `ids` is meant to fill, in the
    same order. Positional prepending has no way to notice on its own if a
    resource's leading parameters are ever ordered differently from `ids` --
    the wrong values would flow into a well-formed but wrong URL with no
    error at all. So before making the call, `__getattr__` checks (via
    `inspect.signature`) that the resolved method's first `len(ids)`
    parameters are named exactly `names`, and raises `TypeError` if not.

    Generic over the resource it wraps so a loaded row's navigation property can
    declare `Owned[States]`, and so the per-child `if TYPE_CHECKING` view classes
    (`_OwnedStates` and friends, built with `bind1`/`bind2`/`bind3` below) inherit
    from a type that names their resource. Those views -- not this class -- are what
    give `project.states.list()` a real type: see `_loaded/project.py`."""

    def __init__(self, resource: TResource, ids: tuple[Any, ...], names: tuple[str, ...]) -> None:
        self._resource = resource
        self._ids = ids
        self._names = names

    if not TYPE_CHECKING:
        # Hidden from type checkers for the same reason as `Loaded.__getattr__`: a
        # declared `-> Any` would silently make every navigation call untyped, and
        # would swallow a misspelled method name instead of flagging it. Callers see
        # the per-child view classes' declared methods instead.
        def __getattr__(self, name: str) -> Any:
            attribute = getattr(self._resource, name)
            if _is_resource(attribute):
                # A *sub-resource* of the child, e.g. `project.estimates.points`.
                # `callable()` is False for one, so it used to fall through the
                # branch below and be handed back raw: an unbound resource that
                # looks perfectly usable and has silently dropped every id this
                # `Owned` was carrying. `points.create(estimate_id, data)` then
                # raises `MissingPathId` for a `slug` the caller had already
                # supplied, and the same expression means two different things
                # depending on how many arguments you pass it.
                #
                # Binding it here instead would work at runtime -- a sub-resource's
                # leading path ids are its parent's, by URL nesting -- but it would
                # be an *untyped* navigation hop, which the design rules out
                # (CLAUDE.md, "Navigation must be typed, not `Any`"): the per-child
                # view classes declare methods, not nested children, so a type
                # checker sees nothing here. So it refuses and names both routes
                # that are typed.
                raise AttributeError(
                    f"{type(self._resource).__name__}.{name} is a sub-resource, not a "
                    f"method, and reaching it through a bound {type(self).__name__} "
                    f"would drop the ids {self._ids!r} this row already carries.\n"
                    f"Use the flat path, which takes every id explicitly "
                    f"(`client.v2.workspaces...{name}.list(...)`), or fetch the row in "
                    f"between and navigate from it -- that is the hop that is typed."
                )
            if not callable(attribute):
                return attribute

            expected = self._names
            actual = tuple(
                parameter.name
                for parameter in list(inspect.signature(attribute).parameters.values())[
                    : len(expected)
                ]
            )
            if actual != expected:
                raise TypeError(
                    f"{type(self._resource).__name__}.{name} does not take its leading "
                    f"parameters in the order {expected!r} that {type(self).__name__} was "
                    f"built with -- found {actual!r} instead. Refusing to prepend ids that "
                    f"would silently land in the wrong parameters."
                )

            @functools.wraps(attribute)
            def bound(*args: Any, **kwargs: Any) -> Any:
                return attribute(*self._ids, *args, **kwargs)

            return bound


class LoadsNavigableRows(Generic[TLoaded]):
    """Mixin for a resource whose fetches return `Loaded` rows rather than plain models.

    Every navigable resource needs the same three things -- turn a row into its loaded
    form, do that across a page, and know which path id a child URL uses for the row --
    and they were being written out per resource. Mixed in as
    `LoadsNavigableRows[LoadedProject]`, a resource declares two class attributes and
    (only where the pk is not `id`) overrides `_row_id`; `retrieve`/`list`/`iterate`/
    `create`/`update`/`upsert` then all read the same one line.

    Generic over the loaded type so `_load` and `_load_page` keep their precise return
    types at the call site instead of degrading to `Any`."""

    loaded_model: ClassVar[type[Loaded] | None] = None
    """The `Loaded` subclass a fetch returns. `None` means the resource is not
    navigable and `_load` must not be called."""

    loaded_names: ClassVar[tuple[str, ...]] = ()
    """The parameter name of every path id a *child* of one of these rows needs, in URL
    order, ending with this row's own (`("slug", "project")` for projects). `Owned`
    checks a child method's leading parameters against it before prepending anything."""

    def _row_id(self, row: Any) -> Any:
        """The path id a child URL uses for this row -- its `id`, unless the resource
        has a readable key the API accepts in its place (projects override this to
        prefer `identifier`, so children hit `.../projects/ENG/`, not the UUID)."""
        return row.id

    def _load(
        self,
        row: BaseModel,
        *parent_ids: Any,
        fields: Sequence[str] | None = None,
        expand: Sequence[str] | None = None,
    ) -> TLoaded:
        """A fetched row in its `Loaded` form: the row's own data plus the path ids its
        children need. `parent_ids` are this resource's own leading path ids in URL
        order; the row contributes the last one itself, through `_row_id`."""
        loaded_model = type(self).loaded_model
        if loaded_model is None:
            raise TypeError(
                f"{type(self).__name__} has no `loaded_model`, so it cannot return "
                "navigable rows. Set it (and `loaded_names`) on the class, or do not "
                "call `_load`."
            )
        loaded = loaded_model.build(
            row,
            ids=(*parent_ids, self._row_id(row)),
            names=self.loaded_names,
            fields=fields,
            expand=expand,
        )
        # A loaded row reaches its children through the resource that fetched it.
        object.__setattr__(loaded, "_resources", self)
        return cast("TLoaded", loaded)

    def _load_page(
        self,
        page: Page[Any],
        *parent_ids: Any,
        fields: Sequence[str] | None = None,
        expand: Sequence[str] | None = None,
    ) -> Page[TLoaded]:
        """`_load` across a page, keeping whichever envelope (offset or cursor) came
        back and whatever paging state it carries."""
        rows = [self._load(row, *parent_ids, fields=fields, expand=expand) for row in page.data]
        return cast("Page[TLoaded]", page.model_copy(update={"data": rows}))


# -- Typed views on an `Owned` ------------------------------------------------------
#
# `Owned` prepends N path ids at runtime, so the method a caller reaches through it has
# the *same* signature as the resource's own method minus `self` and those N leading
# ids. Python's type system can express exactly that with `Concatenate`, which is what
# these helpers do. They are only ever evaluated by a type checker -- each per-child
# view class lives inside `if TYPE_CHECKING` -- and each entry is one line:
#
#     if TYPE_CHECKING:
#         class _OwnedStates(Owned[States]):
#             list = staticmethod(bind2(States.list))
#             retrieve = staticmethod(bind2(States.retrieve))
#
# `staticmethod` stops the checker from re-binding `self` onto the already-bound
# callable. The result is a real type: `project.states.list()` is `Page[State]`, an
# unknown keyword is rejected, and `project.states.lst()` is an attribute error.
#
# Follow-on migrations copy this block verbatim, changing only the arity and the
# method list -- see the "loaded rows" rule in CLAUDE.md.


def bind1(method: Callable[Concatenate[Any, Any, P], R]) -> Callable[P, R]:
    """The type of `method` with `self` and one leading path id already supplied."""
    raise NotImplementedError("bind1 exists for type checkers only")


def bind2(method: Callable[Concatenate[Any, Any, Any, P], R]) -> Callable[P, R]:
    """The type of `method` with `self` and two leading path ids already supplied."""
    raise NotImplementedError("bind2 exists for type checkers only")


def bind3(method: Callable[Concatenate[Any, Any, Any, Any, P], R]) -> Callable[P, R]:
    """The type of `method` with `self` and three leading path ids already supplied."""
    raise NotImplementedError("bind3 exists for type checkers only")
