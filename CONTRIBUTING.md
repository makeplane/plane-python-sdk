# Contributing to the Plane Python SDK

Thanks for helping improve `plane-sdk`. This guide covers local setup, the checks a change has to pass, and how
to open a pull request.

Found a bug or want a feature? [Open an issue](https://github.com/makeplane/plane-python-sdk/issues) first if the
change is large, so we can agree on the shape before you write it. For help using the SDK, write to
[support@plane.so](mailto:support@plane.so).

## Local setup

You need Python 3.10 or later.

```bash
git clone https://github.com/makeplane/plane-python-sdk.git
cd plane-python-sdk
python -m venv .venv
source .venv/bin/activate
pip install -e .
pip install -r requirements.txt
```

## Commands

| Command                                            | What it does                                                 |
| -------------------------------------------------- | ------------------------------------------------------------ |
| `pytest tests/v2 --ignore=tests/v2/integration`    | Run the offline v2 suite. This is what CI runs               |
| `pytest tests/v2/integration`                      | Run the live v2 suite                                        |
| `pytest tests/unit`                                | Run the live v1 suite                                        |
| `ruff check plane/api/v2 plane/models/v2 tests/v2` | Lint the scope CI lints                                      |
| `ruff check --fix <files>`                         | Lint the files you changed, and fix what it can              |
| `black <files>`                                    | Format the files you changed                                 |
| `mypy plane`                                       | Type-check. CI does not gate on it, so compare with `main`   |

Run `black` and `ruff check --fix` on the files you changed, never on the whole tree. Outside the v2 scope the
tree has older lint errors and a few unformatted files, and reformatting them buries your change.

## Running tests

Everything in `tests/v2` outside `integration/` runs offline against mocked responses, so it needs no setup:

```bash
pytest tests/v2 --ignore=tests/v2/integration
pytest tests/v2/test_states_resource.py
```

The other suites call a real Plane API. Without credentials they skip themselves; they do not fail. To run them,
set:

```bash
export PLANE_BASE_URL="https://api.plane.so"
export PLANE_API_KEY="your-api-key"
export WORKSPACE_SLUG="your-workspace"
```

- `tests/unit` takes `PLANE_ACCESS_TOKEN` in place of `PLANE_API_KEY`. `tests/v2/integration` takes an API key
  only.
- The agent run tests also need `AGENT_SLUG`, the slug of an agent app installed in the workspace. The v2 tests
  that act as the agent need `AGENT_BOT_TOKEN` too.
- `tests/scripts` holds longer end-to-end scripts. They are programs, not pytest tests, so run one directly:
  `python tests/scripts/test_work_items.py`.
  [tests/scripts/TEST_SCRIPT_USAGE.md](tests/scripts/TEST_SCRIPT_USAGE.md) lists them. The one pytest file
  there, `test_generate_v2_constants.py`, tests the constants generator offline:
  `pytest tests/scripts/ --override-ini="addopts="`.

Use a workspace you can afford to lose: these suites create and delete real data. Never commit a key.

## Making a change

Read [AGENTS.md](AGENTS.md) before you write code. It has the repository layout, the conventions every change
follows, and the design of the v2 surface. The step-by-step checklists in [.agents/skills/](.agents/skills) are
written for coding agents, and they are the same steps a person follows.

The rules that catch most first pull requests:

- Every endpoint URL ends with `/`.
- Say "work item", never "issue", in endpoint and parameter names.
- Write `X | None`, not `Optional[X]`, and `list[str]`, not `List[str]`. Import abstract types from
  `collections.abc`.
- Lines are 100 characters at most, for Black and Ruff.
- Response models use `extra="allow"`, so a new API field does not break them. Request and query parameter
  models use `extra="ignore"`.
- A v1 resource extends `BaseResource`. A v2 resource extends `V2Resource`: follow
  [.agents/skills/add-v2-resource/SKILL.md](.agents/skills/add-v2-resource/SKILL.md), and the sweeps in
  `tests/v2` tell you what a new one has to satisfy.
- Never edit `plane/api/v2/_generated/constants.py` by hand. `scripts/generate_v2_constants.py` generates it
  from the API's OpenAPI document, which is not in this repository, so a maintainer regenerates it. If your
  change needs new constants, say so in the pull request.

Add or update tests with the change. A v2 method needs an offline test in `tests/v2` that asserts the request
it sends.

## Documentation

User documentation lives in two places, and a change to public behavior updates each one it touches:

| Where                                                                   | What belongs there                                           |
| ----------------------------------------------------------------------- | ------------------------------------------------------------ |
| [README.md](README.md)                                                  | Installation and setup only. It is also the PyPI page        |
| [developers.plane.so](https://developers.plane.so/dev-tools/python-sdk) | The published guides. Their source is not in this repository |

If the published guides need a change, say so in the pull request, and a maintainer updates them.

Release notes do not go in the README. The GitHub release generates them from the merged pull requests, so
say in yours what a caller needs to know.

## Opening a pull request

1. Branch from `main`. Name the branch `<type>/<work-item-id>-<short-description>`, or
   `<type>/<short-description>` when the work has no Plane work item: `fix/cli-27-null-clears-fields`,
   `chore/drop-golden-drift-job`.
2. Before you push, run what CI runs, and check the formatting of your own files:

   ```bash
   ruff check plane/api/v2 plane/models/v2 tests/v2
   pytest tests/v2 --ignore=tests/v2/integration
   pytest tests/v2/integration
   black --check <the .py files you changed>
   ```

3. Write the pull request title as a [Conventional Commit](https://www.conventionalcommits.org), with the Plane
   work item ID in front when there is one: `[WEB-10685] feat: add page labels to the v2 client`,
   `chore(ci): remove the v2 golden drift job`. It becomes the commit message on `main`.
4. Describe what changed, where a reviewer should look first, and which checks you ran.
   [.agents/skills/create-pull-request/SKILL.md](.agents/skills/create-pull-request/SKILL.md) has the layout
   reviewers expect.
5. Leave `version` in `pyproject.toml` alone. It changes only in a release pull request.

This repository is public. Do not name or link a private repository, or an internal host, in code, commit
messages or the pull request.

CI runs the lint and the offline v2 suite on Python 3.10 and 3.12 for every pull request. It has no API
credentials, so every live test skips there. If your change touches a request, run the matching live tests
against a test workspace and say in the pull request what you ran.

## Releasing

Maintainers only. A release is one pull request that bumps `version` in `pyproject.toml`. After it merges, run
the **Publish to PyPI** workflow from the Actions tab. It builds the package, publishes it to PyPI and creates
the GitHub release. [.agents/skills/prepare-release/SKILL.md](.agents/skills/prepare-release/SKILL.md) has the
steps and the rule for choosing the version.

## License

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
