import sys, io, contextlib, random, pickle
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
S0 = M.run(M.HOLD5B)
NAMES = {(1,2,2): "F-right", (-1,2,2): "F-left", (2,2,1): "R-front", (2,2,-1): "R-back",
         (1,2,-2): "B-right", (-1,2,-2): "B-left", (-2,2,1): "L-front", (-2,2,-1): "L-back"}
POS = {v: k for k, v in NAMES.items()}
pid = lambda st, p: frozenset(st[i] for i in M.PIECE_ST[p])
UT = ["", "U", "U2", "U'"]
def ref(st):
    for u in UT:
        r = M.run(u, S0) if u else S0
        if pid(r, (0, 2, 2)) == pid(st, (0, 2, 2)): return r
def wrong(st):
    r = ref(st); return [p for p in NAMES if pid(st, p) != pid(r, p)]
def run_set(cases, n=60, seed=2, verbose=False):
    """cases: list of (target name, source name, seq, third name)."""
    rng = random.Random(seed); res = []
    mix = [c[2] for c in cases]
    for t in range(n):
        st = S0
        for _ in range(30):
            u = rng.choice(UT); m = rng.choice(mix); m = M.invert(m) if rng.random() < .5 else m
            st = M.run(f"{u} {m}".strip(), st, M.BARS, check=True)
        steps = kicks = 0
        while wrong(st) and steps < 50:
            done = False
            # try every U turn (puts each edge in front) and every case; prefer a case whose third is wrong
            opts = []
            for u in UT:
                s = M.run(u, st) if u else st
                r = ref(s); w = set(wrong(s))
                for tgt, src, seq, third in cases:
                    T, S, X = POS[tgt], POS[src], POS[third]
                    if T in w and pid(s, S) == pid(r, T):
                        opts.append((X not in w, u, seq))
            if opts:
                opts.sort(); _, u, seq = opts[0]
                st = M.run(f"{u} {seq}".strip(), st, M.BARS, check=True)
            else:
                kicks += 1
                for u in UT:
                    s = M.run(u, st) if u else st
                    if POS[cases[0][0]] in wrong(s):
                        st = M.run(cases[0][2], s, M.BARS, check=True); break
            steps += 1
        res.append((steps, kicks, not wrong(st)))
    ok = sum(r[2] for r in res)
    print(f"{len(cases)} cases: solved {ok}/{n}, steps max {max(r[0] for r in res)}, avg {sum(r[0] for r in res)/n:.1f}, kicks avg {sum(r[1] for r in res)/n:.1f}")
    return res
A  = [("F-right", "R-front", "F R' F' r' F R F' r", "B-right"), ("F-right", "B-right", "r' F R' F' r F R F'", "R-front"),
      ("F-left", "L-front", "F' L F l F' L' F l'", "B-left"), ("F-left", "B-left", "l F' L F l' F' L' F", "L-front")]
run_set(A)
B = [("F-right", "L-front", "R' F R f R' F' R f'", "R-front"), ("F-left", "R-front", "L F' L' f' L F L' f", "L-front")]
run_set(A + B)
C = [("F-right", "L-back", "F' L F r' F' L' F r", "B-right"), ("F-left", "R-back", "F R' F' l F R F' l'", "B-left")]
run_set(A + C)
run_set(A + B + C)
