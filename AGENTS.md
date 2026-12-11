# Agent guidance for ShadowBroker-C2

This file is the only agent guidance file. Do not duplicate it elsewhere.

## Branches and pull requests

- `main` is the fork's default and integration branch. `upstream-main` is a fast-forward-only mirror of BigBodyCobain/Shadowbroker `main` and is never committed to.
- Every change goes to this fork first. Open a pull request into the fork's `main`; do not commit straight to `main`.
- The owner runs the fork in production. A change is live once its fork PR merges and is deployed. Only after the owner verifies it live is an upstream PR prepared.
- Fork PR bodies use `Fixes #n` only when the PR fully resolves the issue, so merging closes it. A partial fix or a step toward an epic uses `Refs #n` and the issue gets a comment saying what remains.
- Upstream-bound fixes are branches named `fix/...` cut from `upstream-main`, so the upstream diff is clean. Fork-only work is cut from `main`.
- The owner opens upstream PRs in the browser. Hand over the pair `SRF-Audio/ShadowBroker-C2:<branch>` to `BigBodyCobain/Shadowbroker:main`, plus a ready-to-paste title and body.
- Upstream PR bodies follow upstream's template, use `Fixes #n`, and disclose AI assistance. Commit messages use `Refs BigBodyCobain/Shadowbroker#n`, never `Fixes`.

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
- Every fork PR that merges into `main` and changes behavior or tooling adds an entry to the manifest in the same PR or the next one. Entries use `pr` for a PR merge, or `commit` for a merge made without a PR. Docs-only PRs go in `ignore.prs`. Fields: `kind` is `feature`, `fix` or `tooling`; `fork_issues` and `upstream_issues` are issue numbers; `upstream_branch` is the `fix/...-upstream` branch cut from `upstream-main`, set only once it exists and the owner has verified the change live; `upstream_pr` is set when the owner opens the upstream PR.
- A change moves to "Merged into upstream" on its own once its head commit is an ancestor of `upstream-main`. Fast-forward `upstream-main` first. When upstream squash-merged it, the commit is never an ancestor, so set `merged_upstream` to `{"commit": "<sha on upstream-main>"}` and `upstream_pr` to the upstream PR number.
- The summary line, "This variant adds N changes, X of which are integrated upstream.", is computed. Never write it by hand.
- "Based on upstream" is the merge base of the change with `upstream-main`, with the `frontend/package.json` version at that commit. The README rebuilds against the current `upstream-main` tip each time, so run the script after every upstream sync.

## Roadmap register

- The Roadmap section of `.github/README.md` links every roadmap issue. When an issue is filed, merged or closed, update its line in the same PR or the next one. Any new roadmap issue is added to the matching group.
