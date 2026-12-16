"""Draw the pictures for the Skewb page into img/*.svg, and the animation data anim.js, from model.py states.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
Each puzzle is drawn from above, front and right (top, front, right faces). A second
drawing of the same state shows the hidden faces: "back" (turned half round: top, back,
left) or "from below" (bottom, left, back; for Step 1, where white is on top).
Pieces that moved get a thick outline; the piece the reader tracks is outlined in orange.
Turn arrows are built from the model's own rotation, so they point the way the model turns.
"""
import json
import math
import os

import model as m

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#26262a}
.hot{stroke:#1f1f1c;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
.case{stroke:#ffffff;fill:none}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0d0d0f}
.hot{stroke:#ecebe6}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
HEX = {m.U: "#f2d21b", m.D: "#f4f4f0", m.F: "#2f7fd0", m.B: "#2fa35f", m.R_: "#d8312c", m.L_: "#f08236"}
GREY = "#c9c7c0"
C30, S30 = math.cos(math.radians(30)), 0.5
VIEW = [m.U, m.F, m.R_]                                   # faces the drawing shows
VIEWS = {"front": lambda v: v,
         "back": lambda v: (-v[0], v[1], -v[2]),          # turned half round: top, back, left
         "below": lambda v: (-v[2], -v[1], -v[0])}        # bottom on top, left in front, back on the right
VIEW_LABEL = {"front": "front", "back": "back (turned round)", "below": "from below"}


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle"):
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>")

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(self.svg() + "\n")
        print("wrote img/" + name)


def proj(v, ox, oy, s):
    x, y, z = v
    return ox + (x - z) * C30 * s, oy + ((x + z) * S30 - y) * s


def pts(vs, ox, oy, s):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (proj(v, ox, oy, s) for v in vs))


def axes(n):
    return [tuple(1 if k == j else 0 for k in range(3)) for j in range(3) if n[j] == 0]


def shrink(poly, k):
    c = [sum(p[i] for p in poly) / len(poly) for i in range(3)]
    return [tuple(c[i] + (p[i] - c[i]) * k for i in range(3)) for p in poly]


def sticker_poly(place):
    """The sticker's outline, in puzzle coordinates."""
    p, n = place
    u, v = axes(n)
    if p == n:                                             # centre: a diamond
        return [tuple(n[i] + d * w[i] for i in range(3)) for d, w in ((1, u), (1, v), (-1, u), (-1, v))]
    cu, cv = m.dot(p, u), m.dot(p, v)
    return [p, tuple(n[i] + cu * u[i] for i in range(3)), tuple(n[i] + cv * v[i] for i in range(3))]


def visible(view, n):
    return VIEWS[view](n) in VIEW


def key(view, place):
    p, n = place
    return view + ":" + ",".join(map(str, p)) + ":" + ",".join(map(str, n))


def cube(f, st, ox, oy, s=40, view="front", hot=(), track=(), grey=(), tag=False):
    """Draw state st. hot / track = piece positions (corner or centre) to outline; grey = places drawn grey."""
    T = VIEWS[view]
    for n in m.FACES:
        if not visible(view, n):
            continue
        u, v = axes(n)
        sq = [tuple(n[i] + a * u[i] + b * v[i] for i in range(3)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        f.p.append(f'<polygon points="{pts([T(q) for q in sq], ox, oy, s)}" class="body"/>')
        for pl in m.PLACES:
            if pl[1] != n:
                continue
            poly = [T(q) for q in shrink(sticker_poly(pl), 0.9)]
            col = GREY if pl in grey else HEX[st[pl]]
            k = f' data-k="{key(view, pl)}"' if tag else ""
            f.p.append(f'<polygon{k} points="{pts(poly, ox, oy, s)}" fill="{col}" class="ln" stroke-width="1"/>')
    items = [(p, "hot", 3.2) for p in hot] + [(p, "ln", 6.5) for p in track] + [(p, "track", 3.6) for p in track]
    outline(f, ox, oy, s, view, items)


def outline(f, ox, oy, s, view, items):
    T = VIEWS[view]
    for p, cls, w in items:
        for pl in m.PLACES:
            if pl[0] == p and visible(view, pl[1]):
                poly = [T(q) for q in shrink(sticker_poly(pl), 0.97)]
                f.p.append(f'<polygon points="{pts(poly, ox, oy, s)}" class="{cls}" fill="none" '
                           f'stroke-width="{w}" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- turn arrows

def rot_f(a, v):
    """The model's rotation (exact on unit vectors), applied to a float point."""
    cols = [m.rot(a, e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    return tuple(sum(cols[j][i] * v[j] for j in range(3)) for i in range(3))


def turn_path(mv, view="front", k=1.6):
    """Arrow path for a corner turn: the loop round the corner where the plane dot(p, a) = k cuts the
    cube, in the direction the model turns. Only the parts on faces the view shows."""
    name = mv.rstrip("'")
    a = m.MOVES[name]
    # a point of the loop on an edge next to the corner: two coordinates at the corner, one inside
    v0 = (a[0], a[1], a[2] * (k - 2))
    loop = [v0, rot_f(a, v0), rot_f(a, rot_f(a, v0))]
    if mv.endswith("'"):
        loop = loop[::-1]
    segs = []
    for i in range(3):
        p, q = loop[i], loop[(i + 1) % 3]
        n = next(n for n in m.FACES if m.dot(n, p) == 1 and m.dot(n, q) == 1 and m.dot(n, a) == 1)
        segs.append((p, q, n))
    vis = [visible(view, n) for _, _, n in segs]
    if all(vis):                     # all three faces: leave a gap before the start
        order = [0, 1, 2]
    else:                            # start after a hidden segment
        i = vis.index(False)
        order = [(i + j) % 3 for j in range(1, 3)]
        order = [o for o in order if vis[o]]
    path = []
    for o in order:
        p, q, n = segs[o]
        lift = tuple(0.06 * x for x in n)
        steps = 8
        for t in range(steps + 1):
            if path and t == 0:
                continue
            path.append(tuple(p[i] + (q[i] - p[i]) * t / steps + lift[i] for i in range(3)))
    if all(vis):
        path = path[2:-3]
    return path


def arrow(f, mv, ox, oy, s, view="front", w=6):
    T = VIEWS[view]
    xy = [proj(T(v), ox, oy, s) for v in turn_path(mv, view)]
    (x0, y0), (x1, y1) = xy[-2], xy[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - 12 * math.cos(ang), y1 - 12 * math.sin(ang)
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in xy[:-1]) + f" L{bx:.1f},{by:.1f}"
    f.p.append(f'<path d="{d}" class="case" stroke-width="{w + 4}" stroke-linejoin="round" stroke-linecap="round"/>')
    f.p.append(f'<path d="{d}" class="arrow" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    l, r = ang + 2.6, ang - 2.6
    f.p.append(f'<path d="M{x1:.1f},{y1:.1f} L{x1 + 18*math.cos(l):.1f},{y1 + 18*math.sin(l):.1f} '
               f'L{x1 + 18*math.cos(r):.1f},{y1 + 18*math.sin(r):.1f} Z" class="head"/>')


def check_arrows():
    """Each arrow runs the way the model turns: a sticker at a point of the arrow goes forward along it."""
    for name in m.MOVES:
        for mv in (name, name + "'"):
            a = m.MOVES[name]
            path = turn_path(mv, "front") or []
            loop_dir = 1 if not mv.endswith("'") else 2
            # which way round a turns: the model's turn is +120 deg about +a or about -a
            ax = tuple(x / math.sqrt(3) for x in a)
            v = (1.0, 0.0, 0.0)
            c, sn = math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)
            kxv = m.cross(ax, v)
            rv = tuple(v[i] * c + kxv[i] * sn + ax[i] * m.dot(ax, v) * (1 - c) for i in range(3))
            sign = 1 if all(abs(rv[i] - rot_f(a, v)[i]) < 1e-9 for i in range(3)) else -1
            if mv.endswith("'"):
                sign = -sign
            for p, q in zip(path, path[1:]):          # each piece of the arrow runs with the turn
                vel = tuple(sign * x for x in m.cross(ax, p))
                d = tuple(q[i] - p[i] for i in range(3))
                assert sum(d[i] * vel[i] for i in range(3)) > 0, mv
            st = m.run(mv)                         # and the model agrees: the run moves the centre the same way
            fc = next(n for n in m.FACES if m.dot(n, a) == 1)
            to = rot_f(a, fc) if not mv.endswith("'") else rot_f(a, rot_f(a, fc))
            assert st[(tuple(int(x) for x in to),) * 2] == fc
    print("ok  every turn arrow points the way the model turns")


# ---------------------------------------------------------------- layout helpers

def changed(a, b):
    return {p for (p, n) in m.PLACES if a[(p, n)] != b[(p, n)]}


def right_arrow(f, x, y):
    f.p.append(f'<path d="M{x-20},{y} L{x+10},{y}" class="arrow" stroke-width="5"/>'
               f'<path d="M{x+22},{y} L{x+6},{y-10} L{x+6},{y+10} Z" class="head"/>')


def pair(f, st, x, y, s, views=("front", "back"), **kw):
    """Two views of one state, side by side, centred on x."""
    gap = 3.9 * s
    for i, v in enumerate(views):
        cx = x + (i - 0.5) * gap
        cube(f, st, cx, y, s, view=v, **kw)
        f.text(cx, y + 2.35 * s, VIEW_LABEL[v], 15, cls="muted")


def non_white(st):
    """Places to grey in Step 1: every piece with no white sticker, and the side centres."""
    out = set()
    for c in m.CORNERS:
        if m.D not in [st[(c, n)] for n in m.faces_of(c)]:
            out |= {(c, n) for n in m.faces_of(c)}
    out |= {(f, f) for f in m.FACES if st[(f, f)] != m.D}
    return out


def centres(st):
    return {(f, f) for f in m.FACES}


# ---------------------------------------------------------------- pictures

def fig_icon():
    f = Fig(64, 64, "Skewb")
    st = m.run("R L'")
    for n in VIEW:
        u, v = axes(n)
        sq = [tuple(n[i] + a * u[i] + b * v[i] for i in range(3)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        f.p.append(f'<polygon points="{pts(sq, 32, 32, 15)}" fill="#26262a"/>')
        for pl in m.PLACES:
            if pl[1] == n:
                f.p.append(f'<polygon points="{pts(shrink(sticker_poly(pl), 0.84), 32, 32, 15)}" fill="{HEX[m.SOLVED[pl]]}"/>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Skewb">\n'
                 + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


def fig_turns():
    """R and L on a solved puzzle (yellow up): the arrow, then the result."""
    s = 38
    f = Fig(640, 560, "The two turns. R: the top front right corner turns clockwise as you look at it; the "
                      "front centre goes up, the top centre to the right, the right centre to the front. L: the top "
                      "front left corner turns the same way; front goes left, left goes up, top goes to the front")
    for row, mv in enumerate(("R", "L")):
        y = 140 + row * 270
        f.text(320, y - 105, f"{mv}: the top front {'right' if mv == 'R' else 'left'} corner", 26, True)
        cube(f, m.SOLVED, 170, y, s)
        arrow(f, mv, 170, y, s)
        right_arrow(f, 320, y)
        after = m.run(mv)
        cube(f, after, 470, y, s, hot=changed(m.SOLVED, after))
        f.text(170, y + 104, "before", 20, cls="muted")
        f.text(470, y + 104, f"after {mv}", 20, cls="muted")
    f.save("turns.svg")


def fig_bottom_turns():
    s = 36
    st = m.WHITE_TOP
    f = Fig(660, 260, "The three bottom turns of Step 1, white on top: FR, the bottom front right corner; FL, the "
                      "bottom front left corner; BR, the bottom back right corner. Each turns clockwise as you look "
                      "at that corner")
    for i, (mv, t) in enumerate((("FR", "front right"), ("FL", "front left"), ("BR", "back right"))):
        x = 110 + i * 220
        f.text(x, 34, mv, 26, True)
        f.text(x, 60, t, 20, cls="muted")
        cube(f, st, x, 150, s, hot={m.MOVES[mv]})
        arrow(f, mv, x, 150, s)
    f.save("bottom-turns.svg")


def fig_goal1():
    import random
    st = m.solve(m.run(m.scramble(random.Random(3), 30)))[0]
    f = Fig(420, 220, "Goal of Step 1: white centre on top with its four white corners. Seen from the front and "
                      "turned round: the side colours of the corners match along each side; the side centres "
                      "can still be wrong")
    pair(f, st, 210, 100, 34, grey={(c, c) for c in m.FACES if c != m.U})
    f.save("goal1.svg")


def case_state(seq):
    return m.run(m.inverse(seq), m.WHITE_TOP)


def fig_inserts():
    s = 32
    cases = [c for c in m.INSERTS]
    rows = len(cases)
    h = 220
    f = Fig(680, h * rows + 10, "The Step 1 cases, white on top, the slot at the top front right. In each row: the "
                                "white corner, outlined in orange, seen from the front and from below; then the "
                                "moves; then the corner in its slot, white up. Grey pieces don't matter here")
    names = {"B": "back", "L": "left", "R": "right", "F": "front", "D": "down"}
    where_n = {"DRB": "bottom back right", "DLF": "bottom front left"}
    for r, (where, white, seq) in enumerate(cases):
        y = h * r
        st = case_state(seq)
        after = m.run(seq, st)
        c = m.NAMED[where]
        f.text(20, y + 30, f"{r + 1}. {where_n[where]}, white {names[white]}:", 21, True, anchor="start")
        f.text(660, y + 30, seq, 22, True, anchor="end")
        grey = non_white(st)
        cube(f, st, 110, y + 120, s, track={c}, grey=grey)
        f.text(110, y + 205, "front", 17, cls="muted")
        cube(f, st, 290, y + 120, s, view="below", track={c}, grey=grey)
        f.text(290, y + 205, "from below", 17, cls="muted")
        right_arrow(f, 420, y + 120)
        white = {p for p in changed(st, after) if p in m.CORNERS and m.D in [after[(p, k)] for k in m.faces_of(p)]}
        cube(f, after, 560, y + 120, s, hot=white - {m.URF}, track={m.URF}, grey=non_white(after))
        f.text(560, y + 205, "after", 17, cls="muted")
    f.save("inserts.svg")


def piece_at(st, colours):
    """Where the corner with these colours is."""
    return next(c for c in m.CORNERS if {st[(c, n)] for n in m.faces_of(c)} == colours)


def fig_take_out():
    s = 34
    st = None
    for where, white, seq in m.INSERTS:                 # a case, then FR': the corner sits in the slot, twisted
        t = m.run(m.inverse(m.TAKE_OUT), case_state(seq))
        if m.facing(t, m.URF, m.D) not in (None, m.U):
            st = t
            break
    cols = {st[(m.URF, n)] for n in m.faces_of(m.URF)}
    after = m.run(m.TAKE_OUT, st)
    c = piece_at(after, cols)
    assert c in m.BOTTOM
    f = Fig(560, 240, "A white corner in the slot but twisted (white not on top), outlined in orange. FR takes it "
                      "down to the bottom; then it is one of the cases above")
    cube(f, st, 130, 120, s, track={m.URF}, grey=non_white(st))
    arrow(f, "FR", 130, 120, s)
    f.text(130, 210, "twisted in the slot", 19, cls="muted")
    right_arrow(f, 280, 120)
    cube(f, after, 430, 120, s, track={c}, grey=non_white(after))
    f.text(430, 210, "after FR: at the bottom", 19, cls="muted")
    f.save("take-out.svg")


def down_arrow(f, x, y):
    f.p.append(f'<path d="M{x},{y-18} L{x},{y+8}" class="arrow" stroke-width="5"/>'
               f'<path d="M{x},{y+20} L{x-10},{y+4} L{x+10},{y+4} Z" class="head"/>')


def before_after(f, st, after, moves, s, kb, ka):
    """Before (two views) on top, the moves and an arrow, after (two views) below."""
    f.text(210, 26, "before", 18, True)
    pair(f, st, 210, 115, s, **kb)
    down_arrow(f, 120, 262)
    f.text(140, 268, moves, 18, True, anchor="start")
    f.text(210, 316, "after", 18, True)
    pair(f, after, 210, 405, s, **ka)


def s2_cases():
    """Example states for Step 2 (white down, hold as the rule says)."""
    none = m.run(m.inverse(m.SLEDGE))           # the rule's hold: the two right corners show yellow on the right
    assert m.yellow_up(none) == 0 and m.facing(none, m.URF, m.U) == m.R_ and m.facing(none, m.URB, m.U) == m.R_
    two = next(t for t in (m.run(m.inverse(m.SLEDGE), m.held(none, h)) for h in m.HOLDS)
               if m.yellow_up(t) == 2 and m.facing(t, m.URF, m.U) == m.F)
    assert m.yellow_up(two) == 2 and m.facing(two, m.URF, m.U) == m.F
    return none, two


def fig_step2():
    none, two = s2_cases()
    s = 30
    for name, st, label in (("s2-none.svg", none, "No yellow on top. Held with the two corners whose yellow faces "
                             "right on the right, outlined in orange. After the sledgehammer all four top corners "
                             "show yellow on top"),
                            ("s2-two.svg", two, "Two corners with yellow on top. Held with a twisted corner at the "
                             "front right, its yellow facing you, outlined in orange. After the sledgehammer no "
                             "corner shows yellow on top: the case above")):
        after = m.run(m.SLEDGE, st)
        trk = {m.URF, m.URB} if st is none else {m.URF}
        f = Fig(420, 520, label)
        before_after(f, st, after, "R' L R L'", s, dict(track=trk, grey=centres(st)),
                     dict(hot=set(m.TOP), grey=centres(after)))
        f.save(name)


def fig_sledge_steps():
    none, _ = s2_cases()
    s = 30
    f = Fig(480, 440, "The sledgehammer move by move on the case with no yellow on top: R', L, R, L'. Each "
                      "arrow shows the next turn; outlined pieces moved in the turn before")
    st = none
    prev = None
    for i, mv in enumerate(m.SLEDGE.split() + [None]):
        x, y = 80 + (i % 3) * 160, 120 + (i // 3) * 215
        if i >= 3:
            x += 80
        cube(f, st, x, y, s, hot=changed(prev, st) if prev else (), grey=centres(st))
        if mv:
            arrow(f, mv, x, y, s, w=5)
        f.text(x, y - 82, f"{i + 1}. {mv}" if mv else f"{i + 1}. done", 20, True)
        prev, st = st, (m.run(mv, st) if mv else st)
    f.save("sledge-steps.svg")


def s3_cases():
    a = m.run(m.inverse(m.CYCLE))                 # yellow centre at the back
    assert a[(m.B, m.B)] == m.U
    b = m.run(m.inverse(m.SIDES))                 # back right; the front centre belongs on the right
    assert b[(m.B, m.B)] == m.B and b[(m.F, m.F)] == m.R_
    c = m.run(m.inverse(m.SIDES_BACK))            # back right; the front centre belongs on the left
    assert c[(m.B, m.B)] == m.B and c[(m.F, m.F)] == m.L_
    return a, b, c


def fig_step3():
    a, b, c = s3_cases()
    s = 30
    for name, st, seq, trk, label in (
            ("s3a.svg", a, "sledgehammer, y2, sledgehammer", (m.B,), "The yellow centre at the back, outlined in "
             "orange. After the centre cycle it is on top; the front and back centres moved too, the corners did not"),
            ("s3b.svg", b, "side cycle", (m.F,), "Yellow on top, the back centre right. The front centre, outlined in "
             "orange, belongs on the right. After the side cycle the left, front and right centres have each moved "
             "one place to the right, and all are right"),
            ("s3b-back.svg", c, "side cycle, other way", (m.F,), "Yellow on top, the back centre right. The front "
             "centre, outlined in orange, belongs on the left. After the other side cycle the three side centres "
             "have each moved one place to the left, and all are right")):
        after = m.run(seq_of(seq), st)
        f = Fig(420, 520, label)
        before_after(f, st, after, seq, s, dict(track=set(trk)), dict(hot=changed(st, after)))
        f.save(name)


def seq_of(label):
    return {"sledgehammer, y2, sledgehammer": m.CYCLE, "side cycle": m.SIDES,
            "side cycle, other way": m.SIDES_BACK}[label]


# ---------------------------------------------------------------- animations (anim.js)

def anim_data(start, rounds, label, grey_fn=None):
    """Player data: a base picture (front and back views, every sticker tagged), then the colours after
    each move. rounds: (title, caption, moves). y and y2 turn the whole puzzle (no arrow)."""
    s, w, h = 30, 400, 200
    f = Fig(w, h, label)
    xs = {"front": 95, "back": 305}
    for v, x in xs.items():
        cube(f, start, x, 95, s, view=v, tag=True)
        f.text(x, 180, VIEW_LABEL[v], 13, cls="muted")
    for (p, n) in [(c, None) for c in m.CORNERS + m.FACES]:
        f.p.append(f'<g data-hot="{p}" style="display:none">')
        for v, x in xs.items():
            outline(f, x, 95, s, v, [(p, "hot", 4)])
        f.p.append("</g>")
    for mv in sorted({mv for _, _, ms in rounds for mv in ms}):
        f.p.append(f'<g data-mv="{mv}" style="display:none">')
        if mv[0] == "y":
            f.text(200, 24, "turn the whole puzzle " + ("half round" if mv == "y2" else
                                                         "a quarter left" if mv == "y" else "a quarter right"),
                   16, True)
        else:
            arrow(f, mv, xs["front"], 95, s, w=5)
        f.p.append("</g>")
    keys = [key(v, pl) for v in xs for pl in m.PLACES if visible(v, pl[1])]
    places = [(v, pl) for v in xs for pl in m.PLACES if visible(v, pl[1])]

    def frame(st, prev, mv):
        g = grey_fn(st) if grey_fn else set()
        hot = [] if (prev is None or mv[0] == "y") else [str(p) for p in changed(prev, st)]
        return {"c": [GREY if pl in g else HEX[st[pl]] for v, pl in places], "hot": hot, "trk": []}

    st, steps = start, []
    for r, (_, _, moves) in enumerate(rounds):
        for mv in moves:
            nxt = m.run(mv, st)
            steps.append(dict(frame(nxt, st, mv), t=mv, g=r, a=mv))
            st = nxt
    data = {"base": f.svg(), "keys": keys, "dur": 900, "start": frame(start, None, ""),
            "groups": [{"label": t, "cap": c, "moves": [[mv, False] for mv in ms]} for t, c, ms in rounds],
            "steps": steps}
    return data, st


def animations():
    none, two = s2_cases()
    global STEP2_TURN
    mid = m.run(m.SLEDGE, two)
    STEP2_TURN = next(h for h in m.HOLDS[1:] if m.facing(m.held(mid, h), m.URF, m.U) == m.R_
                      and m.facing(m.held(mid, h), m.URB, m.U) == m.R_)
    a, b, c = s3_cases()
    out = {}
    out["step2"], end = anim_data(two, [("sledgehammer 1", "no corner shows yellow on top now. Turn the puzzle so the "
                                         "two yellows facing the same way are on the right.", m.SLEDGE.split()),
                                        ("turn", "the two yellows facing the same way are on the right.", [STEP2_TURN]),
                                        ("sledgehammer 2", "all four top corners show yellow on top.",
                                         m.SLEDGE.split())],
                                  "Animation of Step 2 from two yellows on top: sledgehammer, turn, sledgehammer",
                                  grey_fn=centres)
    assert m.yellow_up(end) == 4
    out["cycle"], end = anim_data(a, [("centre cycle", "the yellow centre is on top.", m.CYCLE.split())],
                                  "Animation of the centre cycle: sledgehammer, turn round, sledgehammer, turn back")
    assert end[(m.U, m.U)] == m.U
    out["sides"], end = anim_data(b, [("side cycle", "the side centres are right.", m.SIDES.split())],
                                  "Animation of the side cycle")
    assert m.is_solved(end)
    with open(os.path.join(HERE, "anim.js"), "w") as fh:
        fh.write("// Generated by figures.py from model.py. Do not edit by hand.\n")
        fh.write("window.ANIM = " + json.dumps(out, separators=(",", ":")) + ";\n")
    print("wrote anim.js")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    check_arrows()
    fig_icon()
    fig_turns()
    fig_bottom_turns()
    fig_goal1()
    fig_inserts()
    fig_take_out()
    fig_step2()
    fig_sledge_steps()
    fig_step3()
    animations()
