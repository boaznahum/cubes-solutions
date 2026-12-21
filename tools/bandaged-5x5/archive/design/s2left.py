import sys, io, contextlib, time
sys.path.insert(0, 'guides/bandaged-5x5')
with contextlib.redirect_stdout(io.StringIO()):
    import model as m
HOME = [(p, q) for p, q in m.EDGE_TILES if m.tile_place(p) == ("F", "L")][0]
WANT = {
    "stand-front": ((1, -2, 2), (1, -1, 2)),
    "stand-right": ((2, -2, -1), (2, -1, -1)),
    "lying-front": ((-2, -1, 2), (-1, -1, 2)),
    "lying-right": ((2, -1, 2), (2, -1, 1)),
    "flat": ((-1, -2, 2), (-1, -2, 1)),
}
FRAME = [(p, q) for p, q in m.BARS if m.kind(p) != "wing"]
def ok(seq):
    try:
        before = m.run(m.invert(seq))
    except Exception:
        return None
    now = m.tile_places(before)
    if sum(v is None for v in now.values()) != 1 or now[("F", "L")] is not None:
        return None
    loc = m.where(before)
    if not all(loc[p] == p and loc[q] == q for p, q in FRAME):
        return None
    pos = (loc[HOME[0]], loc[HOME[1]])
    name = [k for k, v in WANT.items() if v == pos]
    if not name:
        return None
    try:
        m.run(seq, before, m.BARS, check=True)
    except Exception:
        return None
    return name[0]
A = ["", "Dw", "Dw'", "Dw2"]
X = [a + s for a in ["F", "B", "R", "L"] for s in ("", "'", "2")]
S1 = [a + s for a in ["r", "l", "f", "b", "d", "D", "Dw"] for s in ("", "'", "2")]
S = [[a] for a in S1] + [[a, b] for a in S1 for b in S1 if a[0] != b[0]]
found = {k: [] for k in WANT}
t = time.time()
for a in A:
    for x in X:
        for s in S:
            seq = " ".join(([a] if a else []) + [x] + s + [m.invert(x)])
            r = ok(seq)
            if r: found[r].append(seq)
SL = [a + s for a in "rlfb" for s in ("", "'", "2")]
YY = [a + s for a in ["Dw", "d", "D"] for s in ("", "'", "2")]
for a in A:
    for x in SL:
        for y in YY:
            seq = " ".join(([a] if a else []) + [x, y, m.invert(x), m.invert(y), m.invert(x)])
            r = ok(seq)
            if r: found[r].append(seq)
for k, v in found.items():
    v.sort(key=lambda s: (len(s.split()), s))
    print(k, len(v), v[:8])
print(time.time() - t)
