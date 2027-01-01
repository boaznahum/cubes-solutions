"""How do the "All apps" issues stand, and is their form right?   python3 tools/manager/all_apps.py

Reads only. For each open issue with the label "all-apps": one mark for each app, and what is wrong: no lines, a label that doesn't fit
its line, a status that doesn't fit, or a copy ("before: #36") that is still open. The rules: rules/issues.md. Exit 1: something is wrong."""
import json
import re
import subprocess
import sys

issues, bad = {}, []
for page in range(1, 20):
    got = json.loads(subprocess.run(["gh", "api", f"repos/boaznahum/cubes-solutions/issues?state=all&creator=boaznahum&per_page=100&page={page}"], capture_output=True, text=True, check=True).stdout)
    issues.update({i["number"]: i for i in got})
    if len(got) < 100:
        break
STATUS = {"todo": "todo", "working": "working", "blocked": "blocked"}      # "live": the label of the cube, 3x3-live; "has": it has it, no status
FOLDER = {"Bandaged 3x3": "bandaged-3x3-tiles"}      # a cube with a name of more words: its labels have the name of its folder


def cube(app):
    name = re.sub(r" app$", "", app)
    return FOLDER.get(name, name.split()[0].lower())


shown = 0
for n, i in sorted(issues.items()):
    labels = {x["name"] for x in i["labels"]}
    if "all-apps" not in labels or i["state"] == "closed":
        continue
    shown += 1
    lines = re.findall(r"^- \[(.)\] ([^:\n]+): *(\w+)(.*)$", i["body"] or "", re.M)
    print(f"#{n} {i['title'][10:70]}: " + ", ".join(f"{app} {'good' if tick == 'x' else state}" for tick, app, state, _ in lines))
    if not lines:
        bad.append(f"#{n}: no lines")
    left = [(app, state) for tick, app, state, _ in lines if tick != "x" and state != "no"]
    want = {cube(app) + "-app" if app.endswith(" app") else app.lower().replace(" ", "-") for app, _ in left} | {cube(app) + "-live" if state == "live" else STATUS.get(state, f"?{state}") for app, state in left if state != "has"}
    have = {x for x in labels if x.endswith(("-app", "-guide", "-live")) or x == "live-check" or x in STATUS.values()}
    if want != have:
        bad.append(f"#{n}: missing {sorted(want - have)}, too much {sorted(have - want)}")
    if not left:
        bad.append(f"#{n}: nothing is left, close it")
    bad += [f"#{n}: the copy #{c} is still open" for *_, rest in lines for c in re.findall(r"before: #(\d+)", rest) if issues[int(c)]["state"] == "open"]
print("\n".join(bad) if bad else f"{shown} issues, all right")
sys.exit(1 if bad else 0)
