"""Find the unblock entries that free the cubes the step 2 recipe leaves stuck.

Run from guides/bandaged-5x5: BASE=<table name in step2_recipe.TABLES> EXTRA=<json list of extra
entries> N=<cubes> python3 ../../tools/bandaged-5x5/step2_unblock_search.py
Prints how many cubes stay stuck and the single entries that would free the most of them.
"""
import sys, os, multiprocessing as mp, json
sys.argv = ["x", "."] + sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_recipe as R
m, C, T = R.m, R.C, R.T
from collections import Counter
TABLE = list(R.TABLES[os.environ["BASE"]]) if os.environ.get("BASE") else []
extra = json.loads(os.environ.get("EXTRA", "[]"))
TABLE += [tuple(e) for e in extra]
W = [a + b for a in ("Rw", "Lw", "Fw") for b in ("", "'", "2")]
Y = [c + d for c in ("l", "r", "f", "d") for d in ("", "'", "2")]
MAC = [f"{w} {y} {m.invert(w)}" for w in W for y in Y] + [f"{x} {k} {m.invert(x)}" for x in ("l", "l'", "r", "r'", "f", "f'") for k in ("Dw", "Dw'", "Dw2")]
def stuck_state(i):
    r = T.Run(T.make("full", 1, i)); T.step1(r); st = r.st
    while m.step2_full_pair(st):
        a, s = m.step2_easy(st)
        if a is None: break
        st = a
    for _ in range(60):
        if len(R.ups(st)) == 8: return None
        a, _ = m.step2_easy(st)
        rr = (a,) if a is not None else R.one_tile(st)
        if rr: st = rr[0]; continue
        u = R.unblock(st, TABLE)
        if not u: return st
        st = u[0]
    return None
def entries(st):
    out = set()
    for p, q in C.down_tile(st):
        for h in R.HOLDS:
            for a in R.SET:
                pre = " ".join(x for x in (h, a) if x); s = m.run(pre, st) if pre else st
                k = m.step2_down_kind(m.where(s), p, q); cells = " ".join(C.tile_cells(s, p, q))
                if not (cells.startswith("F") or cells.startswith("D") or cells.startswith("R")): continue
                for mv in MAC:
                    seq = " ".join(x for x in (pre, mv, m.invert(h) if h else "") if x)
                    if not m.legal(seq, st, m.BARS): continue
                    after = m.run(seq, st)
                    if not R.keeps(st, after): continue
                    if R.solve(after, TABLE + [("new", k, cells, mv)])[0] == "done":
                        out.add((k, cells, mv))
    return out
if __name__ == "__main__":
    n = int(os.environ.get("N", "200"))
    with mp.Pool() as p:
        sts = [s for s in p.map(stuck_state, range(n)) if s is not None]
        print(len(sts), "stuck with the table")
        ents = p.map(entries, sts)
    c = Counter(e for es in ents for e in es)
    print(sum(1 for e in ents if not e), "with no single-entry fix")
    for e, k in c.most_common(12): print(k, e)
