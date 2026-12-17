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
.case{stroke:#ffffff;fill:none}.mark{fill:#1f1f1c;stroke:#ffffff}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0d0d0f}
.hot{stroke:#ecebe6}.mark{fill:#ecebe6;stroke:#0d0d0f}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
HEX = {m.U: "#f2d21b", m.D: "#f4f4f0", m.F: "#2f7fd0", m.B: "#2fa35f", m.R_: "#d8312c", m.L_: "#f08236"}
GREY = "#c9c7c0"
C30, S30 = math.cos(math.radians(30)), 0.5
VIEW = [m.U, m.F, m.R_]                                   # faces the drawing shows: top, front left, front right
SHADE = {m.F: 0.04, m.R_: 0.10}                           # light shading on the two front faces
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


CAM = {"mode": "corner"}       # "corner": a corner points at you (the page's hold); "face": the front face toward you


def _face_basis():
    yaw, pitch = math.radians(28), math.radians(22)
    d = (math.sin(yaw) * math.cos(pitch), math.sin(pitch), math.cos(yaw) * math.cos(pitch))
    e1 = (d[2], 0.0, -d[0])
    n = math.hypot(e1[0], e1[2])
    e1 = (e1[0] / n, 0.0, e1[2] / n)
    e2 = (d[1] * e1[2] - d[2] * e1[1], d[2] * e1[0] - d[0] * e1[2], d[0] * e1[1] - d[1] * e1[0])
    return e1, e2


FACE_E1, FACE_E2 = _face_basis()


def proj(v, ox, oy, s):
    x, y, z = v
    if CAM["mode"] == "face":
        return (ox + sum(a * b for a, b in zip(v, FACE_E1)) * 0.92 * s,
                oy - sum(a * b for a, b in zip(v, FACE_E2)) * 0.92 * s)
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


def cube(f, st, ox, oy, s=40, view="front", hot=(), track=(), grey=(), tag=False, mark=True):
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
        shade = SHADE.get(T(n))
        if shade:
            f.p.append(f'<polygon points="{pts([T(q) for q in sq], ox, oy, s)}" fill="#000" fill-opacity="{shade}" '
                       f'pointer-events="none"/>')
    items = [(p, "hot", 3.2) for p in hot] + [(p, "ln", 6.5) for p in track] + [(p, "track", 3.6) for p in track]
    outline(f, ox, oy, s, view, items)
    if view == "front" and mark and CAM["mode"] == "corner":
        x, y = proj(m.URF, ox, oy, s)
        f.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(3.5, s * 0.11):.1f}" class="mark" stroke-width="2"/>')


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



def leader(f, x0, y0, x1, y1, text, anchor="start"):
    f.p.append(f'<path d="M{x0:.0f},{y0:.0f} L{x1:.0f},{y1:.0f}" class="arrow" stroke-width="2.5"/>')
    f.p.append(f'<circle cx="{x0:.0f}" cy="{y0:.0f}" r="3.5" class="head"/>')
    f.text(x1 + (6 if anchor == "start" else -6), y1 + 7, text, 24, True, anchor=anchor)


def fig_hold():
    """How to hold the puzzle: a corner points at you; the three faces you see."""
    s = 62
    f = Fig(620, 330, "How to hold the Skewb: one corner points straight at you, marked with a dot. You see three "
                      "faces: the top, the front left face and the front right face. The back left and back right "
                      "faces are hidden")
    ox, oy = 300, 160
    cube(f, m.SOLVED, ox, oy, s)
    cx, cy = proj(m.URF, ox, oy, s)
    leader(f, cx + 6, cy + 4, 440, 40, "this corner")
    f.text(446, 72, "points at you", 24, True, anchor="start")
    tx, ty = proj((0, 1, 0), ox, oy, s)
    leader(f, tx, ty - 14, 140, 40, "top", anchor="end")
    lx, ly = proj((0, 0, 1), ox, oy, s)
    leader(f, lx - 14, ly, 140, 270, "front left", anchor="end")
    rx, ry_ = proj((1, 0, 0), ox, oy, s)
    leader(f, rx + 14, ry_, 470, 270, "front right")
    f.save("hold.svg")


TURN_TEXT = {"R": "bottom right corner", "L": "bottom left corner", "D": "bottom corner nearest you",
             "r": "top right corner", "U": "top corner at the back", "B": "hidden bottom corner at the back"}


def fig_turns():
    """The six turns, GAN style but with the turning half in colour and the rest grey."""
    s = 36
    f = Fig(480, 830, "The six turns, each clockwise as you look at its corner. R: the bottom right corner. L: the "
                      "bottom left corner. D: the bottom corner nearest you. r: the top right corner. U: the top "
                      "corner at the back. B: the hidden bottom corner at the back, seen from below. The half of "
                      "the puzzle that turns is in colour, the rest grey; the dot marks the corner that points at you")
    for i, mv in enumerate(("R", "L", "D", "r", "U", "B")):
        x, y = 120 + (i % 2) * 240, 135 + (i // 2) * 275
        a = m.MOVES[mv]
        still = {pl for pl in m.PLACES if m.dot(pl[0], a) <= 0}
        view = "below" if mv == "B" else "front"
        f.text(x, y - 92, mv, 30, True)
        cube(f, m.SOLVED, x, y, s, view=view, grey=still)
        arrow(f, mv, x, y, s, view=view)
        f.text(x, y + 102, TURN_TEXT[mv].replace(" at the back", ""), 19, cls="muted")
        f.text(x, y + 124, "at the back" + (", from below" if mv == "B" else "") if "back" in TURN_TEXT[mv] else
               "", 19, cls="muted")
    f.save("turns.svg")


def fig_turn_rows():
    """One picture per turn: before (solved) with the turning corner outlined in orange and the arrow,
    after with every piece that moved outlined."""
    s = 40
    for mv in m.MOVES:
        a = m.MOVES[mv]
        view = "below" if mv == "B" else "front"
        after = m.run(mv)
        f = Fig(620, 270, f"The turn {mv}, on a solved puzzle. Before: the {m.CORNER_WORDS[a]} corner, outlined in "
                          f"orange, and the arrow. After: the pieces that moved are outlined"
                          + (". Seen from below" if view == "below" else ""))
        for x, st, lab in ((150, m.SOLVED, "before"), (470, after, f"after {mv}")):
            hot = changed(m.SOLVED, after) - {a} if st is after else ()
            cube(f, st, x, 125, s, view=view, hot=hot, track={a})
            f.text(x, 125 + 2.75 * s, lab + (", from below" if view == "below" else ""), 20, cls="muted")
        arrow(f, mv, 150, 125, s, view=view)
        right_arrow(f, 310, 125)
        f.save(f"turn-{mv}.svg")


QUIZ = [q[0] for q in m.QUIZ]


def fig_quiz():
    s = 40
    for i, mv in enumerate(QUIZ):
        after = m.run(mv)
        f = Fig(620, 260, f"Test {i + 1}: a solved puzzle, then the same puzzle after one turn. The pieces that "
                          f"moved are outlined. Which turn was it?")
        cube(f, m.SOLVED, 150, 120, s)
        f.text(150, 120 + 2.75 * s, "before", 20, cls="muted")
        right_arrow(f, 310, 120)
        f.text(310, 95, "?", 30, True)
        cube(f, after, 470, 120, s, hot=changed(m.SOLVED, after))
        f.text(470, 120 + 2.75 * s, "after", 20, cls="muted")
        f.save(f"quiz-{i + 1}.svg")


FACE_HOLD_WORDS = m.FACE_HOLD_WORDS


def boaz_hold():
    """The solved puzzle as in Boaz's photos: orange in front, green on top (yellow right, white left)."""
    return next(t for t in (m.whole(m.SOLVED, g) for g in m.ALL_TURNS) if t[(m.F, m.F)] == m.L_ and t[(m.U, m.U)] == m.B)


def fig_face_hold():
    """The six letters with a face in front, as in Boaz's photos."""
    st = boaz_hold()
    s = 40
    CAM["mode"] = "face"
    try:
        f = Fig(480, 860, "The six turns with a face toward you, as in the photos: orange in front, green on top, "
                          "yellow on the right. R: bottom right corner at the back. L: bottom left corner at the front. "
                          "D: bottom right corner at the front. r: top right corner at the back. U: top left corner at "
                          "the back. B: bottom left corner at the back, hidden. The half that turns is in colour, the "
                          "rest grey; the turning corner has a thick outline")
        for i, mv in enumerate(("R", "L", "D", "r", "U", "B")):
            x, y = 120 + (i % 2) * 240, 140 + (i // 2) * 280
            a = m.MOVES[mv]
            still = {pl for pl in m.PLACES if m.dot(pl[0], a) <= 0}
            f.text(x, y - 96, mv, 30, True)
            cube(f, st, x, y, s, grey=still, hot={a})
            path = turn_path(mv, "front")
            if path:
                arrow(f, mv, x, y, s)
            w1, w2 = FACE_HOLD_WORDS[mv]
            f.text(x, y + 104, w1 + " corner", 19, cls="muted")
            f.text(x, y + 127, w2 + (" (hidden)" if mv == "B" else ""), 19, True)
        f.save("face-hold.svg")
    finally:
        CAM["mode"] = "corner"


def fig_two_holds():
    """The same solved puzzle in the two holds: face in front (the photos) and corner in front (this page)."""
    st = boaz_hold()
    s = 50
    f = Fig(640, 330, "The same puzzle held two ways. Left: a face toward you, orange in front, green on top, yellow "
                      "on the right. Right: turned a little to the left so the corner between orange, green and yellow "
                      "points at you, marked with a dot; orange is now the front left face, yellow the front right face")
    CAM["mode"] = "face"
    cube(f, st, 160, 150, s, hot={m.URF})
    CAM["mode"] = "corner"
    f.text(160, 40, "face toward you", 21, True)
    f.text(160, 300, "the photos' hold", 18, cls="muted")
    right_arrow(f, 320, 150)
    f.text(320, 128, "turn left", 17, True)
    f.text(320, 185, "a little", 17, True)
    cube(f, st, 480, 150, s, hot={m.URF})
    f.text(480, 40, "corner toward you", 21, True)
    f.text(480, 300, "this page's hold", 18, cls="muted")
    f.save("two-holds.svg")


def fig_x():
    s = 36
    f = Fig(640, 470, "Whole-puzzle turns. x: turn the whole puzzle about the front left face, so the front right "
                      "face goes up to the top. x2: twice, so top and bottom swap; the front left face stays")
    for row, mv in enumerate(("x", "x2")):
        y = 125 + row * 230
        f.text(320, y - 85, f"{mv}: {'front right face up to the top' if mv == 'x' else 'twice: top and bottom swap'}",
               22, True)
        cube(f, m.SOLVED, 170, y, s)
        right_arrow(f, 320, y)
        cube(f, m.run(mv), 470, y, s)
        f.text(170, y + 100, "before", 18, cls="muted")
        f.text(470, y + 100, f"after {mv}", 18, cls="muted")
    f.save("x.svg")


W = m.WHITE_TOP


def grey_but(st, keep_cols):
    """Grey every piece except the corners whose colours are in keep_cols, and the side centres."""
    out = set()
    for c in m.CORNERS:
        if m.colours_of(st, c) not in keep_cols:
            out |= {(c, n) for n in m.faces_of(c)}
    out |= {(f, f) for f in m.FACES if st[(f, f)] != m.D}
    return out


def fig_goal1():
    import random
    st = m.solve(m.run(m.scramble(random.Random(3), 30)))[0]
    f = Fig(420, 220, "Goal of Step 1: white centre on top with its four white corners, white up. Seen from the "
                      "front and turned round: the side colours of the corners match along each side; the side "
                      "centres can still be wrong")
    pair(f, st, 210, 100, 34, grey={(c, c) for c in m.FACES if c != m.U})
    f.save("goal1.svg")


def rows_fig(name, rows, label, h=230, s=32):
    """Rows of a case: title, moves, the views before, an arrow, the result (front view).
    rows: (title, moves, before, [views], tracked colours, keep colours)."""
    f = Fig(680, h * len(rows) + 10, label)
    for r, (title, moves, st, views, trk, keep) in enumerate(rows):
        y = h * r
        after = m.run(moves, st)
        cy = y + 64 + 1.9 * s
        f.text(20, y + 30, title, 21, True, anchor="start")
        f.text(660, y + 30, moves, 22, True, anchor="end")
        for i, v in enumerate(views):
            x = 110 + 180 * i
            cube(f, st, x, cy, s, view=v, track={m.piece_at(st, trk)}, grey=grey_but(st, keep))
            f.text(x, cy + 2.7 * s, VIEW_LABEL[v], 17, cls="muted")
        right_arrow(f, 420, cy)
        moved = {p for p in changed(st, after) if p in m.CORNERS and m.colours_of(after, p) in keep}
        tp = m.piece_at(after, trk)
        cube(f, after, 560, cy, s, hot=moved - {tp}, track={tp}, grey=grey_but(after, keep))
        f.text(560, cy + 2.7 * s, "after", 17, cls="muted")
    f.save(name)


def fig_step1():
    # shown on the second corner: one corner done, at the top left; the place facing you is empty
    piece = m.colours_of(W, m.URF)
    done = m.colours_of(W, m.ULF)
    keep = [done, piece]
    rows = []
    for title, seq in (("At the bottom left:", "D"), ("At the bottom right:", "D'"),
                       ("On top at the back:", "B D")):
        before = m.run(m.inverse(seq), W)
        rows.append((title, seq, before, ["front", "below"], piece, keep))
    rows_fig("s1-bring.svg", rows, "Bringing the white corner, outlined in orange, up to the corner that points at "
             "you. At the bottom left: D. At the bottom right: D prime. On top at the back: B, then D. The corner "
             "already done, at the top left, stays")
    rows = []
    for w, title in ((m.F, "White facing the front left:"), (m.R_, "White facing the front right:")):
        seq = m.TWIST[w]
        before = m.run(m.inverse(seq), W)
        rows.append((title, seq, before, ["front"], piece, keep))
    rows_fig("s1-twist.svg", rows, s=44, h=285, label="Twisting the corner that points at you, outlined in orange, so white is on top. "
             "White facing the front left face: D R D prime R prime. White facing the front right face: D prime "
             "L prime D L. The corner already done stays")
    # the next corner: y brings the empty place on the right to face you
    st = m.run("D", m.run(m.inverse(m.BRING["DRB"]), W))
    st = m.run(m.inverse("y"), W)
    nxt = m.colours_of(W, m.URF)
    f = Fig(640, 270, "After a corner is done, turn the whole puzzle so the empty place on its right comes to face "
                      "you: the corner just done is now at the top left. The next corner has white and the colour "
                      "of the front left side of that corner")
    s = 36
    first = m.colours_of(st, m.URF)
    for i, (t, title) in enumerate(((st, "corner done, facing you"), (m.run("y", st), "after turning: the next place"))):
        x = 160 + 320 * i
        f.text(x, 30, title, 19, True)
        cube(f, t, x, 140, s, track={m.piece_at(t, first)}, grey=grey_but(t, [first]))
        if i == 0:
            right_arrow(f, 320, 140)
            f.text(320, 120, "turn left", 17, True)
    f.text(320, 255, "the empty place on the right comes to face you", 18, cls="muted")
    f.save("s1-next.svg")


def down_arrow(f, x, y):
    f.p.append(f'<path d="M{x},{y-18} L{x},{y+8}" class="arrow" stroke-width="5"/>'
               f'<path d="M{x},{y+20} L{x-10},{y+4} L{x+10},{y+4} Z" class="head"/>')


def before_after(f, st, after, moves, s, kb, ka, views=("front", "back")):
    """Before (two views) on top, the moves and an arrow, after (two views) below."""
    f.text(210, 26, "before", 18, True)
    pair(f, st, 210, 115, s, views=views, **kb)
    down_arrow(f, 120, 262)
    f.text(140, 268, moves, 18, True, anchor="start")
    f.text(210, 316, "after", 18, True)
    pair(f, after, 210, 405, s, views=views, **ka)


def s2_cases():
    """Example states for Step 2 (white on the front left, held as the rule says)."""
    none = m.run(m.inverse(m.S), m.WHITE_FL)
    assert m.yellow_back(none) == 0 and none[(m.DRB, m.D)] == m.U and none[(m.DLB, m.D)] == m.U
    two = next(t for t in (m.run(m.inverse(m.S), m.held(none, h)) for h in m.X_HOLDS)
               if m.yellow_back(t) == 2 and t[(m.URB, m.U)] == m.U)
    return none, two


def centres(st):
    return {(f, f) for f in m.FACES}


def fig_step2():
    none, two = s2_cases()
    s = 30
    for name, st, trk, label in (
            ("s2-none.svg", none, {m.DRB, m.DLB}, "No yellow corner shows yellow on the back right face. Held with "
             "white on the front left and the two bottom back corners showing yellow on the bottom, outlined in "
             "orange. After S all four show yellow on the back right face"),
            ("s2-two.svg", two, {m.URB}, "Two yellow corners show yellow on the back right face. Held with white on "
             "the front left and the top right corner showing yellow on top, outlined in orange. After S none "
             "does: the case above")):
        after = m.run(m.S, st)
        f = Fig(420, 520, label)
        before_after(f, st, after, "S = R' r R r'", s, dict(track=trk, grey=centres(st)),
                     dict(hot={c for c in m.BACK}, grey=centres(after)), views=("front", "below"))
        f.save(name)


def fig_s_steps():
    none, _ = s2_cases()
    s = 30
    f = Fig(480, 440, "S move by move on the case with no yellow on the back right: R prime, r, R, r prime. Each "
                      "arrow shows the next turn; outlined pieces moved in the turn before")
    st, prev = none, None
    for i, mv in enumerate(m.S.split() + [None]):
        x, y = 80 + (i % 3) * 160, 120 + (i // 3) * 215
        if i >= 3:
            x += 80
        cube(f, st, x, y, s, hot=changed(prev, st) if prev else (), grey=centres(st))
        if mv:
            arrow(f, mv, x, y, s, w=5)
        f.text(x, y - 82, f"{i + 1}. {mv}" if mv else f"{i + 1}. done", 20, True)
        prev, st = st, (m.run(mv, st) if mv else st)
    f.save("s-steps.svg")


def s3_case():
    a = m.run(m.inverse(m.CYCLE), m.WHITE_FL)      # yellow centre on the back left
    assert a[(m.L_, m.L_)] == m.U
    return a


def s4_cases():
    """White on top. go: one right at the front left, go at once; flip: needs x2 first; none: no side centre right."""
    base = next(t for t in (m.whole(m.SOLVED, g) for g in m.ALL_TURNS) if t[(m.U, m.U)] == m.D)
    go = m.run(m.inverse(m.CYCLE), base)
    assert m.right_centres(go) == [m.F] and go[(m.R_, m.R_)] != m.opposite(m.f_colour(go, m.F))
    flip = m.run("x2", go)
    flip = next(t for t in (m.whole(flip, g) for g in m.ALL_TURNS) if t[(m.U, m.U)] == m.D and m.right_centres(t) == [m.F])
    assert flip[(m.R_, m.R_)] == m.opposite(m.f_colour(flip, m.F))
    none = next(t for t in (m.run(m.inverse(m.CYCLE), m.held(go, h)) for h in m.Y_HOLDS)
                if not m.right_centres(t))
    return none, go, flip


def fig_centres():
    s = 30
    a = s3_case()
    after = m.run(m.CYCLE, a)
    f = Fig(420, 520, "White on the front left, the yellow centre on the back left, outlined in orange. After S x2 S "
                      "it is on the back right face, with the yellow corners; the puzzle is upside down now")
    before_after(f, a, after, "S x2 S", s, dict(track={m.L_}), dict(hot=changed(a, after) & set(m.FACES),
                                                                     track={m.B}))
    f.save("s3.svg")
    none, go, flip = s4_cases()
    for name, st, label, pre in (
            ("s4-none.svg", none, "White on top, yellow at the bottom, and none of the four side centres right. "
             "After S x2 S exactly one of them is right", ""),
            ("s4-go.svg", go, "White on top; the right side centre at the front left. The front right centre is not "
             "the colour opposite the front left, so go: after S x2 S every centre is right", ""),
            ("s4-x2.svg", flip, "The front right centre, outlined in orange, is the colour opposite the front left "
             "face. Do x2 first; then S x2 S solves the puzzle", "x2 ")):
        after = m.run(pre + m.CYCLE, st)
        f = Fig(420, 520, label)
        trk = {m.R_} if pre else set()
        before_after(f, st, after, pre + "S x2 S", s, dict(track=trk),
                     dict(hot=changed(m.run(pre, st), after) & set(m.FACES)))
        f.save(name)
    assert m.is_solved(m.run(m.CYCLE, go)) and m.is_solved(m.run("x2 " + m.CYCLE, flip))


# ---------------------------------------------------------------- animations (anim.js)

WHOLE_TEXT = {"x": "turn the whole puzzle: front right face up to the top", "x'": "turn the whole puzzle: top down to the front right",
              "x2": "turn the whole puzzle half round: top and bottom swap", "y": "turn the whole puzzle a quarter left"}


def anim_data(start, rounds, label, views=("front", "back"), grey_fn=None):
    """Player data: a base picture (two views, every sticker tagged), then the colours after
    each move. rounds: (title, caption, moves). x and y moves turn the whole puzzle (no arrow)."""
    s, w, h = 30, 400, 200
    f = Fig(w, h, label)
    xs = dict(zip(views, (95, 305)))
    for v, x in xs.items():
        cube(f, start, x, 95, s, view=v, tag=True)
        f.text(x, 180, VIEW_LABEL[v], 13, cls="muted")
    for p in m.CORNERS + m.FACES:
        f.p.append(f'<g data-hot="{p}" style="display:none">')
        for v, x in xs.items():
            outline(f, x, 95, s, v, [(p, "hot", 4)])
        f.p.append("</g>")
    for mv in sorted({mv for _, _, ms in rounds for mv in ms}):
        f.p.append(f'<g data-mv="{mv}" style="display:none">')
        if mv[0] in "xy":
            f.text(200, 24, WHOLE_TEXT[mv], 16, True)
        else:
            arrow(f, mv, xs["front"], 95, s, w=5)
        f.p.append("</g>")
    keys = [key(v, pl) for v in xs for pl in m.PLACES if visible(v, pl[1])]
    places = [(v, pl) for v in xs for pl in m.PLACES if visible(v, pl[1])]

    def frame(st, prev, mv):
        g = grey_fn(st) if grey_fn else set()
        hot = [] if (prev is None or mv[0] in "xy") else [str(p) for p in changed(prev, st)]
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
    mid = m.run(m.S, two)
    turn = next(h for h in m.X_HOLDS[1:] if m.held(mid, h)[(m.DRB, m.D)] == m.U and m.held(mid, h)[(m.DLB, m.D)] == m.U)
    out = {}
    out["step2"], end = anim_data(two, [("S", "no yellow corner shows yellow on the back right now.", m.S.split()),
                                        ("turn", "the two bottom back corners show yellow on the bottom.", [turn]),
                                        ("S", "all four yellow corners show yellow on the back right.",
                                         m.S.split())],
                                  "Animation of Step 2 from two yellow corners right: S, turn, S",
                                  views=("front", "below"), grey_fn=centres)
    assert m.yellow_back(end) == 4
    out["cycle"], end = anim_data(s3_case(), [("S x2 S", "the yellow centre is on the back right.", m.CYCLE.split())],
                                  "Animation of Step 3: S x2 S takes the yellow centre from the back left to the "
                                  "back right")
    assert end[(m.B, m.B)] == m.U
    none, go, flip = s4_cases()
    out["step4"], end = anim_data(flip, [("x2", "now the front right centre is not the colour opposite the front "
                                          "left.", ["x2"]),
                                         ("S x2 S", "every centre is right.", m.CYCLE.split())],
                                  "Animation of Step 4: x2, then S x2 S")
    assert m.is_solved(end)
    with open(os.path.join(HERE, "anim.js"), "w") as fh:
        fh.write("// Generated by figures.py from model.py. Do not edit by hand.\n")
        fh.write("window.ANIM = " + json.dumps(out, separators=(",", ":")) + ";\n")
    print("wrote anim.js")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith(".svg") and old != "icon.svg":
            os.remove(os.path.join(OUT, old))
    check_arrows()
    fig_icon()
    fig_hold()
    fig_turns()
    fig_turn_rows()
    fig_quiz()
    fig_face_hold()
    fig_two_holds()
    fig_x()
    fig_goal1()
    fig_step1()
    fig_step2()
    fig_s_steps()
    fig_centres()
    animations()
