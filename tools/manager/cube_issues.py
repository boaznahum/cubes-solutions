#!/usr/bin/env python3
"""Every open issue of one cube, with its labels and the cube's own lines, for the list of what is left.

    python3 tools/manager/cube_issues.py 3x3

Reads only. One line for each open issue that has a label of that cube (3x3-app, 3x3-guide, 3x3-video, 3x3-live).
"""
import json, re, subprocess, sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
cube = sys.argv[1]


def gh(path):
    return json.loads(subprocess.run(["gh", "api", path], capture_output=True, text=True, check=True).stdout)


issues = []
for page in range(1, 20):
    got = gh(f"repos/boaznahum/cubes-solutions/issues?state=open&per_page=100&page={page}")
    issues += got
    if len(got) < 100:
        break
for i in sorted(issues, key=lambda x: x["number"]):
    labels = [l["name"] for l in i["labels"]]
    if not any(l.startswith(cube + "-") for l in labels):
        continue
    lines = [l[:120] for l in (i["body"] or "").splitlines() if re.match(rf"- \[.\] {re.escape(cube)} ", l, re.I)]
    keep = [l for l in labels if l in ("todo", "working", "blocked", "live-check", "urgent", "later", "need-confirmation") or l.startswith(cube + "-")]
    print(i["number"], keep, i["title"][:70], "||", " / ".join(lines))
