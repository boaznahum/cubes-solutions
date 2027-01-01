#!/usr/bin/env python3
"""Changes one line under "Where it stands" in an issue for all apps. Only the manager writes to the issues (rules/issues.md).

    python3 tools/manager/issue_line.py 275 "3x3 app" "live, Boaz looks. To check: 1.48, ..."
    python3 tools/manager/issue_line.py 219 "3x3 guide" "live, good (Boaz, 2027-01-01)" --tick    # only on Boaz's word
    python3 tools/manager/issue_line.py 275 "3x3 app" "working" --dry                             # shows it, writes nothing

It reads the issue fresh, and stops if the line isn't there exactly once. The labels are changed apart from it.
"""
import argparse, json, re, subprocess

a = argparse.ArgumentParser()
a.add_argument("number", type=int); a.add_argument("who"); a.add_argument("text")
a.add_argument("--tick", action="store_true"); a.add_argument("--dry", action="store_true")
a = a.parse_args()
url = f"repos/boaznahum/cubes-solutions/issues/{a.number}"
body = json.loads(subprocess.check_output(["gh", "api", url]))["body"].replace("\r\n", "\n")
lines = body.split("\n")
found = [i for i, l in enumerate(lines) if re.match(rf"- \[[ x]\] {re.escape(a.who)}:", l)]
if len(found) != 1:
    raise SystemExit(f"#{a.number}: {len(found)} lines for \"{a.who}\", nothing written")
new = f"- [{'x' if a.tick else ' '}] {a.who}: {a.text}"
print("was:", lines[found[0]], "\nnow:", new)
if not a.dry:
    lines[found[0]] = new
    subprocess.run(["gh", "api", "-X", "PATCH", url, "--input", "-", "--silent"],
                   input=json.dumps({"body": "\n".join(lines)}).encode(), check=True)
