#!/usr/bin/env python3
"""Tests issues.py on issues of its own.    python3 tools/issues_test.py"""
import json, pathlib, subprocess, sys, tempfile
bad = 0
def ok(what, good):
    global bad
    print("ok   " if good else "FAIL ", what); bad += not good
def issue(n, title, labels, body="", at="2027-01-01T00:00:00Z", state="open", **more):
    return dict(number=n, title=title, labels=[{"name": l} for l in labels], body=body, updated_at=at, state=state, **more)
LINES = "- [ ] bandaged app: todo, the big one\n- [x] Bandaged 3x3 app: live, Boaz looks\n- [ ] 3x3 app: working on it"
SOME = [issue(1, "one", ["3x3-app", "todo"]), issue(2, "two", ["3x3-guide", "todo", "urgent"], at="2027-01-02T09:00:00Z"), issue(3, "three", ["bandaged-3x3-tiles-app", "todo"]),
        issue(4, "All apps: four", ["all-apps", "todo", "working", "3x3-app", "bandaged-app", "bandaged-3x3-tiles-app"], LINES), issue(5, "five", ["3x3-app"]),
        issue(6, "six", ["3x3-app", "live-check"], at="2027-01-02T09:00:00Z"), issue(7, "seven", ["3x3-app", "live-check"]), issue(8, "a pull request", ["3x3-app", "todo"], pull_request={}),
        issue(9, "nine", ["3x3-app"], at="2027-01-02T09:00:00Z", state="closed"), issue(10, "ten", ["3x3-app", "todo"], None)]
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d, "i.json"); f.write_text(json.dumps(SOME))
    t = lambda *a: subprocess.run([sys.executable, pathlib.Path(__file__).with_name("issues.py"), *a, "--from", str(f)], capture_output=True, text=True).stdout
    all3, late = t("3x3"), t("3x3", "--since", "2027-01-02T00:00:00Z")
    ok("every open issue of the cube is there", all(f"#{n} " in all3 or f"#{n}\n" in all3 for n in (1, 2, 4, 5, 6, 7, 10)) and "7 open" in all3)
    ok("no other cube, no pull request", "three" not in all3 and "pull request" not in all3)
    ok("urgent first", all3.index("#2 URGENT") < all3.index("#1 "))
    ok("without a status: said", "Without a status label (1)" in all3)
    ok("the first look marks nothing", "*" not in all3)
    ok("changed since: marked, also a live one, whole", "* #2" in late and "* #6" in late and "* #1 " not in late and "* #7" not in late)
    ok("closed since: said", "#9" in late.split("Closed since")[1])
    ok("one job only", "#2" not in t("3x3", "app") and "#1 " in t("3x3", "app"))
    ok("an issue for all: the line of this cube", "3x3 app: working on it" in all3 and "the big one" in t("bandaged") and "the big one" not in t("bandaged-3x3-tiles"))
    ok("an issue for all: live here", "Live, Boaz looks at it (1): #4" in t("bandaged-3x3-tiles"))
print("all passed" if not bad else f"{bad} failed"); sys.exit(bool(bad))
