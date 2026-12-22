"""Step 2, a tile lying across (Picture 3): when the opposite slot is free too, is there a move shorter than the three turns
Rw f' Rw' (Boaz, 2026-12-22: is there a picture for "occupied" with no similar one for "free")? Tries every sequence of one
or two turns, on cubes where the tile lies as in Picture 3 and both slots are free:
the tile must be up, yellow kept, no tile lost.
    python3 tools/bandaged-5x5/step2_across_short.py CACHE.json          (CUBES=100: fewer; CACHE from step2_human_list.py)
Design tool; run from anywhere."""
import itertools
import json
import multiprocessing as mp
import os
import sys
from collections import Counter

CACHE = os.path.abspath(sys.argv[1])
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_five_places as F  # noqa: E402
M, T = F.M, F.T
TURNS = [a + p for a in ("r", "l", "u", "d", "f", "b", "R", "L", "U", "D", "F", "B", "Rw", "Lw", "Uw", "Dw", "Fw", "Bw") for p in ("", "'", "2")]


def job(st0):
    """Sequences that work, on each hold and Dw of one cube where Picture 3 (tile at the right edge) fits and both are free."""
    c = Counter()
    for y, _ in F.HOLDS:
        for d in ("", "Dw", "Dw2", "Dw'"):
            st = M.run(f"{y} {d}".strip(), st0) if y or d else st0
            up = {v for v in M.tile_places(st).values() if v}
            if not T.holds(st, F.PLACES["L"][0][0]) or ("R", "L") in up:
                continue
            loc = M.where(st)
            at = {M.grid_sticker("F", 4, n)[0] for n in (4, 5)}
            tile = next(t for t in M.EDGE_TILES if {loc[x] for x in t} == at)
            c["cubes"] += 1
            first = {}
            for a in TURNS:
                if M.legal(a, st, M.BARS):
                    first[a] = M.run(a, st)
            seqs = [(a, s) for a, s in first.items()]
            seqs += [(f"{a} {b}", M.run(b, s)) for a, s in first.items() for b in TURNS if b[0] != a[0] and M.legal(b, s, M.BARS)]
            for q, s in seqs:
                now = M.tile_places(s)
                if now[M.tile_place(tile[0])] and sum(1 for v in now.values() if v) > len(up) \
                        and any(T.yellow_ok(M.run(h, s) if h else s) for h, _ in F.HOLDS):
                    c[q] += 1
            if M.legal("Rw f' Rw'", st, M.BARS):
                c["Rw f' Rw' (Picture 3)"] += 1
    return c


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 60))]
    with mp.Pool() as p:
        c = sum(p.map(job, cubes, chunksize=2), Counter())
    n = c.pop("cubes")
    print(n, "positions with a tile lying across and both slots free; sequences of one or two turns that put it up, and Picture 3:")
    print(c.most_common(12))
