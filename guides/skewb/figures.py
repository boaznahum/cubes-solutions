"""Draw the pictures for the Skewb page into img/*.svg, and the animation data anim.js, from model.py states.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
The puzzle is drawn as you hold it: the front face toward you (on the left of the drawing),
seen a little from above and from the right, so the top and the right face show too. When a
hidden piece matters, a second drawing shows the puzzle turned half round (top still on top).
Pieces that moved get a thick outline; the piece the reader tracks is outlined in orange.
Turn arrows run over the top front edge next to the turning corner: down = from the top onto
the front, up = from the front onto the top (as on the Polaris page). figures.py checks that
each arrow agrees with the model (a down move brings the top centre to the front).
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
VIEW = [m.U, m.F, m.R_]                                   # faces the drawing shows: top, front, right
VIEWS = {"front": lambda v: v,
         "back": lambda v: (-v[0], v[1], -v[2])}          # turned half round, top on top: the back is now in front


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle"):
        if not BW and TAG == 15:                           # a picture of the page (the cheat sheets have big words already)
            size = max(size, -(-17 * self.w // 560))       # on a phone no word is smaller than "front" in hold.svg (#313)
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def svg(self):
        style = STYLE.replace("#1f62c8", "#1f1f1c").replace("#8fb6f0", "#ecebe6") if BW else STYLE       # no blue arrows
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{self.label}">{style}' + "\n".join(self.p) + "</svg>")

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(self.svg() + "\n")
        print("wrote img/" + name)


CAM = {"mode": "face"}         # the front face toward you, seen a little from above and from the right


def _face_basis(pitch_deg=22):
    yaw, pitch = math.radians(28), math.radians(pitch_deg)
    d = (math.sin(yaw) * math.cos(pitch), math.sin(pitch), math.cos(yaw) * math.cos(pitch))
    e1 = (d[2], 0.0, -d[0])
    n = math.hypot(e1[0], e1[2])
    e1 = (e1[0] / n, 0.0, e1[2] / n)
    e2 = (d[1] * e1[2] - d[2] * e1[1], d[2] * e1[0] - d[0] * e1[2], d[0] * e1[1] - d[1] * e1[0])
    return e1, e2


FACE_E1, FACE_E2 = _face_basis()
LOW_E1, LOW_E2 = _face_basis(-22)        # the same hold, seen a little from below: front, right and bottom


def proj(v, ox, oy, s):
    x, y, z = v
    if CAM["mode"] in ("face", "low"):
        e1, e2 = (FACE_E1, FACE_E2) if CAM["mode"] == "face" else (LOW_E1, LOW_E2)
        return (ox + sum(a * b for a, b in zip(v, e1)) * 0.92 * s,
                oy - sum(a * b for a, b in zip(v, e2)) * 0.92 * s)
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
    return VIEWS[view](n) in ([m.D, m.F, m.R_] if CAM["mode"] == "low" else VIEW)


def key(view, place):
    p, n = place
    return view + ":" + ",".join(map(str, p)) + ":" + ",".join(map(str, n))


HIDDEN = {"left": m.L_, "back": m.B, "bottom": m.D}
SHADOW_D = {"left": 1.8, "back": 4.1, "bottom": 2.0}   # how far out a shadow face floats (the cube's half-width is 1)


OPEN_E2 = _face_basis(58)[1]   # the bottom's shadow is laid more open than the puzzle's own view, else it is a thin strip


def shift(poly, off):
    return [tuple(a + b for a, b in zip(p, off)) for p in poly]


def shadow_pts(poly, n, ox, oy, s):
    """The points of a sticker of the hidden face n, floating beside the puzzle."""
    name = next(k for k, v in HIDDEN.items() if v == n)
    if name != "bottom":
        return pts(shift(poly, tuple(SHADOW_D[name] * k for k in n)), ox, oy, s)
    cx, cy = proj(tuple((1 + SHADOW_D[name]) * k for k in n), ox, oy, s)
    flat = [(sum(a * b for a, b in zip(p, FACE_E1)), p[0] * OPEN_E2[0] + p[2] * OPEN_E2[2]) for p in poly]
    return " ".join(f"{cx + 0.92 * s * a:.1f},{cy - 0.92 * s * b:.1f}" for a, b in flat)


BW = False                     # the black-and-white sheet: letters for colours, light grey for what doesn't matter
LETTER = {m.U: "Y", m.D: "W", m.F: "B", m.B: "G", m.R_: "R", m.L_: "O"}


def middle(points):
    xy = [tuple(map(float, q.split(","))) for q in points.split()]
    return tuple(sum(q[i] for q in xy) / len(xy) for i in (0, 1))


TAG = 15           # the size of the words back, left and bottom; bigger in the cheat sheets, where pictures are small


def cube(f, st, ox, oy, s=40, view="front", hot=(), track=(), grey=(), tag=False, mark=True, shadows=()):
    """Draw state st. hot / track = piece positions (corner or centre) to outline; grey = places drawn grey.
    shadows = names of hidden faces that float beside the puzzle, seen through it (as in the bandaged 5x5)."""
    T = VIEWS[view]
    offs = [HIDDEN[name] for name in shadows]
    draw = lambda n, poly: (shadow_pts(poly, n, ox, oy, s) if n in offs else pts([T(q) for q in poly], ox, oy, s))  # noqa: E731
    letters = []                                           # after all stickers, so that none covers them
    for n in offs + [n for n in m.FACES if visible(view, n)]:
        u, v = axes(n)
        sq = [tuple(n[i] + a * u[i] + b * v[i] for i in range(3)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        f.p.append(f'<polygon points="{draw(n, sq)}" class="body"/>')
        for pl in m.PLACES:
            if pl[1] != n:
                continue
            poly = shrink(sticker_poly(pl), 0.965 if BW else 0.9)          # thin lines: the thick outline stands out
            col = GREY if pl in grey else HEX[st[pl]]
            if BW:
                col = "#dedcd5" if pl in grey else "#ffffff"
            k = f' data-k="{key(view, pl)}"' if tag else ""
            f.p.append(f'<polygon{k} points="{draw(n, poly)}" fill="{col}" class="ln" stroke-width="1"/>')
            if BW and mark and pl not in grey:
                (x, y), size = middle(draw(n, poly)), (0.44 if pl[0] == n else 0.23 if n == m.U else 0.25 if n == m.R_ else 0.29) * s
                letters.append(f'<text x="{x:.1f}" y="{y + 0.36 * size:.1f}" font-size="{size:.0f}" font-weight="700" '
                           f'text-anchor="middle">{LETTER[st[pl]]}</text>')
    f.p += letters
    items = [(p, "hot", 5.5 if BW else 3.2) for p in hot] + [(p, "ln", 6.5) for p in track] + [(p, "track", 3.6) for p in track]
    outline(f, ox, oy, s, view, items, offs)
    for name in shadows:                                   # its name, on the side away from the puzzle
        n = HIDDEN[name]
        x, y = proj(tuple((1 + SHADOW_D[name]) * k for k in n), ox, oy, s)
        if name == "bottom":
            f.text(x + 0.95 * s, y + 0.75 * s, name, TAG, cls="muted", anchor="start")
            if TAG == 15:                                  # no room for it in a cheat sheet
                f.text(x - 0.6 * s, y + 0.86 * s + max(18, f.w / 27), "front edge", 14, cls="muted")
        else:
            f.text(x, y - 1.1 * s - 4, name, TAG, cls="muted")


def outline(f, ox, oy, s, view, items, offs=None):
    offs = offs or []
    T = VIEWS[view]
    for p, cls, w in items:
        for pl in m.PLACES:
            if pl[0] == p and (visible(view, pl[1]) or pl[1] in offs):
                poly = shrink(sticker_poly(pl), 0.97)
                shown = shadow_pts(poly, pl[1], ox, oy, s) if pl[1] in offs else pts([T(q) for q in poly], ox, oy, s)
                w = w * 0.6 if pl[1] in offs and not BW else w
                f.p.append(f'<polygon points="{shown}" class="{cls}" fill="none" '
                           f'stroke-width="{w}" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- turn arrows

def is_down(mv):
    return m.WORDS[mv].endswith("down")


PURPLE, EDGE = "#8f35e6", "#ffffff"    # an arrow on the puzzle, light and dark page: as in the apps and the other guides (#205)


def arrow(f, mv, ox, oy, s, view="front", w=6):
    """Polaris-style arrow over the top front edge next to the turning corner."""
    cx = 0.5 if mv[0] == "R" else -0.5
    pts_ = [(cx, 1.03, -0.15), (cx, 1.03, 0.55), (cx, 1.03, 1.03), (cx, 0.55, 1.03), (cx, -0.2, 1.03)]
    if not is_down(mv):
        pts_ = pts_[::-1]
    xy = [proj(v, ox, oy, s) for v in pts_]
    (x0, y0), (x1, y1) = xy[-2], xy[-1]
    ang = math.atan2(y1 - y0, x1 - x0)
    hl = 2.6 * w + 4
    bx, by = x1 - 0.6 * hl * math.cos(ang), y1 - 0.6 * hl * math.sin(ang)
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in xy[:-1]) + f" L{bx:.1f},{by:.1f}"
    l, r = ang + 2.6, ang - 2.6
    head = (f"M{x1:.1f},{y1:.1f} L{x1 + hl*math.cos(l):.1f},{y1 + hl*math.sin(l):.1f} "
            f"L{x1 + hl*math.cos(r):.1f},{y1 + hl*math.sin(r):.1f} Z")
    line = 'stroke-linejoin="round" stroke-linecap="round"'
    f.p.append(f'<path d="{d}" class="case" stroke-width="{w + 5}" {line}/>'
               f'<path d="{head}" fill="{EDGE}" stroke="{EDGE}" stroke-width="5" stroke-linejoin="round"/>')
    f.p.append(f'<path d="{d}" fill="none" stroke="{PURPLE}" stroke-width="{w}" {line}/><path d="{head}" fill="{PURPLE}"/>')


def check_arrows():
    """A down arrow runs from the top onto the front: the model must bring the top centre to the front."""
    for mv in m.WORDS:
        st = m.run(mv)
        assert (st[(m.F, m.F)] == m.U) == is_down(mv), mv
        assert (st[(m.U, m.U)] == m.F) == (not is_down(mv)), mv
    print("ok  every turn arrow points the way the model turns")


# ---------------------------------------------------------------- layout helpers

def changed(a, b):
    return {p for (p, n) in m.PLACES if a[(p, n)] != b[(p, n)]}


def say(seq):
    """A sequence as the page writes it on an arrow: one line per part, | between lines.
    A single corner move gets its words too; whole-puzzle turns are words."""
    w = {"y": "turn left", "y'": "turn right", "y2": "half round", "side": "lay on its side"}
    parts = seq.split()
    if len(parts) == 1 and parts[0] in m.WORDS:
        return f"{m.WORDS[parts[0]]} ({parts[0]})"
    out, run_ = [], []
    for x in parts:
        if x in w:
            if run_:
                out.append(" ".join(run_))
                run_ = []
            out.append(w[x])
        else:
            run_.append(f"{m.WORDS[x]} ({x})" if len(parts) <= 3 else x)
    if run_:
        out.append(" ".join(run_))
    return "|".join(out)


def move_arrow(f, x, y, top="", bottom="", length=100):
    """A right arrow between two pictures with the move written on it."""
    f.p.append(f'<path d="M{x - length / 2:.0f},{y} L{x + length / 2 - 16:.0f},{y}" class="arrow" stroke-width="5"/>'
               f'<path d="M{x + length / 2:.0f},{y} L{x + length / 2 - 20:.0f},{y - 12} L{x + length / 2 - 20:.0f},{y + 12} Z" '
               f'class="head"/>')
    for i, line in enumerate(t for t in top.split("|") if t):
        f.text(x, y - 16 - 24 * (len(top.split("|")) - 1 - i), line, 20, True)
    for i, line in enumerate(t for t in bottom.split("|") if t):
        f.text(x, y + 34 + 24 * i, line, 20, True)


def front_label(f, x, y, s, text="front"):
    fx, fy = proj((0, -1.0, 1), x, y, s)
    f.text(fx, fy + 26 + (TAG - 15) / 2, text, TAG + 2, True)


STAR_LINES = "R' L R L'|half round|R' L R L'"       # the star algorithm on an arrow
assert " ".join(STAR_LINES.split("|")).replace("half round", "y2") == m.STAR


def chain(name, label, rows, s=50, arrow_w=150):
    """Rows of cubes and moves from left to right. A row is (title, items); an item is the text on an arrow,
    or (state, options of cube(), caption). Floating faces get the room they need."""
    # an arrow with its words below it ("//...") goes under the back face: the picture gets narrower, the cubes bigger
    under = any(isinstance(it, str) and it.startswith("//") for _, items in rows for it in items)

    def room(kw):                                          # left, right, up, down, in cube sizes
        sh = kw.get("shadows", ())
        return (2.75 if "left" in sh else 1.3, 1.5 if under and "back" in sh else 3.05 if "back" in sh else 2.2 if "bottom" in sh else 1.3,
                3.15 if "back" in sh else 1.95 if "left" in sh else 1.25, (3.7 if TAG == 15 else 3.0) if "bottom" in sh else 1.25)
    laid, w, y = [], 0, 6
    for title, items in rows:
        cubes = [it for it in items if not isinstance(it, str)]
        up = max(room(kw)[2] for _, kw, _ in cubes) * s
        if any(isinstance(it, str) and it.count("|") >= 2 for it in items):
            up = max(up, 90)                               # three lines of moves over an arrow
        down = max(room(kw)[3] for _, kw, _ in cubes) * s + 30 + (22 if any(c for _, _, c in cubes) else 0)
        down = max([down] + [22 + 24 * (it.count("|") + 1) for it in items if isinstance(it, str) and it.startswith("//")])
        width = sum(arrow_w if isinstance(it, str) else sum(room(it[1])[:2]) * s for it in items)
        y += 30 if title else 0
        laid.append((title, items, y, y + up, width))
        y, w = y + up + down + 12, max(w, width)
    w += 24
    f = Fig(round(w), round(y), label)
    for title, items, top, cy, width in laid:
        if title:
            f.text(12, top - 8, title, 20, True, anchor="start")
        x = (w - width) / 2
        for it in items:
            if isinstance(it, str):
                move_arrow(f, x + arrow_w / 2, cy, *it.split("//"), length=min(110, arrow_w - 30))
                x += arrow_w
                continue
            st, kw, cap = it
            left, right = room(kw)[0] * s, room(kw)[1] * s
            x += left
            cube(f, st, x, cy, s, **kw)
            if "bottom" in kw.get("shadows", ()):          # below the face there is no room for the word
                fx, fy = proj((0, 0, 1), x, cy, s)
                f.text(fx, fy + 6, "front", 15, True, cls="on")
            else:
                front_label(f, x, cy, s)
            if cap:
                f.text(x, cy + 1.25 * s + 46, cap, 15, cls="muted")
            x += right
    f.save(name)


def centres(st):
    return {(fc, fc) for fc in m.FACES}


def grey_but(st, keep_cols):
    """Grey every corner except those whose colours are in keep_cols, and the side centres."""
    out = set()
    for c in m.CORNERS:
        if m.colours_of(st, c) not in keep_cols:
            out |= {(c, n) for n in m.faces_of(c)}
    out |= {(fc, fc) for fc in m.FACES if st[(fc, fc)] != m.D}
    return out


# ---------------------------------------------------------------- the notation

def fig_icon():
    CAM["mode"] = "corner"
    f = Fig(64, 64, "Skewb")
    st = m.run("R L'")
    for n in VIEW:
        u, v = axes(n)
        sq = [tuple(n[i] + a * u[i] + b * v[i] for i in range(3)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        f.p.append(f'<polygon points="{pts(sq, 32, 32, 15)}" fill="#26262a"/>')
        for pl in m.PLACES:
            if pl[1] == n:
                f.p.append(f'<polygon points="{pts(shrink(sticker_poly(pl), 0.84), 32, 32, 15)}" fill="{HEX[m.SOLVED[pl]]}"/>')
    CAM["mode"] = "face"
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Skewb">\n'
                 + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


def fig_hold(name="hold.svg"):
    f = Fig(560, 330, "How to hold the Skewb: a face toward you is the front, the top up. The two corners that turn "
                      "are the top corners of the front face: the Left corner and the Right corner")
    s, x, y = 70, 280, 165
    cube(f, m.SOLVED, x, y, s, hot={m.URF, m.ULF}, mark=False)
    front_label(f, x, y, s)
    for c, txt, anchor, dx in ((m.ULF, "Left corner", "end", -60), (m.URF, "Right corner", "start", 60)):
        px, py = proj(c, x, y, s)
        f.p.append(f'<path d="M{px:.0f},{py:.0f} L{px + dx:.0f},{py - 55:.0f}" class="arrow" stroke-width="2.5"/>')
        f.text(px + dx + (6 if anchor == "start" else -6), py - 58, txt, 22, True, anchor=anchor)
    tx, ty = proj((0, 1, 0), x, y, s)
    f.text(tx, ty + 6, "top", 18, True, cls="on")
    rx, ry_ = proj((1, 0, 0), x, y, s)
    f.text(rx + 62, ry_, "right", 18, True)
    f.save(name)


def fig_moves():
    for mv in ("R'", "R", "L", "L'"):
        f = Fig(640, 290, f"{m.WORDS[mv]} ({mv}), on a solved puzzle. Before: the arrow next to the "
                          f"{'Right' if mv[0] == 'R' else 'Left'} corner. After: the pieces that moved are outlined")
        s = 58
        after = m.run(mv)
        cube(f, m.SOLVED, 150, 140, s, hot={m.MOVES[mv[0]]})
        arrow(f, mv, 150, 140, s)
        front_label(f, 150, 140, s)
        move_arrow(f, 320, 140, m.WORDS[mv], mv)
        cube(f, after, 490, 140, s, hot=changed(m.SOLVED, after))
        front_label(f, 490, 140, s)
        f.save(f"move-{m.WORDS[mv].replace(' ', '-').lower()}.svg")


def fig_whole_turns():
    for name, seq, top, bottom, label in (
            ("turn-left.svg", "y", "turn left|top stays on top", "", "Turn the whole puzzle a quarter to the left, the top "
             "staying on top: the front goes to the left and the right face comes to the front"),
            ("turn-half.svg", "y2", "turn half round|top stays on top", "", "Turn the whole puzzle half round, the top "
             "staying on top: the back comes to the front"),
            ("turn-side.svg", "side", "lay it on|its side", "top goes|to the right", "Lay the whole puzzle on its side: "
             "the top goes to the right, the bottom to the left, the front stays in front")):
        f = Fig(640, 290, label)
        s = 58
        cube(f, m.SOLVED, 150, 140, s)
        front_label(f, 150, 140, s)
        move_arrow(f, 320, 140, top, bottom)
        cube(f, m.run(seq), 490, 140, s)
        front_label(f, 490, 140, s)
        f.save(name)


# ---------------------------------------------------------------- Step 1

def fig_goal(name, st, grey, label):
    """A step's goal: one view, and the three hidden faces floating beside it. Blue in front, as in the hold."""
    assert st[(m.DRF, m.F)] == m.F and m.white_face_done(st)
    f = Fig(440, 400, label + ". The left, back and bottom faces float beside the puzzle, seen through it")
    cube(f, st, 190, 180, 50, grey=grey, shadows=("left", "back", "bottom"))
    fx, fy = proj((0, 0, 1), 190, 180, 50)
    f.text(fx, fy + 6, "front", 17, True, cls="on")
    f.save(name)


def fig_goal1():
    import random
    st = m.solve(m.run(m.scramble(random.Random(3), 30)))[0]
    st = next(t for t in (m.held(st, h) for h in m.TURNS) if t[(m.DRF, m.F)] == m.F)
    fig_goal("goal1.svg", st, grey_but(st, [m.colours_of(st, c) for c in m.BOTTOM]),
             "Goal of Step 1: the white centre and its four white corners at the bottom, white down; on each side the "
             "two bottom corners show the same colour. The top corners and the other centres are grey: they can be "
             "anything")


def rows_fig(name, rows, label, bottom=False, s=50):
    """Rows: title, before, the move on the arrow, after. rows: (title, moves, before, tracked colours, keep colours).
    bottom = the bottom face floats below the puzzle: there the white sticker of a twist ends."""
    w, h = (480, 335) if bottom else (530, 245)            # narrow, so that a phone shows the Skewbs and the words large (#313)
    f = Fig(w, h * len(rows) + 10, label + (". The bottom face floats below the puzzle, seen through it" if bottom else ""))
    for r, (title, moves, st, trk, keep) in enumerate(rows):
        after = m.run(moves, st)
        cy = h * r + (108 if bottom else 118)
        f.text(12, h * r + 28, title, 21, True, anchor="start")
        for x, state in ((84, st), (w - (106 if bottom else 84), after)):
            tp = m.piece_at(state, trk)
            moved = {p for p in changed(st, after) if p in m.CORNERS and m.colours_of(after, p) in keep} - {tp}
            cube(f, state, x, cy, s, track={tp}, hot=moved if state is after else (), grey=grey_but(state, keep),
                 shadows=("bottom",) if bottom else ())
            if bottom:
                fx, fy = proj((0, 0, 1), x, cy, s)
                f.text(fx, fy + 5, "front", 14, True, cls="on")
            else:
                front_label(f, x, cy, s)
        move_arrow(f, w / 2 - (4 if bottom else 0), cy, say(moves), length=90 if bottom else 120)
    f.save(name)


def white_shows(seq, start, views=("front",)):
    """A state in which seq takes the corner from start to the bottom front right (or up to the top), with its white
    sticker on a face the reader sees, before and after. The corner may still need its twist."""
    piece = m.colours_of(m.SOLVED, m.DRF)
    for twist in m.TWIST.values():
        after = m.run(m.inverse(twist), m.SOLVED)
        if seq == m.FROM_BACK:                             # it goes up to the top: before "bring it down"
            after = m.run(m.inverse(m.BRING[m.cname(m.corner_moves(seq)[start])]), after)
        before = m.run(m.inverse(seq), after)
        assert m.piece_at(before, piece) == start
        if all(any(visible(v, m.facing(st, m.piece_at(st, piece), m.D)) for v in vs)
               for st, vs in ((before, views), (after, ("front",)))):
            return before
    raise AssertionError("white never shows")


def fig_step1():
    W = m.SOLVED
    piece = m.colours_of(W, m.DRF)
    done = m.colours_of(W, m.DLF)
    keep = [done, piece]
    rows = []
    for where, title in (("ULF", "On top at the front left:"), ("URB", "On top at the back right:")):
        seq = m.BRING[where]
        before = white_shows(seq, m.NAMED[where])
        rows.append((title, seq, before, piece, keep))
    rows_fig("s1-bring.svg", rows, "Bringing the white corner, outlined in orange, down to the bottom front right. "
             "On top at the front left: Right down. On top at the back right: Right up. The corner already done, at "
             "the bottom front left, stays")
    rows = []
    for w, title in ((m.F, "White facing the front:"), (m.R_, "White facing the right:")):
        seq = m.TWIST[w]
        before = m.run(m.inverse(seq), W)
        rows.append((title, seq, before, piece, keep))
    rows_fig("s1-twist.svg", rows, "Twisting the corner at the bottom front right, outlined in orange, so white faces "
             "down. White facing the front: L R L prime R prime. White facing the right: R L R prime L prime. The "
             "corner already done stays", bottom=True)
    # the second corner at the bottom back left
    top = m.corner_moves(m.FROM_BACK)[m.DLB]
    before = white_shows(m.FROM_BACK, m.DLB, views=("front", "back"))
    assert m.piece_at(before, piece) == m.DLB and m.piece_at(m.run(m.FROM_BACK, before), piece) == top
    def part(seq, **kw):
        st = m.run(seq, before)
        return (st, dict(kw, track={m.piece_at(st, piece)}, grey=grey_but(st, keep)), "")
    assert m.FROM_BACK == "y2 R y2"
    chain("s1-back.svg", "The second corner, outlined in orange, at the bottom back left. The left and back faces "
          "float beside the puzzle, seen through it: the corner is on both. Turn half round, Right up, turn half round "
          "back: it is on top at the back right. Then bring it down as above",
          [("Second corner, at the bottom back left:", [part("", shadows=("left", "back")), "half round", part("y2")]),
           ("", ["Right up (R)", part("y2 R"), "half round", part("y2 R y2")])], s=44)
    # the next place: turn left
    st = m.run("y'", W)
    first = m.colours_of(st, m.DRF)
    f = Fig(640, 290, "After a corner is done at the bottom front right, turn the whole puzzle a quarter to the left: "
                      "the corner goes to the bottom front left, and the next empty place comes to the bottom front "
                      "right")
    s = 50
    cube(f, st, 140, 130, s, track={m.piece_at(st, first)}, grey=grey_but(st, [first]))
    front_label(f, 140, 130, s)
    move_arrow(f, 320, 130, "turn left|top stays on top", length=110)
    t = m.run("y", st)
    cube(f, t, 500, 130, s, track={m.piece_at(t, first)}, grey=grey_but(t, [first]))
    front_label(f, 500, 130, s)
    f.text(320, 270, "the corner done goes to the bottom front left", 17, cls="muted")
    f.save("s1-next.svg")


# ---------------------------------------------------------------- Steps 2 to 4

def s2_cases():
    none = m.run(m.inverse(m.SLEDGE))
    assert m.yellow_up(none) == 0 and m.facing(none, m.URF, m.U) == m.R_ and m.facing(none, m.URB, m.U) == m.R_
    two = next(t for t in (m.run(m.inverse(m.SLEDGE), m.held(none, h)) for h in m.TURNS)
               if m.yellow_up(t) == 2 and m.facing(t, m.URF, m.U) == m.F)
    return none, two


def side_centres(st):
    """The five centres that don't matter in Step 2: all but the white one."""
    return {(fc, fc) for fc in m.FACES if st[(fc, fc)] != m.D}


def fig_goal2():
    st = m.run(m.STAR)                                     # every corner done, the centres mixed
    st = m.held(st, next(h for h in m.TURNS if m.held(st, h)[(m.DRF, m.F)] == m.F))
    assert m.yellow_up(st) == 4
    fig_goal("goal2.svg", st, side_centres(st), "Goal of Step 2: all four top corners show yellow on top, so every "
             "corner is done. The yellow centre and the side centres are grey: they can be anything")


def fig_step2():
    """One view each: everything the case is recognised by, and the yellow that comes up, shows from the front."""
    none, two = s2_cases()
    s, y = 58, 100
    for name, st, trk, label in (
            ("s2-none.svg", none, {m.URF, m.URB}, "No yellow on top. Held with the two right corners, outlined in "
             "orange, showing their yellow on the right face. After the sledgehammer all four top corners show "
             "yellow on top"),
            ("s2-two.svg", two, {m.URF}, "Two corners with yellow on top. Held with a twisted corner at the top front "
             "right, its yellow facing the front, outlined in orange. After the sledgehammer none does: the case "
             "with no yellow on top")):
        after = m.run(m.SLEDGE, st)
        f = Fig(560, 205, label)
        cube(f, st, 95, y, s, track=trk, grey=centres(st))
        front_label(f, 95, y, s)
        move_arrow(f, 280, y, "R' L R L'", length=110)
        cube(f, after, 465, y, s, hot=set(m.TOP), grey=centres(after))
        front_label(f, 465, y, s)
        f.save(name)


def fig_sledge_steps():
    none, _ = s2_cases()
    s = 34
    f = Fig(480, 470, "The sledgehammer move by move: Right down, Left down, Right up, Left up. Each arrow shows the "
                      "next move; outlined pieces moved in the move before")
    st, prev = none, None
    for i, mv in enumerate(m.SLEDGE.split() + [None]):
        x, y = 80 + (i % 3) * 160, 130 + (i // 3) * 225
        if i >= 3:
            x += 80
        cube(f, st, x, y, s, hot=changed(prev, st) if prev else (), grey=centres(st))
        front_label(f, x, y, s)
        if mv:
            arrow(f, mv, x, y, s, w=5)
        f.text(x, y - 82, f"{i + 1}. {m.WORDS[mv]}" if mv else f"{i + 1}. done", 19, True)
        prev, st = st, (m.run(mv, st) if mv else st)
    f.save("sledge-steps.svg")


def s3_case():
    a = m.run(m.inverse(m.STAR))
    assert a[(m.B, m.B)] == m.U
    return a


def s4_upright():
    """Step 4 as it begins, white down. go and half: one side centre matches, on the right, blue in front (laid on its
    side, the top centre belongs in front / at the back). none: none matches, and the first round leads to go or half."""
    sides = (m.F, m.R_, m.B, m.L_)
    found = {}
    for st in m.white_face_states():
        t = m.step3(m.step2(st))
        t = next(x for x in (m.held(t, h) for h in m.TURNS) if m.f_colour(x, m.F) == m.F)
        right = [f for f in sides if t[(f, f)] == m.f_colour(t, f)]
        if right == [m.R_]:
            laid = m.run("side", t)
            found.setdefault("go" if laid[(m.U, m.U)] == m.f_colour(laid, m.F) else "half", t)
    for end in (found["go"], found["half"]):
        t = m.run(m.inverse(f"side {m.STAR} side"), end)
        if not any(t[(f, f)] == m.f_colour(t, f) for f in sides) and t[(m.U, m.U)] == m.U:
            found.setdefault("none", t)
    return found["go"], found["half"], found["none"]


def s4_cases():
    """The two cases with one match, laid on the side (white left, yellow right, the match at the bottom)."""
    go, half, _ = s4_upright()
    go, half = m.run("side", go), m.run("side", half)
    assert go[(m.D, m.D)] == m.f_colour(go, m.D) and go[(m.U, m.U)] == m.f_colour(go, m.F)
    assert half[(m.D, m.D)] == m.f_colour(half, m.D) and half[(m.U, m.U)] == m.f_colour(half, m.B)
    return go, half


def not_yet(st):
    """The centres that don't matter in Step 3: all but the white and the yellow one."""
    return {(fc, fc) for fc in m.FACES if st[(fc, fc)] not in (m.U, m.D)}


def fig_step3():
    st = m.SOLVED                                          # the side centres are drawn grey: any will do
    fig_goal("goal3.svg", st, not_yet(st), "Goal of Step 3: the yellow centre on top; all corners and the white "
             "centre stay done. The four side centres are grey: they can be anything")
    a = s3_case()
    after = m.run(m.STAR, a)
    chain("s3.svg", "The yellow centre, outlined in orange, at the back. After Right down, Left down, Right up, Left "
          "up, half round and the same four it is on top. The back face floats behind the puzzle, seen through it",
          [("", [(a, dict(track={m.B}, grey=not_yet(a), shadows=("back",)), ""), STAR_LINES,
                 (after, dict(track={m.U}, hot=changed(a, after) & set(m.FACES) - {m.U}, grey=not_yet(after)), "")])])


LAY, STAND = "lay it on|its side//top goes|to the right", "stand it up//top goes|to the right"


def fig_step4():
    fig_goal("goal4.svg", m.SOLVED, (), "Goal of Step 4: every centre the colour of its face: solved")
    go, half, none = s4_upright()
    hidden = ("back", "bottom")
    for name, up, title, turn, label in (
            ("s4-go.svg", go, "The top centre has the colour of the front:", "", "The top centre, outlined in orange, "
             "has the colour of the front face"),
            ("s4-half.svg", half, "The top centre hasn't the colour of the front:", "y2", "The top centre, outlined in "
             "orange, has the colour of the back face. Turn half round")):
        laid = m.run("side", up)
        ready = m.run(turn, laid)
        end = m.run(m.STAR, ready)
        assert m.is_solved(end)
        done = (end, dict(hot=changed(m.run("y2", ready), end) & set(m.FACES)), "")
        row2 = ["half round", (ready, dict(track={m.U}), ""), STAR_LINES, done] if turn else [STAR_LINES, done]
        chain(name, "The centre that matches is on the right. Lay the puzzle on its side: it goes to the bottom, "
              "white to the left, yellow to the right. " + label + ". After Right down, Left down, Right up, Left up, "
              "half round and the same four every centre matches. The back and bottom faces float beside the puzzle",
              [(title, [(up, dict(hot={m.R_}), ""), LAY, (laid, dict(track={m.U}, hot={m.D}, shadows=hidden), "")]),
               ("", row2)], s=44)
    laid = m.run("side", none)
    after = m.run(m.STAR, laid)
    end = m.run("side", after)
    chain("s4-none.svg", "None of the four side centres matches; the left and back faces float beside the puzzle. Lay it "
          "on its side. After Right down, Left down, Right up, Left up, half round and the same four, stand it up "
          "again, white at the bottom: one centre matches now, here the red one, outlined in orange",
          [("None match:", [(none, dict(shadows=("left", "back")), ""), LAY, (laid, {}, "")]),
           ("", [STAR_LINES, (after, dict(hot=changed(m.run("y2", laid), after) & set(m.FACES)), ""), STAND, (end, dict(track={m.R_}), "")])], s=44)


# ---------------------------------------------------------------- the cheat sheets
# Small pictures with big text. In colour: before, the moves, after. In black and white: one big "before", the moves
# above it, and an arrow from each sticker that matters to the place where it goes.

def cheat_cases():
    """name -> (what it shows, moves, state, options of cube(), arrows). An arrow is the place of a sticker."""
    piece, done = m.colours_of(m.SOLVED, m.DRF), m.colours_of(m.SOLVED, m.DLF)
    out = {}

    def corner(name, text, seq, st, shadows=()):
        c = m.piece_at(st, piece)
        out[name] = (text, seq, st, dict(track={c}, grey=grey_but(st, [done, piece]), shadows=shadows),
                     [(c, m.facing(st, c, m.D))])
    for where, text in (("ULF", "On top at the front left"), ("URB", "On top at the back right")):
        corner(f"s1-bring-{where.lower()}", text, m.BRING[where], white_shows(m.BRING[where], m.NAMED[where]))
    corner("s1-back", "Second corner, at the bottom back left", m.FROM_BACK,
           white_shows(m.FROM_BACK, m.DLB, views=("front", "back")), ("left", "back"))
    for w, name, text in ((m.F, "front", "White facing the front"), (m.R_, "right", "White facing the right")):
        corner(f"s1-twist-{name}", text, m.TWIST[w], m.run(m.inverse(m.TWIST[w])), ("bottom",))
    none, two = s2_cases()
    for name, text, st, track in (("s2-none", "None up", none, {m.URF, m.URB}), ("s2-two", "Two up", two, {m.URF})):
        out[name] = (text, m.SLEDGE, st, dict(track=track, grey=centres(st)), [])    # they twist in place
    a = s3_case()
    out["s3"] = ("Yellow centre at the back", m.STAR, a, dict(track={m.B}, grey=not_yet(a), shadows=("back",)),
                 [(m.B, m.B)])
    go, half = s4_cases()
    for name, text, seq, st in (("s4-go", "Top centre: the front's colour", m.STAR, go),
                                ("s4-half", "Top centre: the back's colour", "y2 " + m.STAR, half)):
        out[name] = (text, seq, st, dict(track={m.U}, shadows=("back",)), [(n, n) for n in (m.U, m.F, m.B)])
    out["s4-none"] = ("None match", f"side {m.STAR} side", s4_upright()[2], dict(shadows=("left", "back")), [])
    return out


def cheat_words(seq):
    """The moves as lines: whole-puzzle turns in words. The last tip of "none match" is "stand it up"."""
    lines = say(seq).split("|")
    if seq.startswith("side") and seq.endswith("side"):
        lines[-1] = "stand it up"
    return lines


def fig_cheat():
    global TAG
    TAG = 20
    for name, (text, seq, st, kw, _) in cheat_cases().items():
        after = m.run(seq, st)
        end = {k: v for k, v in kw.items() if k == "shadows" and v == ("bottom",)}
        if name.startswith("s1"):
            piece = m.colours_of(m.SOLVED, m.DRF)
            end.update(track={m.piece_at(after, piece)}, grey=grey_but(after, [m.colours_of(m.SOLVED, m.DLF), piece]))
        elif name.startswith("s2"):
            end.update(hot=set(m.TOP), grey=centres(after))
        elif name == "s3":
            end.update(track={m.U}, grey=not_yet(after))
        elif name == "s4-none":
            end.update(track={m.R_})
        words = "|".join(cheat_words(seq))
        chain(f"cheat-{name}.svg", f"{text}. Before, then {words.replace('|', ', ')}, and after",
              [(text + ":", [(st, kw, ""), "//" * ("back" in kw.get("shadows", ())) + words, (after, end, "")])], s=46,
              arrow_w=165 if words.startswith("Right") else 142)
    TAG = 15


def curve(f, a, b, bow, gap=11):
    """A dashed black arrow from a to b, bent to one side; it leaves the letters at both ends free
    (gap 0: no letter at the end, the tip goes into the place)."""
    (x0, y0), (x1, y1) = a, b
    d = math.hypot(x1 - x0, y1 - y0)
    nx, ny = (y1 - y0) / d, -(x1 - x0) / d
    cx, cy = (x0 + x1) / 2 + nx * bow * d, (y0 + y1) / 2 + ny * bow * d
    t = math.atan2(cy - y0, cx - x0)
    x0, y0 = x0 + 13 * math.cos(t), y0 + 13 * math.sin(t)
    ang = math.atan2(y1 - cy, x1 - cx)
    x1, y1 = x1 - gap * math.cos(ang), y1 - gap * math.sin(ang)
    bx, by = x1 - 11 * math.cos(ang), y1 - 11 * math.sin(ang)
    path = f"M{x0:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {bx:.1f},{by:.1f}"
    f.p.append(f'<path d="{path}" fill="none" stroke="#fff" stroke-width="8"/>'
               f'<path d="{path}" fill="none" stroke="#000" stroke-width="3.6" stroke-dasharray="8 4"/>')
    l, r = ang + 2.6, ang - 2.6
    f.p.append(f'<path d="M{x1:.1f},{y1:.1f} L{x1 + 18 * math.cos(l):.1f},{y1 + 18 * math.sin(l):.1f} '
               f'L{x1 + 18 * math.cos(r):.1f},{y1 + 18 * math.sin(r):.1f} Z" fill="#000" stroke="#fff" stroke-width="1.5"/>')


BOW = {"s1-twist-front": [0.5], "s1-twist-right": [0.4], "s1-bring-urb": [-0.25], "s1-back": [-0.3],
       "s3": [0.35], "s4-go": [0.3, 0.62, 0.35], "s4-half": [-0.35, -0.3, -0.62]}


def fig_bw():
    global BW, TAG
    os.makedirs(os.path.join(OUT, "bw"), exist_ok=True)
    BW, TAG = True, 20
    try:
        fig_hold("bw/hold.svg")
        for name, (text, seq, st, kw, arrows) in cheat_cases().items():
            sh, s = kw.get("shadows", ()), 62
            half = [2.75 if "left" in sh else 1.45, 3.05 if "back" in sh else 1.45]
            words = cheat_words(seq)
            beside = "back" in sh                          # the words stand left of the back face, over the puzzle
            top = 30 + 25 * max(0, len(words) - 3) if beside else 26 + 24 * len(words)
            w = max(300, round(sum(half) * s) + 12)
            x = (w - sum(half) * s) / 2 + half[0] * s
            y = top + (3.0 if "back" in sh else 1.35) * s
            f = Fig(w, round(y + (3.75 * s if "bottom" in sh else 1.25 * s + 34)), f"{text}. The moves: {', '.join(words)}")
            f.text(w / 2, 20, text, 20)
            for i, line in enumerate(words):
                f.text(x - (30 if "left" in sh else 5) if beside else w / 2, (52 if beside else 46) + 25 * i, line, 22, True)
            kw = dict(kw)
            cube(f, st, x, y, s, hot=kw.pop("track", ()), **kw)
            if "bottom" in sh:
                fx, fy = proj((0, 0, 1), x, y, s)
                f.text(fx, fy + 6, "front", 16, True)
            else:
                front_label(f, x, y, s)
            # where each sticker goes, seen from the hold at the start: a half round in the moves is taken back
            back = " y2" if seq.split().count("y2") % 2 else ""
            to = m.run(seq + back, m.LABELLED)
            def spot(pl):
                poly = sticker_poly(pl)
                hidden = pl[1] in [HIDDEN[k] for k in sh]
                assert hidden or visible("front", pl[1]), (name, pl)
                return middle(shadow_pts(poly, pl[1], x, y, s) if hidden else pts(poly, x, y, s))
            for pl, bow in zip(arrows, BOW.get(name, [0.25] * len(arrows))):
                end = next(q for q in m.PLACES if to[q] == pl)
                curve(f, spot(pl), spot(end), bow, -5 if end in kw.get("grey", ()) else 11)
            f.save(f"bw/{name}.svg")
    finally:
        BW, TAG = False, 15


# ---------------------------------------------------------------- animations (anim.js)

WHOLE_TEXT = {"y": "turn the whole puzzle a quarter left", "y'": "turn the whole puzzle a quarter right",
              "y2": "turn the whole puzzle half round", "side": "lay the puzzle on its side"}


# under the player, as the page says it: never a letter for a whole-puzzle turn
TOKEN = {"y": "(turn left)", "y'": "(turn right)", "y2": "(half round)", "side": "(lay on its side)"}


def anim_data(start, rounds, label, views=("front", "back"), grey_fn=None):
    s, w, h = 34, 400, 210
    f = Fig(w, h, label)
    xs = dict(zip(views, (100, 300)))
    for v, x in xs.items():
        cube(f, start, x, 105, s, view=v, tag=True)
        fx, fy = proj((0, -1.0, 1), x, 105, s)
        f.text(fx, fy + 18, "front", 13, True)
        if v == "back":
            f.text(x, 200, "the same, turned half round", 13, cls="muted")
    for p in m.CORNERS + m.FACES:
        f.p.append(f'<g data-hot="{p}" style="display:none">')
        for v, x in xs.items():
            outline(f, x, 105, s, v, [(p, "hot", 4)])
        f.p.append("</g>")
    for mv in sorted({mv for _, _, ms in rounds for mv in ms}):
        f.p.append(f'<g data-mv="{mv}" style="display:none">')
        if mv in WHOLE_TEXT:
            f.text(200, 22, WHOLE_TEXT[mv], 16, True)
        else:
            arrow(f, mv, xs["front"], 105, s, w=5)
        f.p.append("</g>")
    keys = [key(v, pl) for v in xs for pl in m.PLACES if visible(v, pl[1])]
    places = [(v, pl) for v in xs for pl in m.PLACES if visible(v, pl[1])]

    def frame(st, prev, mv):
        g = grey_fn(st) if grey_fn else set()
        hot = [] if (prev is None or mv in WHOLE_TEXT) else [str(p) for p in changed(prev, st)]
        return {"c": [GREY if pl in g else HEX[st[pl]] for v, pl in places], "hot": hot, "trk": []}

    st, steps = start, []
    for r, (_, _, moves) in enumerate(rounds):
        for mv in moves:
            nxt = m.run(mv, st)
            steps.append(dict(frame(nxt, st, mv), t=m.WORDS.get(mv, WHOLE_TEXT.get(mv, mv)), g=r, a=mv))
            st = nxt
    data = {"base": f.svg(), "keys": keys, "dur": 900, "start": frame(start, None, ""),
            "groups": [{"label": t, "cap": c, "moves": [[TOKEN.get(mv, mv), False] for mv in ms]} for t, c, ms in rounds],
            "steps": steps}
    return data, st


def star_rounds(end):
    """The star algorithm on three lines, so that a phone breaks no line inside the four moves."""
    four = m.SLEDGE.split()
    out = [("star algorithm, the first four", "now turn half round.", four),
           ("turn half round", "now the same four moves.", ["y2"]),
           ("star algorithm, the same four", end, four)]
    assert [mv for _, _, ms in out for mv in ms] == m.STAR.split()
    return out


def animations():
    none, two = s2_cases()
    mid = m.run(m.SLEDGE, two)
    turn = next(h for h in m.TURNS[1:] if m.facing(m.held(mid, h), m.URF, m.U) == m.R_
                and m.facing(m.held(mid, h), m.URB, m.U) == m.R_)
    out = {}
    out["step2"], end = anim_data(two, [("sledgehammer", "no corner shows yellow on top now. Turn the puzzle so the "
                                         "two yellows facing the same way are on the right.", m.SLEDGE.split()),
                                        ("turn", "the two yellows facing the same way are on the right.", [turn]),
                                        ("sledgehammer", "all four top corners show yellow on top.",
                                         m.SLEDGE.split())],
                                  "Animation of Step 2 from two yellows on top: sledgehammer, turn, sledgehammer",
                                  grey_fn=centres)
    assert m.yellow_up(end) == 4
    out["star"], end = anim_data(s3_case(), star_rounds("the yellow centre is on top."),
                                 "Animation of the star algorithm: Right down, Left down, Right up, Left up, turn "
                                 "half round, the same four", grey_fn=not_yet)
    assert end[(m.U, m.U)] == m.U
    out["step4"], end = anim_data(s4_upright()[1],
                                  [("lay it on its side", "the centre that matches is at the bottom now. The top centre hasn't "
                                    "the colour of the front: turn half round.", ["side"]),
                                   ("half round", "now it has.", ["y2"])] + star_rounds("every centre matches: solved."),
                                  "Animation of Step 4: lay it on its side, turn half round, then the same moves as in "
                                  "Step 3")
    assert m.is_solved(end)
    with open(os.path.join(HERE, "anim.js"), "w") as fh:
        fh.write("// Generated by figures.py from model.py. Do not edit by hand.\n")
        fh.write("window.ANIM = " + json.dumps(out, separators=(",", ":")) + ";\n")
    print("wrote anim.js")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith(".svg"):
            os.remove(os.path.join(OUT, old))
    check_arrows()
    fig_icon()
    fig_hold()
    fig_moves()
    fig_whole_turns()
    fig_goal1()
    fig_step1()
    fig_goal2()
    fig_step2()
    fig_sledge_steps()
    fig_step3()
    fig_step4()
    fig_cheat()
    fig_bw()
    animations()
