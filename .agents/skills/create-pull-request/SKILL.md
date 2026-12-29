---
name: create-pull-request
description: Use when opening a pull request for the current branch of this repo, or when rewriting the title or description of one that is already open. Not for release pull requests, which the prepare-release skill covers.
---

# Create a pull request

This repo has no pull request template. The shape below is what reviewers here expect, and they read **Where to look** and **Watch out for** first.

## Rules that are easy to miss

- **The base is `main`.**
- **This repository is public.** Never name, link or quote a private repository, its pull requests, commits, branches or file paths, or an internal host. That holds for the title, the body, commit messages, code comments and docs, even where an older pull request did it. Describe an API change by its route and behaviour instead: "`/api/v2/workspaces/{slug}/agents/`; a server without these routes answers 404".
- **No version bump.** `version` in `pyproject.toml` changes only in a release pull request.
- **No AI attribution.** No co-author trailers and no "generated with" lines, in commits or in the body.
- **No labels** unless the user names one. Merged pull requests here carry none, and `dependencies` and `python` belong to Dependabot.

## Workflow

1. **Gather context.** These are independent, so run them together if you can.
   - `git status -s`: uncommitted work.
   - `git fetch origin main`, then `git log origin/main..HEAD --format='%h %s%n%b'`: every commit on the branch, with its body. Summarize all of them, not the last one.
   - `git diff origin/main...HEAD --stat`, then the full diff. Read `plane/api/v2/_generated/constants.py` last: it is generated.
   - `git rev-parse --abbrev-ref @{u}`: whether the branch has an upstream.
2. **Find the work item ID.** Read it off the branch (`feat/web-10685-page-labels` gives `WEB-10685`) or off a commit subject (`[WEB-10685] ...`). If neither has one, ask. If the user says there is none, the title has no prefix. If the branch is unpushed and its name does not follow the `branch-name` skill, offer to rename it, and keep the name if the user prefers it: a worktree tool may have chosen it.
3. **Run the checks** in the section below, so that the body reports what happened.
4. **Look for private references before the first push.**

   ```bash
   { git log origin/main..HEAD --format=%B; git log -p --cc --format= origin/main..HEAD | grep '^+'; } \
     | grep -n -o -E '[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#[0-9]+|github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+'
   ```

   - It reads every commit's message and added lines, because a reference that one commit adds and a later one removes is still pushed. `--cc` adds what a merge commit itself brought in, which `git log -p` alone leaves out.
   - Every repository it prints, other than this one, stays only if `gh repo view <owner>/<repo> --json visibility -q .visibility` prints `PUBLIC`. Treat one you cannot check as private.
   - Also read the commit messages for a repository named without a pull request number, and for internal hostnames.
   - A reference in the last unpushed commit: `git commit --amend` with it removed, and tell the user what you changed.
   - A reference in an older unpushed commit: stop and ask the user before you push. Removing it rewrites history, which is theirs to approve.
   - A reference in a commit that is already pushed: it is public already. Tell the user.
5. **Write the title and the body** as described below. Put the body in a file outside the repo.
6. **Push and create.**

   ```bash
   git push -u origin HEAD
   gh pr create --base main --title "[WEB-10685] feat: add page labels to the v2 client" --body-file <file>
   ```

7. **Give the user the URL.**

To rewrite an open pull request, do steps 1 to 5 and then `gh pr edit --title "..." --body-file <file>`.

## Title

`[WORK-ITEM-ID] <type>: <summary>`, under 70 characters, in the SDK caller's terms. The type is the branch's type. A scope is optional: `feat(v2):`, `chore(ci):`.

```
[WEB-10685] feat: add page labels to the v2 client
[CLI-27] fix: let None clear more fields on update
chore(ci): remove the v2 golden drift job
```

## Body

Keep every heading, in this order. Write "None" under a heading that has nothing.

````markdown
## What

- **Was:** what a caller of the SDK could not do, or what went wrong.
- **Now:** what they can do, with the attribute path (`client.v2.workspaces.wiki.pages.labels`).

```python
# A short example, when the change adds something a caller can call.
```

## Where to look

1. `plane/api/v2/page_labels.py` is the new resource: say why to read it first.
2. Files in reading order, not alphabetical. Group mechanical repeats in one line.
3. `plane/api/v2/_generated/constants.py` last: say which operations were added.

## Watch out for

- **Behaviour change:** anything that changes what existing caller code gets after an upgrade.
- A decision likely to draw pushback, or a conflict with another open pull request.

## Checks

- Each command you ran and its result.
- **Not run:** what you did not run, why, and the exact command to run it.

## Release

No version bump here. Say what the release notes must mention, and whether a behaviour
change makes the next release a minor one (the prepare-release skill has the rule).

Work item: WEB-10685
````

## Checks

The commands need the dev environment: in a virtualenv, `pip install -e . && pip install -r requirements.txt`. CI runs them on Python 3.10 and 3.12.

```bash
ruff check plane/api/v2 plane/models/v2 tests/v2     # the scope CI lints
pytest tests/v2 --ignore=tests/v2/integration -q     # offline, about ten seconds
pytest tests/v2/integration -q                       # with no PLANE_* variables: all skipped, ends with the "dormant" banner
black --check <the .py files you changed>            # not the whole tree: a few older files are unformatted
```

- For a change outside the v2 tree, run `ruff check` and `black --check` on the files you changed.
- `mypy plane` is not gated, because `main` has errors of its own. If you ran it, compare its last line on your branch and on `main`, and report whether the count grew.
- Live tests need a server: `tests/v2/integration` with `PLANE_BASE_URL`, `PLANE_API_KEY` and `WORKSPACE_SLUG` set (an access token is not accepted there), and `tests/unit` for the v1 client. Without a server, list them under **Not run**. Never claim a test that you did not run.

## Common mistakes

- Naming the private backend repository or one of its pull requests, because the commit message or the user's request did.
- Bumping the version, or adding release notes to the README, which is also the PyPI page.
- Describing only the last commit.
- Listing **Where to look** in `git diff --stat` order.
- Reporting a check as passing because it should pass.
- Adding `enhancement`, `bug` or `python` out of habit.
- Opening a release pull request with this skill. Use `prepare-release`.
- More than about 800 changed lines, not counting the generated constants: suggest a split before creating it.
