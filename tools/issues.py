#!/usr/bin/env python3
"""The open issues of one cube, one short line each, and what changed since the last look. Reads only.

    python3 tools/issues.py CUBE [app|guide|video] [--since 2027-01-02T08:00:00Z]      # CUBE as in the role ids: 3x3, bandaged, bandaged-3x3-tiles
    bash tools/role.sh issues                                                          # the same for my role, and it remembers when I looked

"*": changed since the last look (text, comment or label): read that one. Work on an issue: read it whole, with its comments.
--from FILE: the issues from a file, for the test.
"""
import argparse, json, re, subprocess

p = argparse.ArgumentParser()
p.add_argument("cube"); p.add_argument("job", nargs="?", choices=["app", "guide", "video"]); p.add_argument("--since", default=""); p.add_argument("--from", dest="file")
a = p.parse_args()
REPO = "repos/boaznahum/cubes-solutions/issues"
SPOKEN = {"bandaged-3x3-tiles": "(?:bandaged 3x3|bicube 3x3)", "bandaged": "bandaged(?! 3x3)"}.get(a.cube, re.escape(a.cube))      # the cube's name in the lines of an issue for all


def read(query):
    got = []
    for page in range(1, 30):
        part = json.loads(subprocess.run(["gh", "api", f"{REPO}?{query}&per_page=100&page={page}"], capture_output=True, text=True, check=True).stdout)
        got += part
        if len(part) < 100:
            return got


if a.file:
    every = json.load(open(a.file, encoding="utf-8"))
    opened, closed = [i for i in every if i["state"] == "open"], [i for i in every if i["state"] == "closed"]
else:
    opened, closed = read("state=open"), read(f"state=closed&since={a.since}") if a.since else []
jobs = [a.job] if a.job else ["app", "guide", "video"]
mine = {f"{a.cube}-{j}" for j in jobs}
names = lambda i: {l["name"] for l in i["labels"]}
ours = lambda some: sorted((i for i in some if "pull_request" not in i and names(i) & mine), key=lambda i: ("urgent" not in names(i), i["number"]))
new = lambda i: bool(a.since) and i["updated_at"] > a.since
groups = {"working": [], "todo": [], "blocked": [], "later": [], "live-check": [], "no status": []}
for i in ours(opened):
    labels, line = names(i), ""
    if "all-apps" in labels or len({l.rsplit("-", 1)[0] for l in labels if re.search(r"-(app|guide|video)$", l)}) > 1:      # for several cubes: our own line says where it stands here
        own = [m[1] for l in (i["body"] or "").splitlines() if (m := re.match(rf"- \[.\] ((?:{SPOKEN}) ?(?:{'|'.join(jobs)})?:.*)", l.strip(), re.I))]
        line = " | " + " / ".join(own)[:130] if own else " | no line for this cube in it"
    where = "" if a.job else ",".join(sorted(l.rsplit("-", 1)[1] for l in labels & mine)) + ": "
    kind = next((g for g in ("blocked", "later", "working", "todo", "live-check") if g in labels), "no status")
    if line and re.search(r":\s*\**live", line, re.I):
        kind = "live-check"
    groups[kind].append((i, f"{'*' if new(i) else ' '} #{i['number']} {'URGENT ' if 'urgent' in labels else ''}{where}{i['title'][:100]}{line}"))
for kind, head in (("working", "In work"), ("todo", "To do"), ("blocked", "Blocked, waits for something"), ("no status", "Without a status label"), ("later", "Later")):
    if groups[kind]:
        print(f"{head} ({len(groups[kind])}):"); print("\n".join(l for _, l in groups[kind]))
live = groups["live-check"]
short = lambda l: l if len(l) < 170 else l[:170].rstrip() + "…"
if live:
    print(f"Live, Boaz looks at it ({len(live)}): " + " ".join(f"#{i['number']}" for i, _ in live))
    print("\n".join(short(l) for i, l in live if new(i)), end="\n" if any(new(i) for i, _ in live) else "")
if gone := ours(closed):
    print("Closed since the last look, or changed after it: " + " ".join(f"#{i['number']}" for i in gone))
print(f"{sum(map(len, groups.values()))} open" + (f"; * changed since {a.since}" if a.since else "; the first look, so nothing is marked as changed"))
