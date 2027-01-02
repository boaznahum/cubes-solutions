"""The shape of the barrel: from a state of model.py to the outlines that figures.py draws.

The barrel is a cylinder (radius 1, height 2), cut into 20 pieces as on the photos. A piece is the part of the cylinder behind its own
field of the surface, down to the middle. So a turned piece keeps its true shape, and the barrel bulges where the real one does.

picture(rotations, view) -> Scene: for each dot of a grid, which piece is seen there (numpy, parallel light, nearest first), and the
outlines between them as smooth lines. Nothing here knows colours.
"""
import hashlib
import math
import os
import pickle
import tempfile

import numpy as np

import model as M

ARM = 0.034                    # half of the thin arm of a corner between two end edges, on the flat ends
FORK = 0.43                    # where the arm opens, on the flat end
RIM = math.radians(19.5)       # half of an end edge at the rim
TIP = 0.08                     # on the side an end edge ends this far from the middle of the hole
KINK = (0.47, math.radians(27.4))     # the kink of an end edge on the side: height, half width
DROP = 0.34                    # half of the widest place of a long edge
DEEP = 0.62                    # a wall is the piece's colour down to here, black below
SCALE = 190                    # dots for one radius
HALF = 1.75                    # the grid goes from -HALF to HALF
ID = {p: i for i, p in enumerate(M.PIECES)}
END, SIDE, WALL = 0, 1, 2
BLACK = 90


def piece_at(x, y, z):
    """The number of the piece that each point belongs to."""
    rho = np.hypot(x, z)
    top = np.abs(y) >= rho
    out = np.empty(x.shape, np.int16)
    corner = np.array([ID[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)])
    out[...] = corner[4 * (x > 0) + 2 * (y > 0) + (z > 0)]
    sy = np.where(y > 0, 1, -1)
    # the nearest of the four sides, and how far the point is from its middle line
    fb = np.abs(z) >= np.abs(x)
    sx, sz = np.where(fb, 0, np.sign(x)).astype(int), np.where(fb, np.sign(z), 0).astype(int)
    along, across = np.where(fb, np.abs(z), np.abs(x)), np.where(fb, np.abs(x), np.abs(z))
    edge = np.zeros((3, 3, 3), np.int16)
    for p in M.EDGES: edge[p[0] + 1, p[1] + 1, p[2] + 1] = ID[p]
    with np.errstate(divide="ignore", invalid="ignore"):
        a, c = along / np.abs(y), across / np.abs(y)                     # on the flat end
        rim_x, rim_z = math.sin(RIM), math.cos(RIM)
        kink = FORK - ARM * math.sqrt(2)                               # the line has no step: not here, not where it goes over the rim
        wide = np.where(a < FORK, a - ARM * math.sqrt(2), kink + (a - FORK) * (rim_x - kink) / (rim_z - FORK))
        on_end = top & (c < wide)
        angle = np.arctan2(across, along)                                # on the side
        h = np.abs(y) / rho
        ky, ka = 1 - KINK[0], KINK[1]
        wide = np.where(h < ky, (h - TIP) / (ky - TIP) * ka, ka - (h - ky) * (ka - RIM) / (1 - ky))
        on_side = ~top & (angle < wide)
        t = np.abs(np.arctan2(np.abs(x), np.abs(z)) / (math.pi / 4) - 1)
        long_ = ~top & (h < DROP * (1 - t ** 2.2))
    pick = on_end | on_side
    out[pick] = edge[sx[pick] + 1, sy[pick] + 1, sz[pick] + 1]
    out[long_] = edge[np.sign(x[long_]).astype(int) + 1, 1, np.sign(z[long_]).astype(int) + 1]
    return out


class View:
    """The eye, `yaw` degrees round to the right and `pitch` up. right, up and eye are the axes of the picture."""
    def __init__(s, yaw=0, pitch=32):
        a, b = math.radians(yaw), math.radians(pitch)
        s.eye = np.array([math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b)])
        s.right = np.array([math.cos(a), 0, -math.sin(a)])
        s.up = np.cross(s.eye, s.right)

    def flat(s, p): return float(np.dot(s.right, p)), float(np.dot(s.up, p))
    def sees(s, n): return float(np.dot(s.eye, n)) > 0


def _march(view, rot, wanted, far):
    """For the pieces of the numbers `wanted`, all turned by `rot`: depth and label of the first point of them on each ray; far: the
    last point, that is the side that the eye doesn't see."""
    n = int(2 * HALF * SCALE); g = (np.arange(n) + .5) / SCALE - HALF
    sx, sy = np.meshgrid(g, -g)
    eye = view.eye * (-1 if far else 1)
    r = np.array(rot, float).T                                           # world -> home of the piece
    o = (sx[..., None] * view.right + sy[..., None] * view.up) @ r.T
    d = -(r @ eye)                                                       # along the ray, away from the eye
    a = d[0] ** 2 + d[2] ** 2; b = o[..., 0] * d[0] + o[..., 2] * d[2]; c = o[..., 0] ** 2 + o[..., 2] ** 2 - 1
    with np.errstate(divide="ignore", invalid="ignore"):
        if a > 1e-9:
            q = b * b - a * c; root = np.sqrt(np.maximum(q, 0)); t0, t1 = (-b - root) / a, (-b + root) / a
            t0, t1 = np.where(q > 0, t0, 9), np.where(q > 0, t1, -9)
        else:
            t0, t1 = np.where(c < 0, -9, 9), np.where(c < 0, 9, -9)
        if abs(d[1]) > 1e-9:
            e0, e1 = sorted_pair((-1 - o[..., 1]) / d[1], (1 - o[..., 1]) / d[1])
        else:
            e0, e1 = np.where(np.abs(o[..., 1]) < 1, -9., 9.), np.where(np.abs(o[..., 1]) < 1, 9., -9.)
    by_end = e0 > t0
    lo, hi = np.maximum(t0, e0), np.minimum(t1, e1)
    depth = np.full(lo.shape, np.inf); label = np.full(lo.shape, -1, np.int16)
    rows = np.nonzero((hi - lo).ravel() > 1e-4)[0]
    O, L, T = o.reshape(-1, 3)[rows], lo.ravel()[rows], (hi - lo).ravel()[rows]
    table = np.zeros(len(M.PIECES), bool); table[list(wanted)] = True
    what = lambda o_, t_: piece_at(*(o_ + t_[:, None] * d).T)
    steps = 70
    for k in range(steps):
        if not len(rows): break
        t = L + T * (k + 1e-4) / steps
        w = what(O, t); hit = table[w]
        if hit.any():
            h = np.nonzero(hit)[0]; th = t[h]
            if k:                                                        # a wall: look closer where it begins
                l, u = th - T[h] / steps, th.copy()
                for _ in range(6):
                    m = (l + u) / 2; inside = table[what(O[h], m)]; u = np.where(inside, m, u); l = np.where(inside, l, m)
                th = u; w[h] = what(O[h], th)
                p = O[h] + th[:, None] * d
                deep = np.maximum(np.hypot(p[:, 0], p[:, 2]), np.abs(p[:, 1])) < DEEP
                lab = np.where(deep, BLACK, w[h] * 4 + WALL)
            else:
                lab = w[h] * 4 + np.where(by_end.ravel()[rows[h]], END, SIDE)
            depth.ravel()[rows[h]] = th; label.ravel()[rows[h]] = lab
            keep = ~hit; rows, O, L, T = rows[keep], O[keep], L[keep], T[keep]
    return depth, label


def sorted_pair(a, b): return np.minimum(a, b), np.maximum(a, b)


def calm(label):
    """Each dot takes the label that most of the 9 dots round it have: no crumbs."""
    best = np.zeros(label.shape, np.int8); out = label.copy()
    for v in np.unique(label):
        m = np.pad((label == v).astype(np.int8), 1, mode="edge")
        n = sum(m[1 + i:m.shape[0] - 1 + i, 1 + j:m.shape[1] - 1 + j] for i in (-1, 0, 1) for j in (-1, 0, 1))
        better = n > best; best[better] = n[better]; out[better] = v
    return out


def big(mask, step=4, least=150):
    """The mask without its small islands."""
    m = mask[::step, ::step]; left = {(int(i), int(j)) for i, j in zip(*np.nonzero(m))}; keep = np.zeros(m.shape, bool)
    while left:
        todo = [left.pop()]; isle = list(todo)
        while todo:
            i, j = todo.pop()
            for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if q in left: left.remove(q); todo.append(q); isle.append(q)
        if len(isle) >= least: keep[tuple(np.array(isle).T)] = True
    near = np.pad(keep, 1); near = near[1:-1, 1:-1] | near[2:, 1:-1] | near[:-2, 1:-1] | near[1:-1, 2:] | near[1:-1, :-2]
    return mask & near.repeat(step, 0).repeat(step, 1)[:mask.shape[0], :mask.shape[1]]


def simplify(p, tol):
    if len(p) < 3: return p
    keep = np.zeros(len(p), bool); keep[[0, -1]] = True; todo = [(0, len(p) - 1)]
    while todo:
        i, j = todo.pop()
        if j - i < 2: continue
        v = p[j] - p[i]; w = p[i + 1:j] - p[i]; n = math.hypot(*v)
        dist = np.abs(v[0] * w[:, 1] - v[1] * w[:, 0]) / n if n > 1e-9 else np.hypot(w[:, 0], w[:, 1])
        k = int(dist.argmax())
        if dist[k] > tol:
            k += i + 1; keep[k] = True; todo += [(i, k), (k, j)]
    return p[keep]


def smooth(p, closed):
    """Takes the steps of the grid out of a line; its ends stay."""
    for _ in range(3):
        if closed:
            q = p[:-1]; q = (np.roll(q, 1, 0) + 2 * q + np.roll(q, -1, 0)) / 4; p = np.vstack([q, q[:1]])
        elif len(p) > 2:
            p = np.vstack([p[:1], (p[:-2] + 2 * p[1:-1] + p[2:]) / 4, p[-1:]])
    return p


def outlines(label):
    """All lines between two labels, each once: [(label on the one side, label on the other side, points)], in radii, y up."""
    L = np.pad(label, 1, constant_values=-1); n = L.shape[1]
    nxt = {}                                                             # dot corner -> [(next one, left label, right label)]
    def add(a, b, one, two):
        nxt.setdefault(a, []).append((b, one, two)); nxt.setdefault(b, []).append((a, two, one))
    for i, j in zip(*np.nonzero(L[:, 1:] != L[:, :-1])): add((i, j + 1), (i + 1, j + 1), int(L[i, j + 1]), int(L[i, j]))
    for i, j in zip(*np.nonzero(L[1:] != L[:-1])): add((i + 1, j), (i + 1, j + 1), int(L[i, j]), int(L[i + 1, j]))
    used, arcs = set(), []
    def walk(a, b, one, two):
        line = [a, b]; used.add((a, b)); used.add((b, a))
        while len(nxt[b]) == 2 and b != line[0]:
            c, one2, two2 = next(e for e in nxt[b] if e[0] != a) if nxt[b][0][0] != nxt[b][1][0] else nxt[b][0]
            if (b, c) in used: break
            a, b = b, c; line.append(b); used.add((a, b)); used.add((b, a))
        p = np.array(line, float); closed = line[0] == line[-1]
        p = np.column_stack([(p[:, 1] - 1) / SCALE - HALF, HALF - (p[:, 0] - 1) / SCALE])
        arcs.append((one, two, simplify(smooth(p, closed), .6 / SCALE)))
    joints = [v for v, e in nxt.items() if len(e) != 2]
    for v in joints + list(nxt):
        for b, one, two in nxt[v]:
            if (v, b) not in used: walk(v, b, one, two)
    return arcs


class Scene:
    def __init__(s, arcs, labels): s.arcs, s.labels = arcs, labels

    def rings(s, label):
        """The closed lines round a label; drawn together (even-odd) they are its area."""
        out = {}                                                         # start -> lines
        for one, two, p in s.arcs:
            if label == one: pass
            elif label == two: p = p[::-1]
            else: continue
            out.setdefault(tuple(p[0].round(6)), []).append(p)
        rings = []
        while out:
            start = next(iter(out)); here, ring = start, []
            while here in out:
                p = out[here].pop()
                if not out[here]: del out[here]
                ring.append(p); here = tuple(p[-1].round(6))
                if here == start: break
            rings.append(np.vstack(ring))
        return rings


def picture(rotations, view, far=False, part=None):
    """rotations: {piece: matrix}, as a state of model.py, or with a part of a turn. far: what the eye doesn't see, seen through;
    part "bottom" or "back" keeps only that side of it."""
    key = hashlib.sha1(repr((sorted((p, np.round(r, 5).tolist()) for p, r in rotations.items()), view.eye.round(5).tolist(), far, part,
                             open(__file__).read())).encode()).hexdigest()
    store = os.path.join(tempfile.gettempdir(), "redi-barrel"); os.makedirs(store, exist_ok=True); store = os.path.join(store, key)
    if os.path.exists(store): return pickle.load(open(store, "rb"))
    groups = {}
    for p, r in rotations.items(): groups.setdefault(tuple(np.round(np.array(r, float), 6).ravel()), []).append(ID[p])
    depth = label = None
    for r, wanted in groups.items():
        d, l = _march(view, np.array(r).reshape(3, 3), wanted, far)
        if depth is None: depth, label = d, l
        else: near = d < depth; depth = np.where(near, d, depth); label = np.where(near, l, label)
    if part:
        n = label.shape[0]; g = (np.arange(n) + .5) / SCALE - HALF; sx, sy = np.meshgrid(g, -g)
        eye = -view.eye if far else view.eye
        p = sx[..., None] * view.right + sy[..., None] * view.up - np.where(np.isinf(depth), 0, depth)[..., None] * eye
        low = -p[..., 1] >= np.hypot(p[..., 0], p[..., 2]) - .02
        label = np.where(low == (part == "bottom"), label, -1)
        label = np.where(big(label >= 0), label, -1)
    label = calm(calm(label))
    s = Scene(outlines(label), sorted(set(int(v) for v in np.unique(label)) - {-1}))
    with open(store + f".{os.getpid()}", "wb") as f: pickle.dump(s, f)
    os.replace(store + f".{os.getpid()}", store)
    return s
