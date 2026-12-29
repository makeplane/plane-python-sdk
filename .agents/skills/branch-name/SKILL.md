---
name: branch-name
description: Use when starting a new branch or renaming an existing one in this repo, including giving a worktree's auto-generated branch a reviewable name before its first push, and naming a release branch.
---

# Branch naming

A branch is named so that the pull request's type and its Plane work item ID can be read straight off it. The `create-pull-request` skill does exactly that.

## Format

```
<type>/<work-item-id>-<short-description>
<type>/<short-description>            # only when the work has no work item
release-<version>                     # release branches: see the prepare-release skill
```

- All lowercase, hyphen-separated.
- The work item ID keeps its form, lowercased: `WEB-10685` becomes `web-10685`.
- The description is 2-5 words in kebab-case and names the outcome, not the implementation (`page-labels`, not `add-labels-class`).

## Workflow

1. **Type.** The one the pull request title will carry: `feat`, `fix`, `chore`, `refactor`, `docs`, `test` or `perf`.
2. **Work item ID.**
   - The user gave one, or named a Plane work item by URL or title: use it.
   - Otherwise ask once. Never invent an ID.
   - The user says there is none (CI and tooling chores often have none): leave the segment out.
3. **Description.** 2-5 words, no filler (`the`, `a`, `for`).
4. **Create or rename.**
   - New branch: `git fetch origin main`, then `git switch -c <name> origin/main`.
   - Unpushed branch: `git branch -m <name>`.
   - Branch that already has an upstream (`git rev-parse --abbrev-ref @{u}` prints one) or an open pull request: keep its name and say why. A pull request's head branch cannot be changed.
5. **Tell the user the name.**

## Examples

```
feat/web-10685-page-labels
feat/pai-2060-v2-agents
fix/cli-27-null-clears-fields
chore/drop-golden-drift-job
release-0.4.1
```

## Common mistakes

- The work item ID at the end, or in upper case. It goes right after the type, lowercased; it is upper-cased again only in the pull request title.
- Underscores or camelCase instead of hyphens.
- A type that will not match the pull request title.
- A sentence for a description. Keep it scannable.
- An invented work item ID, or a dropped one when the work has one.
