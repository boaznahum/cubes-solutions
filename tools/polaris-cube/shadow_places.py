"""Where the hidden faces ("shadows") stand best round the Polaris: near the puzzle, none covered by it or by a button, and the puzzle as large as possible.

    NODE_PATH=$(npm root -g) node apps/polaris-cube/test/shadow_room.cjs ROOM.json -25,22 ...
    python3 tools/polaris-cube/shadow_places.py ROOM.json

All lengths are half edges of the cube on the screen. A hidden face keeps the form that it has from this point of view (a parallelogram); only its place changes, and perhaps its size.
"""
import itertools
import json
import sys

import numpy as np

GAP = .1                                                              # between a hidden face and the puzzle


def axes(yaw, pitch):
    """What one half edge to the right, up and to the front is on the screen (y up)."""
    y, p = np.radians([yaw, pitch])
    right, up = np.array([np.cos(y), 0, -np.sin(y)]), np.array([-np.sin(y) * np.sin(p), np.cos(p), -np.cos(y) * np.sin(p)])
    return {k: np.array([right[i], up[i]]) for i, k in enumerate("XYZ")}


SPAN = {"R": ("Y", "Z"), "B": ("X", "Y"), "D": ("X", "Z")}
OUT = {"R": ("X", 1), "B": ("Z", -1), "D": ("Y", -1)}


def points(a, b, gap=0, n=25):
    t = np.linspace(-1, 1, n)
    k = 1 + gap / min(np.linalg.norm(a), np.linalg.norm(b))
    return np.array([k * (u * a + v * b) for u in t for v in t])


class Puzzle:
    def __init__(self, rows):
        self.m = np.zeros((400, 400), bool)
        for y, r in enumerate(rows):
            for a, b in zip(r[::2], r[1::2]):
                self.m[y, a:b] = True
        yy, xx = np.nonzero(self.m[::5, ::5])
        self.pts = np.stack([(xx * 5 - 200) / 100, (200 - yy * 5) / 100], 1)

    def hit(self, p):
        x, y = np.round(200 + 100 * p[:, 0]).astype(int), np.round(200 - 100 * p[:, 1]).astype(int)
        ok = (x >= 0) & (x < 400) & (y >= 0) & (y < 400)
        return self.m[y[ok], x[ok]].any()


def clear(pz, form, way, step=.02):
    """How far along `way` this form must go until it is clear of the puzzle."""
    d = 0
    while pz.hit(form + d * way):
        d += step
    return d


def fits(shapes, room, words=.0):
    """The largest half edge in pixels, and where the middle of the puzzle is then."""
    (w, h), best = room["box"], (0, None)
    allp = np.concatenate(shapes)
    lo, hi = allp.min(0), allp.max(0)
    s = min(w / (hi[0] - lo[0]), h / (hi[1] - lo[1]))
    boxes = [b[1:] for b in room["buttons"] if b[0] not in ("auto", "speed", "tips") and "Try" not in b[0]]
    while s > 20:
        for x, y in itertools.product(np.linspace(-lo[0] * s, w - hi[0] * s, 9), np.linspace(hi[1] * s, h + lo[1] * s, 9)):
            px, py = x + allp[:, 0] * s, y - allp[:, 1] * s
            if not any(((px > a) & (px < a + c) & (py > b) & (py < b + d)).any() for a, b, c, d in boxes):
                return s, (round(x), round(y))
        s *= .985
    return best


def search(pz, A, rooms, angles, sizes=(1,), screens=("390x664", "320x568", "844x390")):
    """Every hidden face may stand in any direction of its own range (degrees on the screen), as near as it goes: the places with the largest puzzle, for the screen where it is worst."""
    cand = {f: [] for f in SPAN}
    for f, (a, b) in SPAN.items():
        for g in angles[f]:
            u = np.array([np.cos(np.radians(g)), np.sin(np.radians(g))])
            for k in sizes if f == "B" else (1,):
                d = clear(pz, k * points(A[a], A[b], GAP / k), u)
                cand[f].append((g, k, d, k * points(A[a], A[b], 0, 9) + d * u))
    small, out = pz.pts[::3], []
    for c in itertools.product(*cand.values()):
        q = np.concatenate([small] + [x[3] for x in c])
        ext = q.max(0) - q.min(0)
        out.append((min(min(rooms[k]["box"] / ext) / BASE[k] for k in screens), c))
    out.sort(key=lambda x: -x[0])
    done = []
    for bound, c in out:
        if done and bound <= done[0][0] or len(done) > 250:
            break
        if any(apart(x[3], y[3]) for x, y in itertools.combinations(c, 2)):
            continue
        s = {k: fits([small] + [x[3] for x in c], rooms[k])[0] for k in screens}
        done.append((min(s[k] / BASE[k] for k in screens), s, [x[:3] for x in c]))
        done.sort(key=lambda x: -x[0])
    return done[:3]


BASE = {"390x664": 50.9, "390x780": 58.3, "320x568": 37.3, "844x390": 53.3}      # half an edge in pixels in version 1.16 of the app, seen from D


def apart(p, q):
    """True: the two forms touch."""
    return (np.abs(p[:, None] - q[None]).max(2) < .12).any()


def main():
    data = json.load(open(sys.argv[1]))
    for v, rows in data["masks"].items():
        A, pz = axes(*map(float, v.split(","))), Puzzle(rows)
        form = {f: points(A[a], A[b]) for f, (a, b) in SPAN.items()}
        wide = {f: points(A[a], A[b], GAP) for f, (a, b) in SPAN.items()}
        way = {f: k * A[a] for f, (a, k) in OUT.items()}
        need = {f: clear(pz, wide[f], way[f]) for f in form}
        sets = {"straight out, as near as it goes": {f: need[f] * way[f] for f in form}}
        if v == "-25,22":
            sets = {"today": {f: d * way[f] for f, d in {"R": 2.7, "B": 4.9, "D": 2.95}.items()}, **sets}
        for name, at in sets.items():
            shapes = [pz.pts] + [form[f] + at[f] for f in form]
            covered = [f for f in form if pz.hit(form[f] + at[f])]
            print(f"{v:8} {name:34}", {f: round(float(np.dot(at[f], way[f]) / np.dot(way[f], way[f])), 2) for f in at}, "covered:", covered or "none", " ".join(f"{k}: {fits(shapes, r)[0]:.1f}" for k, r in data["rooms"].items()))
        if v == "-25,22":
            for name, sizes, b in (("back anywhere up to the left", (1,), range(90, 176, 5)), ("back straight behind, over the cube", (1,), range(95, 121, 5)), ("back smaller, as farther away", (.8,), range(95, 146, 5))):
                for r in search(pz, A, data["rooms"], {"B": b, "R": range(-20, 41, 10), "D": range(-110, -59, 10)}, sizes)[:2]:
                    print(name, f"{r[0]:.2f} x today", {k: round(x, 1) for k, x in r[1].items()}, {f: (g, k, round(d, 2)) for f, (g, k, d) in zip(SPAN, r[2])})


if __name__ == "__main__":
    main()
