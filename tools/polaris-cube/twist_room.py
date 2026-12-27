"""How much of the star stands in the way of a full corner (the corner with its 3 leaves) while it twists, and where?

    python3 twist_room.py [FOLDER of real3d.py]       # needs numpy, shapely and the real3d.py of the guide's branch

A twisting body needs the round space that its farthest points draw about the diagonal. For each depth in the star's
plate this prints how far that space reaches into the star, sideways from its edge. Half an edge of the cube = 1.
Outlines with rounded corners, without the bevels (they take away a little more, so the real overlap is smaller).
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE)
import real3d as P  # noqa: E402
from shapely import contains_xy, distance, points  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402

p = (1, 1, 1)
STEP, H = 0.0025, 0.004
g = np.arange(0, 1 + STEP / 2, STEP)
x, y = [c.ravel() for c in np.meshgrid(g, g)]


def flat(q, face):
    pts = next(o for letter, o in P.OUTLINES[q] if letter == face)
    return Polygon([(v[0], v[1]) for v in P.rounded(pts, P.ROUND[q[0]])])


block = [flat(q, "F") for q in P.OUTLINES if q[0] != "star" and q[1] == p and any(l == "F" for l, _ in P.OUTLINES[q])]
star = flat(("star", (0, 0, 1)), "F")
on = np.zeros(len(x), bool)
for b in block:
    on |= contains_xy(b.buffer(1e-9), x, y)
v = np.c_[x, y, np.ones(len(x))][on]
bins = int(2 / H)
reach = np.zeros(bins)                                         # the farthest point at each height on the diagonal
for t in np.arange(0.5, 1.0001, 0.002):                        # the body goes down towards the centre
    h = v @ np.array(p) * t / 3 ** 0.5
    r = np.sqrt(np.maximum((v * t * v * t).sum(1) - h * h, 0))
    np.maximum.at(reach, np.minimum((h / H).astype(int), bins - 1), r)
print("depth below the face | deepest overlap | reaches in from the star's edge, sideways | at (x, y)")
for depth in (0, 0.005, 0.01, 0.015, 0.02, 0.03, 0.04, 0.05, 0.06):
    s = 1 - depth
    inside = contains_xy(star, x, y)
    w = np.c_[x, y, np.ones(len(x))][inside] * s
    h = w @ np.array(p) / 3 ** 0.5
    r = np.sqrt((w * w).sum(1) - h * h)
    over = reach[np.minimum((h / H).astype(int), bins - 1)] - r
    side = distance(star.exterior, points(w[:, :2] / s)) * s
    hit = over > 0.002
    i = np.argmax(np.where(hit, side, 0))
    print(f"{depth:.3f}  {max(over.max(), 0):.4f}  {side[hit].max() if hit.any() else 0:.4f}  {np.round(w[i, :2], 2) if hit.any() else ''}")

# Which of it is in the outlines you see, and which only in what lies below the surface?
print("\nheight on the diagonal | star's nearest point, on the face | corner and leaves: farthest on the face | farthest below it")


def rh(w):
    h = w @ np.array(p) / 3 ** 0.5
    return h, np.sqrt(np.maximum((w * w).sum(1) - h * h, 0))


hs, rs = rh(np.c_[x, y, np.ones(len(x))][contains_xy(star, x, y)])
hb, rb = rh(v)
worst = []
for a in np.arange(0.76, 1.16, 0.02):
    m, n = abs(hs - a) < H, abs(hb - a) < H
    if m.any() and n.any():
        worst.append(rb[n].max() - rs[m].min())
        print(f"{a:.2f}  {rs[m].min():.3f}  {rb[n].max():.3f}  {reach[int(a / H)]:.3f}")
print(f"deepest overlap of the outlines on the faces alone: {max(worst):.3f}")

# So the inside of the full corner has to stay within this round profile (0.004 of room to the star's whole plate).
s0 = np.c_[x, y, np.ones(len(x))][contains_xy(star, x, y)]
hs, rs = [np.concatenate(c) for c in zip(*[rh(s0 * (1 - d)) for d in np.arange(0, P.STAR_DEPTH + 1e-9, 0.005)])]
print("\nPROFILE = [(height on the diagonal, largest radius)]; no limit below the first height")
table = [(round(float(a), 2), round(float(rs[abs(hs - a) < H].min()) - 0.004, 3)) for a in np.arange(0.80, 1.16, 0.02) if (abs(hs - a) < H).any()]
print(table)
at = np.interp(hb, *zip(*table), left=9, right=9)
print(f"the outline on the faces goes over the profile by {max(float((rb - at).max()), 0):.4f}")
