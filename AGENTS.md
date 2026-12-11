# Agent guidance for ShadowBroker-C2

This file is the only agent guidance file. Do not duplicate it elsewhere.

## Branches and pull requests

- `main` is the fork's default and integration branch. `upstream-main` is a fast-forward-only mirror of BigBodyCobain/Shadowbroker `main` and is never committed to.
- Every change goes to this fork first. Open a pull request into the fork's `main`; do not commit straight to `main`.
- The owner runs the fork in production. A change is live once its fork PR merges and is deployed.
- Fork PR bodies use `Fixes #n` only when the PR fully resolves the issue, so merging closes it. A partial fix or a step toward an epic uses `Refs #n` and the issue gets a comment saying what remains.
- Commit messages use `Refs BigBodyCobain/Shadowbroker#n`, never `Fixes`.

## Fork to upstream flow

Every change follows the same steps. Nothing is opened on upstream by hand and nothing skips a step.

1. File a fork issue from the Fix or improvement form. Its Problem, Steps to reproduce, Expected behavior, Actual behavior and Upstream issue fields become the upstream PR description, so write them for upstream readers.
2. Open a fork PR into `main` using the PR template. The Summary and Test plan sections become the upstream PR's Fix and Test plan sections. The body carries `Fixes #n` for the fork issue.
3. Every `fix/*` branch is upstream-bound. Cut `fix/<slug>-upstream` from `upstream-main`; that clean branch is what upstream receives. If it merges into `main` without conflict, open the fork PR from it. If it conflicts because the fork already changed the same code, cut `fix/<slug>` from `main`, merge the clean branch into it, resolve there, and open the fork PR from `fix/<slug>`. The clean branch is never merged with `main`. The `upstream-clean` check fails a clean branch that contains fork-only commits or touches a path listed in `tooling/upstream/fork_paths.txt`, a `fix/<slug>` that does not contain the clean branch head, and a `fix/*` branch with no clean sibling.
4. Fork-only work does not use the `fix/` prefix: use `feature/`, `tooling/`, `docs/` or `chore/`. A fix that depends on fork-only code is fork-only until the dependency lands upstream, then it is recut from `upstream-main` as a `fix/` branch.
5. Upstream-bound PRs never touch `tooling/` or the README, so they carry no register entry. The Upstream PR workflow's bookkeeping PR adds it, titled from the fork PR.
6. All required checks pass, then the PR merges with a merge commit. Squash and rebase are disabled because the register relies on the branch head being an ancestor of `main`.
7. Never delete a clean `fix/*-upstream` branch while its upstream PR is open. The upstream PR is opened from it.
8. After merge, the Upstream PR workflow waits at the `upstream` environment for the owner to approve after verifying the change live. On approval it opens `SRF-Audio:<clean branch>` against `BigBodyCobain/Shadowbroker:main` with `maintainer_can_modify` false, comments the upstream PR link on the fork issue, and opens a bookkeeping PR that records `upstream_branch` and `upstream_pr` and regenerates the README register. Merge that PR.
9. If the Upstream PR run failed or never started, start it again with Actions, Upstream PR, Run workflow, `fork_pr` set to the merged fork PR number. It is safe to repeat: an existing upstream PR for the branch is reused and the link comment is not duplicated. Do not use Re-run, which replays the old workflow file.
10. Upstream PR bodies disclose AI assistance. The workflow adds the disclosure line, so do not write one by hand in the fork PR.
11. When upstream merges, fast-forward `upstream-main`, rerun `tooling/bin/fork-changes`, and merge `upstream-main` into `main`.

Opening a PR on a commit that already ran CI (for example reopening a PR under a new branch name) can leave the required checks at Expected, because `ci.yml` serializes on the commit SHA and the new run gets cancelled. Re-run the cancelled CI run from the Actions tab; do not push empty commits.

The workflow authenticates with a classic personal access token with only the `public_repo` scope, stored as the `UPSTREAM_PR_TOKEN` secret of the `upstream` environment. `GITHUB_TOKEN` cannot write outside the fork, a fine-grained token cannot write to repositories the owner does not own, and a GitHub App cannot be installed on upstream. Never use that token for anything else and never expose it to a workflow outside the `upstream` environment.

## Path-aware CI

- `tooling/ci/changed_paths.py` reads the files a pull request changes and maps them to job groups in `tooling/ci/paths.json`. Each workflow starts with a `changes` job and gates jobs with `if:`.
- Never use workflow-level `paths:` filters. A workflow that does not start leaves its required checks at Expected forever; a job skipped by `if:` reports as skipped and satisfies the ruleset.
- Pushes, tags and any change whose files cannot be determined run every job. A changed file that no rule claims runs the product jobs (frontend, backend, Windows), so an unknown path never skips a check.
- Always run on pull requests: `upstream-clean`, `Secret Scan`, `Detect changed paths`. Docs-only changes run only `docs` (codespell and Prettier on the changed Markdown files; `.github/README.md` is generated and excluded from Prettier).
- Backend smoke tests read `.env.example`, `docker-compose*.yml` and `docs/mesh/`, so those paths are in the backend group. When a test starts reading another path outside its own directory, add that path to the group in `paths.json`.
- Image builds on pull requests run only when frontend or backend inputs change.
- Pinned doc tooling lives in `tooling/ci/docs` (hash-locked); bump versions there.

## Stacked pull requests

- When a change depends on an open PR, base the second PR on the first PR's branch, not on `main`. GitHub then shows only the second PR's own changes and enforces the order.
- Merge bottom-up, always with a merge commit (the ruleset allows nothing else). Never squash or rebase a lower PR: the upper branches contain its commits and would be left with duplicates and conflicts.
- Never merge an upper PR into a lower branch. Keep the lower PR's head branch until the upper PR has been retargeted to `main`; the repository setting "Automatically delete head branches" is what makes GitHub retarget the upper PR automatically when the lower one merges.
- Update an upper branch by merging the lower branch (or `main`) into it. Never rebase or force-push a branch that another PR is built on.
- `ci.yml` and `docker-publish.yml` run on every pull request regardless of base so stacked PRs get every required check. The ruleset only gates `main`, so a PR into a lower branch is not blocked by it; required checks must be green before the lowest PR merges, and the retargeted upper PR keeps the checks already run on its head commit.
- The Upstream PR workflow only fires when a `fix/*` PR merges into `main`, so a `fix/*` PR stacked on another branch opens its upstream PR after retargeting and merging into `main`. Do not stack one upstream-bound `fix/*` branch on another: each clean branch is cut from `upstream-main` and must stay independent.
- A stacked PR's CI result reflects the lower branch, not `main`. If the lower PR changed after the upper PR's checks ran, merge the lower branch into the upper one before merging.

## Comments

- No comments in any file type: Python, TypeScript, YAML, Dockerfiles, shell, Helm values. LLM-written comments are noise and rot by default.
- Functional pragmas are the only exception: shebangs, `noqa`, `type: ignore`, `eslint-disable` naming a rule, `@ts-expect-error`.
- Python docstrings are allowed on public API and non-obvious contracts. They state intent, never what the code does.
- A rationale that truly cannot live in code, a test name or a commit message belongs in this file as a standing principle.
- `tooling/hooks/no_added_comments.py` enforces this on added lines.

## Fixes

- Fix the root cause. Do not patch around an anti-pattern so that it passes.
- Prefer removing code over adding it, without losing behavior.
- Every fix carries a regression test that is shown failing without the fix and passing with it.
- Run the changed tests, eslint and prettier before pushing.

## Fork changes register

- `.github/README.md` lists every change that differs from upstream, each paired with the upstream version and commit it descends from, and a "Merged into upstream" section. The sections between `## Features that differ from ShadowBroker` and `## Roadmap` are generated. Never edit them by hand.
- The source of truth is `tooling/fork-changes/changes.json` plus git history. Regenerate with `git fetch origin main upstream-main && tooling/bin/fork-changes`. `tooling/bin/fork-changes --check` fails if the README is stale or a merged PR is missing from the manifest.
- Every fork PR that merges into `main` and changes behavior or tooling adds an entry to the manifest in the same PR or the next one. Upstream-bound `fix/*-upstream` PRs are the exception: the Upstream PR workflow adds theirs. Entries use `pr` for a PR merge, or `commit` for a merge made without a PR. Docs-only PRs go in `ignore.prs`. Fields: `kind` is `feature`, `fix` or `tooling`; `fork_issues` and `upstream_issues` are issue numbers; `upstream_branch` and `upstream_pr` are written by the Upstream PR workflow's bookkeeping PR once the owner has approved the upstream submission.
- A change moves to "Merged into upstream" on its own once its head commit is an ancestor of `upstream-main`. Fast-forward `upstream-main` first. When upstream squash-merged it, the commit is never an ancestor, so set `merged_upstream` to `{"commit": "<sha on upstream-main>"}` and `upstream_pr` to the upstream PR number.
- The summary line, "This variant adds N changes, X of which are integrated upstream.", is computed. Never write it by hand.
- "Based on upstream" is the merge base of the change with `upstream-main`, with the `frontend/package.json` version at that commit. The README rebuilds against the current `upstream-main` tip each time, so run the script after every upstream sync.

## Roadmap register

- The Roadmap section of `.github/README.md` links every roadmap issue. When an issue is filed, merged or closed, update its line in the same PR or the next one. Any new roadmap issue is added to the matching group.
