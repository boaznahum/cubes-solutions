import sys, io, contextlib, pickle, itertools
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
S0 = M.run(M.HOLD5B)
NAMES = {(1,2,2): "F-right", (-1,2,2): "F-left", (2,2,1): "R-front", (2,2,-1): "R-back",
         (1,2,-2): "B-right", (-1,2,-2): "B-left", (-2,2,1): "L-front", (-2,2,-1): "L-back"}
TOP = list(NAMES)
pid = lambda st, p: frozenset(st[i] for i in M.PIECE_ST[p])
ID0 = {pid(S0, p): p for p in M.POSITIONS}
base = ["F R' F' l F R F' l'", "F R' F' r' F R F' r", "F' L F l F' L' F l'", "F' L F r' F' L' F r",
        "L F' L' f' L F L' f", "R' F R f R' F' R f'", "f R' F R f' R' F' R", "f' L F' L' f L F L'",
        "l F R' F' l' F R F'", "l F' L F l' F' L' F", "r' F R' F' r F R F'", "r' F' L F r F' L' F",
        "U' f U F' U' f' U F", "U f' U' F U f U' F'"]
setups = [""] + [m + s for m in ["F", "R", "L", "f", "r", "l", "U", "Fw", "Rw", "Lw", "M", "S", "u"] for s in ("", "'", "2")]
cov = {}
for b in base:
    for seq0 in (b, M.invert(b)):
        for x in setups:
            seq = f"{x} {seq0} {M.invert(x)}".strip() if x else seq0
            try:
                M.run(seq, S0, M.BARS, check=True)
                for pre in ("U", "U2", "U'"): M.run(pre + " " + seq, S0, M.BARS, check=True)
            except Exception:
                continue
            for u in ("", "U", "U2", "U'"):
                full = f"{u} {seq} {M.invert(u)}".strip() if u else seq
                st = M.run(full, S0, M.BARS, check=True)
                mv = [p for p in M.POSITIONS if pid(st, p) != pid(S0, p)]
                if len(mv) != 3 or not all(p in NAMES for p in mv): break
                mp = {ID0[pid(st, p)]: p for p in mv}       # from -> to
                for a, bb in mp.items():
                    if bb in ((1,2,2), (-1,2,2)):
                        third = [q for q in mv if q not in (a, bb)][0]
                        cov.setdefault((NAMES[bb], NAMES[a]), []).append((len(seq.split()), u, seq, NAMES[third]))
for key in sorted(cov):
    best = sorted(set(cov[key]))[:5]
    print(key, [(n, u, s_, t) for n, u, s_, t in best])
pickle.dump(cov, open('tools/bandaged-5x5/archive/design/s5c_cov.pkl', 'wb'))
