# Agent guidance for ShadowBroker-C2

This file is the only agent guidance file. Do not duplicate it elsewhere.

## Branches and pull requests

- `main` is the fork's default and integration branch. `upstream-main` is a fast-forward-only mirror of BigBodyCobain/Shadowbroker `main` and is never committed to.
- Every change goes to this fork first. Open a pull request into the fork's `main`; do not commit straight to `main`.
- The owner runs the fork in production. A change is live once its fork PR merges and is deployed. Only after the owner verifies it live is an upstream PR prepared.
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
