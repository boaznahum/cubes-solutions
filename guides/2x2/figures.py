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
PURPLE, EDGE = "#8f35e6", "#ffffff"      # the arrows on a cube: purple with a white edge, as in the apps (Boaz, 2026-12-28)
PINK, CYAN = "#ff2bd1", "#19c8f5"       # the numbers' pictures (#285): a place of the piece, and its home, as in the Bandaged 3x3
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
    """show gives True (its own colours), False (grey), or {side: colour name} for a corner that isn't on the cube."""
    c = show is None or show(st, p)
    if isinstance(c, dict):
        return HEX[c.get(n, "grey")]
    return HEX[M.col(st, p, n)] if c else HEX["grey"]


def cube(f, st, ox, oy, s=52, hot=(), track=(), marks=(), show=None, shadows=(), small=13):
    """small: the size of the shadow faces' names. show(st, p) -> True if the corner at p is in colour (else grey). marks: (corner, face normal) of single stickers to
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
            f.text(x + dx * s - (1.8 if name == "bottom" else 0) * (small - 13), y + dy * s + 0.8 * (small - 13), name, small, cls="muted")
    lines = [(p, n, d, "hot", 4) for p in hot for n, d, k in faces if on(p, n) and not k]
    seen = [(p, n, d) for p in track for n, d, _ in faces if on(p, n)]
    seen += [(p, n, d) for p, n in marks for m, d, _ in faces if m == n]
    lines += [(*t, "ln", 8) for t in seen] + [(*t, "track", 4.5) for t in seen]
    for p, n, d, cls, w in lines:
        f.p.append(f'<polygon points="{pts(tile(p, n, d, 0.04), ox, oy, s)}" class="{cls}" fill="none" '
                   f'stroke-width="{w}" stroke-linejoin="round"/>')


def front(f, x, y, s, size=13):
    f.text(x - s * C30 - 22 - 0.6 * (size - 13), y + 1.75 * s + 0.7 * (size - 13), "front", size, cls="muted")


def ticks(f, places, x, y, s):
    """An orange outline and a tick on the top of each corner in places: it is in its place."""
    for p in places:
        for cls, w in (("ln", 8), ("track", 4.5)):
            f.p.append(f'<polygon points="{pts(tile(p, (0, 1, 0), 0, 0.04), x, y, s)}" class="{cls}" fill="none" stroke-width="{w}" stroke-linejoin="round"/>')
        cx, cy = proj((0.52 * p[0], 1, 0.52 * p[2]), x, y, s)
        k = s / 60
        d = f"M{cx - 13 * k:.1f},{cy + 0.5 * k:.1f} l{9 * k:.1f},{8 * k:.1f} l{17 * k:.1f},{-17 * k:.1f}"
        for col, w in (("#fff", 11), ("#1f1f1c", 5.5)):
            f.p.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def purple(f, line, heads, w, edge):
    """An arrow on a cube: its line and its heads (paths), w wide, with a white edge of that width all round."""
    for col, more in ((EDGE, 2 * edge), (PURPLE, 0)):
        f.p.append(f'<path d="{line}" fill="none" stroke="{col}" stroke-width="{w + more:.1f}" stroke-linecap="round"/>'
                   + "".join(f'<path d="{h}" fill="{col}" stroke="{col}" stroke-width="{1 + more:.1f}" stroke-linejoin="round"/>' for h in heads))


def corner_arrows(f, seq, x, y, s):
    """Arrows on the top of the cube: where each top corner goes that moves; two that change places get one arrow."""
    st = M.run(seq)
    go = [(st[b][0], b) for b in map(pos, M.TOP) if st[b][0] != b]
    if len(go) == 2:
        a, b = go[0]
        return swap_arrow(f, *(proj((0.62 * p[0], 1, 0.62 * p[2]), x, y, s) for p in (a, b)), s / 62)
    for a, b in go:
        mx, mz = (a[0] + b[0]) / 2, (a[2] + b[2]) / 2           # a little outwards, so that they don't meet
        if not (mx or mz):                                      # the long one, across: away from the corner that stays
            mx, mz = 0, 0
        out = 0.3 if mx or mz else 0
        at = lambda t: proj((0.5 * (a[0] + t * (b[0] - a[0])) + mx * out, 1, 0.5 * (a[2] + t * (b[2] - a[2])) + mz * out), x, y, s)
        (ax, ay), (bx, by) = at(0.06), at(0.94)
        t, u = math.atan2(by - ay, bx - ax), s / 62
        line = f"M{ax:.1f},{ay:.1f} L{bx - 12 * u * math.cos(t):.1f},{by - 12 * u * math.sin(t):.1f}"
        head = " L".join(f"{bx + r * u * math.cos(t + d):.1f},{by + r * u * math.sin(t + d):.1f}" for r, d in ((0, 0), (22, 2.6), (22, -2.6)))
        purple(f, line, [f"M{head} Z"], 8 * u, 2.5 * u)


def swap_arrow(f, a, b, u):
    """One arrow with a head at each end, from point a to point b: these two change places. u: its size."""
    t = math.atan2(b[1] - a[1], b[0] - a[0])
    at = lambda p, r, d: f"{p[0] + r * u * math.cos(t + d):.1f},{p[1] + r * u * math.sin(t + d):.1f}"
    line = f"M{at(a, 12, 0)} L{at(b, -12, 0)}"
    heads = [f"M{at(b, 0, 0)} L{at(b, 21, 2.6)} L{at(b, 21, -2.6)} Z", f"M{at(a, 0, 0)} L{at(a, 21, math.pi + 2.6)} L{at(a, 21, math.pi - 2.6)} Z"]
    purple(f, line, heads, 8 * u, 2.5 * u)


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


def case(name, label, title, sub, st0, seq, show, track, moves=None, marks=((), ()), shadows=((), ()), s=50, over=None, cheat=True):
    """Before -> moves -> after. track(st) -> the corners to follow. over(fig, x, y, s): draws on the before picture."""
    st1 = M.run(seq, st0)
    a, b = room(shadows[0], s), room(shadows[1], s)
    w = max(560, 48 + a[0] + a[1] + 116 + b[0] + b[1] + 30)
    spare = (w - (a[0] + a[1] + b[0] + b[1] + 116 + 78)) / 2
    x0 = 48 + spare + a[0]
    mid = x0 + a[1] + 58
    x1 = mid + 58 + b[0]
    k = w / 400                                 # two cubes side by side are wide, so a phone shows them small: words as large there as in a picture of one cube (#287)
    small = round(13 * k)
    y = 14 + 52 * k + max(a[2], b[2])
    f = Fig(round(w), round(y + max(a[3], b[3]) + 12), label)
    f.text(w / 2, 9 + 20 * k, title, round(18 * k), True)
    f.text(w / 2, 9 + 41 * k, sub, round(14 * k), cls="muted")
    t0, t1 = (() if m else track(st) for m, st in zip(marks, (st0, st1)))
    cube(f, st0, x0, y, s, track=t0, marks=marks[0], show=show, shadows=shadows[0], small=small)
    if over:
        over(f, x0, y, s)
    hot = {p for p in CORNERS if st0[p] != st1[p] and show(st1, p)} - set(track(st1))
    cube(f, st1, x1, y, s, hot=hot, track=t1, marks=marks[1], show=show, shadows=shadows[1], small=small)
    beside(f, mid, y + 8, moves or seq)
    front(f, x0, y, s, small)
    f.save(name)
    if not cheat:
        return
    # the cheat sheet's copy: tighter, bigger text, the moves below
    s = 40
    a, b = room(shadows[0], s), room(shadows[1], s)
    x0, y = 34 + a[0], 40 + max(a[2], b[2])
    x1 = x0 + a[1] + 44 + b[0]
    g = Fig(round(x1 + b[1] + 6), round(y + max(a[3], b[3]) + 36), label)
    g.text(g.w / 2, 24, title, 21, True)
    cube(g, st0, x0, y, s, track=t0, marks=marks[0], show=show, shadows=shadows[0], small=18)
    if over:
        over(g, x0, y, s)
    cube(g, st1, x1, y, s, hot=hot, track=t1, marks=marks[1], show=show, shadows=shadows[1], small=18)
    g.arrow(x0 + a[1] + 6, y, x0 + a[1] + 38)
    front(g, x0, y, s, 18)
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
            head = " L".join(f"{b[0] + r * math.cos(t + d):.1f},{b[1] + r * math.sin(t + d):.1f}" for r, d in ((0, 0), (15, 2.6), (15, -2.6)))
            purple(f, line, [f"M{head} Z"], 5.5, 1.8)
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
    three = lambda st: "the other three: " + {4: "all", 2: "one", 1: "none"}[len(right(st))]
    # 2b: a corner in its place comes to the top front right
    st = flat({"UBR"})
    assert right(M.run("y", st)) == {"UFR"}
    down("hold.svg", "one in its place", "bring it to the top front right", st, "y", ["y"], cheat=None, arrows=False)
    # 2c: the other three
    for i, (want, title, sub) in enumerate(((set(M.TOP), "all three", "go to Step 3"), ({"UFR"}, "none", "go to 2d"), ({"UFR", "UBL"}, "only one", "parity: go to 2e"))):
        st = flat(want)
        s = 52
        a = room(BEHIND, s)
        f = Fig(400, round(62 + a[2] + a[3] + 10), f"The front right corner is in its place; of the other three: {title}. The corners in their places have a tick. "
                "The left side and the back float beside the cube as shadow faces")
        f.text(200, 26, title, 18, True)
        f.text(200, 47, sub, 14, cls="muted")
        y = 62 + a[2]
        cube(f, st, 200, y, s, shadows=BEHIND)
        ticks(f, [pos(k) for k in want], 200, y, s)
        front(f, 200, y, s)
        f.save(f"count-{i + 1}.svg")
    # 2d and 2e
    once, twice, swap = M.CYCLE, f"{M.CYCLE} {M.CYCLE}", M.SWAP_LEFT
    before = lambda seq: M.run(M.inverse(seq), PLACES_GOAL)
    assert right(before(once)) == right(before(twice)) == {"UFR"} and right(before(swap)) == {"UFR", "UBR"}
    down("cycle-1.svg", "none: move the three", "here once is enough", before(once), once, [once], cheat=None)
    down("cycle-2.svg", "none: the other way round", "the same sequence twice", before(twice), twice, [f"({once}) ×2"], cheat=None)
    down("parity-1.svg", "only one: parity", "here all four fit at once", before(swap), swap, [f"{once} U2", f"{once} U'"], cheat="only one: parity")


BEHIND = ("left", "back")


def down(name, title, sub, st, seq, rows, cheat, arrows=True):
    """Before, the moves, after, one below the other: with two shadow faces each, two cubes side by side are too small on a
    phone. Ticks: in its place. cheat: the title of the cheat sheet's copy, which has only the cube before; None: no copy."""
    end, s = M.run(seq, st), 52
    a = room(BEHIND, s)
    h = a[2] + a[3]
    gap = 34 + 24 * len(rows)
    f = Fig(400, round(60 + 2 * h + gap + 8), f"{title}. Before and after {seq}. Corners with a tick are in their places: {len(right(st))} before, {len(right(end))} after. "
            "The left side and the back float beside the cube as shadow faces")
    f.text(200, 26, title, 18, True)
    f.text(200, 47, sub, 14, cls="muted")
    y0, y1 = 60 + a[2], 60 + h + gap + a[2]
    for y, now in ((y0, st), (y1, end)):
        cube(f, now, 200, y, s, shadows=BEHIND)
        ticks(f, [pos(k) for k in right(now)], 200, y, s)
        front(f, 200, y, s)
    if arrows:
        corner_arrows(f, seq, 200, y0, s)
    y = 60 + h + 8
    for k, row in enumerate(rows):
        f.text(222, y + 17 + 24 * k, row, 18, True, mono=True)
    f.p.append(f'<path d="M62,{y - 2} L62,{y + 24 * len(rows) + 4}" class="arrow" stroke-width="4"/>'
               f'<path d="M62,{y + 24 * len(rows) + 16} l-8,-14 l16,0 Z" class="head"/>')
    f.save(name)
    if cheat:
        s = 46
        a = room(BEHIND, s)
        g = Fig(350, round(36 + a[2] + a[3] + 14 + 24 * len(rows)), f.label)
        g.text(175, 24, cheat, 21, True)
        y = 36 + a[2]
        cube(g, st, 175, y, s, shadows=BEHIND)
        ticks(g, [pos(k) for k in right(st)], 175, y, s)
        corner_arrows(g, seq, 175, y, s)
        front(g, 175, y, s)
        for k, row in enumerate(rows):
            g.text(175, g.h - 8 - 24 * (len(rows) - 1 - k), row, 20, True, mono=True)
        g.save("cheat-" + name)


def fig_step3():
    upper = lambda st, p: p[1] == 1
    for i, (n, title, sub, moves) in enumerate(((1, "yellow on the right", "do it once", "(R' D' R D) ×2"),
                                                (2, "yellow in front", "do it twice", "(R' D' R D) ×2, twice"))):
        seq = " ".join([M.TWIST] * n)
        st = M.run(M.inverse(seq))
        assert mark(st, pos("UFR"), "yellow")[1] == ((1, 0, 0), (0, 0, 1))[i]
        case(f"twist-{i + 1}.svg", f"The top front right corner has {title}. After (R' D' R D) x2{', twice,' if n == 2 else ''} yellow is on top; the other "
             "top corners stay", title, sub, st, seq, upper, lambda s: (pos("UFR"),), moves=moves, cheat=False)   # the sheet has times-twist in their place
    st = M.run(M.TWIST, pick(lambda s: len(right(s)) == 4 and up(s) == {"UBR", "UBL"} and mark(s, pos("UFR"), "yellow")[1] == (1, 0, 0)))
    assert up(st) == {"UFR", "UBR", "UBL"}
    one("twist-mess.svg", "The front right corner is oriented, the front left one not yet. The first layer, the white one, now at the bottom, looks broken; its moved corners are outlined",
        st, track=[p for p in CORNERS if p[1] == -1 and st[p] != M.SOLVED[p]], title="between two corners", sub="the first layer looks broken: keep going")


def numbered(name, label, title, sub, foot, show, at, done=()):
    """One cube with a number at each place (#285): how many times to do the sequence when the piece is there. at: [(the sides of
    the place as (corner, face), the side where the number stands, number)]; 0 is its home. foot: the moves. done: corners with a tick."""
    for file, s, size in ((name, 70, 18), ("cheat-" + name, 64, 21)):
        cheat = file != name
        f = Fig(360, round((36 if cheat else 60) + 4 * s + 46), label)
        x, y = 180, (36 if cheat else 60) + 2 * s
        f.text(180, 26, title, size, True)
        if not cheat:
            f.text(180, 47, sub, 14, cls="muted")
        cube(f, M.SOLVED, x, y, s, show=show)
        ticks(f, done, x, y, s)
        for sides, (p, n), k in sorted(at, key=lambda t: not t[2]):
            for q, m in sides:
                for col, w in (("#1f1f1c", 8), (PINK if k else CYAN, 4.5)):
                    f.p.append(f'<polygon points="{pts(tile(q, m, 0, 0.04), x, y, s)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>')
        for sides, (p, n), k in at:
            cx, cy = proj(tuple(0.5 * p[i] + 0.5 * n[i] for i in range(3)), x, y, s)
            f.p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{0.27 * s:.1f}" fill="#fff" stroke="#1f1f1c" stroke-width="1.5"/>'
                       f'<text x="{cx:.1f}" y="{cy + 0.145 * s:.1f}" font-size="{0.41 * s:.0f}" font-weight="700" fill="#1f1f1c" text-anchor="middle">{k}</text>')
        front(f, x, y, s, 18 if cheat else 13)
        f.text(180, f.h - 10, foot, 23 if cheat and len(foot) < 20 else 20, True, mono=True)
        f.save(file)


TOP_SIDE = (0, 1, 0)


def fig_times():
    n = M.times_round()
    at = [([(pos(k), m) for m in VIEW if on(pos(k), m)], (pos(k), TOP_SIDE), i) for k, i in n.items()]
    numbered("times-round.svg", "How many times to do U R U' L' U R' U' L, for the corner that belongs at the front left. It is there: "
             f"{n['UFL']}. At the back left: {n['UBL']}. At the back right: {n['UBR']}. The front right corner has a tick: it is in its place",
             "front left: where is its corner?", "the number: how many times", M.CYCLE,
             lambda st, p: p[1] == -1 or p == pos("UFR"), at, [pos("UFR")])
    n, p = M.times_twist(), pos("UFR")
    side = {f: M.NORMAL[f] for f in n}
    numbered("times-twist.svg", f"How many times to do (R' D' R D) x2, for the corner at the top front right. Yellow on top: {n['U']}. On the right: {n['R']}. In front: {n['F']}",
             "where is its yellow?", "the number: how many times", "(R' D' R D) ×2",
             lambda st, q: {m: "yellow" for m in side.values()} if q == p else False, [([(p, side[f])], (p, side[f]), i) for f, i in n.items()])


def fig_swap():
    """Advanced: the two corners in front change places."""
    seq, two = M.SWAP_FRONT, (pos("UFL"), pos("UFR"))
    st = M.run(M.inverse(seq))
    assert right(st) == {"UBR", "UBL"} and len(up(st)) == 4
    arrow = lambda f, x, y, s: swap_arrow(f, proj((-0.72, 1, 0.5), x, y, s), proj((0.72, 1, 0.5), x, y, s), s / 62)
    case("swap.svg", f"The two top corners in front are swapped: an arrow with two heads goes between them. After {seq} both are in their places. The left "
         "side floats beside the cube as its shadow face", "swap the two in front", "nothing else changes", st, seq, lambda st, p: True, lambda s: two,
         shadows=(("left",), ("left",)), over=arrow)
    then = f"{seq} U"
    st = pick(lambda s: len(up(s)) == 4 and right(s) == {"UFL", "UBR"} and right(M.run(then, s)) == {"UBL", "UFL"})
    down("swap-across.svg", "two across from each other", "once from any side, then U: two side by side", st, then, ["R' F R' B2 R F'", "R' B2 R2 U'  then U"], cheat=None, arrows=False)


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
    fig_times()
    fig_swap()
    fig_icon()
