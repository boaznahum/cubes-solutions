"""Draw the pictures for the 3x3 beginner guide into img/*.svg, from model.py states.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
Cube views are from the front, right and above (U, F and R). Pieces that moved
get a thick outline; the piece the reader tracks gets an orange one. Grey
pieces don't matter for that step. Arrows on a cube are purple with a white
edge, as in the apps (Boaz, 2026-12-28); the one between two cubes stays blue.
"""
import json
import math
import os
import random

import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#26262a}
.hot{stroke:#1f1f1c;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
.mv{stroke:#1f1f1c;fill:none}.mvh{fill:#1f1f1c}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0d0d0f}.hot{stroke:#ecebe6}
.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
HEX = {"yellow": "#f2d21b", "white": "#f4f4f0", "blue": "#2f7fd0", "green": "#2fa35f",
       "red": "#d8312c", "orange": "#f08236", "grey": "#c9c7c0"}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
C30, S30 = math.cos(math.radians(30)), 0.5


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle", mono=False):
        b = ' font-weight="600"' if bold else ""
        m = ' font-family="ui-monospace,SFMono-Regular,Menlo,monospace"' if mono else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b}{m} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def arrow(self, x0, y, x1):
        self.p.append(f'<path d="M{x0},{y} L{x1-12},{y}" class="arrow" stroke-width="5"/>'
                      f'<path d="M{x1},{y} L{x1-16},{y-10} L{x1-16},{y+10} Z" class="head"/>')

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                    f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/" + name)


def proj(v, ox, oy, s):
    x, y, z = v
    return ox + (x - z) * C30 * s, oy + ((x + z) * S30 - y) * s


def pts(vs, ox, oy, s):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (proj(v, ox, oy, s) for v in vs))


def quad(c, u, v, d):
    return [tuple(c[i] + a * u[i] * d + b * v[i] * d for i in range(3)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def axes(n):
    return [tuple(1 if k == j else 0 for k in range(3)) for j in range(3) if n[j] == 0]


LOOK = json.load(open(os.path.join(HERE, "look.json")))


def tile(p, n, up=0.0, inset=0.05):
    """The outline of piece p on face n, as on the real cube, a little inside its edge; up: how far above the face."""
    h, (u, v) = 0.5 - inset, axes(n)
    kind = M.kind(p)
    arc = lambda x, y, r, a, b: [(x + r * math.cos(a + (b - a) * k / 12), y + r * math.sin(a + (b - a) * k / 12)) for k in range(13)]
    if kind == "corner":
        ring = [(-h, -h), (h, -h), (h, h), (-h, h)]
    elif kind == "centre":
        r = LOOK["centre"]["circle"] - inset
        a = math.acos(h / r)
        ring = [q for k in range(4) for q in arc(0, 0, r, k * math.pi / 2 + a, (k + 1) * math.pi / 2 - a)]
    else:                                                   # v goes out to the edge of the cube, the round end is towards the centre
        if sum(p[i] * v[i] for i in range(3)) == 0:
            u, v = v, u
        v = tuple(p[i] * v[i] * v[i] for i in range(3))
        bow, end = LOOK["edge_piece"]["bow"], LOOK["edge_piece"]["round"]
        x, y = 0.5 - end, bow - 0.5
        a = math.asin(x / (bow - end))
        low = y - (bow - end) * math.cos(a)
        ring = ([(h, h), (-h, h)] + arc(-x, low, end - inset, math.pi, 1.5 * math.pi - a)
                + arc(0, y, bow - inset, 1.5 * math.pi - a, 1.5 * math.pi + a) + arc(x, low, end - inset, 1.5 * math.pi + a, 2 * math.pi))
    c = [p[i] + (0.5 + up) * n[i] for i in range(3)]
    return [tuple(c[i] + a * u[i] + b * v[i] for i in range(3)) for a, b in ring]


def sticker_colour(st, p, n, show):
    """show may also give the name of a colour: then every side of the piece has it."""
    c, v = M.col(st, p, n), show is None or show(st, p)
    return HEX[v if isinstance(v, str) else c if v else "grey"]


HIDDEN = {"left": (-1, 0, 0), "back": (0, 0, -1), "bottom": (0, -1, 0)}
SHADOW_D = 3.25         # how far out a shadow face floats: just clear of the cube (half its width is 1.5)
# Shadow faces: a hidden face floats beside the cube, seen through it, as in the bandaged 5x5 guide. picture -> (faces before, faces after).
SHADOWS = {"cross-side-2.svg": (("left",), ()), "cross-front-2.svg": (("left",), ()), "cross-top-1.svg": (("back",), ()),
           "cross-back-1.svg": (("back",), ()), "cross-back-2.svg": (("back",), ()),
           "cross-bottom-1.svg": (("bottom",), ()), "cross-bottom-2.svg": (("bottom",), ()),
           "corners-other-1.svg": (("bottom",), ()), "corners-other-2.svg": ((), ("left", "bottom"))}
# A new picture gets one wherever a hidden face matters for its moves (HOW-TO-MAKE-A-GUIDE.md); middle-2 stays without (Boaz, 2026-12-26).


def reach(shadows, s):
    """How far a cube with these shadow faces goes from its middle: left, right, up, down."""
    w, h, d = 3 * C30 * s, 3 * s, SHADOW_D
    return ((1.5 + d + 1.5) * C30 * s if "left" in shadows else w,
            (1.5 + d + 1.5) * C30 * s if "back" in shadows else w,
            ((1.5 + d) / 2 + 2.25) * s if {"left", "back"} & set(shadows) else h,
            (1.5 + d + 1.5) * s if "bottom" in shadows else h)


NAME_AT = {"left": (0.75, 1.9), "back": (-0.75, 1.9), "bottom": (-1.75, 1.35)}        # the name of a shadow face, from its middle


def cube(f, st, ox, oy, s=30, hot=(), track=(), show=None, shadows=(), names=(NAME_AT, 13)):
    """show(st, p) -> True if the piece at p is drawn in colour (else grey). shadows: names of HIDDEN; names: where they are written, how big."""
    for name in shadows:
        n = HIDDEN[name]
        ax, (u, v) = [i for i in range(3) if n[i]][0], axes(n)
        at = lambda c: tuple(c[i] + SHADOW_D * n[i] for i in range(3))
        f.p.append(f'<polygon points="{pts(quad(at(tuple(1.5*k for k in n)), u, v, 1.5), ox, oy, s)}" class="body"/>')
        for p in M.PIECES:
            if p[ax] == n[ax]:
                q = pts(quad(at(tuple(p[i] + 0.5 * n[i] for i in range(3))), u, v, 0.43), ox, oy, s)
                f.p.append(f'<polygon points="{q}" fill="{sticker_colour(st, p, n, show)}" class="ln" stroke-width="1"/>')
        x, y = proj(at(tuple(1.5 * k for k in n)), ox, oy, s)
        dx, dy = names[0][name]
        f.text(x + dx * s, y + dy * s, name, names[1], cls="muted")
    for n in VIEW:
        u, v = axes(n)
        f.p.append(f'<polygon points="{pts(quad(tuple(1.5*k for k in n), u, v, 1.5), ox, oy, s)}" class="body"/>')
        ax = [i for i in range(3) if n[i]][0]
        for p in M.PIECES:
            if p[ax] != n[ax]:
                continue
            c = tuple(p[i] + 0.5 * n[i] for i in range(3))
            f.p.append(f'<polygon points="{pts(quad(c, u, v, 0.43), ox, oy, s)}" '
                       f'fill="{sticker_colour(st, p, n, show)}" class="ln" stroke-width="1"/>')
    for p, cls, w in [(p, "hot", 4) for p in hot] + [(p, "ln", 8) for p in track] + [(p, "track", 4) for p in track]:
        for n in VIEW:
            ax = [i for i in range(3) if n[i]][0]
            if p[ax] != n[ax]:
                continue
            f.p.append(f'<polygon points="{pts(tile(p, n), ox, oy, s)}" class="{cls}" fill="none" '
                       f'stroke-width="{w}" stroke-linejoin="round"/>')
        for n in [HIDDEN[name] for name in shadows if cls != "hot"]:
            ax = [i for i in range(3) if n[i]][0]
            if p[ax] == n[ax]:
                f.p.append(f'<polygon points="{pts(tile(p, n, SHADOW_D), ox, oy, s)}" class="{cls}" fill="none" '
                           f'stroke-width="{w}" stroke-linejoin="round"/>')


def top(f, st, x, y, c=30, hot=(), track=(), show=None, yellow_only=False, centres=False):
    """Top layer from above: U face with the top row of each side as a strip. Back at the top."""
    g = 0.32 * c          # strip depth
    for p in M.layer(1):
        if M.kind(p) == "centre" and p != (0, 1, 0):
            continue
    cell = {}
    for p in M.layer(1):
        if M.kind(p) == "centre":
            continue
        cell[p] = (x + (p[0] + 1) * c, y + (p[2] + 1) * c)
    cell[(0, 1, 0)] = (x + c, y + c)
    for p, (cx, cy) in cell.items():
        fill = sticker_colour(st, p, (0, 1, 0), show)
        if yellow_only and M.col(st, p, (0, 1, 0)) != "yellow":
            fill = HEX["grey"]
        f.p.append(f'<rect x="{cx+1.5:.1f}" y="{cy+1.5:.1f}" width="{c-3:.1f}" height="{c-3:.1f}" rx="4" '
                   f'fill="{fill}" class="ln" stroke-width="1.2"/>')
        for n in M.normals(p):
            if n[1]:
                continue
            if n == (0, 0, 1):
                r = (cx + 1.5, y + 3 * c + 3, c - 3, g)
            elif n == (0, 0, -1):
                r = (cx + 1.5, y - g - 3, c - 3, g)
            elif n == (1, 0, 0):
                r = (x + 3 * c + 3, cy + 1.5, g, c - 3)
            else:
                r = (x - g - 3, cy + 1.5, g, c - 3)
            fs = HEX["grey"] if yellow_only and M.col(st, p, n) != "yellow" else sticker_colour(st, p, n, show)
            f.p.append(f'<rect x="{r[0]:.1f}" y="{r[1]:.1f}" width="{r[2]:.1f}" height="{r[3]:.1f}" rx="2" '
                       f'fill="{fs}" class="ln" stroke-width="1"/>')
    for p, cls, w in [(p, "hot", 3.5) for p in hot] + [(p, "ln", 7) for p in track] + [(p, "track", 3.5) for p in track]:
        cx, cy = cell[p]
        f.p.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{c:.1f}" height="{c:.1f}" rx="5" class="{cls}" '
                   f'fill="none" stroke-width="{w}"/>')
    if centres:
        # each side's centre colour, just outside that side's edge strip: what the edge must match
        k = 0.55 * c
        for n, (cx, cy) in {(0, 0, 1): (x + 1.5 * c, y + 3 * c + g + 8 + k / 2),
                            (0, 0, -1): (x + 1.5 * c, y - g - 8 - k / 2),
                            (1, 0, 0): (x + 3 * c + g + 8 + k / 2, y + 1.5 * c),
                            (-1, 0, 0): (x - g - 8 - k / 2, y + 1.5 * c)}.items():
            f.p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{k/2:.1f}" fill="{HEX[M.centre(st, n)]}" '
                       f'class="ln" stroke-width="1.2"/>')
        f.text(x + 1.5 * c, y + 3 * c + g + k + 26, "front", 11, cls="muted")
    else:
        f.text(x + 1.5 * c, y + 3 * c + g + 20, "front", 11, cls="muted")


PURPLE, EDGE = "#8f35e6", "#ffffff"      # the arrows on a cube, as in the apps; orange is only for outlines


def purple_arrow(f, a, b, w, bow=0.0, both=False):
    """An arrow on the paper from a to b, w thick; bow: how far its middle is pulled to the left of a -> b. both: a head at each end."""
    (x0, y0), (x1, y1) = a, b
    d = math.hypot(x1 - x0, y1 - y0)
    qx, qy = (x0 + x1) / 2 + (y1 - y0) / d * bow, (y0 + y1) / 2 - (x1 - x0) / d * bow
    hl, heads, ends = 2.7 * w, [], [a, b]
    for i in (0, 1) if both else (1,):
        x, y = ends[i]
        t = math.atan2(y - qy, x - qx)
        heads.append("M" + " L".join(f"{x + k * math.cos(t + e):.1f},{y + k * math.sin(t + e):.1f}" for k, e in ((0, 0), (hl, 2.6), (hl, -2.6))) + " Z")
        ends[i] = (x - .75 * hl * math.cos(t), y - .75 * hl * math.sin(t))
    line = f'<path d="M{ends[0][0]:.1f},{ends[0][1]:.1f} Q{qx:.1f},{qy:.1f} {ends[1][0]:.1f},{ends[1][1]:.1f}" fill="none" stroke-linecap="round" '
    e = max(3, .6 * w)                                  # the white edge, both sides together
    f.p.append(line + f'stroke="{EDGE}" stroke-width="{w + e:.1f}"/>'
               + "".join(f'<path d="{h}" fill="{EDGE}" stroke="{EDGE}" stroke-width="{e:.1f}" stroke-linejoin="round"/>' for h in heads)
               + line + f'stroke="{PURPLE}" stroke-width="{w:.1f}"/>' + "".join(f'<path d="{h}" fill="{PURPLE}"/>' for h in heads))


# How the arrow of a case goes: the face it starts on, the face it ends on, its bow in stickers (+ = to the left of its way).
TRAVEL = {"cross-side-1": ("F", "F", -.75), "cross-side-2": ("F", "F", .75), "cross-front-1": ("F", "F", -.75), "cross-front-2": ("F", "F", .75),
          "cross-back-1": ("R", "F", .9), "cross-back-2": ("R", "F", .9), "cross-bottom-1": ("F", "F", 1.0), "cross-bottom-2": ("F", "F", 1.0),
          "cross-top-1": ("U", "R", 1.0), "corners-1": ("F", "F", -1.0), "corners-2": ("R", "R", 1.0), "corners-other-2": ("F", "F", 1.0),
          "middle-1": ("F", "F", 1.0), "middle-2": ("F", "F", -1.0)}
STAYS = {"cross-top-2", "corners-other-1", "twist-1", "twist-2"}       # the piece only turns in its place: no arrow


def travel_arrow(f, name, a, b, ox, oy, s):
    """On the before picture: from where the followed piece is (a) to where the moves take it (b), both read from the model."""
    name = name.removeprefix("cheat-").removesuffix(".svg")
    assert (a == b) == (name in STAYS), (name, a, b)
    if a == b:
        return
    n, m, bow = TRAVEL[name]
    ends = []
    for p, face in ((a, M.NORMAL[n]), (b, M.NORMAL[m])):
        assert face in M.normals(p) and face in VIEW, (name, p, face)
        ends.append(proj([p[i] + .5 * face[i] for i in range(3)], ox, oy, s))
    purple_arrow(f, *ends, .19 * s, bow * s)


def swap_arrow(f, st0, st1, x, y, c):
    """On a top view: the two edges that swap, an arrow with two heads between them, round the centre."""
    a, b = (p for p in M.layer(1) if M.kind(p) == "edge" and st0[p][0] != st1[p][0])
    assert st0[a][0] == st1[b][0] and st0[b][0] == st1[a][0]
    pa, pb = ((x + (p[0] + 1.5) * c, y + (p[2] + 1.5) * c) for p in (a, b))
    out = (pb[1] - pa[1]) * (x + 1.5 * c - pa[0]) - (pb[0] - pa[0]) * (y + 1.5 * c - pa[1])      # > 0: the centre is on the left
    purple_arrow(f, pa, pb, .15 * c, math.copysign(.35 * c, -out), both=True)


PINK = "#ff2bd6"                          # the outline of every piece that the moves change, as in the apps


def moved_edges(st0, seq):
    """{from: to} for the top edges that seq moves, read from the model."""
    st1 = M.run(seq, st0)
    return {p: M.where(st1, M.colours(st0, p)) for p in M.layer(1) if M.kind(p) == "edge" and st0[p] != st1[p]}


def turn_sign(a, b, bow, r, colour="#6a14bd"):
    """The round sign of an edge that turns over, at the middle of the arrow a -> b: a round arrow in a white disc, as the app's turnsOver()."""
    d, end, q = math.hypot(b[0] - a[0], b[1] - a[1]), -.9, .52 * r
    x, y = (a[0] + b[0]) / 2 + (b[1] - a[1]) / d * bow / 2, (a[1] + b[1]) / 2 - (b[0] - a[0]) / d * bow / 2
    at = lambda t: f"{q * math.cos(t):.2f},{q * math.sin(t):.2f}"
    return (f'<g transform="translate({x:.1f},{y:.1f})"><circle r="{r:.1f}" fill="#fff" stroke="{colour}" stroke-width="{.13 * r:.2f}"/>'
            f'<path d="M{at(.2)} A{q:.2f},{q:.2f} 0 1 1 {at(end - .25)}" fill="none" stroke="{colour}" stroke-width="{.24 * r:.2f}"/>'
            f'<path transform="translate({at(end)}) rotate({math.degrees(end):.1f})" d="M{-.42 * r:.2f},{-.2 * r:.2f} L{.42 * r:.2f},{-.2 * r:.2f} L0,{.42 * r:.2f} Z" fill="{colour}"/></g>')


def yellow_ways(f, st0, seq, x, y, c):
    """On a top view: an arrow for each edge that seq moves, from where its yellow is to where its yellow ends, with a sign if the edge turns over (#277)."""
    st1, strip = M.run(seq, st0), 1.5 + .08 + .16           # the middle of a side's strip, in stickers from the centre
    signs = []
    for a, b in moved_edges(st0, seq).items():
        ends, up = [], []
        for st, p, other in ((st0, a, b), (st1, b, a)):
            n = next(n for n in M.normals(p) if M.col(st, p, n) == "yellow")
            up.append(n[1])
            at = [p[i] if n[1] else strip * n[i] for i in (0, 2)]
            if a[0] * b[0] + a[2] * b[2] == 0:             # neighbours: a little towards the other one, so that two arrows at one edge don't meet
                at = [at[k] + .24 * other[i] for k, i in enumerate((0, 2))]
            ends.append((x + (at[0] + 1.5) * c, y + (at[1] + 1.5) * c))
        (ax, ay), (bx, by) = ends
        out = (by - ay) * (x + 1.5 * c - ax) - (bx - ax) * (y + 1.5 * c - ay)     # > 0: the centre is on the left
        bow = math.copysign(.3 * c, -out) if abs(out) > 1 else .55 * c
        purple_arrow(f, *ends, .13 * c, bow)
        if up[0] != up[1]:
            signs.append(turn_sign(*ends, bow, .2 * c))
    assert len(signs) == 2
    f.p += signs                                            # over all the arrows


def pink_edges(f, places, x, y, c):
    """On a top view: pink round each of these edges, its top and its side together."""
    g = .32 * c + 3
    for p in places:
        x0, y0 = x + (p[0] + 1) * c - (g if p[0] < 0 else 0), y + (p[2] + 1) * c - (g if p[2] < 0 else 0)
        w, h = c + (g if p[0] else 0), c + (g if p[2] else 0)
        for colour, k in ((EDGE, 6), (PINK, 3.6)):
            f.p.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="none" stroke="{colour}" stroke-width="{k}"/>')


def yellow_pair(f, st0, seq, xs, y, c):
    """Step 4a: the top before (pink edges, arrows) and after seq (the same edges pink), each at its middle in xs."""
    ways = moved_edges(st0, seq)
    for st, places, x in ((st0, ways, xs[0]), (M.run(seq, st0), ways.values(), xs[1])):
        top(f, st, x - 1.5 * c, y, c, show=cross_only, yellow_only=True)
        pink_edges(f, places, x - 1.5 * c, y, c)
    yellow_ways(f, st0, seq, xs[0] - 1.5 * c, y, c)


def changed(a, b, ps=None):
    return {p for p in (ps or M.PIECES) if a[p] != b[p] and M.kind(p) != "centre"}


# ---- what is shown in colour, per step ----------------------------------------
def white_cross(st, p):
    return M.kind(p) == "centre" or "white" in M.colours(st, p) and M.kind(p) == "edge"


def white_layer(st, p):
    return M.kind(p) == "centre" or "white" in M.colours(st, p)


def two_layers(st, p):
    return "yellow" not in M.colours(st, p) or M.kind(p) == "centre"


def all_but_top_corners(st, p):
    return M.kind(p) != "corner" or "yellow" not in M.colours(st, p)


def yellow_only(st, p):
    """Last layer before the cross: only yellow stickers matter."""
    return True


def beside(f, x, y, label):
    """The moves above an arrow at (x, y), between the two cubes (Boaz, 2026-12-26): lines of three or four turns, as even as can be."""
    if "×" in label:                                    # "(R' D' R D) ×2, twice": the group in one line
        a, b = label.split(") ")
        lines, size = [a + ")", b], 17
    else:
        turns, size = label.split(" "), 19
        k = -(-len(turns) // 4) if len(turns) != 13 else 5      # the dot of step 4: two sequences of six with a U between
        if k == 5:
            sizes = [3, 3, 1, 3, 3]
        else:
            sizes = [len(turns) // k + (i < len(turns) % k) for i in range(k)]
        lines = [" ".join(turns[sum(sizes[:i]):sum(sizes[:i + 1])]) for i in range(k)]
        assert " ".join(lines) == label
    y += max(0, 11 * (len(lines) - 2))                  # many lines: the arrow a little lower, all of it in the middle
    for k, line in enumerate(lines):
        f.text(x, y - 18 - 23 * (len(lines) - 1 - k), line, size, True, mono=True)
    f.arrow(x - 26, y, x + 26)


def case_fig(name, label, cases, show, view="cube", w=560, h=285, s=28, track_fn=None, front=False, cheat=True):
    """cases: list of (title, sub, before_state, seq). Before -> seq -> after, side by side.
    front: write "front" under the front face of the first cube. cheat: also a copy for the sheet."""
    n = len(cases)
    if n > 1:                    # one picture per case, so they stack on a phone
        for i, case in enumerate(cases):
            big = 36 if view == "cube" else 38      # one case per picture: room for bigger cubes
            case_fig(name.replace(".svg", f"-{i+1}.svg"), f"{label} ({case[0]})", [case], show,
                     view=view, w=w, h=h, s=big, track_fn=track_fn, front=front, cheat=cheat)
        stale = os.path.join(OUT, name)
        if os.path.exists(stale):
            os.remove(stale)
        return
    if name in SHADOWS:
        shadow_fig(name, label, cases[0], show, s, track_fn)
        cheat_fig("cheat-" + name, label, cases[0], show, view, track_fn)
        return
    f = Fig(w, h, label)
    col = w / n
    for i, case in enumerate(cases):
        title, sub, st0, seq = case[:4]
        label = case[4] if len(case) > 4 and case[4] and "×" in case[4] else seq       # the turns, always written out
        tfn = case[5] if len(case) > 5 else track_fn
        st1 = M.run(seq, st0)
        x = col * i + col / 2
        f.text(x, 30, title, 17, True)
        f.text(x, 50, sub, 13, cls="muted")
        tr0 = tfn(st0) if tfn else ()
        tr1 = tfn(st1) if tfn else ()
        hot = changed(st0, st1) - set(tr1)
        if view == "cube":
            cube(f, st0, x - col * 0.25, 170, s, track=tr0, show=show)
            travel_arrow(f, name, tr0[0], tr1[0], x - col * 0.25, 170, s)
            cube(f, st1, x + col * 0.25, 170, s, hot={p for p in hot if show(st1, p)}, track=tr1, show=show)
            beside(f, x, 178, label)
            if front:
                f.text(x - col * 0.25 - 1.5 * s * C30 - 27, 170 + 1.5 * s * 1.75, "front", 13, cls="muted")
        else:
            yo = view == "top-yellow"
            ce = view == "top-cross"
            top(f, st0, x - col * 0.25 - 1.5 * s, 110, s, track=tr0, show=show, yellow_only=yo, centres=ce)
            top(f, st1, x + col * 0.25 - 1.5 * s, 110, s,
                hot=() if yo else {p for p in hot if p[1] == 1 and show(st1, p)},
                track=tr1, show=show, yellow_only=yo, centres=ce)
            if ce:
                swap_arrow(f, st0, st1, x - col * 0.25 - 1.5 * s, 110, s)
            beside(f, x, 118 + 1.5 * s, label)
    f.save(name)
    if n == 1 and cheat:
        cheat_fig("cheat-" + name, f.label, cases[0], show, view, track_fn)


def shadow_fig(name, label, case, show, s, track_fn):
    """A one-case picture with shadow faces: as case_fig, with the room that the faces need."""
    title, sub, st0, seq = case[:4]
    tfn = case[5] if len(case) > 5 else track_fn
    st1 = M.run(seq, st0)
    sh0, sh1 = SHADOWS[name]
    a, b = reach(sh0, s), reach(sh1, s)
    x0 = 46.5 + a[0]
    mid = x0 + a[1] + 46.5
    x1 = mid + 46.5 + b[0]
    w, y = x1 + b[1] + 46.5, 62 + max(a[2], b[2])
    f = Fig(round(w), round(y + max(a[3], b[3]) + 7), label)
    f.text(w / 2, 30, title, 17, True)
    f.text(w / 2, 50, sub, 13, cls="muted")
    tr1 = tfn(st1)
    cube(f, st0, x0, y, s, track=tfn(st0), show=show, shadows=sh0)
    travel_arrow(f, name, tfn(st0)[0], tr1[0], x0, y, s)
    cube(f, st1, x1, y, s, hot={p for p in changed(st0, st1) - set(tr1) if show(st1, p)}, track=tr1, show=show, shadows=sh1)
    beside(f, mid, y + 8, seq)
    f.text(x0 - 1.5 * s * C30 - 27, y + 1.5 * s * 1.75, "front", 13, cls="muted")
    f.save(name)


def cheat_fig(name, label, case, show, view, track_fn):
    """The cheat sheet's copy of a one-case picture: tighter, with bigger title and moves,
    so it can be printed small and still be read."""
    title, sub, st0, seq = case[:4]
    moves = case[4] if len(case) > 4 and case[4] else seq
    tfn = case[5] if len(case) > 5 else track_fn
    st1 = M.run(seq, st0)
    tr0 = tfn(st0) if tfn else ()
    tr1 = tfn(st1) if tfn else ()
    hot = changed(st0, st1) - set(tr1)
    w = 360
    if view == "cube":
        return cheat_cubes(name, label, (title, moves), (st0, tr0, ()), (st1, tr1, {p for p in hot if show(st1, p)}), show)
    else:
        yo, ce = view == "top-yellow", view == "top-cross"
        c = 27 if ce else 34
        h = 262 if ce else 236
        y0 = 72 if ce else 46
        f = Fig(w, h, label)
        top(f, st0, 90 - 1.5 * c, y0, c, track=tr0, show=show, yellow_only=yo, centres=ce)
        top(f, st1, 270 - 1.5 * c, y0, c, hot=() if yo else {p for p in hot if p[1] == 1 and show(st1, p)},
            track=tr1, show=show, yellow_only=yo, centres=ce)
        if ce:
            swap_arrow(f, st0, st1, 90 - 1.5 * c, y0, c)
        f.arrow(166, y0 + 1.5 * c, 194)
    f.text(w / 2, 24, title, 22, True)
    f.text(w / 2, h - 8, moves, 23 if len(moves) < 24 else 19, True, mono=True)
    f.save(name)


# next to a face that floats above the cube there is room for a title of two short lines
SHEET_TITLES = {"cross-back-1.svg": ("back right,", "white at back"), "cross-back-2.svg": ("back right,", "white on side"),
                "cross-top-1.svg": ("on top,", "wrong place"), "corners-other-2.svg": ("stuck in", "the top")}


def cheat_cubes(name, label, words, before, after, show):
    """Two cubes for the cheat sheet, with their shadow faces. All have the same scale, so a picture with a shadow face is wider;
    the page gives each one its width (--w there: the width / 30)."""
    s, edge, half = 30, 3, 3 * C30 * 30
    pic = name.removeprefix("cheat-")
    sh0, sh1 = SHADOWS.get(pic, ((), ()))
    up = 17 if pic.startswith(("cross", "corners-other")) else 0    # these stand in a row with one that has a face above the cube
    mid = 126 + up
    x0 = edge + half
    if sh0 or sh1:
        x1 = x0 + 14 + max(reach(sh0, s)[1] + half, half + reach(sh1, s)[0])
    if not (sh0 or sh1) or x1 < x0 + 180:
        x1 = x0 + 180
    f = Fig(round(x1 + half + edge), mid + (195 if "bottom" in sh0 + sh1 else 136), label)
    under = -1 if "bottom" in sh1 else 1
    names = {"left": (0.6, 2.25), "back": (-0.45, 2.45), "bottom": (1.95 * under, 1.5)}, 20
    cube(f, before[0], x0, mid, s, track=before[1], show=show, shadows=sh0, names=names)
    travel_arrow(f, name, before[1][0], after[1][0], x0, mid, s)
    cube(f, after[0], x1, mid, s, hot=after[2], track=after[1], show=show, shadows=sh1, names=names)
    x, y = (x0 + x1) / 2, mid + (16 if {"left", "back"} & {*sh0, *sh1} else 0)
    f.arrow(round(x - 14), y, round(x + 14))
    if pic in SHEET_TITLES:
        for line, up in zip(SHEET_TITLES[pic], (123, 99)):
            f.text(x0, mid - up, line, 22, True)
    else:
        f.text(f.w / 2, mid - 102, words[0], 22, True)
    f.text({(True, 1): x1, (True, -1): x0}.get(("bottom" in sh0 + sh1, under), f.w / 2), mid + 128, words[1], 23 if len(words[1]) < 24 else 19, True, mono=True)
    f.save(name)


Z2 = "z2"


def tracker(cols):
    return lambda st: (M.where(st, cols),)


# ---- multi-picture layout -----------------------------------------------------
def cell(i, n, cols, w, h):
    """Centre x and top y of picture i of n, laid out cols to a row in cells w wide and h high.
    A short last row is centred."""
    row = i // cols
    in_row = min(cols, n - row * cols)
    return w // 2 + w * (i % cols) + w * (cols - in_row) / 2, h * row


def rows(n, cols):
    return -(-n // cols)


# ---- notation ----------------------------------------------------------------
def fig_notation(cols, name):
    """cols = cubes per row (2 for phones, 4 for wide screens)."""
    f = Fig(225 * cols, 230 * rows(7, cols) + 10, "The moves. Each small cube shows the layer that turns in colour and arrows for where "
                      "its stickers go: U, D, R, L, F, B, then y (whole cube, like U)")
    items = [("U", "top"), ("D", "bottom"), ("R", "right"), ("L", "left"),
             ("F", "front"), ("B", "back"), ("y", "whole cube, like U")]
    s = 26
    for i, (mv, sub) in enumerate(items):
        x, y = cell(i, 7, cols, 225, 230)
        y += 150
        f.text(x, y - 108, mv, 24, True)
        f.text(x, y - 86, sub, 13, cls="muted")
        if mv in M.WHOLE:
            ax, sg = M.WHOLE[mv]
            layers = (-1, 0, 1)
        else:
            ax, sg = M.FACES[mv]
            layers = (sg,)
        cube(f, M.SOLVED, x, y, s, show=lambda st, p: p[ax] in layers)
        # arrows: motion of sticker centres under a small clockwise-from-outside turn
        w = [0, 0, 0]
        w[ax] = -sg          # clockwise seen from outside the face = negative rotation about its normal
        for n in VIEW:
            nax = [i for i in range(3) if n[i]][0]
            for p in M.PIECES:
                if p[nax] != n[nax] or p[ax] not in layers or M.kind(p) == "centre" and n[ax] == 0 and False:
                    continue
                c = tuple(p[i] + 0.5 * n[i] for i in range(3))
                v = (w[1] * c[2] - w[2] * c[1], w[2] * c[0] - w[0] * c[2], w[0] * c[1] - w[1] * c[0])
                if sum(abs(a) for a in v) < 1e-9:
                    continue
                # only draw on the middle sticker of each visible strip to keep it clean
                if sum(1 for k in range(3) if k != nax and p[k] != 0) > (0 if n[ax] else 1):
                    continue
                if len(layers) == 3 and M.kind(p) != "centre" or len(layers) == 3 and n[ax]:      # y: one arrow on each side
                    continue
                L = math.sqrt(sum(a * a for a in v))
                v = tuple(a / L * 0.55 for a in v)
                a0 = tuple(c[i] - v[i] for i in range(3))
                a1 = tuple(c[i] + v[i] for i in range(3))
                (x0, y0), (x1, y1) = proj(a0, x, y, s), proj(a1, x, y, s)
                purple_arrow(f, (x0, y0), (x1, y1), 3.6)
    f.save(name)


# ---- step 1: white cross (white up) ------------------------------------------
def turn_arrows(f, mv, x, y, s):
    """Two arrows on the layer that a face turn moves, for a cube at x, y of size s."""
    ax, sg = M.FACES[mv[0]]
    w = [0, 0, 0]
    w[ax] = sg if mv.endswith("'") else -sg
    for n in VIEW:
        if n[ax]:
            continue
        p = [sg if k == ax else n[k] for k in range(3)]             # the middle sticker of the strip
        c = [p[k] + 0.5 * n[k] for k in range(3)]
        v = (w[1] * c[2] - w[2] * c[1], w[2] * c[0] - w[0] * c[2], w[0] * c[1] - w[1] * c[0])
        k = next(i for i in range(3) if i != ax and not n[i])
        v = [math.copysign(1.05, v[i]) if i == k else 0 for i in range(3)]
        a, b = (proj([c[i] + q * v[i] for i in range(3)], x, y, s) for q in (-1, 1))
        purple_arrow(f, a, b, .17 * s)


WB = frozenset({"white", "blue"})


def cross_before(seq):
    """The state from which seq brings the white-blue edge home, with the other three done."""
    st = M.run(Z2 + " " + M.inverse(seq))
    assert all(M.fits(st, M.pos(k)) for k in ("UR", "UB", "UL"))
    return st


def fig_cross_goal():
    f = Fig(300, 262, "The goal of step 1: a white cross on top; blue and red above their centres. The corners are grey")
    st = M.run(Z2)
    cube(f, st, 150, 126, 38, show=lambda st, p: white_cross(st, p))
    f.text(150 - 1.5 * 38 * C30 - 16, 126 + 1.5 * 38 * 1.75, "front", 13, cls="muted")
    f.save("cross-goal.svg")


def fig_goals():
    """The goals of the steps after the first: what matters in colour. Step 4's two halves are seen from above, as their cases are."""
    def goal(name, label, st, show):
        f = Fig(300, 262, label)
        cube(f, st, 150, 126, 38, show=show)
        f.text(150 - 1.5 * 38 * C30 - 16, 126 + 1.5 * 38 * 1.75, "front", 13, cls="muted")
        f.save(name + "-goal.svg")

    def goal_top(name, label, st, **kw):
        c = 44
        h = 3 * c + (150 if kw.get("centres") else 90)
        f = Fig(300, h, label)
        top(f, st, 150 - 1.5 * c, 62 if kw.get("centres") else 32, c, show=cross_only, **kw)
        f.save(name + "-goal.svg")

    goal("corners", "The goal of step 2: the white layer done on top, each side's top row one colour. The rest is grey", M.run(Z2), white_layer)
    goal("middle", "The goal of step 3: yellow on top, the bottom two layers done. The top layer is grey", M.SOLVED, two_layers)
    goal("yellow-cross", "The goal of step 4: a yellow cross on top, each edge above the centre of its side colour. The top corners are grey",
         M.SOLVED, all_but_top_corners)
    mixed = M.run(M.SWAP + " U")                # yellow up, but no edge has to be above its own centre
    assert shape(mixed) == {"UF", "UR", "UB", "UL"} and not all(M.fits(mixed, M.pos(k)) for k in shape(mixed))
    goal_top("yellow-up", "The goal of step 4a, seen from above: yellow up on the four top edges. All else is grey", mixed, yellow_only=True)
    goal_top("sides", "The goal of step 4b, seen from above: yellow up on the four top edges, and each edge's side colour the same as the centre next to it", M.SOLVED, centres=True)
    turned = M.run(f"{M.TWIST} U' {M.TWIST} {M.TWIST} U")       # the two front corners turned in their places, all else done
    assert {p for p in M.PIECES if not M.fits(turned, p)} == {M.pos("UFR"), M.pos("UFL")} and all(turned[p][0] == p for p in M.PIECES)
    goal("places", "The goal of step 5: every top corner between the three centres of its colours. The two front ones are still turned the wrong way", turned, None)
    goal("twist", "The goal of step 6: the cube solved", M.SOLVED, None)


def fig_cross_idea(cols, name):
    """One case, turn by turn: the place comes to the edge, the edge goes in, the top goes back."""
    f = Fig(230 * cols, 300 * rows(4, cols), "The white-blue edge at the front right, white in front, turn by turn. U': its place moves "
            "to the right, over the edge. R: the edge goes up into it. U: the top goes back, and the cross is right")
    turns = M.CROSS_RIGHT_FRONT.split()
    st = cross_before(M.CROSS_RIGHT_FRONT)
    words = ["its place comes to the edge", "the edge goes in", "the top goes back"]
    for i in range(4):
        x, y = cell(i, 4, cols, 230, 300)
        f.text(x, y + 30, f"{i + 1}. {turns[i]}" if i < 3 else "Done", 20, True, mono=i < 3)
        f.text(x, y + 52, words[i] if i < 3 else "the edge is in its place", 13, cls="muted")
        cube(f, st, x, y + 170, 36, track=(M.where(st, WB),), show=white_cross)
        f.text(x - 1.5 * 36 * C30 - 8, y + 170 + 1.5 * 36 * 1.75, "front", 13, cls="muted")
        if i < 3:
            turn_arrows(f, turns[i], x, y + 170, 36)
            st = M.run(turns[i], st)
    assert M.fits(st, M.pos("UF"))
    f.save(name)


def fig_cross():
    def pair(name, label, cases):
        case_fig(name, "Step 1, the white-blue edge " + label,
                 [(title, sub, cross_before(seq), seq) for title, sub, seq in cases], white_cross, track_fn=tracker(WB), front=True)

    pair("cross-side.svg", "in the second layer in front, blue in front", [
        ("front right, white on the side", "one turn", M.CROSS_RIGHT_SIDE),
        ("front left, white on the side", "one turn", M.CROSS_LEFT_SIDE)])
    pair("cross-front.svg", "in the second layer in front, white in front", [
        ("front right, white in front", "", M.CROSS_RIGHT_FRONT),
        ("front left, white in front", "the mirror", M.CROSS_LEFT_FRONT)])
    pair("cross-back.svg", "in the second layer at the back right", [
        ("back right, white at the back", "", M.CROSS_BACK_RIGHT_BACK),
        ("back right, white on the side", "", M.CROSS_BACK_RIGHT_SIDE)])
    pair("cross-bottom.svg", "at the bottom, under its place", [
        ("bottom, white facing down", "under its place", M.CROSS_BOTTOM_DOWN),
        ("bottom, white in front", "under its place", M.CROSS_BOTTOM_FRONT)])
    down = "U " + M.CROSS_OUT + " U'"               # the edge sits at the back: down, then the case "front right, white in front"
    st = M.run(Z2 + " " + M.inverse(down + " " + M.CROSS_RIGHT_FRONT))
    assert M.where(st, WB) == M.pos("UB") and M.col(st, M.pos("UB"), M.NORMAL["U"]) == "white"
    case_fig("cross-top.svg", "Step 1, the white-blue edge on top, but wrong", [
        ("on top, wrong place (at the back)", "take it down", st, down),
        ("on top, in place but flipped", "down, and in again", cross_before(M.CROSS_FLIPPED), M.CROSS_FLIPPED)],
             white_cross, track_fn=tracker(WB), front=True)


# ---- step 2: white corners (white up) ----------------------------------------
def fig_corners():
    at_ufr = lambda st: (M.where(st, M.wanted(st, M.pos("UFR"))),)
    cases = []
    for title, seq in (("white facing front", M.CORNER_WHITE_FRONT), ("white facing right", M.CORNER_WHITE_RIGHT)):
        st = M.run(Z2 + " " + M.inverse(seq))
        cases.append((title, "below its place", st, seq))
    case_fig("corners.svg", "Step 2, the corner below its place, at the bottom front right. White facing front: "
             "D' R' D R. White facing right: D F D' F'", cases, white_layer, track_fn=at_ufr, front=True)
    for nxt in (M.CORNER_WHITE_FRONT, M.CORNER_WHITE_RIGHT):
        st = M.run(Z2 + " " + M.inverse(M.CORNER_WHITE_DOWN + " " + nxt))
        if M.col(st, M.pos("DFR"), M.NORMAL["D"]) == "white":
            break
    st_out = M.run(Z2 + " " + M.TWIST)       # the corner is on top but turned (the mess below is grey)
    assert at_ufr(st_out) == (M.pos("UFR"),) and at_ufr(M.run(M.CORNER_OUT["UFR"], st_out))[0][1] == -1
    case_fig("corners-other.svg", "Step 2, two other cases. White facing down: R' D2 R D turns it so white faces "
             "the side. Corner in the top layer in the wrong place or turned: R' D' R takes it down", [
                 ("white facing down", "turn it first", st, M.CORNER_WHITE_DOWN),
                 ("stuck in the top", "take it down first", st_out, M.CORNER_OUT["UFR"])],
             white_layer, track_fn=at_ufr, front=True)


# ---- step 3: second layer (yellow up) ----------------------------------------
def fig_middle():
    cases = []
    for title, seq, slot in (("edge to the right", M.EDGE_RIGHT, "FR"), ("edge to the left", M.EDGE_LEFT, "FL")):
        st = M.run(M.inverse(seq))
        cases.append((title, "front colour matches", st, seq))
    cases = [c + (None, tracker(t)) for c, t in zip(cases, (frozenset({"blue", "red"}),
                                                          frozenset({"blue", "orange"})))]
    case_fig("middle.svg", "Step 3. An edge with no yellow at the top front, its front colour matching the front "
             "centre, goes down to the right with U R U' R' U' F' U F, or to the left with U' L' U L U F U' F'",
             cases, two_layers, front=True)


# ---- step 4: yellow cross ----------------------------------------------------
def ll_states(seed=1, n=4000):
    """Last-layer states (bottom two layers solved), made with last-layer moves."""
    rnd = random.Random(seed)
    algs = ["U", M.FUR, M.FRU, M.SWAP, M.CYCLE, "R U R' U R U2 R'"]
    out = []
    st = dict(M.SOLVED)
    for _ in range(n):
        st = M.run(rnd.choice(algs), st)
        out.append(st)
    return out


def shape(st):
    return {k for k in ("UF", "UR", "UB", "UL") if M.col(st, M.pos(k), (0, 1, 0)) == "yellow"}


def yellow_edges(st, p):
    return M.kind(p) != "corner" or p[1] != 1


def fig_yellow_cross():
    """Two tutorials (Boaz, 2027-01-01). Beginner, yellow-one-1 to 3: only FUR, dot -> line -> L -> cross, a picture for each time.
    Advanced, yellow-cross-1 to 3: two sequences; the dot has two rows, because every row of moves has its own before and after."""
    states = ll_states()
    def pick(want, seq):
        return next(st for st in states if shape(st) == want and len(shape(M.run(seq, st))) == 4)
    dot, line, ell = pick(set(), M.DOT), pick({"UL", "UR"}, M.FRU), pick({"UL", "UB"}, M.FUR)
    half = M.run(M.FUR + " U", dot)
    one = pick(set(), M.FUR + " U " + M.FUR + " " + M.FUR)
    two = M.run(M.FUR + " U", one)
    three = M.run(M.FUR, two)
    assert shape(half) == shape(two) == {"UL", "UR"} and shape(three) == {"UL", "UB"}
    say = "Step 4, the yellow cross, seen from above. The three edges that move are pink, with an arrow from where the yellow of each is to where it ends. "
    for name, title, sub, rows, words in (
            ("one-1", "dot", "any way: it becomes a line", [(one, M.FUR)], M.FUR),
            ("one-2", "line", "left to right: it becomes an L", [(two, M.FUR)], M.FUR),
            ("one-3", "L shape", "left and back: it becomes the cross", [(three, M.FUR)], M.FUR),
            ("cross-1", "line", "left to right", [(line, M.FRU)], M.FRU),
            ("cross-2", "L shape", "left and back", [(ell, M.FUR)], M.FUR),
            ("cross-3", "dot", "no yellow edge up", [(dot, M.FUR), (half, M.FRU)], "L shape, U, line")):
        label = say + f"{title}: " + ", U, ".join(seq for _, seq in rows)
        f, c = Fig(560, 275 + 235 * (len(rows) - 1), label), 38
        f.text(280, 30, title, 17, True)
        f.text(280, 50, sub, 13, cls="muted")
        for k, (st, seq) in enumerate(rows):
            y = 110 + 235 * k
            if k:
                f.text(280, y - 42, "then U: now it is a line, left to right", 15, True)
            yellow_pair(f, st, seq, (140, 420), y, c)
            beside(f, 280, y + 8 + 1.5 * c, seq)
        f.save(f"yellow-{name}.svg")
        if name.startswith("cross"):                    # the sheets show the Beginner way
            continue
        g, c = Fig(360, 236, label), 34
        yellow_pair(g, *rows[0], (90, 270), 46, c)
        g.arrow(166, 46 + 1.5 * c, 194)
        g.text(180, 24, title, 22, True)
        g.text(180, 228, words, 23, True, mono=True)
        g.save(f"cheat-yellow-{name}.svg")


def cross_only(st, p):
    """Step 4: only the cross counts. Top corners grey."""
    return not (M.kind(p) == "corner" and p[1] == 1)


def yellow_top_only(st, p):
    return True


def fig_cross_sides():
    st = M.run(M.inverse(M.SWAP))
    case_fig("swap.svg", "Step 4, putting the yellow cross edges in place. R U R' U R U2 R' U swaps the front and "
             "left edges; the yellow cross stays", [
                 ("front and left swapped", "the others fit", st, M.SWAP)],
             cross_only, view="top-cross", h=275, s=34)


# ---- step 5 and 6 ------------------------------------------------------------
def corner_arrows(f, seq, x, y, c):
    """Arrows on a top view: where each moving corner goes."""
    st = M.run(seq)
    moves = {st[p][0]: p for p in M.layer(1) if M.kind(p) == "corner" and st[p][0] != p}
    for a, b in moves.items():
        ax, ay = x + (a[0] + 1) * c + c / 2, y + (a[2] + 1) * c + c / 2
        bx, by = x + (b[0] + 1) * c + c / 2, y + (b[2] + 1) * c + c / 2
        k = .22                                    # both ends a little off the middle of the corners
        purple_arrow(f, (ax + (bx - ax) * k / 2, ay + (by - ay) * k / 2), (bx + (ax - bx) * k / 2, by + (ay - by) * k / 2), .13 * c)


def fig_corner_cycle():
    """One top view per direction, like most guides: cross in colour, corners grey (which way a
    corner faces doesn't matter in this step), arrows for where each corner goes."""
    s = 40
    one = M.CYCLE
    for i, (title, seq, label, times) in enumerate((("anticlockwise", one, one, "do it once"),
                                                    ("clockwise", one + " " + one, f"({one}) ×2", "do it twice"))):
        f = Fig(450, 330, f"Step 5, seen from above, front at the bottom. The yellow cross is done; the corners are "
                          f"grey. The front right corner stays; {label} moves the other three {title}")
        no_corners = lambda st, p: not (M.kind(p) == "corner" and p[1] == 1)
        x = 225
        f.text(x, 30, f"three corners go {title}", 17, True)
        f.text(x, 50, f"front right stays: {times}", 13, cls="muted")
        x0 = x - 1.5 * s
        top(f, dict(M.SOLVED), x0, 90, s, show=no_corners)
        corner_arrows(f, seq, x0, 90, s)
        f.text(x, 312, label, 16, True, mono=True)
        f.save(f"cycle-{i+1}.svg")             # the sheet has times-round in their place
    if os.path.exists(os.path.join(OUT, "cycle.svg")):
        os.remove(os.path.join(OUT, "cycle.svg"))


def fig_twist():
    st1 = M.run(M.inverse(M.TWIST))
    st2 = M.run(M.inverse(M.TWIST + " " + M.TWIST))
    assert M.col(st1, M.pos("UFR"), M.NORMAL["R"]) == "yellow"
    assert M.col(st2, M.pos("UFR"), M.NORMAL["F"]) == "yellow"
    show = lambda st, p: p[1] == 1
    case_fig("twist.svg", "Step 6. Yellow on the right side of the front right corner: (R' D' R D) x2 once. "
             "Yellow on the front: twice. Only that corner changes in the top layer", [
                 ("yellow on the right", "do it once", st1, M.TWIST, "(R' D' R D) ×2"),
                 ("yellow on the front", "do it twice", st2, M.TWIST + " " + M.TWIST, "(R' D' R D) ×2, twice")],
             show, view="cube", s=28, track_fn=lambda st: (M.pos("UFR"),), front=True, cheat=False)      # the sheet has times-twist in their place


CYAN = "#19c8f5"                          # the numbers' pictures (#285): the home of the piece; its other places are pink, as in the 2x2


def number(f, x, y, r, k):
    f.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#fff" stroke="#1f1f1c" stroke-width="1.5"/>'
               f'<text x="{x:.1f}" y="{y + .54 * r:.1f}" font-size="{1.52 * r:.0f}" font-weight="700" fill="#1f1f1c" text-anchor="middle">{k}</text>')


def fig_times():
    """One picture with a number at each place: how many times to do the sequence when the piece is there (#285). 0 is its home."""
    n = M.times_round()
    label = (f"Seen from above, front at the bottom. How many times to do {M.CYCLE}, for the corner that belongs at the front left. It is there: "
             f"{n['UFL']}. At the back left: {n['UBL']}. At the back right: {n['UBR']}. The front right corner has a tick: it is in its place")
    for name, w, h, y, c in (("times-round.svg", 450, 326, 78, 50), ("cheat-times-round.svg", 300, 268, 52, 50)):
        cheat = name.startswith("cheat")
        f, x = Fig(w, h, label), w / 2 - 1.5 * c
        f.text(w / 2, 26 if cheat else 30, "front left: where is its corner?", 18, True)
        if not cheat:
            f.text(w / 2, 50, "the number: how many times", 13, cls="muted")
        top(f, dict(M.SOLVED), x, y, c, show=lambda st, p: not (M.kind(p) == "corner" and p[1] == 1))
        mid = lambda k: (x + (M.pos(k)[0] + 1.5) * c, y + (M.pos(k)[2] + 1.5) * c)
        for k, i in n.items():
            cx, cy = mid(k)
            for col, t in (("#1f1f1c", 8), (CYAN if i == 0 else PINK, 4.5)):
                f.p.append(f'<rect x="{cx - .5 * c + 3:.1f}" y="{cy - .5 * c + 3:.1f}" width="{c - 6}" height="{c - 6}" rx="5" fill="none" stroke="{col}" stroke-width="{t}"/>')
            number(f, cx, cy, .29 * c, i)
        cx, cy = mid("UFR")
        for col, t in (("#fff", 11), ("#1c8a3c", 6)):
            f.p.append(f'<path d="M{cx - .22 * c:.1f},{cy + .02 * c:.1f} L{cx - .05 * c:.1f},{cy + .19 * c:.1f} L{cx + .25 * c:.1f},{cy - .19 * c:.1f}" '
                       f'fill="none" stroke="{col}" stroke-width="{t}" stroke-linecap="round" stroke-linejoin="round"/>')
        f.text(w / 2, h - (6 if cheat else 14), M.CYCLE, 23 if cheat else 20, True, mono=True)
        f.save(name)
    n, p = M.times_twist(), M.pos("UFR")
    label = f"How many times to do (R' D' R D) x2, for the corner at the top front right. Yellow on top: {n['U']}. On the right: {n['R']}. In front: {n['F']}"
    for name, s in (("times-twist.svg", 46), ("cheat-times-twist.svg", 46)):
        cheat = name.startswith("cheat")
        y = (38 if cheat else 62) + 3 * s
        f, x = Fig(360, round(y + 3 * s + 42), label), 180
        f.text(x, 26, "where is its yellow?", 21 if cheat else 18, True)
        if not cheat:
            f.text(x, 47, "the number: how many times", 14, cls="muted")
        cube(f, M.SOLVED, x, y, s, show=lambda st, q: "yellow" if q == p else False)
        sides = sorted(n.items(), key=lambda t: -t[1])
        for k, i in sides:                                      # the home last: its outline lies on top
            for col, t in (("#1f1f1c", 8), (CYAN if i == 0 else PINK, 4.5)):
                f.p.append(f'<polygon points="{pts(tile(p, M.NORMAL[k], 0, .04), x, y, s)}" fill="none" stroke="{col}" stroke-width="{t}" stroke-linejoin="round"/>')
        for k, i in sides:
            number(f, *proj([p[j] + .5 * M.NORMAL[k][j] for j in range(3)], x, y, s), .29 * s, i)
        f.text(x - 1.5 * s * C30 - 20, y + 1.5 * s * 1.75, "front", 17 if cheat else 13, cls="muted")
        f.text(x, f.h - 10, "(R' D' R D) ×2", 23 if cheat else 20, True, mono=True)
        f.save(name)


def fig_twist_mess():
    st = M.run(M.inverse(f"U' {M.TWIST} U"))     # the front right corner is done, the front left one is still to do
    assert M.col(st, M.pos("UFR"), M.NORMAL["U"]) == "yellow" == M.col(st, M.pos("UFL"), M.NORMAL["F"])
    f = Fig(450, 350, "Between two corners: the front right one is done, the front left one is still turned, and the lower "
                      "layers look scrambled. That is expected: keep going, and they come back after the last corner")
    f.text(225, 30, "between two corners: don't panic", 17, True)
    f.text(225, 50, "the lower layers come back at the end", 13, cls="muted")
    cube(f, st, 225, 200, 42, hot={p for p in M.moved(st) if p[1] != 1})
    f.text(225 - 1.5 * 42 * C30 - 20, 200 + 1.5 * 42 * 1.75, "front", 13, cls="muted")
    f.save("twist-mess.svg")


def fig_steps(cols, name):
    """The six goals, one small cube each. cols = cubes per row (2 for phones, 5 for wide screens)."""
    rnd = random.Random(11)
    names = [f + s for f in M.FACES for s in M.SUFFIX]
    sv = M.Solver(M.run(" ".join(rnd.choice(names) for _ in range(25))))
    s1, s2, s3, s4 = sv.solve()
    s1g = M.Solver(M.run(" ".join(rnd.choice(names) for _ in range(25))))
    f = Fig(180 * cols, 220 * rows(5, cols) + 20, "The six steps: 1 white cross on top, 2 white corners, 3 second layer with yellow up, "
                      "4 yellow cross, 5 yellow corners in place, 6 yellow corners turned: solved")
    labels = ["1. white cross", "2. white layer", "3. second layer", "4. yellow cross", "5+6. yellow corners"]
    sts = [s1, s2, s3, s4, M.SOLVED]
    shows = [white_cross, white_layer, two_layers, all_but_top_corners, None]
    for i, (lb, st, sh) in enumerate(zip(labels, sts, shows)):
        x, y = cell(i, 5, cols, 180, 220)
        f.text(x, y + 30, lb, 15, True)
        cube(f, st, x, y + 130, 26, show=sh)
        f.text(x - 1.5 * 26 * C30 - 8, y + 130 + 1.5 * 26 * 1.75, "front", 12, cls="muted")
    f.save(name)


def fig_icon():
    f = Fig(64, 64, "3x3 beginner")
    for n in VIEW:
        u, v = axes(n)
        f.p.append(f'<polygon points="{pts(quad(tuple(1.5*k for k in n), u, v, 1.5), 32, 32, 10.5)}" fill="#26262a"/>')
        ax = [i for i in range(3) if n[i]][0]
        for p in M.PIECES:
            if p[ax] == n[ax]:
                c = tuple(p[i] + 0.5 * n[i] for i in range(3))
                f.p.append(f'<polygon points="{pts(quad(c, u, v, 0.42), 32, 32, 10.5)}" '
                           f'fill="{HEX[M.col(M.SOLVED, p, n)]}"/>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="3x3 beginner">\n'
                 + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_notation(2, "notation.svg")
    fig_notation(4, "notation-wide.svg")
    fig_steps(2, "steps.svg")
    fig_steps(5, "steps-wide.svg")
    fig_cross_goal()
    fig_goals()
    fig_cross_idea(2, "cross-idea.svg")
    fig_cross_idea(4, "cross-idea-wide.svg")
    fig_cross()
    fig_corners()
    fig_middle()
    fig_yellow_cross()
    fig_cross_sides()
    fig_corner_cycle()
    fig_twist()
    fig_times()
    fig_twist_mess()
    fig_icon()
