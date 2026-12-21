import sys, io, contextlib, pickle, re
sys.path.insert(0, 'tools/bandaged-5x5/archive/design')
sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('tools/bandaged-5x5/archive/design/s5b_flip.py').read().split('out = []')[0])
NAMES = {(1,2,2): "UF-right", (-1,2,2): "UF-left", (2,2,1): "UR-front", (2,2,-1): "UR-back",
         (1,2,-2): "UB-right", (-1,2,-2): "UB-left", (-2,2,1): "UL-front", (-2,2,-1): "UL-back"}
res = []
for seq, (cyc, nc) in comm.items():
    if nc: continue
    fc = {fp(a): fp(b) for a, b in cyc.items()}
    if not all(p[1] == 2 for p in fc): continue
    fs = flipseq(seq)
    try:
        st = M.run(fs, S0, M.BARS, check=True)
        for pre in ("U", "U2", "U'"): M.run(pre + " " + fs, S0, M.BARS, check=True)
    except Exception: continue
    if len(moved(st)) != 3: continue
    res.append((fs, {NAMES[a]: NAMES[b] for a, b in fc.items()}))
print(len(res), "top-only 3-cycles")
for fs, c in sorted(res, key=lambda r: (len(set(m[0] for m in r[0].split())), r[0]))[:40]:
    print(fs, " ", c)

# coverage: with U turns free (the white layer turns as one), for the target UF-right, which source slots
# can an alg (or its inverse), done after some U turn, bring a half from?
POS = {v: k for k, v in NAMES.items()}
cov = {}
for fs, c in res:
    for seq in (fs, M.invert(fs)):
        for k in ("", "U", "U2", "U'"):
            full = f"{k} {seq} {M.invert(k)}".strip() if k else seq
            st = M.run(full, S0, M.BARS, check=True)
            w = M.where(st)          # home -> now, homes as held positions of S0? S0 = z2 of solved
            # map: which held slot's piece goes to which held slot
            h0 = M.where(S0)
            inv0 = {v: k2 for k2, v in h0.items()}
            mp = {}
            for p in NAMES:
                q = w[inv0[p]]
                if q != p: mp[p] = q
            for a, b in mp.items():
                if b == (1, 2, 2):
                    third = [x for x in mp if x not in (a, b)][0]
                    cov.setdefault(NAMES[a], []).append((full, NAMES[third]))
for s_, lst in sorted(cov.items()):
    print(s_, len(lst), lst[:3])
