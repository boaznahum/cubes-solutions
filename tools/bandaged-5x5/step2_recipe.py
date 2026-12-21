"""Step 2 the way a reader would do it (Boaz, 2026-12-21), no search:
  phase 1: the page's easy moves while a place and the place behind it are both empty;
  then repeat: a one-tile case (s2-*) whose turns are all free (its picture matches after a hold
  and Dw, nothing blocks it); else the first unblock move in UNBLOCK whose picture matches and whose
  turns are free; until all 8 tiles are up or nothing fits (stuck).
UNBLOCK: (name, tile kind, its cells after the hold and Dw, moves).
Usage: python3 tools/bandaged-5x5/step2_recipe.py <guides/bandaged-5x5 folder> <cubes> <seed> [table]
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

HOLDS, SET = ("", "y", "y2", "y'"), ("", "Dw", "Dw'", "Dw2")
TABLES = {
    "none": [],
    "lying-edge": [("lying at the right edge", "lying", "F44 F45", "Rw f' Rw'"),
                   ("lying at the left edge", "lying", "F41 F42", "Lw' f Lw")],
}
TABLES["lying-edge+flat"] = TABLES["lying-edge"] + [
    ("flat, end at the front edge, left", "flat", "D12 D22", "l Dw' l'"),
    ("flat, end at the front edge, right", "flat", "D14 D24", "r' Dw r")]
TABLES["lying-edge+flat+flip"] = TABLES["lying-edge+flat"] + [
    ("lying at the right edge, flip it", "lying", "F44 F45", "Fw2 r2 Fw2"),
    ("lying at the left edge, flip it", "lying", "F41 F42", "Fw2 l2 Fw2")]


def ups(s):
    return {k for k, v in m.tile_places(s).items() if v is not None}


def keeps(st, after):
    return ups(st) <= ups(after) and all(m.where(after)[x] == x for x in m._top_frame())


def one_tile(st):
    r = m.step2_one_case(st, list(ups(st)))
    return r


def unblock(st, table):
    for name, kind, cells, mv in table:
        for p, q in C.down_tile(st):
            for h in HOLDS:
                for a in SET:
                    pre = " ".join(x for x in (h, a) if x)
                    s = m.run(pre, st) if pre else st
                    if m.step2_down_kind(m.where(s), p, q) != kind or " ".join(C.tile_cells(s, p, q)) != cells:
                        continue
                    seq = " ".join(x for x in (pre, mv, m.invert(h) if h else "") if x)
                    if not m.legal(seq, st, m.BARS):
                        continue
                    after = m.run(seq, st)
                    if keeps(st, after):
                        return after, seq, name
    return None


def solve(st, table):
    while m.step2_full_pair(st):
        a, s = m.step2_easy(st)
        if a is None:
            break
        st = a
    used, seen = [], set()
    for _ in range(60):
        if len(ups(st)) == 8:
            return "done", used
        a, _ = m.step2_easy(st)          # a phase 1 move may fit again after an unblock
        r = (a,) if a is not None else one_tile(st)
        if r:
            st = r[0]
            used.append("one-tile")
            continue
        key = tuple(st)
        if key in seen:
            return "loop", used
        seen.add(key)
        u = unblock(st, table)
        if not u:
            return "stuck", used
        st = u[0]
        used.append(u[2])
    return "loop", used


def one(a):
    seed, i, table = a
    r = T.Run(T.make("full", seed, i))
    T.step1(r)
    return solve(r.st, TABLES[table])


if __name__ == "__main__":
    cubes, seed = int(sys.argv[2]), int(sys.argv[3])
    for table in (sys.argv[4:] or TABLES):
        with mp.Pool() as p:
            rows = p.map(one, [(seed, i, table) for i in range(cubes)], chunksize=4)
        print(f"{table:18} {dict(Counter(r[0] for r in rows))}  unblocks used: {dict(Counter(x for r in rows for x in r[1] if x != 'one-tile'))}")
