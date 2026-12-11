#!/usr/bin/env python3
"""Record an opened upstream PR in tooling/fork-changes/changes.json for the fork PR that carried the fix."""

import argparse
import json
import sys
from pathlib import Path

MANIFEST = Path(__file__).resolve().parents[1] / "fork-changes" / "changes.json"


def render(data):
    lines = ["{", '  "ignore": {']
    ignore = data["ignore"]
    lines.append(f'    "prs": {json.dumps(ignore["prs"])},')
    lines.append(f'    "commits": {json.dumps(ignore["commits"])}')
    lines.append("  },")
    lines.append('  "changes": [')
    lines.append(",\n".join("    " + json.dumps(entry) for entry in data["changes"]))
    lines.append("  ]")
    lines.append("}")
    return "\n".join(lines) + "\n"


def find_entry(data, pr):
    for entry in data["changes"]:
        if entry.get("pr") == pr:
            return entry
    raise SystemExit(f"fork PR {pr} has no entry in the changes manifest")


def record(data, pr, branch, upstream_pr):
    entry = find_entry(data, pr)
    entry["upstream_branch"] = branch
    if upstream_pr is not None:
        entry["upstream_pr"] = upstream_pr
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    parser.add_argument("--pr", type=int, required=True)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--upstream-pr", type=int)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.manifest.read_text())
    if args.verify:
        find_entry(data, args.pr)
        return 0
    if args.upstream_pr is None:
        parser.error("--upstream-pr is required unless --verify is given")
    args.manifest.write_text(render(record(data, args.pr, args.branch, args.upstream_pr)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
