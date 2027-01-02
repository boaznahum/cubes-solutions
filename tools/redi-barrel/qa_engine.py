"""The QA's own Redi Barrel, written without looking at model.py: whole pieces turned by matrices, colours read from the outside.

    python3 tools/redi-barrel/qa_engine.py        # checks itself, the seven sequences, and agrees with method_check.py on random turns

y = the axis of the barrel. Every piece keeps its rotation (a 3x3 matrix), so nothing is assumed about twist or flip.
"""
import itertools, random, sys
import numpy as np
CORNER = {1:(1,1,1),2:(-1,1,1),3:(1,-1,1),4:(-1,-1,1),5:(-1,-1,-1),6:(-1,1,-1),7:(1,-1,-1),8:(1,1,-1)}
EDGES = [v for v in itertools.product((-1,0,1), repeat=3) if sum(map(abs, v)) == 2]
# from above, clockwise: blue, yellow, green, red (photo 5013). Columns stand at the corners; above, clockwise = front > left > back > right
COLUMN = {(1,1):'R', (-1,1):'B', (-1,-1):'Y', (1,-1):'G'}          # (x, z), red and blue in front as in photo 5015

def cw(axis):
    """A third of a turn, clockwise for who looks at that corner from outside."""
    k = np.array(axis) / 3 ** .5; t = -2 * np.pi / 3
    K = np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
    return np.rint(np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K).astype(int)

def home_colour(v):
    x, y, z = v
    if y == 0 or x and z: return COLUMN[(x, z)]
    # an end edge: the colour of the corner before it, clockwise, for who looks at that end
    hits = [COLUMN[(a, b)] for a, b in COLUMN if a * x + b * z == 1 and np.cross((a, 0, b), (x, 0, z))[1] * y < 0]
    assert len(hits) == 1
    return hits[0]

class Barrel:
    def __init__(s): s.m = {p: np.eye(3, dtype=int) for p in EDGES + list(CORNER.values())}     # home -> rotation since then
    def at(s, p): return tuple(int(i) for i in s.m[p] @ np.array(p))
    def turn(s, axis, back=False):
        r = cw(axis); r = r.T if back else r
        for p in s.m:
            if np.dot(s.at(p), axis) >= 2: s.m[p] = r @ s.m[p]
    def do(s, seq):
        for w in seq.split(): s.turn(CORNER[int(w[0])], w.endswith('i'))
        return s
    def moved(s): return {p: s.at(p) for p in s.m if s.at(p) != p}
    def turned(s): return [p for p in s.m if s.at(p) == p and (s.m[p] != np.eye(3)).any()]
    def solved(s): return not s.moved() and not s.turned()

SEQUENCES = ["4i 2i 4 2", "2i 1i 2 1", "1 2 1i 2i", "2 1 2i 1i", "1i 2i 1 2", "2 1i 2i 1", "1i 2 1 2i"]
if __name__ == "__main__":
    for c in CORNER.values():
        b = Barrel(); b.turn(c); assert len(b.moved()) == 3 and b.turned() == [c]
        b.turn(c); b.turn(c); assert b.solved()
    for v in EDGES:                                                     # an end edge of one colour never fits flat in the other's place
        if v[1]: twin = next(w for w in EDGES if w[1] and w != v and home_colour(w) == home_colour(v)); assert twin[1] == -v[1]
    for s in SEQUENCES:
        b = Barrel().do(s); assert len(b.moved()) == 3 and not b.turned(), s
        print("ok ", s, {home_colour(p) + str(p): q for p, q in b.moved().items()})
    import method_check as mc
    random.seed(7)
    for _ in range(300):
        a, b = Barrel(), mc.Barrel()
        for _ in range(30):
            c, i = random.choice(list(CORNER.values())), random.random() < .5; a.turn(c, i); b.turn(c, i)
        assert all(b.at[a.at(p)] == p for p in EDGES)
        assert all((b.tw[c] == 0) == (a.m[c] == np.eye(3)).all() for c in CORNER.values())
    print("ok  the same as method_check.py on 300 x 30 random turns")
    for top in (1, -1): print("end", top, "clockwise:", [home_colour(v) for v in
        sorted((v for v in Barrel().m if v[1] == top), key=lambda v: top * np.arctan2(v[2], v[0]))])
