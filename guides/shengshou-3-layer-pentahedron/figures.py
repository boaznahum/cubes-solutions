"""Draw the pictures for the ShengShou Five Axis 3x3 page into img/*.svg, from model.py states.

Run:  python3 figures.py
It also draws the cheat sheet's pictures again in black and white, into img/bw/ (see BW).
The puzzle is drawn as you hold it: the front vertical edge toward you, seen a little from
above, so the top and the right and left faces show ("turned" pictures: the whole puzzle turned
a third, top still on top, so the back face shows on the right). Pieces that moved get a white
ring; the piece the reader tracks is outlined in orange; pieces that don't matter yet are grey.
The drawing code is the same as the Five Axis 5x5's, for 3 layers.
"""
import math
import os

import model as m

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")
OVER = True        # True: drawn as held white on top (steps 1 and 2); False: yellow on top (step 3)

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}
.hot{stroke:#ffffff;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#6b6a64;fill:none}.frame{stroke:#9a988f}.head{fill:#6b6a64}
.turn{stroke:#1f62c8;fill:none}.thead{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.arrow{stroke:#a6a49b}.head{fill:#a6a49b}
.turn{stroke:#8fb6f0}.thead{fill:#8fb6f0}}
</style>"""
HEX = {"U": "#f2d21b", "D": "#f4f4f0", "L": "#2fa35f", "R": "#d8312c", "B": "#2f7fd0"}
GREY = "#c9c7c0"
# Black-and-white print version (img/bw/, for cheat-sheet-bw.html; Boaz prints in black and white,
# 2026-12-19), as on the Five Axis 5x5: every piece that matters carries its colour's letter, a piece
# that doesn't matter is blank white, and the orange outline is black and dashed.
BW = False
LET = {"#f2d21b": "Y", "#f4f4f0": "W", "#2fa35f": "G", "#d8312c": "R", "#2f7fd0": "B"}
BW_PICS = {"s1-r.svg", "s1-flip.svg", "s2a.svg", "s2b.svg", "s3-cw.svg", "s3-acw.svg"}
BODY = "#26262a"
ELEV = math.radians(36)


def proj(v, ox, oy, s):
    x, y, z = v
    return ox + x * s, oy - (z * math.cos(ELEV) + y * math.sin(ELEV)) * s


# ---- sticker outlines -------------------------------------------------------
TRI = [(0.0, -2 * m.H / 3), (m.W / 2, m.H / 3), (-m.W / 2, m.H / 3)]


def clip(poly, f, lo, hi):
    """Keep the part of a 2D polygon with lo <= dist(f) <= hi."""
    for sign, lim in ((1, lo), (-1, hi)):
        out = []
        n = len(poly)
        for i in range(n):
            a, b = poly[i], poly[(i + 1) % n]
            da = sign * (m.dist(f, *a) - lim)
            db = sign * (m.dist(f, *b) - lim)
            if da >= 0:
                out.append(a)
            if da * db < 0:
                t = da / (da - db)
                out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        poly = out
        if not poly:
            return []
    return poly


BANDS = [(0, m.CUT), (m.CUT, m.H)]


def _outlines():
    """place -> list of 3D points of its sticker outline."""
    out = {}
    for b in [(i, j, k) for i in range(2) for j in range(2) for k in range(2)]:
        poly = TRI
        for f, bi in zip(m.SIDES, b):
            poly = clip(poly, f, *BANDS[bi])
        if len(poly) < 3 or abs(_area(poly)) < 1e-6:
            continue
        for face, z in (("U", m.ZH / 2), ("D", -m.ZH / 2)):
            place = m.snap(face, *_area_centroid(poly), z)
            out[place] = [(x, y, z) for x, y in poly]
    for f in m.SIDES:
        nx, ny = m.NORM[f]
        tx, ty = -ny, nx
        cx, cy = m.RIN * nx, m.RIN * ny
        a = m.CUT / m.H
        cols = [0, a, 1 - a, 1]                    # column edges along the face, from the cuts
        for i in range(3):
            s0, s1 = -m.W / 2 + m.W * cols[i], -m.W / 2 + m.W * cols[i + 1]
            for r in range(3):
                z0, z1 = m.ROWS[r], m.ROWS[r + 1]
                pts = [(cx + s * tx, cy + s * ty, z) for s, z in ((s0, z0), (s1, z0), (s1, z1), (s0, z1))]
                sm, zm = (s0 + s1) / 2, (z0 + z1) / 2
                place = m.snap(f, cx + sm * tx, cy + sm * ty, zm)
                out[place] = pts
    assert len(out) == len(m.PLACES), (len(out), len(m.PLACES))
    return out


def _area(poly):
    n = len(poly)
    return sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n)) / 2


def _area_centroid(poly):
    a = cx = cy = 0.0
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        c = x0 * y1 - x1 * y0
        a += c
        cx += (x0 + x1) * c
        cy += (y0 + y1) * c
    return cx / (3 * a), cy / (3 * a)


OUTLINE = _outlines()
VISIBLE = ["U", "L", "R"]


def shrink(poly, k=0.86):
    c = [sum(p[i] for p in poly) / len(poly) for i in range(3)]
    return [tuple(c[i] + (p[i] - c[i]) * k for i in range(3)) for p in poly]


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=15, bold=False, cls="ink", anchor="middle"):
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def arrow(self, x0, x1, y):
        self.p.append(f'<line x1="{x0}" y1="{y}" x2="{x1 - 10}" y2="{y}" class="arrow" stroke-width="3"/>')
        self.p.append(f'<polygon points="{x1},{y} {x1 - 12},{y - 7} {x1 - 12},{y + 7}" class="head"/>')

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>")

    def save(self, name):
        if BW and name not in BW_PICS:
            return
        sub = "bw/" if BW else ""
        with open(os.path.join(OUT, sub + name), "w") as f:
            f.write(self.svg() + "\n")
        print("wrote img/" + sub + name)


def letters(f, items, s):
    """Black-and-white: write each (x, y, letter, room) on its piece; room = the piece's size.
    One size for the puzzle (from its scale s), smaller only where a piece is much too small for it.
    Thin slivers at a face's edge get none (it would crowd its neighbours), except white ones, so a
    white piece never looks like a blank one."""
    big = 0.2 * s
    for x, y, t, r in items:
        if r < 0.45 * big and t != "W":
            continue
        fs = min(big, 1.8 * r)
        f.p.append(f'<text x="{x:.1f}" y="{y + fs * 0.36:.1f}" font-size="{fs:.1f}" font-weight="800" '
                   f'text-anchor="middle" style="font-family:Arial,Helvetica,sans-serif" fill="#000" stroke="#fff" '
                   f'stroke-width="{fs * 0.2:.1f}" stroke-linejoin="round" paint-order="stroke">{t}</text>')


def pstr(vs, ox, oy, s):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (proj(v, ox, oy, s) for v in vs))


def _turned(face, turn):
    """The face that shows in face's place when the puzzle is drawn turned `turn` thirds
    (turn=1: the back face shows on the right, the right face on the left)."""
    if face not in m.SIDES:
        return face
    a = (m.FACE_ANG[face] - 120 * turn) % 360
    return {330: "R", 210: "L", 90: "B"}[a]


def _rot_pts(poly, turn):
    ang = math.radians(-120 * turn)
    c, s_ = math.cos(ang), math.sin(ang)
    return [(x * c - y * s_, x * s_ + y * c, z) for x, y, z in poly]


BULGE = 0.10                                  # how much the faces bulge (pillowed, like the real puzzle)
CORNER_R = math.sqrt((2 * m.H / 3) ** 2 + (m.ZH / 2) ** 2)   # centre to a prism corner
SHADE = {"U": -0.05, "R": 0.06, "L": 0.16}      # per visible face: lighter (<0) or darker (>0)
LINE = "#2a2a2e"


def bulge(p):
    """Push a point out from the centre: most in the middle of a face, not at all at the corners."""
    x, y, z = p
    r = math.sqrt(x * x + y * y + z * z)
    g = max(0.0, 1 - (r / CORNER_R) ** 2)
    k = 1 + BULGE * g * CORNER_R / max(r, 1e-9)
    return (x * k, y * k, z * k)


def dense(poly, n=8):
    """The polygon with each side cut into n, so it can curve once bulged."""
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        out += [tuple(a[j] + (b[j] - a[j]) * t / n for j in range(3)) for t in range(n)]
    return out


def shade(hexc, k):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    if k >= 0:
        return "#%02x%02x%02x" % tuple(int(c * (1 - k)) for c in (r, g, b))
    return "#%02x%02x%02x" % tuple(int(c + (255 - c) * -k) for c in (r, g, b))


def puzzle(f, st, ox, oy, s=120, hot=(), track=(), grey=lambda home: False, thin=False, turn=0):
    """Draw state st (place -> home place), pillowed. hot / track: cells to mark (white ring /
    orange outline). grey(home place) -> True draws that piece grey. turn: the puzzle turned that
    many thirds round (top on top), to show the back face."""
    P = lambda pts: pstr([bulge(q) for q in dense(pts)], ox, oy, s)
    zt, zb = m.ZH / 2, -m.ZH / 2
    v0, v1, v2 = [(x, y) for x, y in TRI]
    body = {"U": [(*v0, zt), (*v1, zt), (*v2, zt)],
            "R": [(*v0, zb), (*v1, zb), (*v1, zt), (*v0, zt)],
            "L": [(*v2, zb), (*v0, zb), (*v0, zt), (*v2, zt)]}
    if not any('id="shine"' in q for q in f.p):
        f.p.append('<defs><linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">'
                   '<stop offset="0" stop-color="#fff" stop-opacity="0.28"/>'
                   '<stop offset="0.45" stop-color="#fff" stop-opacity="0"/>'
                   '<stop offset="0.8" stop-color="#fff" stop-opacity="0.12"/>'
                   '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
    for face in VISIBLE:
        f.p.append(f'<polygon points="{P(body[face])}" fill="{BODY}" stroke="{BODY}" stroke-width="3" '
                   f'stroke-linejoin="round"/>')
    marks, lets = [], []
    for place, poly in OUTLINE.items():
        face = _turned(place[0], turn)
        if face not in VISIBLE:
            continue
        poly = _rot_pts(poly, turn)
        home = st[place]
        col = GREY if grey(home) else HEX[m.HOLD_OVER[home[0]] if OVER else home[0]]
        fill = shade(col, SHADE[face])
        if BW and grey(home):
            fill = "#ffffff"
        elif BW:
            pts = [proj(bulge(q), ox, oy, s) for q in poly]
            xs, ys = [a for a, _ in pts], [b for _, b in pts]
            lets.append((sum(xs) / len(xs), sum(ys) / len(ys), LET[col], min(max(xs) - min(xs), max(ys) - min(ys))))
        f.p.append(f'<polygon points="{P(poly)}" fill="{fill}" stroke="{LINE}" '
                   f'stroke-width="1.6" stroke-linejoin="round"/>')
        c = m.cell(place)
        if c in track:
            marks.append((poly, "track"))
        elif c in hot:
            marks.append((poly, "hot"))
    for face in VISIBLE:                            # the shine, then a firm outline round each face
        f.p.append(f'<polygon points="{P(body[face])}" fill="url(#shine)"/>')
    for face in VISIBLE:
        f.p.append(f'<polygon points="{P(body[face])}" fill="none" stroke="{BODY}" stroke-width="2.5" '
                   f'stroke-linejoin="round"/>')
    for poly, cls in marks:
        if cls == "hot":        # a white ring inside the piece, with a dark edge so it shows on white too
            pts = P(shrink(poly, 0.62))
            f.p.append(f'<polygon points="{pts}" stroke="{BODY}" fill="none" stroke-width="6" stroke-linejoin="round"/>')
            f.p.append(f'<polygon points="{pts}" class="hot" stroke-width="2.5" stroke-linejoin="round"/>')
        elif BW:
            f.p.append(f'<polygon points="{P(shrink(poly, 0.9))}" fill="none" stroke="#000" stroke-dasharray="6 3" '
                       f'stroke-width="4.5" stroke-linejoin="round"/>')
        else:
            f.p.append(f'<polygon points="{P(shrink(poly, 0.9))}" class="track" stroke-width="4" '
                       f'stroke-linejoin="round"/>')
    letters(f, lets, s)


def moved_cells(a, b):
    """Cells whose piece differs between states a and b (visible pieces only)."""
    return {m.cell(p) for p in m.PLACES if a[p] != b[p]}


def before_after(name, label, before, after, grey=lambda h: False, track=(), caption=("Before", "After"),
                 block=(), marks=None, moves="", turn=0):
    """block: cells (places in space) to outline in orange in both pictures, e.g. a turning layer.
    Pieces that are grey in both pictures get no outline."""
    hot = {c for c in moved_cells(before, after)
           if not all(grey(before[p]) and grey(after[p]) for p in m.PLACES if m.cell(p) == c)}
    trk_b = {m.cell(p) for p in m.PLACES if m.cell(before[p]) in track} | set(block)
    trk_a = {m.cell(p) for p in m.PLACES if m.cell(after[p]) in track} | set(block)
    if marks:                                    # cells to outline in orange, picture by picture
        trk_b, trk_a = marks
    toks = moves.replace("(", "").replace(")", "").split()
    lines = []
    if toks:
        n = -(-len(" ".join(toks)) // 13)              # lines needed at 13 characters each
        per = -(-len(toks) // n)                       # split the moves evenly over them
        lines = ["\u2002".join(toks[i:i + per]) for i in range(0, len(toks), per)]   # wide spaces: readable in print

    f = Fig(680, 300, label)               # wide gap: the moves are big enough to read in print
    puzzle(f, before, 140, 160, hot=hot, track=trk_b, grey=grey, turn=turn)
    f.arrow(270, 410, 160)
    for i, ln in enumerate(lines):
        y = 140 - 26 * (len(lines) - 1 - i)
        f.p.append(f'<text x="340" y="{y}" font-size="23" font-weight="700" class="ink" text-anchor="middle" '
                   f'xml:space="preserve" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{ln}</text>')
    puzzle(f, after, 540, 160, hot=hot, track=trk_a, grey=grey, turn=turn)
    f.text(140, 290, caption[0], size=20, bold=True)
    f.text(540, 290, caption[1], size=20, bold=True)
    f.save(name)




def single(name, label, st, grey=lambda h: False, hot=(), track=(), turn=0):
    f = Fig(280, 300, label)
    puzzle(f, st, 140, 160, hot=hot, track=track, grey=grey, turn=turn)
    f.save(name)


def views(name, label, st, grey=lambda h: False):
    """The same state twice: from the front, and turned a third so the back face shows."""
    f = Fig(560, 320, label)
    puzzle(f, st, 140, 160, grey=grey)
    puzzle(f, st, 420, 160, grey=grey, turn=1)
    f.text(140, 300, "From the front", size=22, bold=True)
    f.text(420, 300, "Back face on the right", size=22, bold=True)
    f.save(name)


def icon():
    f = Fig(64, 64, "ShengShou Five Axis 3x3")
    puzzle(f, m.IDENT, 32, 33, s=40)
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
                 'aria-label="ShengShou Five Axis 3x3">' + "\n".join(f.p) + "</svg>\n")
    print("wrote img/icon.svg")


def turn_pic(name, label, x):
    """The same puzzle before and after turning it over like a steering wheel."""
    global OVER
    f = Fig(680, 320, label)
    OVER = True
    puzzle(f, x, 140, 160)
    OVER = False
    puzzle(f, m.turn_over(x), 540, 160)
    f.arrow(270, 410, 160)
    f.text(340, 140, "turn over", size=23, bold=True)
    f.text(140, 300, "White on top", size=22, bold=True)
    f.text(540, 300, "Yellow on top", size=22, bold=True)
    f.save(name)


def main():
    global OVER
    os.makedirs(os.path.join(OUT, "bw"), exist_ok=True)
    I = m.IDENT
    P = m.PIECE
    kind = lambda h: m.kind(m.cell(h))
    sides = lambda h: kind(h) in ("side edge", "side centre")
    g1 = lambda h: not (sides(h) or kind(h) == "centre")    # the white top centre shows the hold
    g2a = lambda h: not (sides(h) or (m.cell(h)[3] == 2 and kind(h) in ("edge", "centre")))
    g2 = lambda h: m.cell(h)[3] == 0
    at = lambda st, nm: m.cell(st[next(p for p in m.PLACES if m.cell(p) == P[nm])])   # the piece at a place

    OVER = True        # steps 1 and 2: white on top, red left, green right
    single("solved.svg", "The puzzle solved, held white on top: white top, red left face, green right face.", I)
    before_after("move-u.svg", "U: the top layer turns a third of a turn clockwise, seen from above. "
                 "The top row of the green face moves to the red face.", I, m.apply(I, "U"),
                 caption=("Solved", "After U"), moves="U")
    before_after("move-d.svg", "D: the bottom layer turns a third of a turn, clockwise as you look up at it. "
                 "The bottom row of the red face moves to the green face.", I, m.apply(I, "D"),
                 caption=("Solved", "After D"), moves="D")
    before_after("move-r.svg", "R: the right face (green) turns half round. Its top row goes to the bottom, "
                 "and the front side edge swaps with the one at the far end of the green face.",
                 I, m.apply(I, "R"), caption=("Solved", "After R"), moves="R")

    # step 1
    views("goal1a.svg", "Goal of 1a: each side edge between the two faces of its colours. Here the two back "
          "side edges are flipped: that's fine for now. Everything but the side edges and the white top centre is grey.",
          m.apply(I, m.inverse(m.FLIP_SIDE)), grey=g1)
    before_after("s1-r.svg", "R: the red/green side edge is at the far end of the green face. After R it is at "
                 "the front.", m.apply(I, "R"), I, grey=g1, track=[P["R-L"]], moves="R")
    before_after("s1-l.svg", "L: the red/green side edge is at the far end of the red face. After L it is at "
                 "the front.", m.apply(I, "L"), I, grey=g1, track=[P["R-L"]], moves="L")
    before_after("s1-b.svg", "B: the green/blue side edge is at the far end of the red face. After B it is "
                 "at the far end of the green face, between green and blue.",
                 m.apply(I, "B"), I, grey=g1, track=[P["R-B"]], moves="B")
    views("goal1.svg", "Goal of step 1: the three side edges in place and the right way round. All but "
          "them and the white top centre is grey.", I, grey=g1)
    before_after("s1-flip.svg", "R L R L B L B L, the good edge at the front. Before: the two back edges (seen at "
                 "the far ends of the red and green faces) are flipped. After: right.",
                 m.apply(I, m.inverse(m.FLIP_SIDE)), I, grey=g1, moves=m.FLIP_SIDE)

    # step 2: the first layer, on top
    views("goal2a.svg", "Goal of 2a: the three white edges on top, each above the side face of its colour, "
          "and the side edges still done. Corners and the bottom layer are grey.", I, grey=g2a)
    before_after("s2a.svg", "R D R. Before: the top of the green face holds a wrong edge; the white/green edge, "
                 "outlined in orange, is in the bottom layer under the red face. After: it is on top of the green face.",
                 m.apply(I, m.inverse(m.FIRST_EDGE)), I, grey=g2a, track=[P["U-R"]], moves=m.FIRST_EDGE)
    pre = m.apply(I, "U")
    before_after("s2a-lift.svg", "R D R to lift an edge. Before: the white edge on top of the green face, "
                 "outlined, belongs somewhere else on top. After: it is in the bottom layer.",
                 pre, m.apply(pre, m.FIRST_EDGE), grey=g2a, track=[at(pre, "U-R")], moves=m.FIRST_EDGE)
    views("goal2.svg", "Goal of step 2: the first layer done on top (white), and the side edges. The bottom "
          "layer is grey.", I, grey=g2)
    before_after("s2b.svg", "R D' R D R D R D' R D R. Before: the top front corner is wrong; its corner, outlined "
                 "in orange, is at the back right of the bottom layer. After: it is in place.",
                 m.apply(I, m.inverse(m.FIRST_CORNER)), I, grey=g2, track=[P["U-R-L"]], moves=m.FIRST_CORNER)
    pre = m.apply(I, m.held(m.FIRST_CORNER, "B") + " " + m.held(m.FIRST_CORNER, "L"))
    before_after("s2b-lift.svg", "R D' R D R D R D' R D R to lift a corner. Before: the top front corner, "
                 "outlined, belongs elsewhere on top. After: it is in the bottom layer.",
                 pre, m.apply(pre, m.FIRST_CORNER), grey=g2, track=[at(pre, "U-R-L")], moves=m.FIRST_CORNER)

    # step 3: turned over, yellow on top
    y = m.apply(I, m.inverse(m.LAST_CW))          # top corners need to go clockwise
    y0 = m.apply(y, "U'")                         # ... and the top layer is one place off
    turn_pic("s3-over.svg", "Turning over like a steering wheel: the front edge still points at you. Before: "
             "white on top, the first layer done. After: yellow on top, green left, red right; the white layer "
             "is now at the bottom.", m.turn_over(y0))
    OVER = False
    single("goal3.svg", "Goal of step 3: the puzzle solved, yellow on top.", I)
    g3e = lambda h: m.cell(h)[3] == 2 and kind(h) == "corner"      # top corners: not yet
    views("goal3e.svg", "Goal of lining up the top edges: each top edge above the side face of its colour. "
          "The top corners are grey.", I, grey=g3e)
    before_after("s3-u.svg", "U: before, the top edges are one place off. After U they match the side "
                 "faces. The top corners are grey: they come next.", y0, y, grey=g3e, moves="U")
    before_after("s3-cw.svg", "Case 1. Before: the three top corners each need to go one place clockwise, seen "
                 "from above. After the sequence they are in place.", y, I, moves=m.LAST_CW)
    before_after("s3-acw.svg", "Case 2. Before: the three top corners each need to go one place anticlockwise, "
                 "seen from above. After the sequence they are in place.",
                 m.apply(I, m.inverse(m.LAST_ACW)), I, moves=m.LAST_ACW)
    if not BW:
        icon()      # yellow on top, like the menu's other pictures


if __name__ == "__main__":
    main()
    BW = True                                     # again, black and white, for the cheat sheet
    main()
