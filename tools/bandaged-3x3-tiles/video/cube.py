"""The bandaged 3x3 with 2x1 tiles (the Bicube), as the videos need it: its tiles, the allowed turns, the names of its blocks, and its
flat drawing. The only file here that knows the puzzle: all of it comes from the guide's model.py and figures.py, so that a change
there is a change here. check.py compares the two.

A state is a tuple of tiles, always in the same order; a tile is (colour, the side it looks to, its one or two places, its block).
x: right, y: up, z: to the reader; places from -1 to 1, always as the reader holds the cube: after a turn of the whole cube U is
still the top, as on the page. "c" turns the whole cube a third round the single corner, which stays in its place: from the hold of
step 1 to that of steps 2 and 3 (the same as y' x'); "c'" goes back.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "bandaged-3x3-tiles"))
import figures as G  # noqa: E402
import model as M  # noqa: E402

BODY, INK, GREY, PINK, CYAN, PURPLE = "#1d1d20", "#1f1f1c", "#a9a7a0", G.PINK, G.CYAN, G.PURPLE      # the grey a little darker than the page's: no white behind it here
HEX, HIDDEN, FAR, C30 = G.HEX, G.HIDDEN, G.OUT_BY, G.C30
FACES = dict(M.m3.FACES)

START = tuple((c, tuple(n), tuple(tuple(p) for p in ps), M.BLOCK_OF[homes[0]]) for (c, n, ps), (_, homes) in zip(M.tiles(M.SOLVED), M.TILES))
BLOCKS = frozenset(M.BLOCKS)
GROUPS = {"all": BLOCKS, "none": (), "centres": M.ARMS.values(), "step1": G.FRAME, **{f"step2.{k}": [*G.FRAME, *M.LAYER_ORDER[:k]] for k in (1, 2, 3, 4)},
          "step2": [*G.FRAME, *M.LAYER_ORDER], "step3": BLOCKS, "red corners": M.LAYER_ORDER, "top corners": set(M.PAIRS) - set(M.LAYER_ORDER),
          "single corner": ["single"], "red and yellow centre": ["fixed"], **{f"{M.COLOUR[f]} centre": [b] for f, b in M.ARMS.items()}}      # what is in colour in a step: as in the guide's pictures


def blocks(words):
    """Blocks by the page's names, with commas between them: white-blue-red, white centre, single corner; or a group: all, step2.1 ..."""
    out = set()
    for w in (x.strip() for x in words.split(",")):
        if w not in GROUPS and w not in M.PAIRS:
            sys.exit(f"no block {w!r}; there are: " + ", ".join([*GROUPS, *M.PAIRS]))
        out |= set(GROUPS.get(w, [w]))
    return frozenset(out)


def name(b):
    """As the page calls it."""
    return next((w for w, g in GROUPS.items() if list(g) == [b]), b + " corner")


WHOLE = {"x": (0, -math.pi / 2), "y": (1, -math.pi / 2), "c": (None, 2 * math.pi / 3)}      # x turns the way of R, y the way of U


def turn_of(move):
    """(what it turns round, the angle, the side that turns or None for the whole cube)."""
    times = {"": 1, "2": 2, "'": -1}.get(move[1:])
    if move[:1] not in {**FACES, **WHOLE} or times is None or move == "c2":
        sys.exit(f"no move {move!r}")
    if move[0] in WHOLE:
        ax, a = WHOLE[move[0]]
        return ax, a * times, None
    ax, side = FACES[move[0]]
    return ax, -side * times * math.pi / 2, side


def spin(v, ax, a):
    """Round an axis, or (None) round the line through the single corner at the top front right."""
    c, s = math.cos(a), math.sin(a)
    if ax is None:
        m, k = sum(v) / 3 * (1 - c), s / math.sqrt(3)
        x, y, z = v
        return [x * c + k * (z - y) + m, y * c + k * (x - z) + m, z * c + k * (y - x) + m]
    i, j = [(1, 2), (2, 0), (0, 1)][ax]
    v = list(v)
    v[i], v[j] = v[i] * c - v[j] * s, v[i] * s + v[j] * c
    return v


def in_the_way(state, face):
    """The tiles that lie half in this layer: with one of them it can't turn."""
    ax, side = FACES[face]
    return [t for t in state if len({p[ax] == side for p in t[2]}) == 2]


class Blocked(Exception):
    pass


def run(moves, state=START):
    """The cube after these moves, in the letters of the hold; Blocked if a tile is in the way."""
    for move in moves.split():
        ax, a, side = turn_of(move)
        stop = side is not None and in_the_way(state, move[0])
        if stop:
            raise Blocked(f"{move}: a tile is in the way: " + ", ".join(sorted({name(t[3]) for t in stop})))
        go = lambda v: tuple(round(c) for c in spin(v, ax, a))  # noqa: E731
        state = tuple((c, go(n), tuple(go(p) for p in ps), b) if side is None or ps[0][ax] == side else (c, n, ps, b) for c, n, ps, b in state)
    return state


# --- the drawing: the 3x3 guide's view, from the front and right, a little above ---

def on_screen(v, ox, oy, s):
    return ox + (v[0] - v[2]) * C30 * s, oy + ((v[0] + v[2]) / 2 - v[1]) * s


def reach(faces, s):
    """How far the cube with these shadow faces reaches from its middle: left, right, up, down (as in the 3x3 guide)."""
    out = (3 + FAR) * C30 * s
    return (out if "left" in faces else 3 * C30 * s, out if "back" in faces else 3 * C30 * s,
            ((1.5 + FAR) / 2 + 2.25) * s if {"left", "back"} & set(faces) else 3 * s, (3 + FAR) * s if "bottom" in faces else 3 * s)


def float_out(m, faces, far):
    """How far out a side floats that looks to m (it may be turning): 0 on the sides we see, far on a shadow face, and between
    them on the way, so that nothing jumps."""
    if sum(m) > -1e-6 or not faces:
        return 0.0
    hidden = [max(0.0, -x) ** 2 for x in m]
    out = sum(h for h, name in zip(hidden, ("left", "bottom", "back")) if name in faces)
    return far * min(1.0, -sum(m)) * out / sum(hidden)


def shape(tile, inset):
    """The outline of a tile, long or short, with round corners."""
    _, n, ps, _ = tile
    flat, r = [k for k in range(3) if not n[k]], max(0.02, 0.17 - inset)
    lo, hi = ([f(p[k] for p in ps) + d * (0.5 - inset) for k in flat] for f, d in ((min, -1), (max, 1)))
    out = []
    for i, (x, y) in enumerate(((hi[0] - r, hi[1] - r), (lo[0] + r, hi[1] - r), (lo[0] + r, lo[1] + r), (hi[0] - r, lo[1] + r))):
        for k in range(5):
            a = (i + k / 4) * math.pi / 2
            v = [1.5 * c for c in n]
            v[flat[0]], v[flat[1]] = x + r * math.cos(a), y + r * math.sin(a)
            out.append(v)
    return out


def side(ax, sign, lo, hi):
    """The corners of one side of a box."""
    u, v = [k for k in range(3) if k != ax]
    q = []
    for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
        c = [0, 0, 0]
        c[ax], c[u], c[v] = (hi if sign > 0 else lo)[ax], (lo, hi)[a][u], (lo, hi)[b][v]
        q.append(c)
    return q


def seen(n, faces):
    """Does the reader see this side: a side of the cube, or a shadow face that is out?"""
    return sum(n) > 0 or any(HIDDEN[f] == tuple(n) for f in faces)


def outline(d, q, s, fill):
    for w, ink in ((0.12, INK), (0.08, fill)):
        d.line(q + q[:2], fill=ink, width=round(w * s), joint="curve")


def draw(d, state, colour, move, part, pink, cyan, ox, oy, s, faces=(), far=0.0):
    """colour, pink: blocks (pink: or single tiles); cyan: tiles, wherever they are, whose places get a cyan outline (not in a turn)."""
    going = bool(move) and part > 0
    ax, angle, turning_side = turn_of(move) if going else (0, 0, None)
    angle *= part
    slabs = [([-1, 0, 1], going)] if turning_side is None else sorted([([turning_side], True), ([c for c in (-1, 0, 1) if c != turning_side], False)])
    cut = ax or 0                          # the layers lie along this axis

    def slab(cs, turning, put, shown):
        """put(points, side): on the screen. shown(side): is it drawn in this round?"""
        a = angle if turning else 0
        lo, hi = [-1.5] * 3, [1.5] * 3
        lo[cut], hi[cut] = min(cs) - 0.5, max(cs) + 0.5
        for k in range(3):
            for sign in (-1, 1):
                n = [sign if i == k else 0 for i in range(3)]
                q = side(k, sign, lo, hi)
                if shown(spin(n, ax, a), abs(q[0][k]) == 1.5):
                    d.polygon(put(q, n, a), fill=BODY)
        late = []
        for t in state:
            if t[2][0][cut] in cs and shown(spin(t[1], ax, a), True):
                d.polygon(put(shape(t, 0.05), t[1], a), fill=HEX[t[0]] if t[3] in colour else GREY)
                if t[3] in pink or t in pink:
                    late.append(t)
        for t in late:                     # over all tiles, or the next one would cover it
            outline(d, put(shape(t, 0.07), t[1], a), s, PINK)

    def floating(q, n, a):
        m = spin(n, ax, a)
        g = float_out(m, faces, far)
        return [on_screen([x + g * k for x, k in zip(spin(c, ax, a), m)], ox, oy, s) for c in q]
    if faces and far > 0:                  # the shadow faces, behind the cube
        for cs, turning in sorted(slabs, key=lambda x: x[1]):
            slab(cs, turning, floating, lambda m, outside: outside and float_out(m, faces, far) > 0)
    for cs, turning in slabs:              # far to near
        slab(cs, turning, lambda q, n, a: [on_screen(spin(c, ax, a), ox, oy, s) for c in q], lambda m, outside: sum(m) > 1e-6)
    if not going:
        cyan_outlines(d, cyan, faces, far, ox, oy, s)


def cyan_outlines(d, cyan, faces, far, ox, oy, s):
    for t in cyan:
        if seen(t[1], faces):
            g = float_out(t[1], faces, far)
            outline(d, [on_screen([x + g * k for x, k in zip(c, t[1])], ox, oy, s) for c in shape(t, 0.19)], s, CYAN)      # inside a pink one


def spot(tiles, faces, far, ox, oy, s):
    """The middle of the best tile to point at, chosen as the guide does: a long one, rather on the cube than on a shadow face. None: nobody sees them."""
    order = [*(HIDDEN[f] for f in faces), *G.VIEW]
    there = [t for t in tiles if tuple(t[1]) in order]
    if not there:
        return None
    _, n, ps, _ = max(there, key=lambda t: (len(t[2]), order.index(tuple(t[1]))))
    g = float_out(n, faces, far)
    return on_screen([sum(p[k] for p in ps) / len(ps) + (0.5 + g) * n[k] for k in range(3)], ox, oy, s)


def way(b, before, after, faces, far=FAR, ox=0, oy=0, s=1):
    """Where the arrow of this block begins and ends. It stops if the reader can't see the block, or its new place: a shadow face is missing."""
    ends = []
    for where, st in (("is", before), ("goes", after)):
        ts = [t for t in st if t[3] == b]
        ends.append(spot(ts, faces, far, ox, oy, s))
        if not ends[-1]:
            sys.exit(f"nobody sees where {name(b)} {where}: shadows " + " or ".join(sorted({f for t in ts for f, n in HIDDEN.items() if n == tuple(t[1])})))
    return ends


def arrows(d, ways, s):
    """The guide's arrows: purple with a white edge, a little bent; of three or more, each bends away from the middle of them all."""
    mid = [sum(c) / len(ways) for c in zip(*(a for a, _ in ways))] if len(ways) > 2 else None
    for (x0, y0), (x1, y1) in ways:
        dist = math.hypot(x1 - x0, y1 - y0)
        if dist < 0.3 * s:
            continue
        bow = 0.22
        if mid and ((x0 + x1) / 2 - mid[0]) * (y1 - y0) - ((y0 + y1) / 2 - mid[1]) * (x1 - x0) < 0:
            bow = -bow
        qx, qy = (x0 + x1) / 2 + (y1 - y0) * bow, (y0 + y1) / 2 - (x1 - x0) * bow
        pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * qx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * qy + t * t * y1) for t in (k / 24 for k in range(25))]
        w = 0.17 * s
        t, head = math.atan2(y1 - pts[-4][1], x1 - pts[-4][0]), 2.8 * w
        stay = [p for p in pts if math.dist(p, pts[-1]) > 0.75 * head]
        for grow, fill in ((0.3 * w, "#ffffff"), (0, PURPLE)):
            d.line(stay, fill=fill, width=round(w + 2 * grow), joint="curve")
            r = w / 2 + grow
            d.ellipse((x0 - r, y0 - r, x0 + r, y0 + r), fill=fill)
            tip, h = (x1 + 2 * grow * math.cos(t), y1 + 2 * grow * math.sin(t)), head + 3.6 * grow
            d.polygon([tip] + [(tip[0] + h * math.cos(t + e), tip[1] + h * math.sin(t + e)) for e in (2.6, -2.6)], fill=fill)
