#!/usr/bin/env python3
"""Decide which CI jobs a change needs.

Reads the files changed by a pull request and maps them onto the job groups in paths.json. Anything that is
not a pull request, or whose changed files cannot be determined, runs every group. A changed file that no rule
claims runs the product jobs, so an unknown path can never skip a check it should have triggered.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = Path(__file__).with_name("paths.json")


def compile_pattern(pattern):
    out = []
    i = 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif pattern[i] == "*":
            out.append("[^/]*")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return re.compile("^" + "".join(out) + "$")


def matches(path, patterns):
    return any(compile_pattern(p).match(path) for p in patterns)


def classify(files, rules):
    groups = {name: False for name in rules["groups"]}
    groups.update({"docs": False, "code": False})
    for path in files:
        if matches(path, rules["ignored"]):
            continue
        claimed = False
        if matches(path, rules["docs"]):
            groups["docs"] = True
            claimed = True
        else:
            groups["code"] = True
        for name, patterns in rules["groups"].items():
            if matches(path, patterns):
                groups[name] = True
                claimed = True
        if not claimed:
            for name in rules["unmatched_triggers"]:
                groups[name] = True
    return groups


def all_groups(rules):
    names = list(rules["groups"]) + ["docs", "code"]
    return {name: True for name in names}


def changed_files():
    parents = subprocess.run(
        ["git", "rev-list", "--parents", "-n", "1", "HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    fields = parents.stdout.split()
    if parents.returncode != 0 or len(fields) != 3:
        return None
    diff = subprocess.run(
        ["git", "diff", "--name-only", fields[1], "HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if diff.returncode != 0:
        return None
    return [line for line in diff.stdout.splitlines() if line]


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--event", required=True)
    args = parser.parse_args(argv)
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    files = changed_files() if args.event == "pull_request" else None
    result = all_groups(rules) if files is None else classify(files, rules)
    lines = [f"{name}={'true' if on else 'false'}" for name, on in result.items()]
    print("\n".join(lines))
    target = os.environ.get("GITHUB_OUTPUT")
    if target:
        with open(target, "a", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
