import sys, io, contextlib, pickle, time
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as M
# pieces that may move in 5b: free wings, and X/T centres not on top
WING_FREE = [p for p in M.POSITIONS if M.kind(p) == "wing" and p not in {q for b in M.BARS for q in b}]
CEN_FREE = [p for p in M.POSITIONS if M.kind(p) in ("x", "t") and p[1] != 2 and p not in {q for b in M.BARS for q in b}]
print(len(WING_FREE), "free wings", len(CEN_FREE), "free centres below the top")
ALLOWED = set(WING_FREE) | set(CEN_FREE)
base = ["D","d","r","l","f","R","L","F","M","E","S","Dw","Rw","Lw","Fw","Uw"]
MV = [b + s for b in base for s in ("", "'", "2")]
inv = M.invert
def run(seq):
    try: return M.run(seq, M.SOLVED, M.BARS, check=True)
    except Exception: return None
res = {}
t = time.time()
def test(seq):
    st = run(seq)
    if st is None: return
    mv = set(M.moved_pieces(st))
    if not mv or not mv <= ALLOWED: return
    w = [p for p in mv if M.kind(p) == "wing"]
    if len(w) != 3: return
    loc = M.where(st)
    res[seq] = ({p: loc[p] for p in w}, len(mv) - 3)
# [a, b] and [a, b c b'] commutators
for a in MV:
    for y in MV:
        if y[0] == a[0]: continue
        test(f"{a} {y} {inv(a)} {inv(y)}")
        for z in MV:
            if z[0] == y[0]: continue
            B = f"{y} {z} {inv(y)}"
            for seq in (f"{a} {B} {inv(a)} {inv(B)}", f"{B} {a} {inv(B)} {inv(a)}"):
                test(seq)
print(len(res), "wing 3-cycles", round(time.time() - t), "s")
pickle.dump(res, open('tools/bandaged-5x5/archive/design/s5b_comm.pkl', 'wb'))
for s, (c, nc) in sorted(res.items(), key=lambda kv: (kv[1][1], len(kv[0].split())))[:40]:
    print(nc, s, c)
