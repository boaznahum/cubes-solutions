"""After the page's phase 1 (its easy moves only, while a place and the place behind it are both
empty), how many tiles are left down, and for N down: how many different cases a reader can see.
A case = where the down tiles are (kind and cells) and which places are empty, the same case up
to turning the whole cube (y) and the bottom two layers (Dw). For each case: can a page one-tile
case (s2-*) put a tile up at once (not blocked)?
Usage: python3 tools/bandaged-5x5/step2_down_cases.py <guides/bandaged-5x5 folder> <cubes> <seed> [N]
"""
import multiprocessing as mp
import os
import sys
from collections import Counter

DIR = os.path.abspath(sys.argv[1])
sys.path.insert(0, DIR)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(DIR)
import model as m  # noqa: E402
import solve_test as T  # noqa: E402
import step2_conditions as C  # noqa: E402

HOLDS = ("", "y", "y2", "y'")
SET = ("", "Dw", "Dw'", "Dw2")


def phase1(st):
    while m.step2_full_pair(st):
        a, s = m.step2_easy(st)
        if a is None:
            break
        st = a
    return st


def key(st):
    loc = m.where(st)
    tiles = tuple(sorted((m.step2_down_kind(loc, p, q), " ".join(C.tile_cells(st, p, q))) for p, q in C.down_tile(st)))
    return tiles, tuple(sorted(m.step2_empties(st)))


def canon(st):
    return min(key(m.run(" ".join(x for x in (h, a) if x), st) if (h or a) else st) for h in HOLDS for a in SET)


def one(a):
    seed, i = a
    r = T.Run(T.make("full", seed, i))
    T.step1(r)
    st = phase1(r.st)
    n = 8 - sum(v is not None for v in m.tile_places(st).values())
    up = [h for h, v in m.tile_places(st).items() if v is not None]
    direct = n == 0 or m.step2_one_case(st, up) is not None
    return n, canon(st) if n else None, direct


if __name__ == "__main__":
    cubes, seed = int(sys.argv[2]), int(sys.argv[3])
    want = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    with mp.Pool() as p:
        rows = p.map(one, [(seed, i) for i in range(cubes)], chunksize=4)
    print(f"{cubes} real cubes, seed {seed}: tiles down after phase 1:", dict(sorted(Counter(r[0] for r in rows).items())))
    sel = [r for r in rows if r[0] == want]
    cases = Counter(r[1] for r in sel)
    stuck = Counter(r[1] for r in sel if not r[2])
    print(f"{want} down: {len(sel)} cubes, {len(cases)} different cases; "
          f"{len(sel) - sum(stuck.values())} cubes have a page one-tile case not blocked; "
          f"{sum(stuck.values())} cubes ({len(stuck)} cases) have none")
    for k, c in cases.most_common(12):
        print(f"  {c:4}  {'stuck' if k in stuck else 'ok   '}  tiles {k[0]}  empty {k[1]}")
