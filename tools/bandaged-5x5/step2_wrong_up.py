"""Boaz 2026-12-21: a tile in the top two layers but not upright in a place (lying across row 4,
flat on yellow) leaves its place looking "empty". How often is there one at the start of step 2,
and which short move pushes it down, keeping yellow and every upright tile?
Usage: python3 step2_wrong_up.py [N cubes, default 200] [seed, default 1]
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, multiprocessing as mp
from collections import Counter, defaultdict
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
sys.argv = sys.argv[:1]
import solve_test as T, model as m

CELLS = {m.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}
HOLDS = ["", "y", "y2", "y'"]
W = [a + b for a in ("Rw", "Lw", "Fw", "Bw") for b in ("", "'", "2")]
Y = [c + d for c in ("l", "r", "f", "b", "d", "Dw", "D", "u") for d in ("", "'", "2")]
SINGLE = [c + d for c in ("l", "r", "f", "b", "d", "Dw", "D", "F", "R", "L", "B") for d in ("", "'", "2")]
MOVES = SINGLE + [f"{w} {y} {m.invert(w)}" for w in W for y in Y] + \
        [f"{x} {k} {m.invert(x)}" for x in ("l", "l'", "r", "r'", "f", "f'", "F", "F'", "R", "R'", "L", "L'") for k in ("Dw", "Dw'", "Dw2", "d", "d'", "d2")]


def tile_cells(loc, p, q):
    out = []
    for x in (p, q):
        pos = loc[x]
        n = [k for k in range(3) if abs(pos[k]) == 2][0]
        normal = tuple((1 if pos[n] > 0 else -1) if k == n else 0 for k in range(3))
        out.append(CELLS[(pos, normal)])
    return " ".join(sorted(out))


def wrong_up(st):
    """[(p, q)] tiles not upright in a place, with both pieces in the top two layers."""
    loc, tp = m.where(st), m.tile_places(st)
    return [(p, q) for p, q in m.EDGE_TILES if tp[m.tile_place(p)] is None and loc[p][1] >= 1 and loc[q][1] >= 1]


def is_wrong(st, p, q):
    return (p, q) in wrong_up(st)


def ups(st):
    return {h: v for h, v in m.tile_places(st).items() if v}


def frame(st):
    return [m.where(st)[x] for x in m._top_frame()]


def states(i):
    """every state the page-only solver passes through in step 2"""
    r = T.Run(T.make("full", SEED, i)); T.step1(r)
    seen = []; orig = T.candidates
    def rec(st, step):
        if step == "2": seen.append(st)
        return orig(st, step)
    T.candidates = rec
    try: T.step2(r)
    except T.Stuck: pass
    T.candidates = orig
    return seen


def one(i):
    out = []; n0 = None
    for st in states(i):
      if n0 is None: n0 = len(wrong_up(st))
      for h in HOLDS:
        s = m.run(h, st) if h else st
        loc = m.where(s)
        for p, q in wrong_up(s):
            if loc[p][1] != 2 or loc[q][1] != 2: continue    # flat on yellow only
            c = tile_cells(loc, p, q)
            if not (c.startswith("F") or (c.startswith("U") and "U5" in c)):
                continue    # each tile once: lying on the front, or flat on yellow at the front edge
            u0, f0 = ups(s), frame(s); good = []
            for mv in MOVES:
                try:
                    a = m.run(mv, s, m.BARS, check=True)
                except Exception:
                    continue
                if frame(a) != f0: continue
                u1 = ups(a)
                if any(u1.get(k) != v for k, v in u0.items()): continue
                if is_wrong(a, p, q): continue
                good.append(mv)
            out.append((c, good))
    return i, n0 or 0, out


if __name__ == "__main__":
    with mp.Pool() as pool: res = pool.map(one, range(N))
    cnt = Counter(n for _, n, _ in res)
    print(f"seed {SEED}, {N} cubes after step 1: wrong-up tiles per cube:", dict(sorted(cnt.items())))
    seen = Counter(); works = defaultdict(Counter)
    for _, _, out in res:
        for c, good in out:
            seen[c] += 1
            for g in set(good): works[c][g] += 1
    for c, n in seen.most_common():
        print(f"{c}: {n} times; best moves (times they work): {works[c].most_common(6)}")
        left = [set(g) for cc, g in (x for _, _, o in res for x in o) if cc == c]; pick = []
        while left and len(pick) < 4:
            k = Counter(g for x in left for g in x).most_common(1)
            if not k: break
            pick.append(k[0]); left = [x for x in left if k[0][0] not in x]
        print(f"   greedy cover: {pick}, not covered {len(left)}")
