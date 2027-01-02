"""The barrel as a picture, fast enough for a film (guides/redi-barrel/barrel.py draws the same shape, but takes 5 to 8 seconds for one).

    python3 draw.py            # is it the same shape? compares it with barrel.py, dot by dot, on mixed barrels and in the middle of a turn

A piece is all that lies behind its own field of the surface, down to the middle of the barrel. So it is a cone: what one sees of it is
its field, and walls that are flat triangles from the edge of the field to the middle. The fields come from barrel.py's piece_at.
"""
import functools, math, os, pathlib, pickle, sys, tempfile

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "guides/redi-barrel"))
import barrel as B  # noqa: E402
import model as M  # noqa: E402

END, SIDE, WALL, BLACK, HALF = B.END, B.SIDE, B.WALL, B.BLACK, B.HALF


@functools.lru_cache(None)
def borders():
    """[(piece, piece, points on the surface)]: the lines between the fields of a solved barrel. Made once, then kept in the temp folder."""
    store = os.path.join(tempfile.gettempdir(), "redi-barrel-borders-2")
    if os.path.exists(store): return pickle.load(open(store, "rb"))
    n = int(2 * HALF * B.SCALE); g = (np.arange(n) + .5) / B.SCALE - HALF
    sx, sy = np.meshgrid(g, -g); out = []
    flat = [(lambda x, y, e=e: (x, np.full_like(x, e), -y), np.hypot(sx, sy) < 1.03) for e in (1, -1)]
    flat += [(lambda x, y, c=c: (np.sin(x + c), y, np.cos(x + c)), (abs(sy) < 1.03) & (abs(sx) < math.pi / 2 + .03)) for c in (0, math.pi)]
    for k, (on, inside) in enumerate(flat):
        x, y, z = on(sx, sy)
        if k > 1: y = np.clip(y, -.9999, .9999)
        label = np.where(inside, B.piece_at(x * (.9999 if k < 2 else 1), y, z * (.9999 if k < 2 else 1)) if k > 1 else B.piece_at(np.clip(x, -2, 2), y * 1.05, z), -1).astype(np.int16)
        for one, two, p in B.outlines(np.where(label >= 0, label * 4, -1)):
            if -1 in (one, two): continue
            q = np.array(p); x, y, z = on(q[:, 0], q[:, 1]); v = np.stack([x, y, z], 1)
            v /= np.maximum(np.hypot(v[:, 0], v[:, 2]), abs(v[:, 1]))[:, None]
            out.append((one // 4, two // 4, v))
    with open(store + f".{os.getpid()}", "wb") as f: pickle.dump(out, f)
    os.replace(store + f".{os.getpid()}", store)
    return out


@functools.lru_cache(None)
def field(i):
    """Points all round the field of piece i: where to look for it."""
    return np.vstack([v for a, b, v in borders() if i in (a, b)])


def through(view, part):
    """A hidden side as if the barrel were glass: seen from the other end of the line of sight, left stays left."""
    v = B.View(); v.right, v.up, v.eye = view.right, view.up, -view.eye
    return v


def labels(rotations, view, scale, part=None):
    """For each dot of a grid, `scale` dots for one radius: the piece that is seen there * 4 + END, SIDE or WALL; BLACK deep inside; -1 beside.
    part: "bottom" or "back", only this hidden side, seen through."""
    if part: view = through(view, part)
    n = int(2 * HALF * scale); g = ((np.arange(n) + .5) / scale - HALF).astype(np.float32)
    depth = np.full((n, n), np.inf, np.float32); label = np.full((n, n), -1, np.int16)
    dot = lambda v: (v + HALF) * scale - .5
    axes = np.stack([view.right, -view.up, view.eye])                     # the picture's x, its y (down) and the way to the eye
    turned = {p: np.array(r, float) for p, r in rotations.items()}
    for p, r in turned.items():
        i = B.ID[p]; f = field(i) @ r.T @ axes.T
        x0, y0 = np.maximum(np.floor(dot(f[:, :2].min(0) - .12)), 0).astype(int); x1, y1 = np.minimum(np.ceil(dot(f[:, :2].max(0) + .12)), n).astype(int)
        sx, sy = np.meshgrid(g[x0:x1], g[y0:y1])
        back = r.T @ axes.T                                                # picture -> home of the piece
        o = [sx * back[k, 0] + sy * back[k, 1] for k in range(3)]; d = -back[:, 2]
        with np.errstate(divide="ignore", invalid="ignore"):
            a = d[0] ** 2 + d[2] ** 2; b = o[0] * d[0] + o[2] * d[2]; c = o[0] ** 2 + o[2] ** 2 - 1
            if a > 1e-9:
                q = b * b - a * c; root = np.sqrt(np.maximum(q, 0)); t0, t1 = np.where(q > 0, (-b - root) / a, 9), np.where(q > 0, (-b + root) / a, -9)
            else: t0, t1 = np.where(c < 0, -9, 9), np.where(c < 0, 9, -9)
            if abs(d[1]) > 1e-9: e0, e1 = B.sorted_pair((-1 - o[1]) / d[1], (1 - o[1]) / d[1])
            else: e0, e1 = np.where(abs(o[1]) < 1, -9., 9.), np.where(abs(o[1]) < 1, 9., -9.)
            lo = np.maximum(t0, e0); hit = np.minimum(t1, e1) - lo > 1e-4
        hit &= lo < depth[y0:y1, x0:x1]
        if not hit.any(): continue
        t = lo[hit] + 1e-4; near = np.zeros(hit.shape, bool); near[hit] = B.piece_at(*(o[k][hit] + t * d[k] for k in range(3))) == i
        depth[y0:y1, x0:x1][near] = lo[near]; label[y0:y1, x0:x1][near] = (i * 4 + np.where(e0 > t0, END, SIDE))[near]
    names = list(B.ID)
    for one, two, v in borders():
        if np.allclose(turned[names[one]], turned[names[two]]): continue      # side by side as in a solved barrel: no wall is seen
        for i in (one, two):
            w = v @ turned[names[i]].T @ axes.T
            for a, b in zip(w[:-1], w[1:]): _wall(depth, label, a, b, i * 4 + WALL, g, dot, n)
    if part:
        sx, sy = np.meshgrid(g, -g); p = sx[..., None] * view.right + sy[..., None] * view.up - np.where(np.isinf(depth), 0, depth)[..., None] * view.eye
        rho = np.hypot(p[..., 0], p[..., 2]); low = -p[..., 1] >= rho - .02
        label = np.where(low if part == "bottom" else ~low & (p[..., 1] < rho), label, -1); label = np.where(B.big(label >= 0, least=round((150 if part == "bottom" else 600) * (scale / B.SCALE) ** 2)), label, -1)
    return label


def _wall(depth, label, a, b, lab, g, dot, n):
    """The triangle from the line a-b of the surface to the middle."""
    det = a[0] * b[1] - a[1] * b[0]
    if abs(det) < 1e-7: return
    xs, ys = (a[0], b[0], 0), (a[1], b[1], 0)
    x0, x1 = max(0, math.ceil(dot(min(xs)))), min(n, math.floor(dot(max(xs))) + 1); y0, y1 = max(0, math.ceil(dot(min(ys)))), min(n, math.floor(dot(max(ys))) + 1)
    if x1 <= x0 or y1 <= y0: return
    x, y = g[x0:x1][None], g[y0:y1][:, None]
    u, v = (x * b[1] - y * b[0]) / det, (y * a[0] - x * a[1]) / det          # the point is u*a + v*b
    t = -(u * a[2] + v * b[2]) + 1e-3
    at = (u >= -1e-6) & (v >= -1e-6) & (u + v <= 1) & (t < depth[y0:y1, x0:x1])
    if at.any():
        depth[y0:y1, x0:x1][at] = np.broadcast_to(t, at.shape)[at]
        label[y0:y1, x0:x1][at] = np.where(u + v < B.DEEP, BLACK, lab)[at]


def test():
    import random, time
    import figures as F
    rnd = random.Random(3); worst = 0
    st = M.run("3i 2 4 1 y 2i 1i 2i 4i y 4 3 1 4 y 3i 4i 2 4i y")
    for name, rot, view in [("solved", M.start(), B.View(0, 32)), ("mixed", st, B.View(0, 32)), ("mixed, from the left", st, B.View(-25, 32)),
                            ("in a turn", F.part_turn(st, (1, 1, 1), 50), B.View(0, 32)), ("in a turn, solved", F.part_turn(M.start(), (-1, -1, 1), 75), B.View(10, 30))]:
        t = time.time(); mine = labels(rot, view, B.SCALE); t = time.time() - t
        groups, depth, label = {}, None, None
        for p, r in rot.items(): groups.setdefault(tuple(np.round(np.array(r, float), 6).ravel()), []).append(B.ID[p])
        for r, wanted in groups.items():
            d, l = B._march(view, np.array(r).reshape(3, 3), wanted, False)
            if depth is None: depth, label = d, l
            else: near = d < depth; depth = np.where(near, d, depth); label = np.where(near, l, label)
        other = mine != label                                              # a line may lie one dot beside: only dots count whose 8 neighbours differ too
        q = np.pad(other, 1); deep = np.logical_and.reduce([q[1 + i:q.shape[0] - 1 + i, 1 + j:q.shape[1] - 1 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)])
        part = deep.sum() / (label >= 0).sum(); worst = max(worst, part)
        print(f"{name:22} {t:.2f} s   {100 * part:.3f} % of the barrel differs by more than a line")
    if worst > .002: sys.exit("WRONG  not the shape of barrel.py")
    print("ok  the shape of barrel.py")


if __name__ == "__main__":
    test()
