"""Step 2 with Boaz's loops (2026-12-22): "look on all sources in current position of D ... iterate all targets that match
the source ... rotate Uw ... rotate Dw ... analyze from the statistics what most outer what is most inner". Measures:
  1. is turning Uw a loop of its own, or the same as turning Dw?      2. in how many places in front can a source lie, and
  which target does each have?      3. at a turn of the recipe: how often does something fit without any Dw, after one ...
  4. what it costs to find a fit with each loop outside (Dw, side in front, source, free slot): Dw turns and whole-cube turns
  5. for a source in front: how often each question says no (target free? red empty?), to ask the quickest one first
    python3 tools/bandaged-5x5/step2_loops.py CACHE.json          (CUBES=100: fewer)
Whether the recipe always finishes: step2_one_loop.py CACHE ends|safe "S-/W-/L/L2+/W2+/S2+/Y+ U S2- Y- L2-".
Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import random
import sys
from collections import Counter

CACHE = os.path.abspath(sys.argv[1])
sys.argv = [sys.argv[0], CACHE, "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_one_loop as L  # noqa: E402
F, M, T, R = L.F, L.M, L.T, L.R
WINS = {"S-", "W-", "L+", "L2+", "W2+", "S2+", "Y+"}
LATER = ["U+", "S2-", "Y-", "L2-"]
YS, DS = ["", "y", "y2", "y'"], ["", "Dw", "Dw2", "Dw'"]


def cells(st):
    """{(side, Dw): [(name, source, held cube, moves)]} that fit, with every one of the 16 ways to hold and turn."""
    out = {}
    for i, y in enumerate(YS):
        for j, d in enumerate(DS):
            s = M.run(f"{y} {d}".strip(), st) if y or d else st
            loc = M.where(s)
            at = {(loc[p], loc[q]): p for p, q in M.EDGE_TILES}
            here = []
            for n, v in F.PLACES.items():
                for k, (see, mv) in enumerate(v):
                    if T.holds(s, see) and not set(at) & set(R.RED[n, k]):
                        src = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in see[1].split()[1:]}
                        here.append((n + "+-"[any(L.SLOT[q] in at for q in L.SECOND[n, k])], next(p for sp, p in at.items() if set(sp) == src), s, mv))
            out[i, j] = here
    return out


def walk(outer, win, rng):
    """Turns made until the first fit: the outer loop's and the inner loop's; each new outer step goes once more round inside."""
    a = b = 0
    for x in range(4):
        for z in range(4):
            i, j = (z, x) if outer == "Dw" else (x, z)
            if win[i, j]:
                return a, b
            b += z < 3
        a += 1
    return a, b


def job(a):
    i, st = a
    rng, c = random.Random(f"o{i}"), Counter()
    sh = L.shape(st)
    c["Uw changes nothing but the hold", all(M.legal(u, st, M.BARS) and L.shape(M.run(u, st)) == sh for u in ("Uw", "Uw'", "Uw2"))] += 1
    for _ in range(40):
        if L.ups(st) == 8:
            c["finished"] += 1
            break
        c["turns"] += 1
        cs = cells(st)
        win = {k: [x for x in v if x[0] in WINS] for k, v in cs.items()}
        loose = 8 - L.ups(st)
        first = next((j for j in range(4) if any(win[i, j] for i in range(4))), None)
        c["Dw turns needed", "none fits" if first is None else first] += 1
        c["Dw", min(loose, 4), "none fits" if first is None else first] += 1
        for y in YS:                                        # the questions, for every source in front now
            s = M.run(y, st) if y else st
            loc = M.where(s)
            lie = {(loc[p], loc[q]) for p, q in M.EDGE_TILES}
            for n in ("S", "W", "L"):
                for k, (see, mv) in enumerate(F.PLACES[n]):
                    if T.holds(s, see[1:]):
                        c["source in front"] += 1
                        if not T.holds(s, see[:1]):
                            c["target occupied"] += 1
                        else:
                            c["target free"] += 1
                            c["target free, red empty"] += not lie & set(R.RED[n, k])
        if first is None:
            for name in LATER:
                hit = [x for v in cs.values() for x in v if x[0] == name]
                if hit:
                    c["then", name] += 1
                    break
            else:
                c["STUCK"] += 1
                out = [M.run("r", M.run(f"{y} {d}".strip(), st)) for y in YS for d in DS
                       if M.legal(f"{y} {d} r".strip(), st, M.BARS)]
                c["STUCK at", loose, "tiles down:", " | ".join(sorted(R.grid(x) for x in L.spots(st) if x not in map(tuple, L.SLOT.values()))),
                  "after r a picture fits:", f"{sum(bool(L.fits(x)) for x in out)} of {len(out)} ways"] += 1
                break
        else:
            for o in ("Dw", "side"):
                x, y = walk(o, win, rng)
                c[o + " outside", "Dw turns"] += x if o == "Dw" else y
                c[o + " outside", "whole-cube turns"] += y if o == "Dw" else x
            c["found"] += 1
            hit = win[next((i, j) for j in range(4) for i in range(4) if win[i, j])]
        _, _, s, mv = rng.choice(hit)
        st = M.run(mv, s)
    return c


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    print("source in front -> target, moves:")
    for n, v in F.PLACES.items():
        for see, mv in v:
            print("  ", n, see[1], "->", see[0], mv)
    with mp.Pool() as p:
        c = sum(p.map(job, list(enumerate(cubes)), chunksize=4), Counter())
    for k, v in sorted(c.items(), key=str):
        print(k, v)
    for o in ("Dw", "side"):
        print(f"{o} outside: Dw turns {c[o + ' outside', 'Dw turns'] / c['found']:.2f}, whole-cube turns {c[o + ' outside', 'whole-cube turns'] / c['found']:.2f} a fit")
