import sys, io, contextlib, itertools, pickle, time
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
base = ["D","d","r","l","f","b","R","L","F","B","M","E","S","Uw","Dw","Rw","Lw","Fw","Bw"]
MV = [b + s for b in base for s in ("", "'", "2")]
def inv(seq): return M.invert(seq)
def ok_run(seq):
    try:
        return M.run(seq, M.SOLVED, M.BARS, check=True)
    except Exception:
        return None
A1 = [[a] for a in MV]
A2 = [[a, b] for a in MV for b in MV if a[0] != b[0]]
res = {}
t = time.time()
seen = set()
for A in A1 + A2:
    for B in A1 + A2:
        if len(A) + len(B) > 3: continue
        seq = " ".join(A + B + inv(" ".join(A)).split() + inv(" ".join(B)).split())
        if seq in seen: continue
        seen.add(seq)
        st = ok_run(seq)
        if st is None: continue
        mv = M.moved_pieces(st)
        if len(mv) != 3: continue
        kinds = {M.kind(p) for p in mv}
        if len(kinds) != 1: continue
        k = kinds.pop()
        if k not in ("x", "t"): continue
        loc = M.where(st)
        cyc = {p: loc[p] for p in mv}   # home piece -> where it went
        res[seq] = (k, cyc)
print(len(res), time.time() - t)
pickle.dump(res, open('tools/bandaged-5x5/archive/design/s5comm.pkl', 'wb'))
up = {s: v for s, v in res.items() if any(q[1] == 2 for q in v[1].values())}
print("touching yellow:", len(up))
for s, (k, c) in sorted(up.items(), key=lambda kv: (kv[1][0], len(kv[0].split()), kv[0]))[:40]:
    print(k, s, c)
