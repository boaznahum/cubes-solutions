"""Puts the guide's example cubes into the app's ready cubes, for the guide's links (#220): not in the list, marked "example".

    python3 app_examples.py --json | python3 app_add_examples.py

An id never changes (apps/polaris-cube/src/link.js): one that is there already with another cube stops it, one that is
there with the same cube stays. A new id also needs its line in apps/polaris-cube/test/link.mjs, FIXED."""
import json
import os
import sys

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apps", "polaris-cube", "cubes.json")

new = json.loads("[" + sys.stdin.read().strip().strip("[]").strip().rstrip(",") + "]")
with open(FILE) as f:
    bank = json.load(f)
have = {c["id"]: c for c in bank}
for c in new:
    old = have.get(c["id"])
    if old is None:
        bank.append({**c, "example": True})
    elif old["cube"] != c["cube"]:
        sys.exit(f"{c['id']} is another cube now: an id never changes")
with open(FILE, "w") as f:
    f.write(json.dumps(bank, indent=1) + "\n")
print(f"{len(bank)} cubes")
