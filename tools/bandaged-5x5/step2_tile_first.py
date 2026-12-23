"""Step 2 searched as a person does it (Boaz, 2026-12-22: "how I know how pictures fit"): not picture by picture, but from the
cube. Take a free slot and a loose tile; how the tile lies says which picture it is; one Dw brings it to the orange outline;
only then look at the red outlines of that one picture. Three things are measured, with a random reader:
  1. is there at most one Dw for a slot and a tile, and does every loose tile lie in one of four ways?
  2. any picture that wins a tile, in any order (1 and 2 also when the opposite is free); only if no pair gives one, Pictures 6, 7 (opposite occupied), 9: does it
     always finish, and can a circle come up whatever the reader takes?
  3. how many looks (slot + tile pairs) it takes, against the looks of the list read picture by picture.
    python3 tools/bandaged-5x5/step2_tile_first.py CACHE.json        (CUBES=100: fewer)
It showed that a picture for a tile flat on yellow with the opposite occupied was missing (2 of 400 stuck). Boaz then chose
picture by picture, so the page does not use this search. Design tool; run from anywhere."""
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
NUM = {"S-": "1", "W-": "2", "S+": "1", "W+": "2",          # 1 and 2 go with the opposite free too, if 7 or 5 is red
        "L+": "3", "L-": "3", "L2+": "4", "W2+": "5", "S2+": "7", "Y+": "8", "Y-": "8o", "U+": "6", "S2-": "7o", "L2-": "9"}
FIRST = {"1", "2", "3", "4", "5", "7", "8"}
LATER = ["6", "7o", "8o", "9"]


def lie(spot):
    """How a loose tile lies: the face where it shows whole, and its edge half's row there."""
    g = R.grid(spot).split()[0]
    return "flat on white" if g[0] == "D" else "flat on yellow" if g[0] == "U" else {"5": "standing low", "4": "lying across"}.get(g[1], "other")


def pairs(st):
    """{(slot, tile): {picture: [(Dw, red clear, held cube, moves)]}} for every free slot and loose tile."""
    out = {}
    slots = {v for v in M.tile_places(st).values() if v}
    for y, _ in F.HOLDS:
        for d in ("", "Dw", "Dw2", "Dw'"):
            s = M.run(f"{y} {d}".strip(), st) if y or d else st
            loc = M.where(s)
            where = {(loc[p], loc[q]): p for p, q in M.EDGE_TILES}
            for n, v in F.PLACES.items():
                for k, (see, mv) in enumerate(v):
                    if not T.holds(s, see):
                        continue
                    at = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in see[1].split()[1:]}
                    tile = next(p for spot, p in where.items() if set(spot) == at)
                    num = NUM.get(n + "+-"[any(L.SLOT[q] in where for q in L.SECOND[n, k])])
                    if num:
                        slot = (y, tuple(see[0].split()[1:]))
                        out.setdefault((slot, tile), {}).setdefault(num, []).append((d, not set(where) & set(R.RED[n, k]), s, mv))
    return out, 8 - len(slots)


def job(a):
    i, st0 = a
    rng, c, met = random.Random(f"t{i}"), Counter(), set()
    st = st0
    for _ in range(60):
        if L.ups(st) == 8:
            c["finished"] += 1
            break
        loc = M.where(st)
        for p, q in M.EDGE_TILES:
            if (loc[p], loc[q]) not in L.SLOT.values():
                c["lies", lie((loc[p], loc[q]))] += 1
        ps, n = pairs(st)
        c["turns"] += 1
        keys = list(ps)
        c["pairs of slot and tile"] += n * n
        c["pairs with a picture"] += len(keys)
        rng.shuffle(keys)
        go = None
        for j, key in enumerate(keys):
            for num, ways in ps[key].items():
                if num != "8":
                    c["Dw", len(ways)] += 1
            c["looks"] += 1
            hit = [w for num, ways in ps[key].items() if num in FIRST for w in ways if w[1]]
            if hit:
                go = rng.choice(hit)
                break
        if not go:
            met.add(L.canon(st))
            c["no winning pair"] += 1
            for num in LATER:
                hit = [w for v in ps.values() for w in v.get(num, []) if w[1]]
                if hit:
                    c["then", num] += 1
                    go = rng.choice(hit)
                    break
            else:
                c["STUCK"] += 1
                break
        st = M.run(go[3], go[2])
    return c, met


def after(st):
    """All that a reader could get to from a cube with no winning pair; None: there a tile is won."""
    ps, _ = pairs(st)
    if any(w[1] for v in ps.values() for num, ways in v.items() if num in FIRST for w in ways):
        return st, {None}
    for num in LATER:
        hit = [w for v in ps.values() for w in v.get(num, []) if w[1]]
        if hit:
            return st, {L.canon(M.run(mv, s)) for _, _, s, mv in hit}
    return st, set()


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    with mp.Pool() as p:
        res = p.map(job, list(enumerate(cubes)), chunksize=4)
        c = sum((x[0] for x in res), Counter())
        graph, todo = {}, set().union(*(x[1] for x in res))
        while todo and len(graph) < 2500:
            graph |= dict(p.map(after, list(todo), chunksize=2))
            todo = {n for v in graph.values() for n in v if n} - set(graph)
    good, more = {s for s, v in graph.items() if v == {None}}, True
    while more:
        new = {s for s, v in graph.items() if s not in good and v and all(n is None or n in good for n in v)}
        good |= new
        more = bool(new)
    for k, v in sorted(c.items(), key=str):
        print(k, v)
    for st in [s for s, v in graph.items() if not v]:
        print("stuck:", sorted(map(R.grid, {(M.where(st)[a], M.where(st)[b]) for a, b in M.EDGE_TILES})), "| list:", sorted({x[0] for x in L.fits(st)}),
              "| blocked:", sorted({(num, R.grid(x)) for v in pairs(st)[0].values() for num, ways in v.items() for w in ways
                                    for n, k in [(n, k) for n in F.PLACES for k in (0, 1) if F.PLACES[n][k][1] == w[3]]
                                    for x in R.RED[n, k] if x in {(M.where(w[2])[a], M.where(w[2])[b]) for a, b in M.EDGE_TILES}}))
    print(f"looks a turn {c['looks'] / c['turns']:.1f}; pictures a cube {c['turns'] / len(cubes):.1f}")
    print(f"cubes without a winning pair, and all that follow: {len(graph)}; stuck {sum(not v for v in graph.values())}, circle possible {len(graph) - len(good)}{', not all followed' if todo else ''}")
