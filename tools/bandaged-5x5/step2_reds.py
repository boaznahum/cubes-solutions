"""Step 2: the exact red outlines. For each picture (step2_five_places.PLACES) every place where another long tile blocks its
moves: each place is tried alone, so "no long tile in a red outline" = "the moves go", with nothing left out. Then checked on
every cube met on the way of the start cubes: is that rule ever wrong, and which red places are ever used?
    python3 tools/bandaged-5x5/step2_reds.py CACHE.json          (CUBES=100: fewer; CACHE from step2_human_list.py)
Imported by the page and the robot's test (reds, grid). Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import random
import sys
from collections import Counter

if __name__ == "__main__":
    CACHE = os.path.abspath(sys.argv[1])
    sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_five_places as F  # noqa: E402
M, T = F.M, F.T
# Flat on yellow: held with the free slot in front, right under the tile's end; the tile goes over to the opposite slot
F.PLACES["Y"] = [(["empty F R", "tile U44 U54"], "r"), (["empty F L", "tile U42 U52"], "l'")]
# Standing low, anywhere: it only turns, to flat on white with its end on the back. Needs no free slot, and no tile blocks it
F.PLACES["T"] = [(["tile F42 F52"], "Lw2 Dw2 Lw Dw2 Lw2"), (["tile F44 F54"], "Rw2 Dw2 Rw' Dw2 Rw2")]
# Lying across, anywhere: the same moves only turn it, to flat on white; needs no free slot either (the 4 real ways with no case)
F.PLACES["A"] = [(["tile F41 F42"], "Lw2 Dw2 Lw Dw2 Lw2"), (["tile F44 F45"], "Rw2 Dw2 Rw' Dw2 Rw2")]
# Flat on white under the free slot, by another way than W2 (other red places); the other back slot must be free (cube w5000:1758)
F.PLACES["W3"] = [(["empty F R", "tile D14 D24"], "Fw2 l Fw2"), (["empty F L", "tile D12 D22"], "Fw2 r' Fw2")]
GRID = {M.grid_sticker(f, r, c)[0]: [] for f in "FRBLUD" for r in range(1, 6) for c in range(1, 6)}
for _f in "FRBLUD":
    for _r in range(1, 6):
        for _c in range(1, 6):
            GRID[M.grid_sticker(_f, _r, _c)[0]].append(f"{_f}{_r}{_c}")
SPOTS = []                                          # every place a long tile of step 2 can lie in: (edge half, X-centre)
for _w in M.POSITIONS:
    if M.kind(_w) == "wing":
        for _x in M.POSITIONS:
            if sum(abs(a - b) for a, b in zip(_w, _x)) == 1 and sum(1 for a in _x if abs(a) == 2) == 1 \
                    and sorted(map(abs, _x)) == [1, 1, 2]:
                SPOTS.append((_w, _x))


def grid(spot):
    """The two squares of a tile on the face where it shows whole, e.g. "F14 F24"."""
    a, b = GRID[spot[0]], GRID[spot[1]]
    return " ".join(next((p, q) for p in a for q in b if p[0] == q[0]))


def reds(mv, own):
    """Every place (but the moving tile's own) where a long tile would be cut by a turn of mv."""
    return [s for s in SPOTS if grid(s) != own and not M.legal(mv, M.SOLVED, [s])]


RED = {(n, k): reds(mv, " ".join(next(x for x in see if x.startswith("tile")).split()[1:]))
       for n, v in F.PLACES.items() for k, (see, mv) in enumerate(v)}


def job(a):
    i, st = a
    rng, c = random.Random(f"red{i}"), Counter()
    for _ in range(25):
        if not T.down(st):
            break
        ok = []
        for y, _ in F.HOLDS:
            for d in ("", "Dw", "Dw2", "Dw'"):
                s = M.run(f"{y} {d}".strip(), st) if y or d else st
                loc = M.where(s)
                lie = {(loc[p], loc[q]) for p, q in M.EDGE_TILES}
                for n, v in F.PLACES.items():
                    for k, (see, mv) in enumerate(v):
                        if T.holds(s, see):
                            hit = lie & set(RED[n, k])
                            goes = M.legal(mv, s, M.BARS)
                            c[n, k, "right" if goes == (not hit) else "WRONG"] += 1
                            for h in hit:
                                c[n, k, "used", grid(h)] += 1
                            if goes:
                                ok.append((n, s, mv))
        good = [x for x in ok if x[0] in ("S", "W", "L")] or ok
        if not good:
            break
        _, s, mv = rng.choice(good)
        st = M.run(mv, s)
    return c


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    print(len(SPOTS), "places a tile can lie in")
    with mp.Pool() as p:
        c = sum(p.map(job, list(enumerate(cubes)), chunksize=5), Counter())
    for n, v in F.PLACES.items():
        for k, (see, mv) in enumerate(v):
            used = {g: c[n, k, "used", g] for g in map(grid, RED[n, k])}
            print(f"{n}{'RL'[k]} {mv:18} rule right {c[n, k, 'right']}, wrong {c[n, k, 'WRONG']}; red:", ", ".join(f"{g} ({u})" for g, u in used.items() if u),
                  "| never used:", ", ".join(g for g, u in used.items() if not u) or "-")
