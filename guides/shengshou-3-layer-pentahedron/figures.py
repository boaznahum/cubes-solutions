"""Draw the pictures for the ShengShou 3-Layer Pentahedron page into img/*.svg, from model.py states.

Run:  python3 figures.py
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
        with open(os.path.join(OUT, name), "w") as f:
            f.write(self.svg() + "\n")
        print("wrote img/" + name)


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


def puzzle(f, st, ox, oy, s=120, hot=(), track=(), grey=lambda home: False, thin=False, turn=0):
    """Draw state st (place -> home place). hot / track: cells to outline.
    grey(home place) -> True draws that sticker grey. turn: draw the puzzle turned that many
    thirds round (top on top), to show the back face."""
    # body: the three visible faces as dark shapes
    zt, zb = m.ZH / 2, -m.ZH / 2
    v0, v1, v2 = [(x, y) for x, y in TRI]
    body = {"U": [(*v0, zt), (*v1, zt), (*v2, zt)],
            "R": [(*v0, zb), (*v1, zb), (*v1, zt), (*v0, zt)],
            "L": [(*v2, zb), (*v0, zb), (*v0, zt), (*v2, zt)]}
    for face in VISIBLE:
        f.p.append(f'<polygon points="{pstr(body[face], ox, oy, s)}" fill="{BODY}" stroke="{BODY}" '
                   f'stroke-width="2" stroke-linejoin="round"/>')
    marks = []
    for place, poly in OUTLINE.items():
        if _turned(place[0], turn) not in VISIBLE:
            continue
        poly = _rot_pts(poly, turn)
        home = st[place]
        col = GREY if grey(home) else HEX[home[0]]
        f.p.append(f'<polygon points="{pstr(shrink(poly), ox, oy, s)}" fill="{col}"/>')
        c = m.cell(place)
        if c in track:
            marks.append((poly, "track", 4))
        elif c in hot:
            marks.append((poly, "hot", 3))
    for poly, cls, w in marks:
        if cls == "hot":        # a white ring inside the sticker: shows on every colour and on the dark body
            pts = pstr(shrink(poly, 0.62), ox, oy, s)    # dark edge under it, so it shows on white too
            f.p.append(f'<polygon points="{pts}" stroke="{BODY}" fill="none" stroke-width="6" stroke-linejoin="round"/>')
            f.p.append(f'<polygon points="{pts}" class="hot" stroke-width="2.5" stroke-linejoin="round"/>')
        else:
            f.p.append(f'<polygon points="{pstr(shrink(poly, 0.93), ox, oy, s)}" class="{cls}" '
                       f'stroke-width="{w}" stroke-linejoin="round"/>')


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
        n = -(-len(" ".join(toks)) // 14)              # lines needed at 14 characters each
        per = -(-len(toks) // n)                       # split the moves evenly over them
        lines = [" ".join(toks[i:i + per]) for i in range(0, len(toks), per)]

    f = Fig(560, 300, label)
    puzzle(f, before, 140, 160, hot=hot, track=trk_b, grey=grey, turn=turn)
    f.arrow(250, 310, 150)
    for i, ln in enumerate(lines):
        y = 138 - 19 * (len(lines) - 1 - i)
        f.p.append(f'<text x="280" y="{y}" font-size="16" font-weight="700" class="ink" text-anchor="middle" '
                   f'xml:space="preserve" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{ln}</text>')
    puzzle(f, after, 420, 160, hot=hot, track=trk_a, grey=grey, turn=turn)
    f.text(140, 290, caption[0], bold=True)
    f.text(420, 290, caption[1], bold=True)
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
    f = Fig(64, 64, "ShengShou 3-Layer Pentahedron")
    puzzle(f, m.IDENT, 32, 33, s=40)
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
                 'aria-label="ShengShou 3-Layer Pentahedron">' + "\n".join(f.p) + "</svg>\n")
    print("wrote img/icon.svg")


def main():
    os.makedirs(OUT, exist_ok=True)
    I = m.IDENT
    kind = lambda h: m.kind(m.cell(h))
    top = lambda h: m.cell(h)[3] == 2
    side_only = lambda h: kind(h) not in ("side edge", "side centre")     # step 1: grey the rest
    bottom_corner = lambda h: kind(h) == "corner" and m.cell(h)[3] == 0
    g2 = lambda h: top(h) or bottom_corner(h)
    P = m.PIECE

    single("solved.svg", "The puzzle solved, seen from the front edge and a little above: "
           "yellow top, green left face, red right face.", I)
    before_after("move-u.svg", "U: the top layer turns a third of a turn clockwise, seen from above. "
                 "The top row of the red face moves to the green face.", I, m.apply(I, "U"),
                 caption=("Solved", "After U"), moves="U")
    before_after("move-r.svg", "R: the outer layer of the red face turns half round. Its top row goes "
                 "to the bottom, the yellow stickers to the bottom, and the front side edge swaps with "
                 "the red face's back side edge.", I, m.apply(I, "R"), caption=("Solved", "After R"), moves="R")

    # step 1
    views("goal1a.svg", "Goal of 1a: each side edge between the two faces of its colours. Here the two "
          "back side edges are flipped: that's fine for now. Everything but the side edges is grey.",
          m.apply(I, m.inverse(m.FLIP)), grey=side_only)
    before_after("s1-r.svg", "R: the green/red side edge is at the back of the red face. After R it is "
                 "at the front.", m.apply(I, "R"), I, grey=side_only, track=[P["R-L"]], moves="R")
    before_after("s1-l.svg", "L: the green/red side edge is at the back of the green face. After L it is "
                 "at the front.", m.apply(I, "L"), I, grey=side_only, track=[P["R-L"]], moves="L")
    before_after("s1-b.svg", "B, drawn turned so the blue face shows on the right: the red/blue side edge "
                 "is at the far end of the blue face. After B it is in front, between red and blue.",
                 m.apply(I, "B"), I, grey=side_only, track=[P["R-B"]], moves="B", turn=1)
    views("goal1.svg", "Goal of step 1: the three side edges in place and the right way round. "
          "Everything else is grey.", I, grey=side_only)
    before_after("s1-flip.svg", "R L R L B L B L, drawn turned so the blue face shows on the right. "
                 "Before: the edges at both ends of the blue face are flipped (colours swapped). After: right.",
                 m.apply(I, m.inverse(m.FLIP)), I, grey=side_only, moves=m.FLIP, turn=1)

    # step 2
    views("goal2.svg", "Goal of step 2: the side edges and the three bottom edges in place. The top "
          "layer and the bottom corners are grey.", I, grey=g2)
    before_after("s2.svg", "R U' R. Before: the bottom of the red face holds a wrong edge; the white/red "
                 "edge, outlined in orange, is in the top layer above the green face. After: it is at the "
                 "bottom of the red face.", m.apply(I, m.inverse(m.STEP2)), I, grey=g2,
                 track=[P["D-R"]], moves=m.STEP2)
    pre = m.apply(I, "D")
    before_after("s2-lift.svg", "R U' R to lift an edge. Before: the edge at the bottom of the red face, "
                 "outlined, belongs somewhere else on the bottom. After: it is in the top layer.",
                 pre, m.apply(pre, m.STEP2), grey=g2,
                 track=[m.cell(pre[next(p for p in m.PLACES if m.cell(p) == P["D-R"])])], moves=m.STEP2)

    # step 3
    single("goal3.svg", "Goal of step 3: everything below the top layer done. The top layer is grey.",
           I, grey=top)
    before_after("s3.svg", "R U R U' R U' R U R U' R. Before: the bottom front corner is wrong; its corner, "
                 "outlined in orange, is at the back right of the top. After: it is in place.",
                 m.apply(I, m.inverse(m.STEP3)), I, grey=top, track=[P["D-R-L"]], moves=m.STEP3)
    pre = m.apply(I, m.held(m.STEP3, "B") + " " + m.held(m.STEP3, "L"))
    wrong = m.cell(pre[next(p for p in m.PLACES if m.cell(p) == P["D-R-L"])])
    before_after("s3-lift.svg", "R U R U' R U' R U R U' R to lift a corner. Before: the bottom front corner, "
                 "outlined, belongs elsewhere on the bottom. After: it is in the top layer.",
                 pre, m.apply(pre, m.STEP3), grey=top, track=[wrong], moves=m.STEP3)

    # step 4
    single("goal4.svg", "Goal of step 4: the puzzle solved.", I)
    before_after("s4-u.svg", "U: before, the top edges are one place off. After U they match the side faces.",
                 m.apply(I, "U'"), I, moves="U")
    before_after("s4-cw.svg", "Case 1. Before: the three top corners each need to go one place clockwise, "
                 "seen from above. After the sequence they are in place.",
                 m.apply(I, m.inverse(m.STEP4_CW)), I, moves=m.STEP4_CW)
    before_after("s4-acw.svg", "Case 2. Before: the three top corners each need to go one place "
                 "anticlockwise, seen from above. After the sequence they are in place.",
                 m.apply(I, m.inverse(m.STEP4_ACW)), I, moves=m.STEP4_ACW)
    icon()


if __name__ == "__main__":
    main()
