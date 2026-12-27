"""Draw the pictures for the 2x2 guide into img/*.svg, from model.py states.

Run:  python3 figures.py
The look is that of the 3x3 guide's figures.py. Each SVG carries its own light/dark colours, so it works as a plain
<img>. Cube views are from the front, right and above (U, F and R). Pieces that moved get a thick outline; the piece the
reader tracks, or the stickers to compare, get an orange one. Grey pieces don't matter for that step.
"""
import json
import math
import os

import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#26262a}
.hot{stroke:#1f1f1c;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0d0d0f}.hot{stroke:#ecebe6}
.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
HEX = {"yellow": "#f2d21b", "white": "#f4f4f0", "blue": "#2f7fd0", "green": "#2fa35f",
       "red": "#d8312c", "orange": "#f08236", "grey": "#c9c7c0"}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
HIDDEN = {"left": (-1, 0, 0), "back": (0, 0, -1), "bottom": (0, -1, 0)}
SHADOW_D = 2.2          # how far out a shadow face floats: just clear of the cube (half its width is 1)
LOOK = json.load(open(os.path.join(HERE, "look.json")))     # the shape of the real cube's pieces
C30, S30 = math.cos(math.radians(30)), 0.5
CORNERS = list(M.SOLVED)
pos = M.pos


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


def rounded(a, b, inset=0):
    """The side of a piece, straight on, as points; a, b = +-1 say on which side of the middle it is. One big round at the
    middle, small ones outside, as on the real cube. inset: that much smaller all round. The side is 1 long."""
    out = []
    for ca, cb, r, t0, k in ((0, 0, LOOK["round"], 180, 9), (1, 0, 0.05, 270, 3), (1, 1, LOOK["outer_edge"], 0, 3), (0, 1, 0.05, 90, 3)):
        r = max(r - inset, 0.012)
        x, y = (1 - inset - r if c else inset + r for c in (ca, cb))
        for j in range(k + 1):
            t = math.radians(t0 + 90 * j / k)
            out.append((a * (x + r * math.cos(t)), b * (y + r * math.sin(t))))
    return out


def tile(p, n, d=0, inset=0):
    """The same on face n of the corner p, in the cube's space; d: how far out the face floats."""
    i = axis(n)
    j, k = (q for q in range(3) if q != i)
    at = lambda a, b: tuple({i: n[i] * (1 + d), j: a, k: b}[q] for q in range(3))
    return [at(a, b) for a, b in rounded(p[j], p[k], inset)]


def axis(n):
    return next(i for i in range(3) if n[i])


def axes(n):
    return [tuple(1 if k == j else 0 for k in range(3)) for j in range(3) if n[j] == 0]


def on(p, n):
    return p[axis(n)] == n[axis(n)]


def fill(st, p, n, show):
    return HEX[M.col(st, p, n)] if show is None or show(st, p) else HEX["grey"]


def cube(f, st, ox, oy, s=52, hot=(), track=(), marks=(), show=None, shadows=()):
    """show(st, p) -> True if the corner at p is in colour (else grey). marks: (corner, face normal) of single stickers to
    outline in orange. shadows: names of HIDDEN; such a face floats beside the cube, seen through it."""
    faces = [(HIDDEN[k], SHADOW_D, k) for k in shadows] + [(n, 0, None) for n in VIEW]
    for n, d, name in faces:
        u, v = axes(n)
        f.p.append(f'<polygon points="{pts(quad(tuple((1 + d) * k for k in n), u, v, 1), ox, oy, s)}" class="body"/>')
        for p in CORNERS:
            if on(p, n):
                f.p.append(f'<polygon points="{pts(tile(p, n, d, 0.012), ox, oy, s)}" fill="{fill(st, p, n, show)}" '
                           f'class="ln" stroke-width="1"/>')
        if name:
            x, y = proj(tuple((1 + d) * k for k in n), ox, oy, s)
            dx, dy = {"left": (0.5, 1.35), "back": (-0.5, 1.35), "bottom": (-1.2, 0.95)}[name]
            f.text(x + dx * s, y + dy * s, name, 13, cls="muted")
    lines = [(p, n, d, "hot", 4) for p in hot for n, d, k in faces if on(p, n) and not k]
    seen = [(p, n, d) for p in track for n, d, _ in faces if on(p, n)]
    seen += [(p, n, d) for p, n in marks for m, d, _ in faces if m == n]
    lines += [(*t, "ln", 8) for t in seen] + [(*t, "track", 4.5) for t in seen]
    for p, n, d, cls, w in lines:
        f.p.append(f'<polygon points="{pts(tile(p, n, d, 0.04), ox, oy, s)}" class="{cls}" fill="none" '
                   f'stroke-width="{w}" stroke-linejoin="round"/>')


def front(f, x, y, s, size=13):
    f.text(x - s * C30 - 22, y + 1.75 * s, "front", size, cls="muted")


def top(f, st, x, y, c=48, good=(), show=None, below=True, pale=()):
    """The top from above, its middle at x, y: the top face, round it the top row of each side folded out, and round that
    (below) the row of the first layer, which the corners are compared with. good: corners in their places, ticked. pale:
    corners whose top is pale, so that an arrow on it can be read."""
    g, gap = 0.34 * c, 4
    f.p.append(f'<rect x="{x - 0.2 * c:.1f}" y="{y - 0.2 * c:.1f}" width="{0.4 * c:.1f}" height="{0.4 * c:.1f}" class="body"/>')     # the hole
    for p in [q for q in CORNERS if q[1] == 1]:
        cx, cy = x + p[0] * c / 2, y + p[2] * c / 2
        rect = lambda a, b, w, h, col, r: f.p.append(
            f'<rect x="{a - w / 2:.1f}" y="{b - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{col}" class="ln" stroke-width="1.1"/>')
        shape = lambda inset: " ".join(f"{x + u * c:.1f},{y + v * c:.1f}" for u, v in rounded(p[0], p[2], inset))
        face = lambda col: f.p.append(f'<polygon points="{shape(1.5 / c)}" fill="{col}" class="ln" stroke-width="1.1"/>')
        face(fill(st, p, (0, 1, 0), show))
        if p in pale:
            face('#fff" fill-opacity="0.72')
        for n in ((p[0], 0, 0), (0, 0, p[2])):
            for k, q in enumerate([p, (p[0], -1, p[2])][:2 if below else 1]):
                r = c / 2 + gap + g / 2 + k * (g + gap + 3)
                a, b = cx + n[0] * r, cy + n[2] * r
                rect(a, b, g if n[0] else c - 3, g if n[2] else c - 3, fill(st, q, n, show), 2)
        if p in good:
            for cls, w in (("ln", 8), ("track", 4.5)):
                f.p.append(f'<polygon points="{shape(1 / c)}" stroke-linejoin="round" '
                           f'class="{cls}" fill="none" stroke-width="{w}"/>')
        if p in good:
            k = c / 48
            d = f"M{cx - 11 * k:.1f},{cy + 1 * k:.1f} l{8 * k:.1f},{9 * k:.1f} l{14 * k:.1f},{-18 * k:.1f}"
            f.p.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{10 * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                       f'<path d="{d}" fill="none" stroke="#1f1f1c" stroke-width="{5 * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    f.text(x, y + half(c, below) + 16, "front", 12, cls="muted")


def half(c, below=True):
    """From the middle of top() to its edge."""
    return c + (2 * (0.34 * c + 4) + 3 if below else 0.34 * c + 4)


def corner_arrows(f, seq, x, y, c):
    """Arrows on a top view: where each corner goes that moves."""
    st = M.run(seq)
    for b in [pos(k) for k in M.TOP]:
        a = st[b][0]
        if a == b:
            continue
        (ax, ay), (bx, by) = ((x + q[0] * c / 2, y + q[2] * c / 2) for q in (a, b))
        t = math.atan2(by - ay, bx - ax)
        mx, my = (ax + bx) / 2 - x, (ay + by) / 2 - y           # a little outwards, so that they don't meet
        if math.hypot(mx, my) < 1:                              # the long one, across: away from the corner that stays
            mx, my = -1, -1
        out = 0.13 * c / math.hypot(mx, my)
        ax, ay, bx, by = ax + mx * out, ay + my * out, bx + mx * out, by + my * out
        u, a0, a1 = c / 60, 0.08 * c, 0.1 * c
        sx, sy, ex, ey = ax + a0 * math.cos(t), ay + a0 * math.sin(t), bx - a1 * math.cos(t), by - a1 * math.sin(t)
        line = f"M{sx:.1f},{sy:.1f} L{ex - 12 * u * math.cos(t):.1f},{ey - 12 * u * math.sin(t):.1f}"
        head = " L".join(f"{ex + r * u * math.cos(t + d):.1f},{ey + r * u * math.sin(t + d):.1f}" for r, d in ((0, 0), (21, 2.6), (21, -2.6)))
        f.p.append(f'<path d="{line}" stroke="#fff" stroke-width="{11 * u:.1f}" stroke-linecap="round"/>'
                   f'<path d="M{head} Z" fill="#fff" stroke="#fff" stroke-width="{6 * u:.1f}" stroke-linejoin="round"/>'
                   f'<path d="{line}" stroke="#1f1f1c" stroke-width="{6 * u:.1f}" stroke-linecap="round"/><path d="M{head} Z" fill="#1f1f1c"/>')


def swap_arrow(f, a, b, u):
    """One arrow with a head at each end, from point a to point b: these two change places. u: its size."""
    t = math.atan2(b[1] - a[1], b[0] - a[0])
    at = lambda p, r, d: f"{p[0] + r * u * math.cos(t + d):.1f},{p[1] + r * u * math.sin(t + d):.1f}"
    line = f"M{at(a, 12, 0)} L{at(b, -12, 0)}"
    heads = [f"M{at(b, 0, 0)} L{at(b, 21, 2.6)} L{at(b, 21, -2.6)} Z", f"M{at(a, 0, 0)} L{at(a, 21, math.pi + 2.6)} L{at(a, 21, math.pi - 2.6)} Z"]
    f.p.append(f'<path d="{line}" stroke="#fff" stroke-width="{11 * u:.1f}"/>'
               + "".join(f'<path d="{h}" fill="#fff" stroke="#fff" stroke-width="{6 * u:.1f}" stroke-linejoin="round"/>' for h in heads)
               + f'<path d="{line}" stroke="#1f1f1c" stroke-width="{6 * u:.1f}"/>' + "".join(f'<path d="{h}" fill="#1f1f1c"/>' for h in heads))


def beside(f, x, y, label):
    """The moves above an arrow at (x, y), between the two cubes: lines of three or four turns, as even as can be."""
    if "×" in label:                                    # "(R' D' R D) ×2, twice": the group in one line
        a, b = label.split(") ")
        lines, size = [a + ")", b], 16
    elif " | " in label:
        lines, size = label.split(" | "), 18
    else:
        turns, size = label.split(" "), 19
        k = -(-len(turns) // 4)
        sizes = [len(turns) // k + (i < len(turns) % k) for i in range(k)]
        lines = [" ".join(turns[sum(sizes[:i]):sum(sizes[:i + 1])]) for i in range(k)]
        assert " ".join(lines) == label
    y += max(0, 11 * (len(lines) - 2))
    for k, line in enumerate(lines):
        f.text(x, y - 18 - 23 * (len(lines) - 1 - k), line, size, True, mono=True)
    f.arrow(x - 26, y, x + 26)


def room(shadows, s):
    """How far a cube with these shadow faces goes from its middle: left, right, up, down."""
    w, far = 2 * C30 * s, (2 + SHADOW_D) * C30 * s
    return (far if "left" in shadows else w, far if "back" in shadows else w,
            ((1 + SHADOW_D) / 2 + 1.5) * s if {"left", "back"} & set(shadows) else 2 * s,
            (2 + SHADOW_D) * s if "bottom" in shadows else 2 * s)


def case(name, label, title, sub, st0, seq, show, track, moves=None, marks=((), ()), shadows=((), ()), s=50, over=None):
    """Before -> moves -> after. track(st) -> the corners to follow. over(fig, x, y, s): draws on the before picture."""
    st1 = M.run(seq, st0)
    a, b = room(shadows[0], s), room(shadows[1], s)
    w = max(560, 48 + a[0] + a[1] + 116 + b[0] + b[1] + 30)
    spare = (w - (a[0] + a[1] + b[0] + b[1] + 116 + 78)) / 2
    x0 = 48 + spare + a[0]
    mid = x0 + a[1] + 58
    x1 = mid + 58 + b[0]
    y = 66 + max(a[2], b[2])
    f = Fig(round(w), round(y + max(a[3], b[3]) + 12), label)
    f.text(w / 2, 30, title, 18, True)
    f.text(w / 2, 51, sub, 14, cls="muted")
    t0, t1 = (() if m else track(st) for m, st in zip(marks, (st0, st1)))
    cube(f, st0, x0, y, s, track=t0, marks=marks[0], show=show, shadows=shadows[0])
    if over:
        over(f, x0, y, s)
    hot = {p for p in CORNERS if st0[p] != st1[p] and show(st1, p)} - set(track(st1))
    cube(f, st1, x1, y, s, hot=hot, track=t1, marks=marks[1], show=show, shadows=shadows[1])
    beside(f, mid, y + 8, moves or seq)
    front(f, x0, y, s)
    f.save(name)
    # the cheat sheet's copy: tighter, bigger text, the moves below
    s = 40
    a, b = room(shadows[0], s), room(shadows[1], s)
    x0, y = 34 + a[0], 40 + max(a[2], b[2])
    x1 = x0 + a[1] + 44 + b[0]
    g = Fig(round(x1 + b[1] + 6), round(y + max(a[3], b[3]) + 36), label)
    g.text(g.w / 2, 24, title, 21, True)
    cube(g, st0, x0, y, s, track=t0, marks=marks[0], show=show, shadows=shadows[0])
    if over:
        over(g, x0, y, s)
    cube(g, st1, x1, y, s, hot=hot, track=t1, marks=marks[1], show=show, shadows=shadows[1])
    g.arrow(x0 + a[1] + 6, y, x0 + a[1] + 38)
    front(g, x0, y, s)
    g.text(g.w / 2, g.h - 8, moves or seq, 23, True, mono=True)
    g.save("cheat-" + name)


def one(name, label, st, show=None, s=60, title=None, sub=None, foot=None, **kw):
    """One cube alone, w 360."""
    up = 58 if title else 14
    bottom = room(kw.get("shadows", ()), s)[3]
    f = Fig(360, round(up + 2 * s + bottom + 12 + (30 if foot else 0)), label)
    if title:
        f.text(180, 26, title, 18, True)
        f.text(180, 47, sub, 14, cls="muted")
    cube(f, st, 180, up + 2 * s, s, show=show, **kw)
    front(f, 180, up + 2 * s, s)
    if foot:
        f.text(180, f.h - 10, foot, 15, True)
    f.save(name)


# ---- states -------------------------------------------------------------------------------------
WHITE_UP = M.run("z2")                                  # white on top, blue in front, orange on the right
NEXT = M.colours(WHITE_UP, pos("UFR"))                  # the corner that goes in beside the first one
FIRST = M.colours(WHITE_UP, pos("UFL"))
where = lambda st, cols: next(p for p in CORNERS if M.colours(st, p) == cols)
faces_of = lambda p: [tuple(p[i] if k == i else 0 for k in range(3)) for i in range(3)]
mark = lambda st, p, colour: next((p, n) for n in faces_of(p) if M.col(st, p, n) == colour)
white = lambda st, p: "white" in M.colours(st, p)
YELLOW = M.yellow_ways()                                # yellow on top, the first layer done


def right(st):
    s = M.Solver(st)
    return {k for k in M.TOP if s.in_place(k)}


def up(st):
    return {k for k in M.TOP if M.col(st, pos(k), (0, 1, 0)) == "yellow"}


def pick(test):
    return next(st for st in sorted(YELLOW, key=lambda s: str(sorted(s.items()))) if test(st))


# ---- the pictures -------------------------------------------------------------------------------
def cell(i, n, cols, w, h):
    row = i // cols
    in_row = min(cols, n - row * cols)
    return w // 2 + w * (i % cols) + w * (cols - in_row) / 2, h * row


def fig_notation(cols, name):
    """cols = cubes per row (2 for phones, 4 for wide screens)."""
    items = [("U", "top"), ("D", "bottom"), ("R", "right"), ("L", "left"), ("F", "front"), ("B", "back"), ("y", "whole cube, like U")]
    f = Fig(225 * cols, 230 * -(-7 // cols) + 10, "The moves. Each small cube shows the layer that turns in colour and arrows for "
            "where its stickers go: U, D, R, L, F, B, then y (whole cube, like U)")
    s = 38
    for i, (mv, sub) in enumerate(items):
        x, y = cell(i, 7, cols, 225, 230)
        y += 148
        f.text(x, y - 108, mv, 24, True)
        f.text(x, y - 86, sub, 13, cls="muted")
        whole = mv in M.m3.WHOLE
        ax, sg = (M.m3.WHOLE if whole else M.m3.FACES)[mv]
        cube(f, M.SOLVED, x, y, s, show=lambda st, p: whole or p[ax] == sg)
        w = [-sg if k == ax else 0 for k in range(3)]
        for n in VIEW:
            if n[ax]:
                continue
            c = [n[k] + (0 if whole or k != ax else 0.5 * sg) for k in range(3)]
            v = (w[1] * n[2] - w[2] * n[1], w[2] * n[0] - w[0] * n[2], w[0] * n[1] - w[1] * n[0])
            a, b = (proj([c[k] + q * 0.7 * v[k] for k in range(3)], x, y, s) for q in (-1, 1))
            t = math.atan2(b[1] - a[1], b[0] - a[0])
            line = f"M{a[0]:.1f},{a[1]:.1f} L{b[0] - 6 * math.cos(t):.1f},{b[1] - 6 * math.sin(t):.1f}"
            head = " L".join(f"{b[0] + r * math.cos(t + d):.1f},{b[1] + r * math.sin(t + d):.1f}" for r, d in ((0, 0), (12, 2.6), (12, -2.6)))
            f.p.append(f'<path d="{line}" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                       f'<path d="M{head} Z" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>'
                       f'<path d="{line}" stroke="#1f1f1c" stroke-width="3.6" stroke-linecap="round"/><path d="M{head} Z" fill="#1f1f1c"/>')
    f.save(name)


PLACES_GOAL = pick(lambda st: len(right(st)) == 4 and up(st) == {"UBR", "UBL"})


def fig_goals():
    one("white-goal.svg", "The goal of Step 1: white on top, the top row of each side in one colour. The other corners are grey",
        WHITE_UP, show=white)
    one("places-goal.svg", "The goal of Step 2: every top corner above the bottom corner with the same two colours. The two in front show yellow on a side",
        PLACES_GOAL)
    one("twist-goal.svg", "The goal of Step 3: the cube solved, yellow on top, blue in front, red on the right", M.SOLVED)
    for cols, name in ((2, "steps.svg"), (3, "steps-wide.svg")):
        f = Fig(210 * cols, 215 * -(-3 // cols) + 10, "The three goals: 1 the first layer, the white one, on top; 2 the cube turned over, the yellow "
                "corners in their places; 3 the yellow corners oriented: solved")
        for i, (lb, st, show) in enumerate((("1. white corners", WHITE_UP, white), ("2. to their places", PLACES_GOAL, None),
                                            ("3. orient them", M.SOLVED, None))):
            x, y = cell(i, 3, cols, 210, 215)
            f.text(x, y + 30, lb, 16, True)
            cube(f, st, x, y + 128, 41, show=show)
            front(f, x, y + 128, 41, 12)
        f.save(name)


def fig_step1():
    one("first.svg", "The first corner, outlined in orange, at the top front left: white on top, blue in front. All other corners are grey",
        WHITE_UP, show=lambda st, p: p == pos("UFL"), track=(pos("UFL"),))
    both = lambda st, p: M.colours(st, p) in (FIRST, NEXT)              # the done corner beside it, and the one that goes in
    track = lambda st: (where(st, NEXT),)
    before = lambda seq: M.run(M.inverse(seq), WHITE_UP)
    # the rule: the same colour in front
    seq = next(q for q in (M.WHITE_FRONT, M.WHITE_RIGHT) if mark(before(q), pos("DFR"), "blue")[1] in VIEW)
    st = before(seq)
    m = lambda s: (mark(s, pos("UFL"), "blue"), mark(s, where(s, NEXT), "blue"))
    case("next.svg", "The done corner at the top front left has blue in front. The other corner with white and blue is at the bottom front "
         f"right. After {seq} it is beside the first one, and the two front stickers, outlined in orange, are both blue",
         "which corner is next?", "white, and the front colour of the done corner", st, seq, both, track, marks=(m(st), m(WHITE_UP)))
    for i, (q, t) in enumerate(((M.WHITE_FRONT, "white facing front"), (M.WHITE_RIGHT, "white facing right"))):
        st = before(q)
        assert where(st, NEXT) == pos("DFR") and mark(st, pos("DFR"), "white")[1] == ((0, 0, 1), (1, 0, 0))[i]
        case(f"corner-{i + 1}.svg", f"The next corner at the bottom front right, {t}. After {q} it is in its place at the top front right",
             t, "below its place", st, q, both, track)
    st = next(s for s in (before(f"{M.WHITE_DOWN} {q}") for q in (M.WHITE_FRONT, M.WHITE_RIGHT)) if mark(s, where(s, NEXT), "white")[1] == (0, -1, 0))
    assert where(st, NEXT) == where(M.run(M.WHITE_DOWN, st), NEXT) == pos("DFR")
    case("corner-3.svg", f"The next corner at the bottom front right, white facing down; the bottom floats under the cube as its shadow face. After {M.WHITE_DOWN} "
         "it is still there, and white faces a side", "white facing down", "turn it first", st, M.WHITE_DOWN, both, track, shadows=(("bottom",), ()))
    st = M.run(M.TWIST, WHITE_UP)
    st = st if where(st, FIRST) == pos("UFL") else None
    after = where(M.run(M.TAKE_DOWN, st), NEXT)
    assert where(st, NEXT) == pos("UFR") and after[1] == -1
    hidden = tuple(k for k, n in HIDDEN.items() if on(after, n))
    case("corner-4.svg", f"The next corner on top but turned the wrong way. After {M.TAKE_DOWN} it is on the bottom; hidden faces float beside the cube",
         "on top, but wrong", "take it down first", st, M.TAKE_DOWN, both, track, shadows=((), hidden))


def fig_step2():
    column = lambda st, p: p in (pos("UFR"), pos("DFR"))
    turned = lambda st: mark(st, pos("UFR"), "yellow")[1] == (0, 0, 1)
    for i, (test, title, sub, foot) in enumerate((
            (lambda st: "UFR" in right(st), "in its place", "also when it is turned like here", "red, blue = red, blue"),
            (lambda st: M.colours(st, pos("UFR")) == {"yellow", "red", "green"}, "not in its place", "only one colour is the same", "red, green ≠ red, blue"))):
        st = pick(lambda s: turned(s) and test(s))
        marks = [mark(st, pos(k), c) for k in ("UFR", "DFR") for c in sorted(M.colours(st, pos(k)) - {"yellow", "white"})]
        one(f"compare-{i + 1}.svg", f"The top front right corner and the one below it, {title}. Without yellow and white, the outlined colours are: {foot}. "
            "The bottom floats under the cube as its shadow face", st, show=column, marks=marks, shadows=("bottom",), title=title, sub=sub, foot=foot, s=52)
    flat = lambda want: pick(lambda st: len(up(st)) == 4 and right(st) == want)
    for i, (want, title, sub) in enumerate(((set(), "none", "turn U, count again"),
                                            ({"UBL"}, "one", "go to 2c"),
                                            ({"UFR", "UBR"}, "two, side by side", "go to 2d"),
                                            ({"UFL", "UBR"}, "two, across from each other", "go to 2e"))):
        f = Fig(360, 330, f"The top from above, with the sides folded out: {title} in place. The corners in their places have a tick")
        f.text(180, 26, title, 18, True)
        f.text(180, 47, sub, 14, cls="muted")
        top(f, flat(want), 180, 182, 66, good=[pos(k) for k in want])
        f.save(f"count-{i}.svg")
    once, twice = M.CYCLE, f"{M.CYCLE} {M.CYCLE}"
    a, b = "U R U' L'", "U R' U' L"                      # the sequence in two lines
    before = lambda seq: M.run(M.inverse(seq), PLACES_GOAL)
    for name, title, sub, cheat, st, seq, rows, small in (
            ("cycle-1.svg", "one in its place, front right", "here once is enough", "one: do it once", before(once), once, ["U R U'", "L' U R'", "U' L"], [once]),
            ("cycle-2.svg", "the other way round", "the same sequence twice", "the other way round: twice", before(twice), twice,
             ["U R U'", "L' U R'", "U' L", "×2"], [f"({once}) ×2"]),
            ("beside.svg", "two side by side", "the swapped two at the left", "two side by side", before(M.SWAP_LEFT), M.SWAP_LEFT, [a, b, "U2", a, b, "U'"],
             [f"{once} U2", f"{once} U'"]),
            ("across.svg", "two across from each other", "from any side; then U until it fits", "two across", before(M.SWAP_ACROSS), M.SWAP_ACROSS,
             [a, b, "U'", a, b], [f"{once} U'", once])):
        assert "".join(rows).replace(" ", "").replace("×2", "") * (2 if rows[-1] == "×2" else 1) == seq.replace(" ", "")
        end, c = M.run(seq, st), 60
        moving = [pos(k) for k in M.TOP if k not in right(st)]
        assert len(right(st)) + len(moving) == 4 == len(right(end))
        h = half(c)
        f = Fig(560, round(66 + 2 * h + 24), f"The top from above, with the sides folded out, before and after {seq}. Ticked corners are in their places: "
                f"{len(right(st))} before, 4 after. Arrows show where the others go")
        f.text(280, 30, title, 18, True)
        f.text(280, 51, sub, 14, cls="muted")
        y = 66 + h

        def arrows(g, x, y, c):
            if len(moving) == 3:
                corner_arrows(g, seq, x, y, c)
            else:
                p, q = moving
                reach = 0.36 if p[0] == q[0] else 0.3
                at = lambda p: (x + 2 * reach * p[0] * c if p[0] != q[0] else x + p[0] * c / 2, y + 2 * reach * p[2] * c)
                swap_arrow(g, at(p), at(q), c / 63)
        for x, s in ((14 + h, st), (546 - h, end)):
            top(f, s, x, y, c, good=[pos(k) for k in right(s)], pale=moving if s is st else ())
        arrows(f, 14 + h, y, c)
        size = 19 if len(rows) < 5 else 16
        y0 = y + 14 * (len(rows) - 3) / 1.3                     # the lines in the middle, the arrow below them
        for k, row in enumerate(rows):
            f.text(280, y0 - 12 - (size + 4) * (len(rows) - 1 - k), row, size, True, mono=True)
        f.arrow(254, round(y0 + 6), 306)
        f.save(name)
        g = Fig(310, round(38 + 2 * h + 34 + 22 * len(small)), f.label)       # the cheat sheet's: only the before picture, with its arrows
        g.text(155, 24, cheat, 21, True)
        top(g, st, 155, 38 + h, c, good=[pos(k) for k in right(st)], pale=moving)
        arrows(g, 155, 38 + h, c)
        for k, row in enumerate(small):
            g.text(155, g.h - 8 - 22 * (len(small) - 1 - k), row, 23 if seq == once else 20, True, mono=True)
        g.save("cheat-" + name)


def fig_step3():
    upper = lambda st, p: p[1] == 1
    for i, (n, title, sub, moves) in enumerate(((1, "yellow on the right", "do it once", "(R' D' R D) ×2"),
                                                (2, "yellow in front", "do it twice", "(R' D' R D) ×2, twice"))):
        seq = " ".join([M.TWIST] * n)
        st = M.run(M.inverse(seq))
        assert mark(st, pos("UFR"), "yellow")[1] == ((1, 0, 0), (0, 0, 1))[i]
        case(f"twist-{i + 1}.svg", f"The top front right corner has {title}. After (R' D' R D) x2{', twice,' if n == 2 else ''} yellow is on top; the other "
             "top corners stay", title, sub, st, seq, upper, lambda s: (pos("UFR"),), moves=moves)
    st = M.run(M.TWIST, pick(lambda s: len(right(s)) == 4 and up(s) == {"UBR", "UBL"} and mark(s, pos("UFR"), "yellow")[1] == (1, 0, 0)))
    assert up(st) == {"UFR", "UBR", "UBL"}
    one("twist-mess.svg", "The front right corner is oriented, the front left one not yet. The first layer, the white one, now at the bottom, looks broken; its moved corners are outlined",
        st, track=[p for p in CORNERS if p[1] == -1 and st[p] != M.SOLVED[p]], title="between two corners", sub="the first layer looks broken: keep going")


def fig_swap():
    """Advanced: the two corners in front change places."""
    seq, two = M.SWAP_FRONT, (pos("UFL"), pos("UFR"))
    st = M.run(M.inverse(seq))
    assert right(st) == {"UBR", "UBL"} and len(up(st)) == 4
    arrow = lambda f, x, y, s: swap_arrow(f, proj((-0.72, 1, 0.5), x, y, s), proj((0.72, 1, 0.5), x, y, s), s / 62)
    case("swap.svg", f"The two top corners in front are swapped: an arrow with two heads goes between them. After {seq} both are in their places. The left "
         "side floats beside the cube as its shadow face", "swap the two in front", "nothing else changes", st, seq, lambda st, p: True, lambda s: two,
         shadows=(("left",), ("left",)), over=arrow)
    f = Fig(360, 330, "The top from above, with the sides folded out: the two corners at the back have a tick. An arrow with two heads between the two in front")
    f.text(180, 26, "two side by side", 18, True)
    f.text(180, 47, "hold them at the back", 14, cls="muted")
    top(f, st, 180, 182, 66, good=[pos("UBR"), pos("UBL")], pale=two)
    swap_arrow(f, (180 - 48, 182 + 33), (180 + 48, 182 + 33), 1.05)
    f.save("swap-hold.svg")
    then = f"{seq} U"
    st = pick(lambda s: len(up(s)) == 4 and right(s) == {"UFL", "UBR"} and right(M.run(then, s)) == {"UBL", "UFL"})
    c = 60
    h = half(c)
    f = Fig(560, round(66 + 2 * h + 24), f"The top from above, before and after {then}. Before, two corners across from each other have a tick; after, two "
            "side by side, at the left")
    f.text(280, 30, "two across from each other", 18, True)
    f.text(280, 51, "once from any side, then turn U: two side by side", 14, cls="muted")
    y = 66 + h
    for x, s in ((14 + h, st), (546 - h, M.run(then, st))):
        top(f, s, x, y, c, good=[pos(k) for k in right(s)])
    beside(f, 280, y + 6, "R' F R' | B2 R F' | R' B2 | R2 U'")
    f.text(280, y + 6 + 22 + 28, "then U", 16, True)
    f.save("swap-across.svg")


def fig_icon():
    f = Fig(64, 64, "2x2")
    for n in VIEW:
        u, v = axes(n)
        f.p.append(f'<polygon points="{pts(quad(n, u, v, 1), 32, 32, 15.5)}" fill="#26262a"/>')
        for p in CORNERS:
            if on(p, n):
                c = tuple(0.5 * p[i] + 0.5 * n[i] for i in range(3))
                f.p.append(f'<polygon points="{pts(quad(c, u, v, 0.43), 32, 32, 15.5)}" fill="{HEX[M.col(M.SOLVED, p, n)]}"/>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="2x2">\n' + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_notation(2, "notation.svg")
    fig_notation(4, "notation-wide.svg")
    fig_goals()
    fig_step1()
    fig_step2()
    fig_step3()
    fig_swap()
    fig_icon()
