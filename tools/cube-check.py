"""What does this cube lack, compared with the list of what a cube must have (how-to-create-a-cube/CAPABILITIES.md) and with every issue for all apps?
Boaz says "check the 3x3": how-to-create-a-cube/CHECK-A-CUBE.md; this is its first step. It only reads.

    python3 tools/cube-check.py 3x3 [--quick]      --quick: without model.py, which takes minutes for some puzzles

1. The app: every cell of its column that isn't "yes". 2. Every issue "All apps", open or closed: has it a line for this app, a row in the list, and is it live here?
(An issue that is in 1 isn't said again.) 3. The cube's own open issues, and the bugs of other cubes that may be here too. 4. The checks of the guide that need no browser, and its videos' folder.
Exit 1: something is missing. What it can't see ("by eye") it only names."""
import json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REPO = "repos/boaznahum/cubes-solutions/issues"
read = lambda f: open(os.path.join(ROOT, f), encoding="utf-8").read()


def table(title, text):
    """The rows of the first table under a heading, as lists of cells."""
    part = re.split(r"^##+ ", re.split(rf"^##+ {title}\n", text, maxsplit=1, flags=re.M)[1], maxsplit=1, flags=re.M)[0]
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in part.split("\n") if l.startswith("|")]
    return [r for r in rows if not set("".join(r)) <= set("-: ")]


def issues():
    got = []
    for page in range(1, 50):
        r = subprocess.run(["gh", "api", f"{REPO}?state=all&per_page=100&page={page}"], capture_output=True, text=True)
        if r.returncode:
            sys.exit("GitHub doesn't answer: " + r.stderr.strip())
        part = json.loads(r.stdout)
        got += part
        if len(part) < 100:
            return [i for i in got if "pull_request" not in i]


apps = {}       # the cube's name, as in its labels -> (topic of its app, folder of the app, folder of the guide)
for topic, app, guide, *_ in table("The apps", read("how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md"))[1:]:
    folder, guide = re.search(r"`([^`]+)`", app)[1], guide.strip("`")
    apps["bandaged-3x3-tiles" if topic == "Bandaged 3x3 app" else topic.split()[0].lower()] = topic, folder, guide
args = [a for a in sys.argv[1:] if a != "--quick"]
if len(args) != 1 or args[0].lower() not in apps:
    sys.exit(f"python3 tools/cube-check.py CUBE [--quick]      CUBE: {', '.join(apps)}")
cube = args[0].lower()
topic, folder, guide = apps[cube]
listed, lacks = read("how-to-create-a-cube/CAPABILITIES.md"), 0


def say(title, lines, missing=True):
    global lacks
    lacks += len(lines) if missing else 0
    print(f"\n## {title}: {len(lines) or 'nothing'}", *(f"- {l}" for l in lines), sep="\n")


plain = lambda t: re.sub(r"\*\*|`", "", t)
head, *rows = table("The features", listed)
column = head.index(topic)
told = [r for r in rows if len(r) == len(head) and any(r[1:]) and not re.match(r"yes|no: ", r[column])]
say("The app: not there yet", [f"{r[column]}: {plain(r[0])[:150]}" for r in told])
# A "yes" is not believed where its row names a test for every app, `apps/shared/test/NAME APP`: the test is run (Boaz, 2027-01-01). --quick: not run, only named.
proof, unproven = [], []
OWN = {("_kept.mjs", "polaris-cube"): "apps/polaris-cube/test/steps_kept.mjs", ("_kept.mjs", "bandaged-3x3-tiles"): "apps/bandaged-3x3-tiles/test/kept.mjs"}      # an app with a test of its own for it (#283)
for r in rows:
    if len(r) == len(head) and r[column] == "yes":
        for name in re.findall(r"`apps/shared/test/(\S+) APP`", r[0]):
            if "--quick" in sys.argv:
                unproven.append(f"not run: {name}, for: {plain(r[0])[:90]}")
                continue
            t = subprocess.run(["node", *([OWN[name, os.path.basename(folder)]] if (name, os.path.basename(folder)) in OWN else [f"apps/shared/test/{name}", os.path.basename(folder)])], cwd=ROOT, capture_output=True, text=True, env={**os.environ, "NODE_PATH": subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()})
            if t.returncode:
                proof.append(f"yes, but {name} says: {' / '.join(l for l in (t.stdout + t.stderr).strip().splitlines() if 'WRONG' in l or 'Error' in l)[:400] or 'exit ' + str(t.returncode)}. For: {plain(r[0])[:90]}")
say('The app: "yes" in the list, and its test says no', proof)
if unproven:
    say('The app: "yes" with a test that --quick did not run', unproven, False)
told = {int(n) for r in told for n in re.findall(r"#(\d+)", r[0])}      # their issues are not said twice

every, own, other, no_row = [], [], [], []
label = lambda i: {l["name"] for l in i["labels"]}
numbers = {int(n) for n in re.findall(r"#(\d+)", listed + "".join(read(f) for f in ("how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md", "how-to-create-a-cube/ISSUES.md") if os.path.exists(os.path.join(ROOT, f))))}
for i in sorted(issues(), key=lambda i: -i["number"]):
    n, title, names, closed = i["number"], i["title"], label(i), i["state"] == "closed"
    if i.get("state_reason") in ("not_planned", "duplicate"):
        continue
    if "all-apps" in names:
        line = re.search(rf"^- \[(.)\] {re.escape(topic)}: *(.*)$", i["body"] or "", re.M | re.I)
        if n not in numbers:
            no_row.append(f"#{n} {title}")
        if n in told:
            continue
        if not line:
            every.append(f"#{n} {'closed, ' if closed else ''}no line for this app: {title}")
        elif not (closed or line[1] == "x" or f"{cube}-live" in names or re.match(r"no\b|live|has it", line[2])):
            every.append(f"#{n} {line[2][:60]}: {title}")
    elif names & {f"{cube}-app", f"{cube}-guide", f"{cube}-video"}:
        if not closed and "live-check" not in names:
            own.append(f"#{n} {title}")
    elif "feature" not in names and not re.search(r"still missing|the whole app|: \d, |\([A-Z]\d[a-z]?\)|all the films", title) and re.match(r"(\S+ )+(app|guide|video)s?: ", title) and not re.search(r"^\W*Other cubes:", i["body"] or "", re.M) and i["created_at"] > "2026-12-27":
        other.append(f"#{n} {title}")
say('The issues for "All apps": not done here', every)
say("For all apps, but without a row in the list", no_row)
say("This cube's own open issues", own)
say('Other cubes\' bugs since 27 December that don\'t say "Other cubes: ...": here too?', other, False)


def run(name, *command, where="."):
    r = subprocess.run(command, cwd=os.path.join(ROOT, where), capture_output=True, text=True)
    return [f"{name}: {l}" for l in [l for l in (r.stdout + r.stderr).strip().split("\n") if l.strip()][-6:]] if r.returncode else []


py, found = sys.executable, []
if "--quick" not in sys.argv:
    found += run("model.py", py, "model.py", where=f"guides/{guide}")
rules = subprocess.run([py, "tools/guide-rules-check.py", guide], cwd=ROOT, capture_output=True, text=True).stdout.strip().split("\n")
found += [f"guide-rules-check.py: {l.strip()}" for l in rules if l.startswith((" ", "-")) and l.strip() and "info:" not in l]
found += run("guide-check.py", py, "tools/guide-check.py") + run("contact.py", py, "tools/contact.py")
found += [f"{f} is missing" for f in ("README.md", "cheat-sheet.html", "cheat-sheet-bw.html", "img/icon.svg") if not os.path.exists(os.path.join(ROOT, "guides", guide, f))]
say("The guide, what the scripts see", found)
say("The videos, what git shows", [] if os.path.isdir(os.path.join(ROOT, "tools", guide, "video")) else [f"no folder tools/{guide}/video/"])

eye = [f"{part}: {plain(r[0])}" for part in ("The guide", "The videos") for r in table(part, listed)[1:] if "by eye" in r[1]]
say("Look by eye", eye, False)
print(f"\n{topic[:-4]}: {lacks} things to look at")
sys.exit(bool(lacks))
