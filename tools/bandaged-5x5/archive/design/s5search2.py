import sys, io, contextlib, pickle, time
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
base = ["D","d","r","l","f","b","R","L","F","B","M","E","S","Dw","Rw","Lw","Fw","Bw"]
MV = [b + s for b in base for s in ("", "'", "2")]
inv = lambda s: M.invert(s)
def run(seq):
    try: return M.run(seq, M.SOLVED, M.BARS, check=True)
    except Exception: return None
print("TU:", M.TOOLS["TU"], "ok" if run(M.TOOLS["TU"]) is not None else "BLOCKED")
res = {}
t = time.time()
for a in MV:
    for y in MV:
        if y[0] == a[0]: continue
        for z in MV:
            if z[0] == y[0]: continue
            B = f"{y} {z} {inv(y)}"
            for seq in (f"{a} {B} {inv(a)} {inv(B)}", f"{B} {a} {inv(B)} {inv(a)}"):
                st = run(seq)
                if st is None: continue
                mv = M.moved_pieces(st)
                if len(mv) != 3: continue
                ks = {M.kind(p) for p in mv}
                if len(ks) != 1 or list(ks)[0] not in ("x", "t"): continue
                loc = M.where(st)
                res[seq] = (list(ks)[0], {p: loc[p] for p in mv})
print(len(res), round(time.time() - t))
pickle.dump(res, open('tools/bandaged-5x5/archive/design/s5comm2.pkl', 'wb'))
up = {s: v for s, v in res.items() if any(p[1] == 2 for p in v[1])}
print("touching yellow:", len(up))
for s, (k, c) in sorted(up.items(), key=lambda kv: (kv[1][0], kv[0]))[:30]:
    print(k, s, c)
