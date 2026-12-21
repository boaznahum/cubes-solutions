"""Boaz 2026-12-21: say before the moves what blocks them, so the reader never has to try and undo.
For each step 2 picture: on the states the page-only solver passes through, wherever the picture's
condition holds, which tile (where it is, before the moves) blocks one of its turns.
A turn is blocked only by a tile (bar) crossing its cut, so each tile is tested alone.
Usage: python3 step2_blockers.py [N cubes, default 100] [seed, default 1]
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, multiprocessing as mp
from collections import Counter, defaultdict
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
sys.argv = sys.argv[:1]
import solve_test as T, model as m

CELLS = {m.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}
EDGE = {frozenset(b) for b in m.EDGE_TILES}


def cells(st, bar):
    loc = m.where(st); out = []
    for x in bar:
        pos = loc[x]
        for n in range(3):
            if abs(pos[n]) == 2:
                normal = tuple((1 if pos[n] > 0 else -1) if k == n else 0 for k in range(3))
                out.append(CELLS[(pos, normal)])
    return " ".join(sorted(out))


def states(i):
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
    tot = Counter(); blk = Counter(); who = defaultdict(Counter); exact = Counter()
    for st in states(i):
        for c in T.step_algs("2"):
            cd = c["conditions"]; chk = cd.get("check")
            setups = [""]
            for fam in cd["setup"]:
                setups = [T.join(x, q) for x in setups for q in [""] + T.powers(fam)]
            for t in (T.YT if "y" in cd["turns"] else [""]):
                for su in setups:
                    s0 = m.run(t, st) if t else st
                    if su and not m.legal(su, s0, m.BARS): continue
                    s1 = m.run(su, s0) if su else s0
                    if chk and not T.holds(s1, chk): continue
                    tot[c["id"]] += 1
                    if m.legal(c["moves"], s1, m.BARS): continue
                    blk[c["id"]] += 1
                    alone = [b for b in m.BARS if not m.legal(c["moves"], s1, [b])]
                    exact[(c["id"], bool(alone))] += 1
                    for b in alone:
                        who[c["id"]][("tile " if frozenset(b) in EDGE else "frame ") + cells(s1, b)] += 1
    return tot, blk, who, exact


if __name__ == "__main__":
    with mp.Pool() as pool: out = pool.map(one, range(N))
    tot = Counter(); blk = Counter(); who = defaultdict(Counter); exact = Counter()
    for a, b, w, e in out:
        tot += a; blk += b; exact += e
        for k, v in w.items(): who[k] += v
    print(f"seed {SEED}, {N} cubes; per picture: times its condition holds, times blocked, and the tile that blocks (cells before the moves)")
    for cid in sorted(tot):
        moves = next(c["moves"] for c in T.step_algs("2") if c["id"] == cid)
        print(f"{cid} ({moves}): {tot[cid]} / blocked {blk[cid]} / no single tile to blame {exact[(cid, False)]}")
        for k, v in who[cid].most_common(10): print(f"    {k}: {v}")
