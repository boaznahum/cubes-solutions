"""Draw the pictures for the 2x2x3 guide into img/*.svg, from model.py states.

Run:  python3 figures.py
The view and the look are those of the 3x3 and 2x2 guides: from the front, right and above. Each SVG carries its own light/dark
colours. Grey doesn't matter for that step. Pink outline: the piece that is followed; cyan: its place, or the pair, or what the words
say; a tick: it fits; purple arrows: where pieces go. Hidden faces float beside the cube. A picture with more than one cube has two
files: NAME.svg for a phone, one cube below the other, and NAME-wide.svg for a computer and for paper, beside each other. The cheat
sheets have cheat-NAME.svg, one cube before the moves, and bw/NAME.svg, the same with letters and without colours.
"""
import math
import os
import re
from itertools import product

import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#26262a}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0d0d0f}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
HEX = {"yellow": "#f2d21b", "white": "#f4f4f0", "blue": "#2f7fd0", "green": "#2fa35f", "red": "#d8312c", "orange": "#f08236", "grey": "#c9c7c0"}
PURPLE, EDGE, PINK, CYAN = "#8f35e6", "#ffffff", "#ff2bd1", "#19c8f5"
UP, DOWN, FRONT, BACK, RIGHT, LEFT = (M.NORMAL[k] for k in "UDFBRL")
VIEW = [UP, FRONT, RIGHT]
HIDDEN = {"left": LEFT, "back": BACK, "bottom": DOWN}
FAR = {"left": 2.2, "back": 2.2, "bottom": 2.1}     # how far out a shadow face floats: just clear of the cube
SIDES = ("left", "back")
C30 = math.cos(math.radians(30))
p_ = M.place
INK = False                                                     # True while a picture of the black-and-white sheet is drawn: letters, no colours
pretty = lambda seq: seq.replace(M.MIDDLE, "(R2 U2) ×3")


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle", mono=False):
        b = ' font-weight="600"' if bold else ""
        m = ' font-family="ui-monospace,SFMono-Regular,Menlo,monospace"' if mono else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size:.4g}"{b}{m} class="{cls}" text-anchor="{anchor}">{s}</text>')

    def save(self, name):
        with open(os.path.join(OUT, name + ".svg"), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" role="img" '
                    f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/" + name + ".svg")


# ---- one cube ------------------------------------------------------------------------------------
def proj(v, ox, oy, s):
    x, y, z = v
    return ox + (x - z) * C30 * s, oy + ((x + z) / 2 - y) * s


def pts(vs, ox, oy, s): return " ".join(f"{a:.1f},{b:.1f}" for a, b in (proj(v, ox, oy, s) for v in vs))
def axis(n): return next(i for i in range(3) if n[i])


def centre(p, n, d=0):
    """The middle of a sticker in the cube's space; d: how far out its face floats."""
    return tuple(c + (.5 + d) * k for c, k in zip((.5 * p[0], p[1], .5 * p[2]), n))


def tile(p, n, d=0, inset=.035):
    """The sticker as a square with a little round at its corners."""
    c, h, r = centre(p, n, d), .5 - inset, .09
    u, v = (tuple(1 if k == j else 0 for k in range(3)) for j in range(3) if not n[j])
    out = []
    for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        ends = [(a * h, b * (h - r)), (a * (h - r), b * h)]
        out += [tuple(c[i] + e * u[i] + g * v[i] for i in range(3)) for e, g in (ends if a * b > 0 else ends[::-1])]
    return out


def side(n, d):
    """A whole face, as four corners."""
    half = (1, 1.5, 1)
    i = axis(n)
    j, k = (q for q in range(3) if q != i)
    return [tuple({i: n[i] * (half[i] + d), j: a * half[j], k: b * half[k]}[q] for q in range(3)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def far(n, shadows):
    """How far out the face is drawn, or None if this picture doesn't have it."""
    return 0 if n in VIEW else next((FAR[k] for k in shadows if HIDDEN[k] == n), None)


def stickers(marks, shadows):
    """marks: places (then all their drawn stickers) or single stickers (place, side)."""
    for m in marks:
        for p, n in ([m] if isinstance(m[0], tuple) else [(m, n) for n in M.faces(m)]):
            if far(n, shadows) is not None:
                yield p, n, far(n, shadows)


def line(f, points, two, u):
    """An arrow on a cube through these points, purple with a white edge; two: a head at each end."""
    def head(a, b):
        t = math.atan2(b[1] - a[1], b[0] - a[0])
        return (b[0] - 12 * u * math.cos(t), b[1] - 12 * u * math.sin(t)), "M" + " L".join(
            f"{b[0] + r * u * math.cos(t + d):.1f},{b[1] + r * u * math.sin(t + d):.1f}" for r, d in ((0, 0), (21, 2.6), (21, -2.6))) + " Z"
    q = list(points)
    q[-1], h = head(points[-2], points[-1])
    heads = [h]
    if two:
        q[0], h = head(points[1], points[0])
        heads.append(h)
    path = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in q)
    for c, more in ((EDGE, 5 * u), ("#1f1f1c" if INK else PURPLE, 0)):
        f.p.append(f'<path d="{path}" fill="none" stroke="{c}" stroke-width="{7.5 * u + more:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                   + "".join(f'<path d="{h}" fill="{c}" stroke="{c}" stroke-width="{1 + more:.1f}" stroke-linejoin="round"/>' for h in heads))


def cube(f, st, ox, oy, s, show=None, shadows=(), pink=(), cyan=(), ticks=(), arrows=(), arc=None, small=13, note=None, word=True):
    """show(st, place, side) -> in colour, or grey. arrows: (sticker, sticker, two heads). arc: a side that makes a half turn."""
    u = s / 52
    ticked = lambda p, n: any(t in ((p, n), p) for t in ticks)                                # no letter under a tick
    ends = {q for a in arrows for q in a[:2] if q[1] == UP == a[0][1] == a[1][1]}             # nor where an arrow lies flat on the top: one colour
    crossed = lambda p, n: n == UP and p != p_("UFR") and any(a[0][1] == LEFT for a in arrows)  # the long arrow goes over these
    for n, d, k in [(HIDDEN[k], FAR[k], k) for k in shadows] + [(n, 0, None) for n in VIEW]:
        f.p.append(f'<polygon points="{pts(side(n, d), ox, oy, s)}" class="body"/>')
        for p in M.PLACES:
            if (p, n) in M.IDX:
                c = M.col(st, p, n) if show is None or show(st, p, n) else "grey"
                f.p.append(f'<polygon points="{pts(tile(p, n, d), ox, oy, s)}" fill="{HEX[c] if not INK else "#dedede" if c == "grey" else "#fff"}" class="ln" stroke-width="1"/>')
                if INK and c != "grey" and not ticked(p, n) and not crossed(p, n) and (p, n) not in ends:
                    x, y = proj(centre(p, n, d), ox, oy, s)
                    f.text(x, y + .17 * s, c[0].upper(), .48 * s, True)
        if k:
            x, y = proj(tuple((h + d) * q for h, q in zip((1, 1.5, 1), n)), ox, oy, s)
            dx, dy = {"left": (-.05, 2.02), "back": (.05, 2.02), "bottom": (-1.15, .78)}[k]
            f.text(x + dx * s - (small if k == "bottom" else 0), y + dy * s + .8 * small, k, small, cls="muted")
    for marks, c in ((cyan, "#fff" if INK else CYAN), (pink, "#1f1f1c" if INK else PINK)):
        seen = list(stickers(marks, shadows))
        for col, w in (("#1f1f1c", 8), (c, 4.5)):
            for p, n, d in seen:
                f.p.append(f'<polygon points="{pts(tile(p, n, d, .07), ox, oy, s)}" fill="none" stroke="{col}" stroke-width="{w * max(u, .7):.1f}" stroke-linejoin="round"/>')
    for p, n, d in stickers(ticks, shadows):
        cx, cy = proj(centre(p, n, d), ox, oy, s)
        path = f"M{cx - 11 * u:.1f},{cy + .5 * u:.1f} l{8 * u:.1f},{7 * u:.1f} l{15 * u:.1f},{-15 * u:.1f}"
        for c, w in (("#fff", 10), ("#1f1f1c", 5)):
            f.p.append(f'<path d="{path}" fill="none" stroke="{c}" stroke-width="{w * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    for a, b, two in arrows:
        q, r = (proj(centre(*t, far(t[1], shadows)), ox, oy, s) for t in (a, b))
        if INK and not {a, b} <= ends:                      # the letters stay free: a long arrow is shorter, a short one runs below them
            long = math.dist(q, r)
            if long > 1.5 * s:
                cut = .33 * s / long
                q, r = (tuple(g + cut * (h - g) for g, h in zip(*t)) for t in ((q, r), (r, q)))
            else:
                q, r = ((x, y + .42 * s) for x, y in (q, r))
        line(f, [q, r], two, u)
    if arc:
        at = {FRONT: lambda a, b: (a, b, 1), RIGHT: lambda a, b: (1, b, -a), UP: lambda a, b: (a, 1.5, -b)}[arc]
        turn = [math.radians(200 - 220 * k / 24) for k in range(25)]
        line(f, [proj(at(.62 * math.cos(t), .62 * math.sin(t)), ox, oy, s) for t in turn], False, .8 * u)
    if word:
        f.text(ox - 1.2 * s - .8 * small, oy + 2.05 * s + .8 * small, "front", small, cls="muted")


def room(shadows, s, small):
    """How far a cube with these shadow faces goes from its middle: left, right, up, down."""
    w, out = 2 * C30 * s, 4.2 * C30 * s
    return (out if "left" in shadows else w, out if "back" in shadows else w, 3.6 * s if set(SIDES) & set(shadows) else 2.5 * s,
            (3.6 + 1) * s if "bottom" in shadows else 2.5 * s)


# ---- a picture -----------------------------------------------------------------------------------
def moves_lines(seq):
    """A sequence as one or two lines."""
    t = pretty(seq)
    m = t.split(" ")
    return [" ".join(m[:5]), " ".join(m[5:])] if len(m) == 10 else [" ".join(m[:6]), " ".join(m[6:])] if len(m) == 11 else [t]


def one(name, label, st, title=None, sub=None, foot=None, s=52, **kw):
    """One cube alone, 360 wide."""
    a = room(kw.get("shadows", ()), s, 13)
    y = (58 if title else 12) + a[2]
    f = Fig(360, y + a[3] + 14 + (30 if foot else 0), label)
    if title:
        f.text(180, 24, title, 18, True)
        f.text(180, 45, sub, 14, cls="muted")
    cube(f, st, 180 + (a[0] - a[1]) / 2, y, s, **kw)
    if foot:
        f.text(180, f.h - 10, foot, 15, True)
    f.save(name)


def sheet(name, label, st, **kw):
    """The cube before the moves, alone: in colour and in black and white."""
    global INK
    s, small, shadows = 34, 16, kw.get("shadows", ())
    a = room(shadows, s, small)
    left = max(a[0], 1.2 * s + 48)
    for INK in (False, True):
        if INK:                                             # a short arrow between two colours on the top would hide their letters
            kw["arrows"] = [q for q in kw.get("arrows", ()) if not (q[0][1] == q[1][1] == UP and M.col(st, *q[0]) != M.col(st, *q[1]))]
        f = Fig(left + a[1] + 4, a[2] + a[3] + (16 if "bottom" in shadows else 8), label)
        cube(f, st, left + 1, a[2] + 3, s, small=small, **kw)
        f.save(f"bw/{name}" if INK else f"cheat-{name}")
    INK = False


def chain(name, label, title, sub, st, seqs, cubes, s=46, wide=40, cheat=None, **kw):
    """The cube st, then how it looks after each of seqs. cubes: for each cube its marks and arrows, and its note: one or two
    short lines; cheat: which of the cubes the cheat sheets have (the phone has them beside the cube when there is room, else under it; the wide picture under it)."""
    states = [st]
    for q in seqs:
        states.append(M.run(q, states[-1]))
    shadows = kw.get("shadows", ())
    cubes = [dict(c) for c in cubes]
    assert len(cubes) == len(states), name
    notes = [c.pop("note", None) or [] for c in cubes]
    if cheat is not None:
        sheet(name, label, states[cheat], **cubes[cheat], **kw)
    # the phone: one below the other
    a = room(shadows, s, 13)
    beside = a[0] + a[1] < 200                                   # room for words at the right
    x = 24 + a[0] if beside else 200 + (a[0] - a[1]) / 2
    under = [0 if beside else 20 * len(n) for n in notes]
    gaps = [22 + 24 * len(moves_lines(q)) for q in seqs]
    f = Fig(400, 58 + len(states) * (a[2] + a[3] + 12) + sum(under) + sum(gaps) + 6, label)
    f.text(200, 24, title, 18, True)
    f.text(200, 45, sub, 14, cls="muted")
    y = 58
    for k, now in enumerate(states):
        cube(f, now, x, y + a[2], s, **cubes[k], **kw)
        for i, t in enumerate(notes[k]):
            if beside:
                f.text(x + a[1] + 18, y + a[2] - 8 + 21 * i, t, 15.5, i == 0, anchor="start")
            else:
                f.text(200, y + a[2] + a[3] + 24 + 20 * i, t, 15.5, i == 0)
        y += a[2] + a[3] + 12 + under[k]
        if k < len(seqs):
            rows = moves_lines(seqs[k])
            ax = x if beside else 90
            f.p.append(f'<path d="M{ax:.0f},{y + 6:.0f} v{gaps[k] - 20}" class="arrow" stroke-width="4"/>'
                       f'<path d="M{ax:.0f},{y + gaps[k] - 2:.0f} l-8,-14 l16,0 Z" class="head"/>')
            for i, t in enumerate(rows):
                f.text(ax + 20, y + 24 + 24 * i, t, 19, True, anchor="start", mono=True)
            y += gaps[k]
    f.save(name)
    # a computer, and paper: beside each other
    a = room(shadows, wide, 16)
    gaps = [max(64, 11.6 * max(map(len, moves_lines(q))) + 24) for q in seqs]
    w = len(states) * (a[0] + a[1]) + sum(gaps) + 24
    w, pad = max(w, 560), max(0, (560 - w) / 2)
    k_ = w / 640
    size = lambda t: max(t, t * k_)
    n = max(map(len, notes))
    top = 16 + size(44)
    f = Fig(w, top + a[2] + a[3] + size(22) * n + 22, label)
    f.text(w / 2, 6 + size(18), title, size(18), True)
    f.text(w / 2, 8 + size(39), sub, size(14), cls="muted")
    x, y = 12 + pad, top + a[2]
    for k, now in enumerate(states):
        cube(f, now, x + a[0], y, wide, small=size(13), **cubes[k], **kw)
        for i, t in enumerate(notes[k]):
            f.text(x + a[0] + (0 if len(shadows) != 1 else 0), y + a[3] + size(20) * (i + 1) + 6, t, size(14.5), i == 0)
        x += a[0] + a[1]
        if k < len(seqs):
            rows = moves_lines(seqs[k])
            for i, t in enumerate(rows):
                f.text(x + gaps[k] / 2, y - 16 - 23 * (len(rows) - 1 - i), t, 19, True, mono=True)
            f.p.append(f'<path d="M{x + 10:.0f},{y:.0f} L{x + gaps[k] - 22:.0f},{y:.0f}" class="arrow" stroke-width="5"/>'
                       f'<path d="M{x + gaps[k] - 10:.0f},{y:.0f} l-16,-10 l0,20 Z" class="head"/>')
            x += gaps[k]
    f.save(name + "-wide")


# ---- states --------------------------------------------------------------------------------------
WHITE_TOP = M.run("z2")                                         # white on top, blue in front, orange on the right
YELLOW_TOP = M.SOLVED                                           # yellow on top, blue in front, red on the right
ALL = M.positions


def find(test, start, moves, longest=7):
    """The first state, by few moves from start, for which test(Solver) is true."""
    seen, layer = {start}, [start]
    for _ in range(longest):
        for st in layer:
            if test(M.Solver(st)):
                return st
        layer = [q for st in layer for m in moves for q in [M.run(m, st)] if not (q in seen or seen.add(q))]
    raise AssertionError("no such state")


ANY = ("R2", "F2", "U", "D", "L2", "B2", "E")
flat = lambda st, p, n: p[1] and n[1]                          # Step 1: only the top and the bottom are in colour
first = lambda st, p, n: p[1] == 1                              # Step 2a: the layer on top
corners = lambda st, p, n: p[1] != 0
ups = lambda s: {q for q in M.COLUMNS if s.white_up(*q)}
downs = lambda s: {q for q in M.COLUMNS if s.white_down(*q)}
top = lambda *names: [(p_("U" + k), UP) for k in names]
low = lambda *names: [(p_("D" + k), DOWN) for k in names]
FL, BL, BR, FR = M.COLUMNS
pair_at = lambda f: [(p, M.NORMAL[f]) for p in M.PLACES if p[1] == 1 and (p, M.NORMAL[f]) in M.IDX]


# ---- notation, goals -----------------------------------------------------------------------------
def fig_notation():
    """Every move of the page, before and after."""
    for name, items in (("moves-layers", ("U", "U'", "U2", "D", "D'", "E")), ("moves-sides", ("R2", "F2", "y", "z2"))):
        words = {"U": "first layer, a quarter turn", "U'": "the other way round", "U2": "half a turn", "D": "last layer, a quarter turn",
                 "D'": "the other way round", "E": "middle layer, like D", "R2": "right side, half a turn", "F2": "front side, half a turn",
                 "y": "the whole cube, like U", "z2": "the whole cube, over"}
        words.update({"U": "the layer on top", "D": "the layer at the bottom"})
        for cols, file in ((1, name), (2, name + "-wide")):
            rows = -(-len(items) // cols)
            f = Fig(390 * cols, 176 * rows, "Each move before and after: " + ", ".join(f"{m}: {words[m]}" for m in items))
            for i, m in enumerate(items):
                ox, oy, s = 390 * (i % cols), 176 * (i // cols), 27
                inside = lambda st, p, n: {"U": p[1] == 1, "D": p[1] == -1, "E": p[1] == 0, "R": p[0] == 1, "F": p[2] == 1}.get(m[0], True)
                f.text(ox + 42, oy + 100, m, 27, True, mono=True)
                f.text(ox + 225, oy + 18, words[m], 14.5, cls="muted")
                cube(f, M.SOLVED, ox + 140, oy + 98, s, show=inside, small=12, arc={"R": RIGHT, "F": FRONT, "z": FRONT}.get(m[0], UP if m == "U2" else None))
                if m[0] in "UDEy" and m != "U2":
                    way = -1 if m[0] in "Uy" else 1                         # the front goes to the left, or to the right
                    way = -way if m.endswith("'") else way
                    for h in {"U": (1,), "D": (-1,), "E": (0,)}.get(m[0], (1, 0, -1)):
                        for row in ([(-.75, h, 1), (.75, h, 1)], [(1, h, .75), (1, h, -.75)]):
                            line(f, [proj(v, ox + 140, oy + 98, s) for v in row[::way]], False, .5)
                f.p.append(f'<path d="M{ox + 204},{oy + 98} h34" class="arrow" stroke-width="5"/><path d="M{ox + 250},{oy + 98} l-16,-10 l0,20 Z" class="head"/>')
                cube(f, M.run(m), ox + 318, oy + 98, s, show=inside, small=12, word=False)
            f.save(file)


PAIRS_GOAL = M.run("U")                                         # both layers in order, but not yet above each other
GOALS = [("1. White on top", ["The side colours don't", "matter yet."], WHITE_TOP, lambda st, p, n: p[1] == 1 and n == UP),
         ("2. The corners in order", ["First and last layer: each", "side has one colour. They", "needn't match yet."], PAIRS_GOAL, corners),
         ("3. The middle layer", ["Solved."], YELLOW_TOP, None)]


def fig_goals():
    for n, ((title, _, st, show), label) in enumerate(zip(GOALS, (
            "The goal of Step 1: four whites on top. Everything else is grey",
            "The goal of Step 2: yellow on top; in the first and in the last layer the two stickers on each side have one colour, but the two layers don't match. The middle layer is grey",
            "The goal of Step 3: the cube solved, yellow on top, blue in front, red on the right"))):
        one(f"goal-{n + 1}", label, st, show=show)
    one("goal-2a", "The goal of Step 2a: white on top, and in the first layer the two stickers on each side have one colour. The rest is grey", WHITE_TOP, show=first)
    label = "The three goals: 1 white on top; 2 the corners of the first and the last layer in order; 3 the middle layer, solved"
    f = Fig(390, 3 * 196, label)
    for k, (title, words, st, show) in enumerate(GOALS):
        y = 196 * k + 96
        cube(f, st, 92, y, 35, show=show)
        for i, t in enumerate([title] + words):
            f.text(176, y - 18 + 22 * i, t, 16 if i == 0 else 14.5, i == 0, "ink" if i == 0 else "muted", "start")
    f.save("story")
    f = Fig(720, 290, label)
    for k, (title, words, st, show) in enumerate(GOALS):
        x = 240 * k + 120
        f.text(x, 24, title, 17, True)
        cube(f, st, x, 134, 39, show=show)
        for i, t in enumerate(words):
            f.text(x, 250 + 18 * i - 0, t, 13.5, cls="muted")
    f.save("story-wide")


# ---- Step 1 --------------------------------------------------------------------------------------
def fig_step1():
    kw = dict(show=flat, shadows=("bottom",))
    need = lambda up, now, then: lambda s: ups(s) == up and downs(s) == now and (then is None or downs(M.Solver(M.run("D", s.st))) == then)
    go = lambda a, b: (low(a)[0], top(b)[0], False)
    left, right, across = {FL, BL}, {FR, BR}, {FR, BL}
    st = find(lambda s: ups(s) == {BL} and len(downs(s)) == 3, WHITE_TOP, ANY)
    chain("over", "One white on top, three at the bottom. After z2, the whole cube over, three are on top", "fewer than two whites on top", "turn the cube over", st,
          ["z2"], [dict(note=["One white on top"]), dict(note=["Now three"])], **kw)
    chain("two-1", "Two whites on top, side by side on the left; two at the bottom, side by side in front. D brings them to the right. After R2 all four are on top",
          "side by side, and below too", "then white is done", find(need(left, {FL, FR}, right), WHITE_TOP, ANY), ["D", "R2"],
          [dict(note=["Top: on the left", "Below: not yet", "on the right"]), dict(pink=low("FR", "BR"), cyan=top("FR", "BR"), arrows=[go("FR", "BR"), go("BR", "FR")],
           note=["Below: on the right", "They go up"]), dict(pink=top("FR", "BR"), note=["Four: done"])], s=36, wide=34, cheat=1, **kw)
    chain("two-2", "Two whites on top, side by side on the left; two at the bottom, across from each other. After R2 three are on top", "side by side, below across",
          "then three are on top", find(need(left, {FL, BR}, None), WHITE_TOP, ANY), ["R2"],
          [dict(pink=low("BR"), cyan=top("FR"), arrows=[go("BR", "FR")], note=["Top: on the left", "Below: across"]), dict(pink=top("FR"), note=["Three"])], cheat=0, **kw)
    chain("two-3", "Two whites on top, across from each other; two at the bottom, side by side in front. D brings them to the right. After R2 three are on top",
          "across, below side by side", "then three are on top", find(need(across, {FL, FR}, right), WHITE_TOP, ANY), ["D", "R2"],
          [dict(note=["Top: across", "Below: not yet", "on the right"]), dict(pink=low("FR", "BR"), cyan=top("FR", "BR"), arrows=[go("FR", "BR"), go("BR", "FR")],
           note=["Below: on the right", "They go up"]), dict(pink=top("FR", "BR"), note=["Three"])], s=36, wide=34, cheat=1, **kw)
    chain("two-4", "Two whites on top, across from each other, and two at the bottom, across too, but not below the whites on top. D brings each below a white. After R2 two "
          "are side by side, on top and at the bottom", "across, and below too", "then two are side by side", find(need(across, {FL, BR}, across), WHITE_TOP, ANY), ["D", "R2"],
          [dict(cyan=top("FR", "BL"), pink=low("FL", "BR"), note=["Top: across", "Below: across, but not", "below the whites"]),
           dict(cyan=top("FR", "BL"), pink=low("FR", "BL"), note=["Each white is", "below a white"]), dict(pink=top("BR"), cyan=low("BR"), note=["Side by side,", "on top and below"])], s=36, wide=34, cheat=1, **kw)
    st = find(lambda s: ups(s) == {FL, BL, BR} and downs(M.Solver(M.run("D", s.st))) == {FL}, WHITE_TOP, ANY)
    chain("three", "Three whites on top, yellow at the front right. D brings the white at the bottom to the front left. After R2 D R2 all four are on top", "three whites on top",
          "then white is done", st, ["D", M.WHITE_LAST],
          [dict(pink=low(*(k for k in ("FL", "BL", "BR", "FR") if p_("D" + k)[::2] in downs(M.Solver(st)))), note=["Yellow: front right", "White below: not yet", "at the front left"]),
           dict(pink=low("FL"), cyan=top("BR"), arrows=[go("FL", "BR"), (top("BR")[0], top("FR")[0], False)], note=["White below: front left", "It goes up. The white", "there goes to the front"]), dict(pink=top("BR"), note=["Four: done"])], s=36, wide=34, cheat=1, **kw)


# ---- Step 2 --------------------------------------------------------------------------------------
def fig_step2():
    two = [(p_("UFR"), UP), (p_("UBR"), UP), True]
    for k, base, show, layer in (("a", WHITE_TOP, first, "the first layer, the white one"), ("b", YELLOW_TOP, corners, "the last layer, the yellow one")):
        kw = dict(show=show, shadows=SIDES)
        pair = M.run(M.inverse(M.SWAP), base)                   # the pair is on the left
        assert M.Solver(pair).pairs() == ["L"] and len(M.Solver(M.run(M.SWAP, pair)).pairs()) == 4
        chain(f"pair-{k}", f"One pair, outlined, on the left. An arrow with two heads goes between the two corners on the right. After {M.SWAP} each side of {layer}, has one colour; "
              "the pair is now at the back", "one pair", "hold it on the left", pair, [M.SWAP],
              [dict(cyan=pair_at("L"), arrows=[tuple(two)], note=["The pair is on the left"]), dict(cyan=pair_at("B"), note=["Four pairs. The layer is a quarter", "turn further: the pair is at the back"])], cheat=0 if k == "b" else None, **kw)
        none = find(lambda s: not s.pairs() and all(M.col(s.st, p, UP) == M.col(base, p_("UFL"), UP) for p in M.PLACES if p[1] == 1)
                    and (k == "a" or M.Solver(M.run("z2", s.st)).pairs() == list("LFRB")), base, (M.SWAP, "U", "y"))
        now = M.Solver(M.run(M.SWAP, none)).pairs()[0]
        bring = {"F": "y", "R": "y2", "B": "y'"}[now]
        chain(f"none-{k}", f"No side of {layer}, has a pair. After {M.SWAP} one side has one, outlined. {bring} brings it to the left", "no pair", "the same sequence, from any side",
              none, [M.SWAP, bring], [dict(note=["No pair"]), dict(cyan=pair_at(now), note=["Now there is one pair"]), dict(cyan=pair_at("L"), note=["On the left: go on", "with “one pair”"])],
              s=38, wide=30, **kw)
        if k == "a":
            one("pair", "A pair: in the top row of the front, both stickers are blue. In the top row of the right side they have two colours: no pair",
                M.run("y'", pair), title="a pair in front", sub="on the right side: no pair", show=first, cyan=pair_at("F"))
    st = M.run(f"{M.inverse(M.SWAP)} z2")
    chain("turn-over", "The first layer, the white one, is done and on top. After z2, the whole cube over, it is at the bottom, and the last layer, the yellow one, is on top",
          "turn the cube over", "the front stays in front", st, ["z2"], [dict(note=["White is on top"]), dict(note=["Yellow is on top"])], show=corners)


# ---- Step 3 --------------------------------------------------------------------------------------
ring = {q: [((q[0], 0, q[1]), n) for n in M.faces((q[0], 0, q[1]))] for q in M.COLUMNS}
fit_marks = lambda st: dict(ticks=[t for q in M.Solver(st).fitting() for t in ring[q]])


def fig_step3():
    kw = dict(shadows=SIDES)
    chain("match", "The top layer doesn't match the bottom layer. After U every side has the same colour above and below", "the top above the bottom", "turn U until the sides match",
          M.run("U'"), ["U"], [dict(note=["They don't match"]), dict(note=["Now they match"])], show=corners)
    column = lambda st, p, n: (p[0], p[2]) == FR
    st = {"fits": M.SOLVED, "turned": None, "wrong": None}
    for s_ in map(lambda m: M.Solver(m), (q for mid in [M.RING[1:]] for q in around())):
        if s_.fits(*FR):
            continue
        same = M.colours(s_.st, (1, 0, 1)) == {"blue", "red"}
        half = M.col(s_.st, (1, 0, 1), FRONT) == "blue"
        if same and not st["turned"]:
            st["turned"] = s_.st
        if half and not same and not st["wrong"]:
            st["wrong"] = s_.st
    for k, title, sub, foot in (("fits", "it fits", "both colours are right", "blue = blue, red = red"), ("turned", "it doesn't fit", "the right piece, but its colours are swapped", "red ≠ blue, blue ≠ red"),
                                ("wrong", "it doesn't fit", "only one colour is right", "blue = blue, but {0} ≠ red")):
        foot = foot.format(M.col(st[k], (1, 0, 1), RIGHT))
        one(f"fit-{k}", f"The middle piece at the front right, outlined, between the corners above and below it: {title}, {sub}. {foot}", st[k], title=title, sub=sub, foot=foot,
            show=column, pink=ring[FR], ticks=ring[FR] if k == "fits" else ())
    count = lambda st: len(M.Solver(st).fitting())
    words = ["None fits", "One fits", "Two fit", "Three fit", "All four fit"]
    # turn and count
    st = next(q for q in around() if [count(M.run(e, q)) for e in ("y y'", "E", "E2")] == [0, 0, 2])
    states = [st, M.run("E", st), M.run("E2", st)]
    chain("count", "The middle layer in three positions, one E apart. A tick: the piece fits. None, none, then two", "turn E until a piece fits", "a tick: this piece fits", st, ["E"] * 2,
          [dict(note=[w], **fit_marks(q)) for w, q in zip(("None fits", "None fits", "Two fit: stop here"), states)], s=38, wide=30, **kw)
    # the cases
    two = (ring[BR][0] if ring[BR][0][1] == RIGHT else ring[BR][1], ring[FR][0] if ring[FR][0][1] == RIGHT else ring[FR][1], True)
    at = lambda q, n: next(t for t in ring[q] if t[1] == n)
    st = M.run(M.inverse(M.MIDDLE))
    chain("side", "The middle pieces at the front left and back left have ticks: they fit. An arrow with two heads goes between the two on the right. After (R2 U2) x3 the cube is solved",
          "two fit, side by side", "hold them on the left", st, [M.MIDDLE], [dict(arrows=[(at(BR, RIGHT), at(FR, RIGHT), True)], note=["Two fit"], **fit_marks(st)), dict(note=["Solved"])], cheat=0, **kw)
    st = M.run(M.inverse(M.MIDDLE_ACROSS))
    chain("across", "The middle pieces at the back left and front right have ticks: they fit. An arrow with two heads goes between the other two. After F2 (R2 U2) x3 F2 the cube is solved",
          "two fit, across from each other", "hold them at the back left and the front right", st, [M.MIDDLE_ACROSS],
          [dict(arrows=[(at(FL, LEFT), at(BR, BACK), True)], note=["Two fit"], **fit_marks(st)), dict(note=["Solved"])], cheat=0, **kw)
    swap = lambda: dict(arrows=[(at(BR, RIGHT), at(FR, RIGHT), True)])
    st = next(q for q in around() if M.Solver(q).fitting() == [BL] and best_of(q) == 1)
    after = M.run(M.MIDDLE, st)
    assert count(after) == best_of(after) == 2
    chain("one", "Only the middle piece at the back left fits: it has a tick. After (R2 U2) x3 two fit", "one fits", "hold it at the back left", st, [M.MIDDLE],
          [dict(note=["One fits"], **swap(), **fit_marks(st)), dict(note=["Now two fit"], **fit_marks(after))], cheat=0, **kw)
    st, turn = next((q, e) for q in around() if best_of(q) == 0 for e in ("E",) if count(M.run(M.MIDDLE, q)) < best_of(M.run(M.MIDDLE, q)) == count(M.run(e, M.run(M.MIDDLE, q))))
    a = M.run(M.MIDDLE, st)
    b = M.run(turn, a)
    chain("nothing", f"No middle piece fits, in none of the four positions of the middle layer. After (R2 U2) x3, turn the middle layer until a piece fits: after {turn} {count(b)} fit",
          "none fits", "any side", st, [M.MIDDLE, turn], [dict(note=["None fits"], **swap()), dict(note=["Turn E until a piece fits"], **fit_marks(a)), dict(note=["Now " + words[count(b)].lower()], **fit_marks(b))],
          s=38, wide=30, cheat=0, **kw)
    one("broken", "In the middle of the sequence, after R2 U2 R2, the corners and the middle pieces look mixed up", M.run("R2 U2 R2", M.run(M.inverse(M.MIDDLE))), title="in the middle of it", sub="after R2 U2 R2: keep going")
    # advanced
    st = M.run(M.inverse(M.SWAP_ACROSS))
    st = find(lambda s: not s.pairs(), M.run("y", st), (M.SWAP, "U"))
    assert len(M.Solver(M.run(M.SWAP_ACROSS, st)).pairs()) == 4
    chain("adv-across", f"No side of the top layer has a pair. After {M.SWAP_ACROSS} each side has one", "no pair: in one go", "from any side", st, [M.SWAP_ACROSS],
          [dict(note=["No pair"], arrows=[((p_("UFL"), UP), (p_("UBR"), UP), True)]), dict(note=["Four pairs"])], show=corners, cheat=0, **kw)
    st = M.run(M.inverse(M.CIRCLE))
    chain("adv-circle", f"Only the middle piece at the back left fits. Arrows show the other three going round. After {M.CIRCLE} the cube is solved", "one fits: in one go", "hold it at the back left",
          st, [M.CIRCLE], [dict(note=["One fits"], arrows=[(at(a, n), at(b, m), False) for a, n, b, m in ((BR, RIGHT, FR, RIGHT), (FR, FRONT, FL, FRONT), (FL, LEFT, BR, BACK))], **fit_marks(st)), dict(note=["Solved"])], cheat=0, **kw)
    # why a piece can look flipped
    for k, m, note in ((1, "E", ["Back right", "Blue: on the right", "Red: at the back"]), (2, "R2", ["Back right", "Red: on the right", "Blue: at the back"])):
        piece = lambda s, p, n: M.colours(s, p) == {"blue", "red"}
        chain(f"why-{k}", f"The blue and red middle piece goes from the front right to the back right with {m}. " + ". ".join(note), f"with {m}", "to the back right", M.SOLVED, [m],
              [dict(pink=ring[FR], note=["Front right"]), dict(pink=ring[BR], note=note)], show=piece)


def around():
    """All orders of the middle pieces, the corners solved, as often turned as can be."""
    seen = {M.SOLVED}
    todo = [M.SOLVED]
    while todo:
        st = todo.pop(0)
        yield st
        for m in ("E", M.MIDDLE, f"y {M.MIDDLE} y'"):
            q = M.run(m, st)
            if q not in seen:
                seen.add(q)
                todo.append(q)


def best_of(st): return max(len(M.Solver(M.run(e, st)).fitting()) for e in ("E", "E2", "E'", "y y'"))


def fig_icon():
    f = Fig(64, 64, "2x2x3")
    for n in VIEW:
        f.p.append(f'<polygon points="{pts(side(n, 0), 32, 32, 12.4)}" fill="#26262a"/>')
        for p in M.PLACES:
            if (p, n) in M.IDX:
                f.p.append(f'<polygon points="{pts(tile(p, n, 0, .06), 32, 32, 12.4)}" fill="{HEX[M.col(M.SOLVED, p, n)]}"/>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="2x2x3">\n' + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "bw"), exist_ok=True)
    fig_notation()
    fig_goals()
    fig_step1()
    fig_step2()
    fig_step3()
    fig_icon()
