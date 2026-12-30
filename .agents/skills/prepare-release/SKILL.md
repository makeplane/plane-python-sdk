---
name: prepare-release
description: Use when asked to cut, prepare or bump a release of `plane-sdk`, to choose its next version number, to write the release pull request or its notes, or to publish the package to PyPI.
---

# Prepare a release

A release is one pull request that changes one line. Publishing is a separate, manual and irreversible step that a person starts.

## Steps

1. **Find what is unreleased.**

   ```bash
   git fetch origin main --tags           # the publish workflow creates the tags, so a local clone is often behind
   git tag --sort=-v:refname | head -1    # the last release, vA.B.C
   git log --first-parent --oneline vA.B.C..origin/main
   ```

   - Nothing listed: there is nothing to release. Say so and stop.
   - `version` in `pyproject.toml` on `origin/main` is already ahead of the last tag: a release was merged and not published. Do not bump again; tell the user.

2. **Read what each merged pull request says about the release.** `gh pr view <n> --json title,body`, then its **Release** and **Watch out for** sections. Authors record there what the notes must mention and whether callers are affected.

3. **Choose the version.** The SDK is on `0.x`, and people pin `~=0.4.1` or `<0.5`.

   | The unreleased changes | Bump | Example |
   | --- | --- | --- |
   | Only add things or fix bugs: new resources, methods, optional fields, CI, docs | patch | `0.4.0` to `0.4.1` |
   | Can change what existing caller code gets after an upgrade | minor | `0.3.4` to `0.4.0` |

   A minor bump is needed when, for example, an explicit `None` starts clearing a field, rows become loaded rows that raise `FieldNotRequested` where they read `None`, a method or parameter is renamed or removed, or a type gets narrower. The highest bump that any one change needs is the bump for the release. Ask the user only when a pull request's own notes contradict its diff.

4. **Branch.** `git status -s` must print nothing first, because uncommitted work would follow you onto the branch. Then `git switch -c release-X.Y.Z origin/main`.

5. **Change the version.** Set `version = "X.Y.Z"` in `pyproject.toml`. That is the whole diff: the version lives nowhere else, there is no changelog file, and version notes do not go in the README, which is also the PyPI page.

6. **Verify the build.** Build from the checkout, then install and import the wheel outside it.

   ```bash
   OUT=$(mktemp -d)
   python3 -m venv "$OUT/tools" && "$OUT/tools/bin/pip" install --quiet build twine
   "$OUT/tools/bin/python" -m build --outdir "$OUT/dist"      # plane_sdk-X.Y.Z.tar.gz and the wheel
   "$OUT/tools/bin/python" -m twine check "$OUT"/dist/*
   python3 -m venv "$OUT/clean" && "$OUT/clean/bin/pip" install --quiet "$OUT"/dist/*.whl
   (cd "$OUT" && clean/bin/python -c 'import importlib.metadata as m, plane.api.v2; print(m.version("plane-sdk"))')
   ```

   The last line must print `X.Y.Z`. `uv build --out-dir` and `uvx twine check` do the same job.

7. **Commit, push and open the pull request** against `main`.

   - Commit message and title, with no work item prefix: `release: plane-sdk X.Y.Z`
   - For a minor bump, add a paragraph under **What**: which pull request changes behaviour, what changes for a caller, and that anyone who pins `~=A.B.C` stays on the old line.
   - Body:

   ```markdown
   ## What

   Bump `plane-sdk` from A.B.C to X.Y.Z. No code changes.

   ## In this release

   - [#132](https://github.com/makeplane/plane-python-sdk/pull/132): one line in the caller's terms.
   - [#134](https://github.com/makeplane/plane-python-sdk/pull/134): CI only.

   ## Verification

   What you built and checked, as it happened.

   ## Rollout

   After merge, run the "Publish to PyPI" workflow (manual dispatch). It publishes to PyPI
   and creates the `vX.Y.Z` GitHub release with generated notes.
   ```

8. **Stop there.** Give the user the URL; `gh pr checks --watch` shows whether CI passed.

This repository is public: name no private repository, pull request or internal host in the commit or the body, even where an older release pull request did. Add no labels and no AI attribution.

## Publishing

A version uploaded to PyPI can never be replaced. Start the publish workflow only when the user asks for it in so many words, and only after the release pull request is merged.

```bash
git fetch origin main
git show origin/main:pyproject.toml | grep '^version'    # must be X.Y.Z
git log --oneline vA.B.C..origin/main                    # nothing merged that the release notes leave out
gh release view vX.Y.Z                                    # must not exist yet
git show origin/main:README.md | grep -oE '\]\(https://[^)]+' | cut -c3- | sort -u \
  | xargs -n1 curl -s -o /dev/null -L -w '%{http_code} %{url_effective}\n'   # every line must start with 200
git rev-parse origin/main                                 # the commit you checked
if [ "$(git ls-remote origin refs/heads/main | cut -f1)" = "$(git rev-parse origin/main)" ]; then
  gh workflow run publish.yml --ref main                  # prints the URL of the run it started
else
  echo "main moved since the fetch: nothing started"
fi
gh run view <run-id> --json headSha,status,url            # the id is the number that ends that URL
```

- A README link that does not answer 200: stop and tell the user. The README is the PyPI page, and an upload can never be replaced.
- The workflow publishes whatever is on `main` when it starts, then creates the tag and the GitHub release. Do not create either by hand.
- "main moved": run the checks again from the top. An error from `gh workflow run` is a different failure, and nothing started then either: report the error as it is.
- Check the run that you started, not the newest one in the list. If `gh` printed no URL, find it with `gh run list --workflow publish.yml --event workflow_dispatch --limit 3 --json databaseId,createdAt,headSha` and take the one created after your dispatch. It can take a few seconds to appear.
- That run's `headSha` must be the commit you checked. If something merged in between, the release contains a change its notes leave out: tell the user at once.
- If it uploaded to PyPI and then failed, do not run it again: the upload would be refused. Tell the user what state it stopped in.

## Common mistakes

- Reading the last version from a clone that has not fetched tags.
- Bumping the version in a feature pull request, or in more than one file.
- A patch bump for a change in behaviour.
- Listing commits instead of merged pull requests, or copying titles where the caller needs to know what changed.
- Adding steps the repo does not have: a changelog file, a hand-made tag, an edited GitHub release.
- Starting the publish workflow because the release pull request was merged.
