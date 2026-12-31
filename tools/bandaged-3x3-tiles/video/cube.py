"""The bandaged 3x3 with 2x1 tiles, as the videos need it: its tiles, the allowed turns, the names of its blocks, and its flat drawing.

The only file here that knows the puzzle. UNTIL THE GUIDE'S MODEL IS APPROVED (G1a, #241) it takes the tiles from the QA's
../scramble.py, so that make.py can be tried. Then: START and run() from guides/bandaged-3x3-tiles/model.py, the names from
words.json, HEX from look.json (G1b, #242), and STEPS from the guide's steps. Nothing else here should change; check.py says so.

A state is a tuple of tiles, always in the same order; a tile is (colour, the side it looks to, its one or two places, its block).
x: right, y: up, z: to the reader; places from -1 to 1. The hold never changes: white up, blue in front, red left.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, ".."))
import explore as E  # noqa: E402
import scramble as S  # noqa: E402

BODY, INK, GREY, PINK, CYAN, PURPLE = "#26262a", "#1f1f1c", "#a9a7a0", "#ff1f9c", "#00b8e6", "#a22be0"
HEX = {"white": "#f0f2f1", "yellow": "#efe545", "blue": "#3f6fc4", "green": "#4fb94f", "orange": "#ff8440", "red": "#d54145"}      # by eye
NAMES = dict(U="white", D="yellow", F="blue", B="green", R="orange", L="red")
FACES = {f: (ax, side - 1) for f, (ax, side) in E.FACES.items()}
C30 = math.cos(math.radians(30))
HIDDEN = {"left": (-1, 0, 0), "back": (0, 0, -1), "bottom": (0, -1, 0)}
FAR = 3.25                                 # how far out a shadow face floats, as in the 3x3 guide
STEPS = {}                                 # step -> the names of the blocks in colour; from the guide, when it is there (G3)

_block = {p: i for i, b in enumerate(E.BL) for p in b}
START = tuple((NAMES[f], n, tuple(tuple(c - 1 for c in p) for p in ps), _block[ps[0]]) for f, n, ps in S.tiles_solved())
BLOCKS = frozenset(t[3] for t in START)


def _name(b):
    """A block by its colours: a centre's (red yellow, blue ...), or those of its corner (yellow green red)."""
    corner = [p for p in E.BL[b] if E.KIND[p] == "corner"]
    if corner:
        at = tuple(c - 1 for c in corner[0])
        return frozenset(c for c, _, ps, _ in START if at in ps)
    centres = [p for p in E.BL[b] if E.KIND[p] == "centre"]
    return frozenset(E.name(p) for p in centres)


NAME = {b: _name(b) for b in BLOCKS}


def block(words):
    """The block with these colours, in any order; it stops if there is none."""
    for b, name in NAME.items():
        if name == frozenset(words.split()):
            return b
    sys.exit(f"no block {words!r}; there are: " + ", ".join(sorted(" ".join(sorted(n)) for n in NAME.values())))


def blocks(words):
    """all, none, a step of the guide, or blocks by their colours with commas between them."""
    if words in ("all", "none"):
        return BLOCKS if words == "all" else frozenset()
    return frozenset(block(w) for w in (STEPS[words] if words in STEPS else words.split(",")))


def turn_of(move):
    """(axis, the side that turns, quarter turns; plus = against the clock seen from the axis' end)."""
    if move[:1] not in FACES or move[1:] not in ("", "2", "'"):
        sys.exit(f"no move {move!r}: the cube is never turned as a whole, and has only U D F B R L")
    ax, side = FACES[move[0]]
    return ax, side, -side * {"": 1, "2": 2, "'": -1}[move[1:]]


def in_the_way(state, face):
    """The tiles that lie half in this layer: with one of them it can't turn."""
    ax, side = FACES[face]
    return [t for t in state if len({p[ax] == side for p in t[2]}) == 2]


class Blocked(Exception):
    pass


def run(moves, state=START):
    """The cube after these moves; Blocked if a tile is in the way."""
    for move in moves.split():
        ax, side, quarters = turn_of(move)
        stop = in_the_way(state, move[0])
        if stop:
            raise Blocked(f"{move}: a tile is in the way: " + ", ".join(sorted({f"the {t[0]} one of {' '.join(sorted(NAME[t[3]]))}" for t in stop})))
        go = lambda v: tuple(round(c) for c in spin(v, ax, quarters * math.pi / 2))  # noqa: E731
        state = tuple((c, go(n), tuple(go(p) for p in ps), b) if ps[0][ax] == side else (c, n, ps, b) for c, n, ps, b in state)
    return state


def spin(v, ax, a):
    i, j = [(1, 2), (2, 0), (0, 1)][ax]
    v = list(v)
    v[i], v[j] = v[i] * math.cos(a) - v[j] * math.sin(a), v[i] * math.sin(a) + v[j] * math.cos(a)
    return v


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
    """colour, pink: blocks; cyan: tiles, wherever they are, whose places get a cyan outline (not in a turn)."""
    ax, turning_side, quarters = turn_of(move) if move and part > 0 else (0, None, 0)
    angle = quarters * math.pi / 2 * part
    slabs = [([-1, 0, 1], False)] if turning_side is None else sorted([([turning_side], True), ([c for c in (-1, 0, 1) if c != turning_side], False)])

    def slab(cs, turning, put, shown):
        """put(points, side): on the screen. shown(side): is it drawn in this round?"""
        a = angle if turning else 0
        lo, hi = [-1.5] * 3, [1.5] * 3
        lo[ax], hi[ax] = min(cs) - 0.5, max(cs) + 0.5
        for k in range(3):
            for sign in (-1, 1):
                n = [sign if i == k else 0 for i in range(3)]
                q = side(k, sign, lo, hi)
                if shown(spin(n, ax, a), abs(q[0][k]) == 1.5):
                    d.polygon(put(q, n, a), fill=BODY)
        late = []
        for t in state:
            if t[2][0][ax] in cs and shown(spin(t[1], ax, a), True):
                d.polygon(put(shape(t, 0.05), t[1], a), fill=HEX[t[0]] if t[3] in colour else GREY)
                if t[3] in pink:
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
    for t in cyan if turning_side is None else ():
        if seen(t[1], faces):
            g = float_out(t[1], faces, far)
            outline(d, [on_screen([x + g * k for x, k in zip(c, t[1])], ox, oy, s) for c in shape(t, 0.19)], s, CYAN)      # inside a pink one


def middle(tile, faces, far, ox, oy, s):
    g = float_out(tile[1], faces, far)
    return on_screen([sum(p[k] for p in tile[2]) / len(tile[2]) + (0.5 + g) * tile[1][k] for k in range(3)], ox, oy, s)


def way(b, before, after, faces):
    """Where the arrow of this block begins and ends: on one tile seen before and after the moves, or on two of its tiles.
    It stops if the reader can't see the block, or its new place: then a shadow face is missing."""
    old, new = ([t for t in st if t[3] == b] for st in (before, after))
    for x, y in zip(old, new):
        if seen(x[1], faces) and seen(y[1], faces):
            return x, y
    ends = []
    for where, ts in (("is", old), ("goes", new)):
        there = [t for t in ts if seen(t[1], faces)]
        if not there:
            need = sorted({f for t in ts for f, n in HIDDEN.items() if n == tuple(t[1])})
            sys.exit(f"nobody sees where {' '.join(sorted(NAME[b]))} {where}: shadows {' or '.join(need)}")
        ends.append(there[0])
    return tuple(ends)


def arrow(d, a, b, s):
    """A thick purple arrow with a white edge, as in the guides."""
    far = math.hypot(b[0] - a[0], b[1] - a[1])
    if far < 0.3 * s:                      # it only turns on its place
        return
    ux, uy = (b[0] - a[0]) / far, (b[1] - a[1]) / far
    for grow, fill in ((0.05 * s, "#ffffff"), (0, PURPLE)):
        w, h, long = 0.07 * s + grow, 0.22 * s + grow, 0.42 * s
        tx, ty = b[0] - ux * long, b[1] - uy * long
        d.line((a[0], a[1], tx, ty), fill=fill, width=round(2 * w))
        d.ellipse((a[0] - w, a[1] - w, a[0] + w, a[1] + w), fill=fill)
        bx, by = b[0] + ux * grow * 1.6, b[1] + uy * grow * 1.6
        tx, ty = tx - ux * grow, ty - uy * grow
        d.polygon([(bx, by), (tx - uy * h, ty + ux * h), (tx + uy * h, ty - ux * h)], fill=fill)
