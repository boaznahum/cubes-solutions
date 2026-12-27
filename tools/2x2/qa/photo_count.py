"""Does the app show exactly the cubes that six photos fit, no one missing and no one too many (#174)?
The same photos go to the app's assemble.js and to the QA's own count (photo_fits.py), and the cubes are compared one by one, however they are held.

    python3 tools/2x2/qa/photo_count.py [APP_ROOT] [CUBES] [SEED]      (400 cubes; APP_ROOT: another checkout, e.g. the app's branch)
"""
import json
import pathlib
import random
import subprocess
import sys

import photo_fits as P

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[3]).resolve()
N, SEED = int((sys.argv[2:3] or [400])[0]), int((sys.argv[3:4] or [2])[0])
# each face row by row, as one looks straight at it: the corner of each square (U from the front, D from the front)
ROWS = {"U": "UBL UBR UFL UFR", "R": "UFR UBR DFR DBR", "F": "UFL UFR DFL DFR", "D": "DFL DFR DBL DBR", "L": "UBL UFL DBL DFL", "B": "UBR UBL DBR DBL"}
SPOTS = [(f, c) for f in "URFDLB" for c in ROWS[f].split()]

NAME = {c[0].upper(): c for c in ("yellow", "white", "blue", "green", "red", "orange")}


def rows(ring):
    """Clockwise -> row by row."""
    return "".join(ring[i] for i in (0, 1, 3, 2))


rnd, all_photos = random.Random(SEED), []
for k in range(N):
    st = P.M.run(" ".join(rnd.choice("RUF") + rnd.choice(("", "'", "2")) for _ in range(rnd.choice((2, 4, 6, 40, 40)))))      # also cubes that are nearly solved: they fit more often
    ph = [(lambda r: p[r:] + p[:r])(rnd.randrange(4)) for p in P.photos(st)]
    rnd.shuffle(ph)
    all_photos.append(ph)
got = json.loads(subprocess.run(["node", str(pathlib.Path(__file__).with_name("photo_count.mjs")), str(ROOT)], input=json.dumps([[rows([c[0].upper() for c in p]) for p in ph] for ph in all_photos]), capture_output=True, text=True, check=True).stdout)
bad, more = 0, 0
for ph, g in zip(all_photos, got):
    want = P.fits(ph)
    have = P.held_once({tuple(sorted(zip(SPOTS, (NAME[q] for q in c)))) for c in g.get("cubes", [])})
    more += len(want) > 1
    if want != have or not g.get("solvable"):
        bad += 1
        if bad < 6:
            print("DIFFERENT", ph, len(want), "fit, the app shows", len(have), g.get("error", ""))
print(f"{N} cubes, {more} with more than one that fits; the app shows others than fit: {bad}")
sys.exit(1 if bad else 0)
