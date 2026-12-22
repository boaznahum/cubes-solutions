"""Step 2: is a side with two free places easier than a side with one (Boaz, 2026-12-22)? Pictures 1 to 3 (S, W, L of
step2_five_places.py) are looked at per side the tile goes to, on every cube met while the start cubes are solved.
  1. a side with two / one free: does a picture fit, does one go, how many tries are blocked before one goes;
  2. the same by how many tiles are still down on the whole cube;
  3. three readers (two-free sides first, one-free sides first, no care): pictures and blocked tries a cube.
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json          (CUBES=100: fewer; CACHE from step2_human_list.py)
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json other    each picture, by whether the slot next to the free one
                                                                     is free or full: how often it goes, does that slot change
Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import random
import sys
from collections import Counter, defaultdict

CACHE, MODE = os.path.abspath(sys.argv[1]), (sys.argv[2:] or [""])[0]
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_five_places as F  # noqa: E402
M, T = F.M, F.T
FACE_AFTER = {"": "FRBL", "y": "RBLF", "y2": "BLFR", "y'": "LFRB"}      # faces F R B L of the held cube, by first names
TURN_OF = {"F": 0, "R": 1, "B": 2, "L": 3}


def free(st):
    """{side: number of free places} of the four sides, as the cube is held now."""
    full = Counter(v[0] for v in M.tile_places(st).values() if v)
    return {f: 2 - full[f] for f in "FRBL"}


def tries(st, names):
    """{side the tile goes to: [(picture, held cube, moves, goes)]}, in the page's order."""
    out = defaultdict(list)
    for n in names:
        for y, _ in F.HOLDS:
            for d in ("", "Dw", "Dw2", "Dw'"):
                if n == "Y" and d:
                    continue
                s = M.run(f"{y} {d}".strip(), st) if y or d else st
                for see, mv in F.PLACES[n]:
                    if T.holds(s, see):
                        out[FACE_AFTER[y][TURN_OF[see[0].split()[1]]]].append((n, s, mv, M.legal(mv, s, M.BARS)))
    return out


def solve(st, prefer, rng, stat=None, limit=60):
    """prefer: 2 / 1 (sides with that many free places first) or 0."""
    pics = blocked = 0
    last = None
    for _ in range(limit):
        down = len(T.down(st))
        if not down:
            return "finished", pics, blocked
        fr, t = free(st), tries(st, ("S", "W", "L"))
        if stat is not None:
            for f in "FRBL":
                if fr[f]:
                    goes = [x[3] for x in t[f]]
                    for k in (("free", fr[f]), ("down", min(down, 6), fr[f])):
                        stat[k, "n"] += 1
                        stat[k, "fits"] += bool(goes)
                        stat[k, "goes"] += any(goes)
                        stat[k, "tries"] += len(goes)
                        stat[k, "good"] += sum(goes)
        sides = [f for f in "FRBL" if fr[f]]
        rng.shuffle(sides)
        if prefer:
            sides.sort(key=lambda f: fr[f] != prefer)
        go = None
        for f in sides:
            for n, s, mv, ok in t[f]:
                if ok:
                    go = (n, s, mv)
                    break
                blocked += 1
            if go:
                break
        if not go:
            t2 = [x for v in tries(st, ("L2", "W2", "U", "S2", "Y")).values() for x in v if x[3]]
            t2 = [x for x in t2 if x[0] != last] or t2
            if not t2:
                return "stuck", pics, blocked
            go = t2[0][:3]
            last = go[0]
        st = M.run(go[2], go[1])
        pics += 1
    return "over", pics, blocked


def other(a):
    """Every picture that fits on the cubes met on the way: (picture, other slot) -> fits, goes, other slot left as it was."""
    i, st = a
    c, rng = Counter(), random.Random(f"o{i}")
    for _ in range(30):
        if not T.down(st):
            break
        t = [x for v in tries(st, list(F.PLACES)).values() for x in v]
        for n, s, mv, ok in t:
            see = next(see for see, m in F.PLACES[n] if m == mv)
            _, f, side = see[0].split()
            slot = (f, "L" if side == "R" else "R")
            was = {v: k for k, v in M.tile_places(s).items() if v}.get(slot)
            k = (n, "full" if was else "free")
            c[k, "fits"] += 1
            if ok:
                now = {v: k for k, v in M.tile_places(M.run(mv, s)).items() if v}
                c[k, "goes"] += 1
                c[k, "same"] += now.get(slot) == was
                c[k, "filled"] += (f, side) in now
        good = [x for x in t if x[3] and x[0] in ("S", "W", "L")] or [x for x in t if x[3]]
        if not good:
            break
        _, s, mv, _ = rng.choice(good)
        st = M.run(mv, s)
    return c


def job(a):
    i, st = a
    stat = Counter()
    res = [solve(st, p, random.Random(f"{i}"), stat if p == 0 else None) for p in (2, 1, 0)]
    return res, stat


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    if MODE == "other":
        with mp.Pool() as p:
            c = sum(p.map(other, list(enumerate(cubes)), chunksize=5), Counter())
        for n in F.PLACES:
            for o in ("free", "full"):
                k = (n, o)
                print(f"{n:3} other slot {o}: fits {c[k, 'fits']:5}  goes {100 * c[k, 'goes'] / max(1, c[k, 'fits']):3.0f}%  "
                      f"of these: slot filled {c[k, 'filled']}/{c[k, 'goes']}, other slot as it was {c[k, 'same']}/{c[k, 'goes']}")
        sys.exit()
    with mp.Pool() as p:
        out = p.map(job, list(enumerate(cubes)), chunksize=5)
    stat = sum((x[1] for x in out), Counter())
    for k in sorted({k[0] for k in stat}, key=str):
        n = stat[k, "n"]
        name = f"side with {k[1]} free" if k[0] == "free" else f"{k[1]} tiles down, side with {k[2]} free"
        print(f"{name:36} seen {n:5}  a picture fits {100 * stat[k, 'fits'] / n:3.0f}%  one goes {100 * stat[k, 'goes'] / n:3.0f}%"
              f"  a try goes {100 * stat[k, 'good'] / max(1, stat[k, 'tries']):3.0f}%")
    for j, name in enumerate(("two free first", "one free first", "no care")):
        r = [x[0][j] for x in out]
        print(f"{name:16} {dict(Counter(x[0] for x in r))}  pictures {sum(x[1] for x in r) / len(r):.1f}  blocked tries {sum(x[2] for x in r) / len(r):.1f}")
