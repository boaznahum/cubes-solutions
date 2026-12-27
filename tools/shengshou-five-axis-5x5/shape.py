"""The real shape of the Five Axis 5x5, from Boaz's photos: every face bulges, the cuts stay flat planes.

on_body(points) takes points of the flat prism's surface (model.py's axes: x right, y away, z up) to the bulged one.
Each point moves within the cut planes it lies on, so the seams stay straight where the real ones are straight.

    python3 tools/shengshou-five-axis-5x5/shape.py      # measures the shape on two photos (needs scipy)
"""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "shengshou-five-axis-5x5"))
import model as M  # noqa: E402

C1, C2 = M.CUT
R0 = 2 * M.H / 3
# How far the surface stands out of the flat prism: a side face across (SIDE) and up (UP), the top (TOP); measured below
SIDE, UP, TOP = 0.075, 0.076, 0.045
HEIGHT = 0.985                                               # the height of the flat prism; the triangle's is 1
ROWS = (0, 0.258, 0.663, 1)                                  # the cuts of the rows, in halves of the height: the middle is thicker
N = {f: np.array([*M.NORM[f], 0.0]) for f in M.SIDES}


def real_z(z):
    """model.py draws five equal rows as high as a side is wide; the real rows."""
    a = np.abs(z) / (M.ZH / 2)
    return np.sign(z) * np.interp(a, (0, 0.2, 0.6, 1), ROWS) * HEIGHT / 2


@functools.lru_cache(None)
def bulge(p):
    """For figures.py: a point of model.py's flat surface, as it lies on the real puzzle."""
    q = np.array([[p[0], p[1], real_z(np.array(p[2]))]], float)
    return tuple(on_body(q)[0][0])


def directions(p, zh=HEIGHT):
    """The way each point of the flat surface moves out: inside every cut plane it lies on."""
    d = {f: M.RIN - p @ N[f] for f in M.SIDES}
    out = np.zeros_like(p)
    all_d = np.stack([d[f] for f in M.SIDES])
    near = all_d.argmin(0)
    d0 = np.clip(all_d.min(0), 0, None)
    for i, f in enumerate(M.SIDES):
        g, h = [k for k in M.SIDES if k != f]
        side = d[g] < d[h]                                   # the nearer one of the two other faces
        dn = np.where(side, d[g], d[h])
        mid = np.clip((0.5 - dn) / (0.5 - C2), 0, 1) * 30
        rim = np.clip((C1 - dn) / np.maximum(C1 - d0, 1e-9), 0, 1) * 30
        a = np.radians(np.where(dn > C2, mid, 30 + rim))
        toward = np.where(side[:, None], N[g], N[h])
        t = toward - (toward @ N[f])[:, None] * N[f]         # along the face, to the nearer edge
        t /= np.linalg.norm(t, axis=1)[:, None]
        w = np.cos(a)[:, None] * N[f] + np.sin(a)[:, None] * t
        part = np.clip(1 - d0 / C1, 0, 1)
        out += np.where((near == i)[:, None], w * part[:, None], 0)
    row = zh / 2 * (1 - ROWS[2])
    out[:, 2] = np.sign(p[:, 2]) * np.clip((np.abs(p[:, 2]) - (zh / 2 - row)) / row, 0, 1)
    return out


def level(p, zh=HEIGHT, k=None):
    """Below 0 inside the bulged body, above 0 outside."""
    side, up, top = k or (SIDE, UP, TOP)
    out = np.abs(p[:, 2]) - zh / 2 - top * (1 - (p[:, 0] ** 2 + p[:, 1] ** 2) / R0 ** 2)
    for f in M.SIDES:
        s = p @ np.array([-N[f][1], N[f][0], 0])
        out = np.maximum(out, p @ N[f] - M.RIN - side * (1 - (2 * s / M.W) ** 2) - up * (1 - (2 * p[:, 2] / zh) ** 2))
    return out


def normals(face, p):
    """The outward direction of a face's bulged surface at points on it."""
    if face in "UD":
        return _unit(np.stack([2 * TOP * p[:, 0] / R0 ** 2, 2 * TOP * p[:, 1] / R0 ** 2, np.full(len(p), 1.0 if face == "U" else -1.0)], 1))
    along = np.array([-N[face][1], N[face][0], 0])
    s = p @ along
    return _unit(N[face] + (8 * SIDE * s / M.W ** 2)[:, None] * along + (8 * UP * p[:, 2] / HEIGHT ** 2)[:, None] * np.array([0, 0, 1.0]))


def _unit(v):
    return v / np.linalg.norm(v, axis=1)[:, None]


def on_body(p, zh=HEIGHT, k=None):
    """(points on the bulged surface, the way out there)."""
    p = np.atleast_2d(np.asarray(p, float))
    w = directions(p, zh)
    lo, hi = np.full(len(p), -0.05), np.full(len(p), 0.4)
    for _ in range(30):
        mid = (lo + hi) / 2
        inside = level(p + mid[:, None] * w, zh, k) < 0
        lo, hi = np.where(inside, mid, lo), np.where(inside, hi, mid)
    return p + lo[:, None] * w, w / np.linalg.norm(w, axis=1)[:, None]


# ---- the photos ------------------------------------------------------------------------------
def top(a, da, b, db, z=1.0):
    """The point at the depths da, db from the faces a, b."""
    A = np.array([N[a][:2], N[b][:2]])
    return (*np.linalg.solve(A, [M.RIN - da, M.RIN - db]), z)


S, T = 1 / 6, 1 / 3
RED_GREEN = [  # solved-white-top-red-green.jpg: (point, x, y); z in halves of the height; S, T stand for the two cuts
    ("L", 0, "R", 0, 1, 657, 930), ("L", 0, "B", 0, 1, 215, 300), ("R", 0, "B", 0, 1, 1088, 292), ("L", 0, "R", 0, -1, 645, 1355),
    ("L", S, "B", S, 1, 400, 375), ("L", T, "B", S, 1, 570, 375), ("R", S, "B", S, 1, 905, 372), ("R", T, "B", S, 1, 735, 372),
    ("L", S, "B", T, 1, 475, 488), ("R", S, "B", T, 1, 825, 485), ("L", S, "R", T, 1, 563, 590), ("R", S, "L", T, 1, 748, 585),
    ("L", S, "R", S, 1, 657, 715), ("L", 0, "R", S, 1, 568, 848), ("L", 0, "R", T, 1, 458, 728), ("L", 0, "B", T, 1, 297, 497),
    ("L", 0, "B", S, 1, 240, 383), ("R", 0, "L", S, 1, 752, 845), ("R", 0, "L", T, 1, 858, 722), ("R", 0, "B", T, 1, 1005, 487),
    ("R", 0, "B", S, 1, 1063, 372), ("B", 0, "L", S, 1, 333, 287), ("B", 0, "L", T, 1, 492, 267), ("B", 0, "R", T, 1, 808, 262),
    ("B", 0, "R", S, 1, 970, 273), ("L", 0, "R", 0, .6, 657, 1102), ("L", 0, "R", 0, .2, 657, 1213), ("L", 0, "R", 0, -.2, 657, 1305),
    ("L", 0, "R", S, .6, 540, 980), ("L", 0, "R", T, .6, 430, 868), ("L", 0, "R", S, .2, 530, 1100), ("L", 0, "R", T, .2, 435, 988),
    ("L", 0, "R", S, -.2, 543, 1200), ("L", 0, "B", T, .6, 250, 595), ("R", 0, "L", S, .6, 782, 965), ("R", 0, "L", T, .6, 885, 860),
    ("R", 0, "L", S, .2, 778, 1100), ("R", 0, "L", T, .2, 880, 985)]


def project(q, cam):
    """Camera (rotation vector, place, log of the focal length in 1000 pixels) of a 1200 x 1600 photo."""
    r, t = np.array(cam[:3]), np.array(cam[3:6])
    a = np.linalg.norm(r)
    u = r / a
    K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    rot = np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
    c = q @ rot.T + t
    return c[:, :2] / c[:, 2:] * math.exp(cam[6]) * 1000 + [600, 800]


def main():
    from scipy.optimize import least_squares
    global ROWS
    want = np.array([p[5:] for p in RED_GREEN], float)
    c = {0: 0, S: S, T: T}

    def off(v):
        global ROWS
        ROWS = (0, v[11], v[12], 1)
        up = {1: 1, -1: -1, .6: v[12], .2: v[11], -.2: -v[11]}
        flat = np.array([top(a, c[da], b, c[db], up[z] * v[10] / 2) for a, da, b, db, z, *_ in RED_GREEN])
        return (project(on_body(flat, v[10], tuple(v[7:10]))[0], v[:7]) - want).ravel()
    best = min((least_squares(off, [-tilt, 0, 0, 0, 0, 4, 1, .08, .05, .05, 1.1, .2, .6], loss="soft_l1", f_scale=8,
                              diff_step=1e-4) for tilt in (2.2, 2.5, 2.8)), key=lambda r: r.cost)
    e = np.linalg.norm(off(best.x).reshape(-1, 2), axis=1)
    print("camera", np.round(best.x[:7], 4).tolist())
    print("SIDE, UP, TOP", np.round(best.x[7:10], 3), "HEIGHT", round(best.x[10], 3), "ROWS", np.round(best.x[11:], 3))
    print("off, in pixels: middle", round(float(np.median(e)), 1), "at most", round(float(e.max()), 1), "(the front corner is blunt)")


if __name__ == "__main__":
    main()
