import sys, io, contextlib, pickle, time, itertools
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
BAR = {q for b in M.BARS for q in b}
STORE = [p for p in M.POSITIONS if M.kind(p) == "wing" and p[1] == -1]          # low halves of vertical edges
BOTTOMW = [p for p in M.POSITIONS if M.kind(p) == "wing" and p[1] == -2]        # bottom-edge wings
CEN = [p for p in M.POSITIONS if M.kind(p) in ("x", "t") and p[1] != 2 and p not in BAR]
print(STORE, BOTTOMW)
TARGETS = [(1, -2, 2), (-1, -2, 2)]
base = ["D","d","r","l","f","R","L","F","M","E","S","Dw","Rw","Lw","Fw"]
MV = [b + s for b in base for s in ("", "'", "2")]
def run(seq):
    try: return M.run(seq, M.SOLVED, M.BARS, check=True)
    except Exception: return None
found = {}
def test(seq):
    st = run(seq)
    if st is None: return
    mv = set(M.moved_pieces(st))
    for T in TARGETS:
        if not mv <= set(STORE) | set(CEN) | {T}: continue
        if T not in mv: continue
        loc = M.where(st)
        src = [p for p in STORE if loc[p] == T]
        if src:
            found.setdefault((src[0], T), []).append(seq)
t = time.time()
for n in (1, 2, 3, 4):
    for seq in itertools.product(MV, repeat=n):
        if any(seq[i][0] == seq[i+1][0] for i in range(n - 1)): continue
        test(" ".join(seq))
    print(n, round(time.time() - t), {k: v[:3] for k, v in found.items()})
    if n >= 3 and len(found) >= 4: break
pickle.dump(found, open('tools/bandaged-5x5/archive/design/s5b_insert.pkl', 'wb'))
