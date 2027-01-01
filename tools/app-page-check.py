"""Are the common page for all apps (how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md) and the list of features (CAPABILITIES.md beside it) complete and true?   python3 tools/app-page-check.py [--offline]

1. Every folder in apps/ is in the table "The apps", with its app session and its QA session, and has the files that every app must have.
2. "The features": every feature says something for every app: yes, todo, no: why, or an issue (#14).
3. Every issue of every app, and every one with the label "all-apps", is named on the page. A cell with an issue that is live now must say yes. An issue for all apps has a line for each app, "- [ ] 3x3 app: ...": it is live there when the line is ticked, says "no", or the issue has the label "3x3-live" (rules/issues.md, "Live, for each cube"). LOOK: a cell with yes, and the issue isn't live: is it in work again after Boaz's comment, or is the cell wrong? No error.
--offline: without GitHub, so without 3. Exit 1: something is wrong. Every QA runs it (test/qa.py)."""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PAGE, LIST = "how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md", "how-to-create-a-cube/CAPABILITIES.md"
MUST = ["README.md", "PLAN.md", "index.html", "test/qa.py", "test/comments.cjs", "test/site.cjs", "test/live.cjs", "test/stress.py", "test/one_voice.cjs", "test/update.cjs"]
page, features = (open(os.path.join(ROOT, f), encoding="utf-8").read() for f in (PAGE, LIST))
ISSUES = os.path.join(ROOT, "how-to-create-a-cube/ISSUES.md")      # the table of the issues, once it has a file of its own
page += "\n" + open(ISSUES, encoding="utf-8").read() if os.path.exists(ISSUES) else ""
text, bad = page + features, []


def table(title, text):
    """The rows of the first table under a heading, as lists of cells; the header first."""
    part = re.split(r"^##+ ", re.split(rf"^##+ {title}\n", text, maxsplit=1, flags=re.M)[1], maxsplit=1, flags=re.M)[0]
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in part.split("\n") if line.startswith("|")]
    return [r for r in rows if not set("".join(r)) <= set("-: ")]


def issues():
    got = []
    for page in range(1, 20):
        r = subprocess.run(["gh", "api", f"repos/boaznahum/cubes-solutions/issues?state=all&creator=boaznahum&per_page=100&page={page}"], capture_output=True, text=True)
        if r.returncode:
            sys.exit("GitHub doesn't answer (--offline: without it): " + r.stderr.strip())
        part = json.loads(r.stdout)
        got += part
        if len(part) < 100:
            return [i for i in got if "pull_request" not in i]


apps = {r[0]: r for r in table("The apps", page)[1:]}
line = re.search(r"^Only begun: ([^.]+)\.", text, re.M)
begun = set(line.group(1).split(", ")) if line else set()      # their issues don't have to be on the page yet
folders = {label: re.search(r"`([^`]+)`", r[1]).group(1) for label, r in apps.items()}
for d in sorted(os.listdir(os.path.join(ROOT, "apps"))):
    if os.path.isfile(os.path.join(ROOT, "apps", d, "index.html")) and d not in folders.values():
        bad.append(f'apps/{d} is not in the table "The apps"')
for label, folder in folders.items():
    bad += [f"{label}: apps/{folder}/{f} is missing" for f in MUST if not os.path.exists(os.path.join(ROOT, "apps", folder, f))]
    bad += [f"{label}: no {what} session in the table" for what, cell in zip(("app", "QA"), apps[label][3:5]) if not cell]

def live_label(app):
    """"3x3 app": 3x3-live. A cube with a name of more words has that of its folder: "Bandaged 3x3 app": bandaged-3x3-tiles-live"""
    words = app.split()[:-1]
    return (words[0].lower() if len(words) == 1 else folders.get(app, "-".join(words).lower())) + "-live"


head, *rows = table("The features", features)
if head[1:] != list(apps):
    bad.append(f"The features: the columns are {head[1:]}, the apps are {list(apps)}")
cells = []
for r in rows:
    if r[0].startswith("**") and not any(r[1:]):
        continue
    if len(r) != len(head):
        bad.append(f"{r[0][:60]}: {len(r) - 1} cells for {len(head) - 1} apps")
        continue
    for label, cell in zip(head[1:], r[1:]):
        cells.append((label, r[0], cell))
        if not re.fullmatch(r"yes|todo(: .+)?|no: .+|#\d+", cell):
            bad.append(f'{label}, "{r[0][:60]}": "{cell}" is not yes, todo, no: why, or an issue')

if "--offline" not in sys.argv:
    called = {label.lower(): label for label in apps}      # "Polaris app: ..." is the topic "polaris app" too
    named, done, topic, look = {int(n) for n in re.findall(r"#(\d+)", text)}, {}, {}, []
    lines = {}      # (issue for all apps, app): is it live there?
    for a, b in re.findall(r"#(\d+) to #(\d+)", text):
        named |= set(range(int(a), int(b) + 1))
    for i in issues():
        labels, n = [x["name"] for x in i["labels"]], i["number"]
        topic[n], done[n] = called.get(i["title"].split(":")[0].lower(), i["title"].split(":")[0]), i["state"] == "closed" or "live-check" in labels and "all-apps" not in labels
        if "all-apps" in labels:
            if "live-check" in labels and i["state"] == "open":
                bad.append(f'#{n}: an "All apps" issue has "<cube>-live", never "live-check"')
            for tick, app, state in re.findall(r"^- \[(.)\] ([^:\n]+): *(\w+)", i["body"] or "", re.M):
                lines[n, app if app in apps else app.lower()] = i["state"] == "closed" or tick == "x" or state == "no" or live_label(app) in labels
        if topic[n] in begun:
            continue
        if (topic[n] in apps or topic[n].endswith(" app") or topic[n].lower() == "all apps" or "all-apps" in labels) and n not in named and i.get("state_reason") != "not_planned":
            bad.append(f'#{n} "{i["title"]}" is not on the page: a line in "The features", or in "The issues"')
        if topic[n].endswith(" app") and topic[n] not in apps:
            bad.append(f'#{n}: the topic "{topic[n]}" is not in the table "The apps"')
    for label, feature, cell in cells:
        mine = [int(n) for n in re.findall(r"#(\d+)", feature) if topic.get(int(n)) == label or (int(n), label) in lines]
        if re.fullmatch(r"#\d+", cell) and lines.get((int(cell[1:]), label), done.get(int(cell[1:]))):
            bad.append(f'{label}, "{feature[:60]}": {cell} is live, so the cell is yes')
        for n in mine if cell == "yes" else []:
            if not lines.get((n, label), done[n]):
                look.append(f'LOOK  {label}, "{feature[:60]}": yes, but #{n} is not live. Right only if it was live and is in work again')
    print("\n".join(look), end="\n" if look else "")

print("\n".join(bad) if bad else f"{LIST}: {len(apps)} apps, {len(cells) // max(1, len(apps))} features, complete")
sys.exit(1 if bad else 0)
