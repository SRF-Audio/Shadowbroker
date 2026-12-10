#!/usr/bin/env python3
"""Fail an upstream-bound fix branch that carries fork-only commits or touches fork-owned paths.

Only branches named fix/<slug>-upstream are upstream-bound; every other branch passes untouched.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORK_PATHS = Path(__file__).with_name("fork_paths.txt")
UPSTREAM_BRANCH = re.compile(r"^fix/.+-upstream$")


def git(*args):
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def is_upstream_branch(name):
    return bool(UPSTREAM_BRANCH.match(name))


def load_fork_paths(path=FORK_PATHS):
    return [line.strip() for line in path.read_text().splitlines() if line.strip()]


def is_fork_path(changed, patterns):
    for pattern in patterns:
        if pattern.endswith("/"):
            if changed.startswith(pattern):
                return True
        elif changed == pattern:
            return True
    return False


def fork_only_commits(head, upstream, main):
    branch = set(git("rev-list", head, "--not", upstream).split())
    fork = set(git("rev-list", main, "--not", upstream).split())
    return sorted(branch & fork)


def fork_path_changes(head, upstream, patterns):
    base = git("merge-base", upstream, head).strip()
    changed = git("diff", "--name-only", base, head).split("\n")
    return sorted(path for path in changed if path and is_fork_path(path, patterns))


def problems(branch, head, upstream, main, patterns):
    if not is_upstream_branch(branch):
        return []
    found = []
    leaked = fork_only_commits(head, upstream, main)
    if leaked:
        found.append(
            "branch contains fork-only commits, recut it from upstream-main: "
            + ", ".join(sha[:12] for sha in leaked)
        )
    touched = fork_path_changes(head, upstream, patterns)
    if touched:
        found.append("branch touches fork-owned paths: " + ", ".join(touched))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--upstream", default="origin/upstream-main")
    parser.add_argument("--main", default="origin/main")
    args = parser.parse_args()
    if not is_upstream_branch(args.branch):
        print(f"{args.branch} is not upstream-bound, nothing to check")
        return 0
    found = problems(args.branch, args.head, args.upstream, args.main, load_fork_paths())
    for line in found:
        print(f"::error::{line}")
    if found:
        return 1
    print(f"{args.branch} is clean against {args.upstream}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
