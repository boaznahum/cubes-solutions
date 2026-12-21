"""Boaz 2026-12-21: a tile up but not upright (flat on yellow, lying across row 4) makes its place
look free. Rule tried here: deal with it first. A tile flat on yellow: turn the cube so its end
is at the back edge, in the l or r column, then l (left) / r' (right): the tile stands up in
front (the front tile, if any, drops flat on white). Counts, on the states the page-only solver
passes through in step 2, how often each kind of tile up but not upright shows up, and how often
that move is legal, keeps yellow and doesn't lower the number of tiles up.
Usage: python3 step2_yellow_first.py [N cubes, default 100] [seed, default 1]
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, multiprocessing as mp
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
sys.argv = sys.argv[:1]
import solve_test as T, model as m

CELLS = {m.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}
UPS = lambda s: len([v for v in m.tile_places(s).values() if v])


def cells(st, p, q):
    loc = m.where(st); out = []
    for x in (p, q):
        pos = loc[x]
        for n in range(3):
            if abs(pos[n]) == 2:
                normal = tuple((1 if pos[n] > 0 else -1) if k == n else 0 for k in range(3))
                if (pos, normal) in CELLS: out.append(CELLS[(pos, normal)])
    return set(out)


def kinds(st):
    loc, tp = m.where(st), m.tile_places(st)
    out = []
    for p, q in m.EDGE_TILES:
        if tp[m.tile_place(p)] is None and loc[p][1] >= 1 and loc[q][1] >= 1:
            out.append(("flat on yellow" if loc[p][1] == 2 and loc[q][1] == 2 else "lying in row 4", p, q))
    return out


def try_up(st, p, q):
    for h in ("", "y", "y2", "y'"):
        s = m.run(h, st) if h else st
        c = cells(s, p, q)
        for need, mv in (({"U12", "U22"}, "l"), ({"U14", "U24"}, "r'")):
            if need <= c:
                if not m.legal(mv, s, m.BARS):
                    return "blocked"
                a = m.run(mv, s)
                if not T.yellow_ok(m.run(T.inv(h), a) if h else a): return "breaks yellow"
                return "up" if UPS(a) > UPS(s) else ("same count" if UPS(a) == UPS(s) else "a tile down")
    return "not found"


def one(i):
    r = T.Run(T.make("full", SEED, i)); T.step1(r)
    seen = []; orig = T.candidates
    def rec(st, step):
        if step == "2": seen.append(st)
        return orig(st, step)
    T.candidates = rec
    try: T.step2(r)
    except T.Stuck: pass
    T.candidates = orig
    c = Counter(); first = Counter()
    for j, st in enumerate(seen):
        for k, p, q in kinds(st):
            c[k] += 1
            if k == "flat on yellow":
                res = try_up(st, p, q); c[("l / r'", res)] += 1
                if j == 0: first[res] += 1
    return c, first, len(seen)


if __name__ == "__main__":
    with mp.Pool() as pool: out = pool.map(one, range(N))
    tot = Counter(); fst = Counter()
    for a, b, _ in out: tot += a; fst += b
    print(f"seed {SEED}, {N} cubes, step 2 states {sum(n for *_, n in out)}:")
    for k in sorted(tot, key=str): print(" ", k, tot[k])
    print("  at the start of step 2, l / r' on a flat-on-yellow tile:", dict(fst))
