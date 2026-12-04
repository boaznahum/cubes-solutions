# Independent check of the star algorithm: Skewb as rotation matrices (no code from model.py).
from itertools import product
def mat_for(a):            # 120 deg clockwise about corner a, seen from outside: D P D
    sx, sy, sz = a
    def f(v):
        x, y, z = v[0]*sx, v[1]*sy, v[2]*sz
        if sx*sy*sz > 0: x, y, z = y, z, x     # (1,1,1): U->R->F->U, clockwise
        else: x, y, z = z, x, y               # a reflection flips the sense, so use the inverse
        return (x*sx, y*sy, z*sz)
    return f
NAME = {"TL": (-1, 1, 1), "TR": (1, 1, 1), "BL": (-1, -1, 1), "BR": (1, -1, 1)}
# pieces: stars by face vector; corner stickers by (corner, face)
start = {}
for f in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]:
    start[(f,)] = ("star", f)
for c in product((-1,1), repeat=3):
    for i in range(3):
        f = tuple(c[j] if j == i else 0 for j in range(3))
        start[(c, f)] = ("corner", c, f)
def move(s, m):
    a = NAME[m.rstrip("'")]; r = mat_for(a); k = 2 if "'" in m else 1
    for _ in range(k):
        t = dict(s)
        for place, piece in s.items():
            if sum(x*y for x, y in zip(place[0], a)) > 0:
                t[tuple(r(v) for v in place)] = piece
        s = t
    return s
s = start
for m in "TR BL TR TL BL' TL' TR' BL'".split():
    s = move(s, m)
F = {(0,1,0): "top", (0,-1,0): "down", (1,0,0): "right", (-1,0,0): "left", (0,0,1): "front", (0,0,-1): "back"}
print("stars:", {F[p[0]]: F[v[1]] for p, v in s.items() if v[0] == "star" and p[0] != v[1]})
print("corner stickers changed:", sum(1 for p in s if len(p) == 2 and s[p] != start[p]))
