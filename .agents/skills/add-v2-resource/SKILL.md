---
name: add-v2-resource
description: Use when adding or extending a resource on the SDK's v2 surface (`client.v2`, `plane/api/v2/`), such as a new resource class, a new method, filter, `expand`, bridge or `find_by_*` on an existing one, a child wired onto the tree or onto a loaded row, or constants regenerated after the API's OpenAPI golden changed. Also use when a v2 sweep test fails after such a change (tree, path-id naming, operations, fields, expand, pagination, loaded navigation, typing).
---

# Add or extend a v2 resource

The rules are in `AGENTS.md`, under "Architecture", in the `plane/api/v2/` entry. Read that entry first. This skill is the list of every place a change has to reach, in order, and what each failing sweep means.

## Copy from

| The resource is | Copy | Why |
| --- | --- | --- |
| Workspace-scoped CRUD, no children | `plane/api/v2/agents.py`, `stickies.py` | Every list parameter, `find_by_name` on the server |
| Project-scoped CRUD | `plane/api/v2/states.py` | Two path ids |
| A catalog plus a per-row bridge | `plane/api/v2/page_labels.py` | `extra_paths`, `_bridge`, `add` and `remove` |
| A singleton with no primary key | `plane/api/v2/features.py` | `_retrieve_singleton`, `_update_singleton` |
| A family whose rows reach children | `plane/api/v2/releases/`, `_loaded/release.py` | `LoadsNavigableRows`, `loaded_model`, `self._load(...)` |

## Steps

The commands need the dev environment: in a virtualenv, `pip install -e . && pip install -r requirements.txt`.

1. **Regenerate the constants**, when the change needs an operation or an option that `plane/api/v2/_generated/constants.py` does not have yet. Never edit that file by hand. A fix that the existing constants already cover, such as a missing line in a view class or a child that is not wired, skips this step.

   ```bash
   python scripts/generate_v2_constants.py <openapi-dir>
   git diff --stat plane/api/v2/_generated/
   ```

   - `<openapi-dir>` is the API's OpenAPI golden: a directory with `root.json`, `paths/*.json` and `components.json`. It is not in this repo. If the user has not said where it is, ask. Do not go looking for one in other checkouts, and do not write models or methods from a guess: without the golden, stop here and report that.
   - Read the diff. An operation the SDK already uses must not disappear: if one does, the golden is older than the one the constants came from, so stop and say so.
   - The generator runs `black`, so use the pinned one from `requirements.txt`.

2. **Models** in `plane/models/v2/<resource>.py`, exported from `plane/models/v2/__init__.py` (the import and `__all__`).
   - Read model: `extra="allow"`, and every field except `id` is optional.
   - `Create*` and `Update*`: `extra="ignore"`.

3. **The resource class** in `plane/api/v2/<resource>.py`.
   - `class Xs(V2Resource[X, CreateX, UpdateX])` with `path` (the golden's template, which keeps `{project_id}`), `model`, and `operations` mapping each method to its operationId.
   - Path ids come first, in path order, named after what they identify, singular, with no `_id`: `slug`, `project`, `work_item`, `reminder`. Everything else is keyword-only.
   - `list` takes every option the golden gives the operation: `fields`, `expand`, `order_by`, `per_page`, `offset`, `paginate`, `count` and `**filters: Unpack[XsListFilters]`. `iterate` takes the same without `offset` and `count`.
   - `list` and `iterate` also take `cursor` whenever they take `paginate`. The golden does not document it, and a caller needs it to spend a `next_cursor`.
   - `retrieve`, `create` and `update` take `fields` and `expand` where the golden declares them.
   - Call the kernel (`_list`, `_iter`, `_retrieve`, `_create`, `_update`, `_delete`, `_find_one`, `_bridge`, `_action`, `_custom_action`). Never call `transport.request` yourself.
   - If an update must be able to clear a field with an explicit `None`, set `patch_exclude_unset = True` or pass `nullable_fields=` to `_update`.

4. **Export it** from `plane/api/v2/__init__.py` (the import and `__all__`).

5. **Wire it onto the tree** in the parent's `__init__`: `self.<name> = Xs(transport)`. Workspace-scoped goes in `plane/api/v2/workspaces.py`, project-scoped in `plane/api/v2/projects.py`.

6. **Give the parent's loaded row the child**, in `plane/api/v2/_loaded/<parent>.py`. All three parts are needed:
   - the import under `TYPE_CHECKING`;
   - a view class with one line for every public method: `list = staticmethod(bind1(Xs.list))`. Use `bind1` under a workspace, `bind2` under a project and `bind3` under a work item, which is the number of ids the parent binds;
   - a property that returns `cast("_OwnedXs", Owned(self._resources.<name>, self._ids, self._id_names))`.

   If your resource gets children of its own, it has to become navigable too. Follow the "Loaded rows" rules in `AGENTS.md`.

7. **Tests.**
   - `tests/v2/test_<resource>_resource.py`: offline, with `responses`. Copy `tests/v2/test_agents_resource.py`. Cover a filter reaching the query string, `iterate` following a cursor, the body of each write, and `find_by_*`.
   - `tests/v2/test_tree.py`: the import, and a row in `WORKSPACE_TREE_ATTACHMENTS` or `PROJECT_TREE_ATTACHMENTS`.
   - `tests/v2/test_loaded_workspace.py`: a row in the spot-check list, for a workspace child.
   - `tests/v2/integration/test_<resource>.py`: the live test. Copy `tests/v2/integration/test_stickies.py` for plain CRUD, or `test_page_labels.py` for a bridge. When the server lacks the feature (it answers 402), call `skip_absent_capability` from `._guard`, never `pytest.skip`.

8. **Docs.**
   - `README.md` is installation and setup only, so a new resource does not change it. The user guides are published on developers.plane.so, and their source is not in this repo: say in the pull request what they need to add.
   - `AGENTS.md` states counts in prose. Recount each one that your change moves; do not add one to a number that may already be wrong.

     ```bash
     # resource classes, then navigable classes
     python -c "from tests.v2 import tree_walk as t; print(len(t.all_resource_classes()), len(t.navigable_resource_classes()))"
     # children a loaded workspace reaches
     grep -c -E '^    def [a-z_]+\(self\) -> _Owned' plane/api/v2/_loaded/workspace.py
     # find_by_* methods
     grep -rhoE 'def find_by_[a-z_]+' plane/api/v2 | wc -l
     ```

9. **Run the gates.**

   ```bash
   ruff check plane/api/v2 plane/models/v2 tests/v2
   pytest tests/v2 --ignore=tests/v2/integration -q
   pytest tests/v2/integration -q            # no PLANE_* variables: all skipped, "dormant" banner
   black --check <the .py files you changed>
   ```

   `mypy plane` is not gated, because `main` has errors of its own; if you run it, compare its last line with `main`'s. A live run needs a server that has the routes. Without one, say that the live test was not run.

## When a sweep fails

| Failing test | What it means |
| --- | --- |
| `test_operations_coverage` | An operationId in the golden has no resource method. Declare it in `operations`, or add it to `DEFERRED_OPERATION_IDS` in that file and say so. Remove an entry when its method lands. |
| `test_tree` | The class is not attached to the tree, or its row is missing from the attachment table. |
| `test_path_id_naming` | A path-id parameter has an `_id` suffix, or the ids are not in path order. |
| `test_loaded_navigation` | The parent's `Loaded*` row lacks the property for a child, or a class has children and no `loaded_model`. |
| `test_loaded_exports` | A new `Loaded*` type is not exported from `plane.api.v2`. |
| `test_fields_coverage`, `test_expand_coverage`, `test_pagination_coverage` | A method leaves out an option the golden declares for its operation. |
| `test_iterate_parity` | `iterate` yields a different type from `list`. |
| `test_typing` | A view class lacks a method, or uses the wrong `bindN`. |
| `test_integration_surface` | A live test calls something the SDK does not have. |

Fix the code, not the sweep. The tables these tests hold (`ONE_TIME_RESPONSES`, `CATALOG_SIBLINGS`, `NAVIGATION_ALIASES`) each list exceptions with a reason, and a new entry needs one too.

## Decisions

- **`find_by_<key>`** asks the server through `_find_one` when the golden's list operation has a filter for the key. Scan on the client only when it has none, and say so in the docstring.
- **Bridges** are a sub-resource with `add` and `remove`, never a `manage_*` method. Properties on a work item type use `link` and `unlink`.
- **`fields`** is left off a method only when its response exists once, such as a secret or a presigned upload. Give the reason in the docstring and in `ONE_TIME_RESPONSES`.
- **Docstrings** say who may call the method and what the server answers when a feature is off (402) or the caller lacks permission (403), as `agents.py` does.

## Common mistakes

- Editing the generated constants, or regenerating from an older golden and losing operations.
- `reminder_id` as a parameter name. The URL template keeps `{reminder_id}`; the parameter is `reminder`.
- `iterate` with `offset` or `count`, or `list` without `paginate` and `cursor`.
- Wiring the class onto the tree and forgetting the loaded row, or the reverse.
- A view class that lists some of the public methods.
- Adding one to a count in the docs that was already wrong.
- Bumping the version. That belongs to the `prepare-release` skill.
- Writing where the golden came from. The repository is public: name the API version, never a private repository or path.
