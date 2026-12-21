"""A reader plays any step 2 picture whose condition holds. On the states the page-only solver
passes through, which pictures then go wrong (a turn blocked, a tile up comes down, nothing
gained), and how many of those have a tile up but not upright (flat on yellow, lying in row 4)
in a place the condition calls empty (Boaz 2026-12-21)?
Usage: python3 step2_traps.py [N cubes, default 100] [seed, default 1]
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, multiprocessing as mp
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
sys.argv = sys.argv[:1]
import solve_test as T, model as m

UPS = lambda s: {h: v for h, v in m.tile_places(s).items() if v}


def wrong_up(st):
    loc, tp = m.where(st), m.tile_places(st)
    return [(p, q) for p, q in m.EDGE_TILES if tp[m.tile_place(p)] is None and loc[p][1] >= 1 and loc[q][1] >= 1]


def one(i):
    r = T.Run(T.make("full", SEED, i)); T.step1(r)
    seen = []
    orig = T.candidates
    def rec(st, step):
        out = orig(st, step)
        if step == "2":
            seen.append((st, out))
        return out
    T.candidates = rec
    try:
        T.step2(r)
    except T.Stuck:
        pass
    T.candidates = orig
    res = Counter(); trap = Counter()
    for st, cands in seen:
        u0 = UPS(st)
        w = "with a tile up but not upright" if wrong_up(st) else "none up but not upright"
        for cid, seq in cands:
            if not m.legal(seq, st, m.BARS):
                k = "blocked"
            else:
                a = m.run(seq, st)
                u1 = UPS(a)
                if not T.yellow_ok(a):
                    k = "breaks yellow"
                elif len(u1) < len(u0):
                    k = "a tile comes down"
                elif len(u1) == len(u0):
                    k = "no gain"
                else:
                    k = "gain"
            res[(w, k)] += 1
            if k != "gain":
                trap[(cid, k)] += 1
    return res, trap


if __name__ == "__main__":
    with mp.Pool() as pool: out = pool.map(one, range(N))
    tot = Counter(); traps = Counter()
    for a, b in out: tot += a; traps += b
    print(f"seed {SEED}, {N} cubes: pictures whose condition holds, on the solver's step 2 states:", "")
    for k in sorted(tot): print(" ", k, tot[k])
    for (cid, k), n in traps.most_common(25):
        print(f"  {cid}: {k} x{n}")
