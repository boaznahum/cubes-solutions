"""Draw the pictures for the Void Cube Pyraminx page into img/*.svg, from model.py states.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
The puzzle is drawn as a rounded tetrahedron, like the real one: each point of
model.py's flat tetrahedron is pushed along its ray onto a smooth convex body
(a soft maximum of the four face planes plus a little sphere). Because the body
is convex, a part of the surface is visible exactly when it faces you, so each
sticker is split into small triangles and only the ones facing you are drawn.
Two views: TOP looks down from above the front, so you see F (bottom of the
picture), L (upper left), R (upper right) and the back top edge; LOW looks from
the front, a little below, so you see F and the yellow bottom D.
Pieces that moved get a thick outline; the piece the reader tracks is outlined
in orange. Edges that don't matter for a step are grey.
"""
import math
import os

import model

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.hole{fill:#fbfaf7;stroke:#1f1f1c}
.hot{stroke:#1f1f1c;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#1f1f1c;fill:none}.head{fill:#1f1f1c}
.shade{fill:#1f1f1c;fill-opacity:.4}.flow{stroke:#c0392b;fill:none}.flowhead{fill:#c0392b}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.hole{fill:#1b1b19;stroke:#6b6a64}
.hot{stroke:#ecebe6}.flow{stroke:#ff7b6b}.flowhead{fill:#ff7b6b}}
</style>"""
# Colours as on Boaz's puzzle and the leaflet.
COL = {"F": "#2fa35f", "R": "#2f7fd0", "L": "#d8312c", "D": "#f2d21b"}
GREY = "#c9c7c0"


def view(pitch, yaw=0.0):
    p, y = math.radians(pitch), math.radians(yaw)
    def rot(v):
        x, yy, z = v
        x, z = x * math.cos(y) + z * math.sin(y), -x * math.sin(y) + z * math.cos(y)
        yy, z = yy * math.cos(p) - z * math.sin(p), yy * math.sin(p) + z * math.cos(p)
        return (x, yy, z)
    return rot


TOP = view(65)       # from above the front: F, L, R
LOW = view(-25)      # from the front, a little below: F and D

V = model.VERT


def add(a, b): return tuple(x + y for x, y in zip(a, b))
def mulk(k, a): return tuple(k * x for x in a)
def lerp(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle"):
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def arrow(self, x0, y0, x1, y1, cls="flow", head="flowhead"):
        """A plain straight arrow (between before and after)."""
        ang = math.atan2(y1 - y0, x1 - x0)
        bx, by = x1 - 12 * math.cos(ang), y1 - 12 * math.sin(ang)
        self.p.append(f'<path d="M{x0:.1f},{y0:.1f} L{bx:.1f},{by:.1f}" class="{cls}" stroke-width="4"/>')
        l, r = ang + 2.6, ang - 2.6
        self.p.append(f'<path d="M{x1:.1f},{y1:.1f} L{x1 + 16*math.cos(l):.1f},{y1 + 16*math.sin(l):.1f} '
                      f'L{x1 + 16*math.cos(r):.1f},{y1 + 16*math.sin(r):.1f} Z" class="{head}"/>')

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                    f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/" + name)


INNER = 0.55      # size of the centre piece, as a fraction of the face
K, SPH = 5.0, 0.5  # roundness: K = softness of the faces' maximum (big = sharp), SPH = how much ball
NORMALS = [model.normal(f) for f in "FRLD"]
LIGHT = (-0.37, 0.74, 0.56)
EDGE_ON = 0.0
RUN_MIN = 0.15     # outline lines only where the surface clearly faces you (no stray lines at the rim)


def g(x):
    return (math.log(sum(math.exp(K * model.dot(n, x)) for n in NORMALS)) / K
            + SPH * math.sqrt(model.dot(x, x)))


LEVEL = g(mulk(0.45, model.normal("D")))       # the body's surface: g = LEVEL
_PUFF = {}


def puff(p):
    """The point of the rounded body on the ray from the centre through p."""
    if p not in _PUFF:
        lo, hi = 0.05, 5.0
        for _ in range(40):
            mid = (lo + hi) / 2
            if g(mulk(mid, p)) > LEVEL:
                hi = mid
            else:
                lo = mid
        _PUFF[p] = mulk(lo, p)
    return _PUFF[p]


def surf_normal(p):
    """Outward normal of the rounded body at puff(p)."""
    q = puff(p)
    w = [math.exp(K * model.dot(n, q)) for n in NORMALS]
    sw, r = sum(w), math.sqrt(model.dot(q, q))
    v = tuple(sum(wi * n[i] for wi, n in zip(w, NORMALS)) / sw + SPH * q[i] / r for i in range(3))
    k = math.sqrt(model.dot(v, v))
    return mulk(1 / k, v)


def dense(poly, n=14):
    """The polygon's outline with n points per side, so it can bend on the round body."""
    out = []
    for i in range(len(poly)):
        out += [lerp(poly[i], poly[(i + 1) % len(poly)], j / n) for j in range(n)]
    return out


def tris(poly, n=6):
    """Split a sticker into small triangles: a fan from its centre, each cut n x n."""
    cen = tuple(sum(p[i] for p in poly) / len(poly) for i in range(3))
    out = []
    for i in range(len(poly)):
        A, B, C = cen, poly[i], poly[(i + 1) % len(poly)]
        P = lambda u, v: tuple(A[k] + (B[k] - A[k]) * u / n + (C[k] - A[k]) * v / n for k in range(3))
        for u in range(n):
            for v in range(n - u):
                out.append((P(u, v), P(u + 1, v), P(u, v + 1)))
                if u + v < n - 1:
                    out.append((P(u + 1, v), P(u + 1, v + 1), P(u, v + 1)))
    return out


def tint(hexcol, f):
    """Lighter (f > 0) or darker (f < 0), for a little 3D shading."""
    c = [int(hexcol[i:i + 2], 16) for i in (1, 3, 5)]
    c = [int(x + (255 - x) * f) if f >= 0 else int(x * (1 + f)) for x in c]
    return "#%02x%02x%02x" % tuple(c)


def face_parts(f):
    """3D polygons of face f (on the flat tetrahedron): the centre, the hole, and each
    edge's strip {edge name: polygon}."""
    vs = model.FACES[f]
    c = tuple(sum(V[v][i] for v in vs) / 3 for i in range(3))
    inner = {v: lerp(c, V[v], INNER) for v in vs}
    strips = {}
    for a, b in ((vs[0], vs[1]), (vs[1], vs[2]), (vs[2], vs[0])):
        strips[model.edge_name({a, b})] = [V[a], V[b], inner[b], inner[a]]
    centre = [inner[v] for v in vs]
    e1 = tuple(x - y for x, y in zip(V[vs[0]], c))
    k = math.sqrt(model.dot(e1, e1)); e1 = mulk(1 / k, e1)
    e2 = model.cross(model.normal(f), e1)
    r = 0.2
    hole = [add(c, add(mulk(r * math.cos(t), e1), mulk(r * math.sin(t), e2)))
            for t in (2 * math.pi * i / 48 for i in range(48))]
    return c, centre, hole, strips


class Tet:
    def __init__(self, fig, ox, oy, s, rot=TOP):
        self.f, self.ox, self.oy, self.s, self.rot = fig, ox, oy, s, rot
        self.hole_min = 0.45           # show a hole only where its face looks at you this much

    def pt(self, v):
        """Screen point of the body's surface above flat point v."""
        x, y, _ = self.rot(puff(v))
        return self.ox + self.s * x, self.oy - self.s * y

    def d(self, pts, close=True):
        return "M" + " L".join("%.1f,%.1f" % self.pt(p) for p in pts) + (" Z" if close else "")

    def facing(self, p):
        return self.rot(surf_normal(p))[2]

    def tri_facing(self, t):
        a, b, c = (self.rot(puff(p)) for p in t)
        n = model.cross(tuple(y - x for x, y in zip(a, b)), tuple(y - x for x, y in zip(a, c)))
        m = tuple((x + y + z) / 3 for x, y, z in zip(a, b, c))
        if model.dot(n, m) < 0:
            n = mulk(-1, n)
        return n[2] > EDGE_ON * math.sqrt(model.dot(n, n))

    def runs(self, poly, n=30, closed=True):
        """The parts of the polygon's outline that face you."""
        pts = dense(poly, n)
        if closed:
            pts.append(pts[0])
        out, cur = [], []
        for p in pts:
            if self.facing(p) > RUN_MIN:
                cur.append(p)
            else:
                if len(cur) > 1:
                    out.append(cur)
                cur = []
        if len(cur) > 1:
            out.append(cur)
        return out

    def sticker(self, poly, fill, shaded):
        ts = tris(poly)
        ok = [self.tri_facing(t) for t in ts]
        if not any(ok):
            return
        if all(ok):
            d = self.d(dense(poly))
            self.f.p.append(f'<path d="{d}" fill="{fill}" class="ln" stroke-width="1.3" stroke-linejoin="round"/>')
            if shaded:
                self.f.p.append(f'<path d="{d}" class="shade"/>')
            return
        d = "".join(self.d(t) for t, k in zip(ts, ok) if k)
        self.f.p.append(f'<path d="{d}" fill="{fill}" stroke="{fill}" stroke-width="0.5" stroke-linejoin="round"/>')
        if shaded:
            self.f.p.append(f'<path d="{d}" class="shade"/>')
        for r in self.runs(poly):
            self.f.p.append(f'<path d="{self.d(r, False)}" fill="none" class="ln" stroke-width="1.3"/>')

    def draw(self, st, colour=None, hot=(), track=(), shade=None):
        """colour: piece names to draw in colour (others grey); None = all.
        hot: edge slots to outline thick; track: edge slots to outline in orange.
        shade: a face whose turning part is darkened (for the notation picture)."""
        layer = set(e for e in model.EDGES if shade and shade in e)
        items, holes = [], []
        for f in "FRLD":
            c, centre, hole, strips = face_parts(f)
            for e, poly in list(strips.items()) + [(None, centre)]:
                cen = tuple(sum(p[i] for p in poly) / len(poly) for i in range(3))
                if e is None:
                    col = COL[f]
                else:
                    piece = model.piece_at(st, e)[0]
                    col = COL[st[(e, f)]] if (colour is None or piece in colour) else GREY
                lit = 0.22 * model.dot(surf_normal(cen), LIGHT) - 0.03
                items.append((self.rot(puff(cen))[2], poly, tint(col, lit), e in layer if e else f == shade))
            if self.facing(c) > self.hole_min:
                holes.append(f)
        # far pieces first: a piece seen edge-on at the rim never covers a nearer one
        for _, poly, fill, shaded in sorted(items, key=lambda t: t[0]):
            self.sticker(poly, fill, shaded)
        for f in holes:                                  # the holes: dark dents
            c, _, hole, _ = face_parts(f)
            self.f.p.append(f'<path d="{self.d(hole)}" fill="#2a2a2c" stroke="#111" stroke-width="1.2"/>')
            inner = [lerp(c, p, 0.6) for p in hole]
            self.f.p.append(f'<path d="{self.d(inner)}" fill="#0b0b0c"/>')
        # the body's outline: it is convex, so the outline is the convex hull of the surface
        self.f.p.append(f'<path d="{self.outline()}" fill="none" class="ln" stroke-width="2.4" stroke-linejoin="round"/>')
        # outlines on top, so neighbours don't cover them
        for e, cls, w in [(e, "hot", 4) for e in hot] + [(e, "ln", 9) for e in track] + \
                         [(e, "track", 5) for e in track]:
            for f in "FRLD":
                strips = face_parts(f)[3]
                if e in strips:
                    for r in self.runs(strips[e]):
                        self.f.p.append(f'<path d="{self.d(r, False)}" class="{cls}" fill="none" '
                                        f'stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')

    def outline(self):
        pts = []
        for f in "FRLD":
            c, centre, _, strips = face_parts(f)
            for poly in list(strips.values()) + [centre]:
                pts += [self.pt(p) for p in dense(poly, 24)]
            pts += [self.pt(lerp(c, p, t / 4)) for p in dense(centre, 8) for t in range(1, 4)]
        pts = sorted(set(pts))
        cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
        lo, hi = [], []
        for p in pts:
            while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
                lo.pop()
            lo.append(p)
        for p in reversed(pts):
            while len(hi) >= 2 and cr(hi[-2], hi[-1], p) <= 0:
                hi.pop()
            hi.append(p)
        h = lo[:-1] + hi[:-1]
        return "M" + " L".join("%.1f,%.1f" % p for p in h) + " Z"

    def turn_arrow(self, f):
        """A curved arrow round face f's centre: the clockwise turn. We see the face from
        outside, so clockwise on the page is clockwise seen from outside."""
        cx, cy = self.pt(face_parts(f)[0])
        r = 0.17 * self.s
        ts = [math.radians(150 + 260 * i / 40) for i in range(41)]     # screen y is down: + = clockwise
        pts = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in ts]
        (x0, y0), (x1, y1) = pts[-3], pts[-1]
        ang = math.atan2(y1 - y0, x1 - x0)
        dd = "M" + " L".join("%.1f,%.1f" % p for p in pts[:-2])
        self.f.p.append(f'<path d="{dd}" stroke="#fbfaf7" fill="none" stroke-width="10" stroke-linecap="round"/>')
        self.f.p.append(f'<path d="{dd}" class="arrow" stroke-width="5" stroke-linecap="round"/>')
        hx, hy = x1 + 6 * math.cos(ang), y1 + 6 * math.sin(ang)
        l, rr = ang + 2.5, ang - 2.5
        self.f.p.append(f'<path d="M{hx:.1f},{hy:.1f} L{hx + 18*math.cos(l):.1f},{hy + 18*math.sin(l):.1f} '
                        f'L{hx + 18*math.cos(rr):.1f},{hy + 18*math.sin(rr):.1f} Z" class="head" '
                        'stroke="#fbfaf7" stroke-width="1.5"/>')


def extent(rot):
    """Top and bottom of the drawing, in units of the size s (screen y goes down)."""
    ys = []
    for f in "FRLD":
        for poly in face_parts(f)[3].values():
            ys += [-rot(puff(p))[1] for p in dense(poly, 6)]
    return min(ys), max(ys)


def pair(name, label, left, right, seq=None, notes=("before", "after"), w=600, s=145, seq2=None):
    """Two puzzles side by side with an arrow and the moves between them.
    left, right: (state, view, draw keyword arguments)."""
    tops = [extent(r) for _, r, _ in (left, right)]
    hi = max(b - a for a, b in tops)
    h = int(hi * s) + 70
    f = Fig(w, h, label)
    mids = []
    for x, (st, rot, kw), (a, b), n in ((w * 0.22, left, tops[0], notes[0]),
                                       (w * 0.78, right, tops[1], notes[1])):
        oy = 18 + (hi * s - (b - a) * s) / 2 - a * s
        Tet(f, x, oy, s, rot).draw(st, **kw)
        mids.append(oy + (a + b) / 2 * s)
        f.text(x, h - 12, n, 16, cls="muted")
    y = sum(mids) / 2
    f.arrow(w * 0.42, y + 10, w * 0.58, y + 10)
    if seq2:
        f.text(w / 2, y - 34, seq, 17, True)
        f.text(w / 2, y - 12, seq2, 17, True)
    elif seq:
        f.text(w / 2, y - 8, seq, 19, True)
    f.save(name)


def strip(name, label, start, seqs, rot, s=110, w=None, colour=None, track_piece=None, notes=None):
    """A row of pictures: start, then the state after each move in seqs, with the move over
    each arrow. Pieces that moved in a frame get a thick outline; track_piece is orange."""
    states = [start]
    for q in seqs:
        states.append(model.run(q, states[-1]))
    n = len(states)
    w = w or int(n * s * 1.9)
    a, b = extent(rot)
    h = int((b - a) * s) + 70
    f = Fig(w, h, label)
    step = w / n
    for i, st in enumerate(states):
        x = step * (i + 0.5)
        oy = 18 - a * s
        hot = model.changed(states[i - 1], st) if i else ()
        trk = (model.where(st, track_piece)[0],) if track_piece else ()
        Tet(f, x, oy, s, rot).draw(st, colour=colour, hot=[e for e in hot if e not in trk], track=trk)
        if notes:
            f.text(x, h - 12, notes[i], 15, cls="muted")
        if i:
            y = oy + (a + b) / 2 * s
            f.arrow(x - step * 0.62, y + 10, x - step * 0.38, y + 10)
            f.text(x - step / 2, y - 6, seqs[i - 1], 19, True)
    f.save(name)


# ---------------------------------------------------------------- the pictures

def fig_hold():
    f = Fig(640, 320, "How to hold it. Left, from the front and a little below: green in front, yellow "
                      "underneath. Right, from above the front: green in front at the bottom of the picture, "
                      "red on the back left (L), blue on the back right (R)")
    s = 175
    a = Tet(f, 160, 145, s, LOW)
    a.draw(model.SOLVED)
    for face in "FD":
        x, y = a.pt(face_parts(face)[0])
        f.text(160 - 0.72 * s, y + 8, face, 22, True)
    f.text(160, 305, "from the front, below: yellow down", 15, cls="muted")
    b = Tet(f, 480, 145, s, TOP)
    b.draw(model.SOLVED)
    for face, dx, dy in (("F", 0, 0.55), ("L", -0.6, -0.3), ("R", 0.6, -0.3)):
        f.text(480 + dx * s, 153 + dy * s, face, 22, True)
    f.text(480, 305, "from above the front: F, L, R", 15, cls="muted")
    f.save("hold.svg")


def fig_turns():
    f = Fig(900, 290, "The three turns F, R and L, each a third of a turn clockwise seen from outside "
                      "the face. The shaded part turns: the face's centre and its three edges")
    for k, t in enumerate("FRL"):
        o = Tet(f, 150 + 300 * k, 170, 175, TOP)
        o.draw(model.SOLVED, shade=t)
        o.turn_arrow(t)
        f.text(150 + 300 * k, 32, t, 28, True)
    f.save("turns.svg")


YELLOW_EDGES = {"FD", "RD", "LD"}


def fig_step1():
    for i, (case, seq) in enumerate(model.STEP1.items(), 1):
        before = model.run(model.inverse(seq))
        e = case[0]
        assert model.where(before, "FD") == case
        assert all(b in model.solved_edges(before) for b in ("RD", "LD"))
        after = model.run(seq, before)
        assert len(model.solved_edges(after)) == 6
        pair(f"step1-case{i}.svg",
             f"Step 1 case {i}, from above the front: before, the green-yellow edge (orange) is at {e}; after {seq} "
             "it is in the bottom, green on the front",
             (before, TOP, dict(colour=YELLOW_EDGES, track=(e,))),
             (after, TOP, dict(colour=YELLOW_EDGES, track=("FD",))), seq)


SIDE = view(-25, -45)    # from the front right, a little below: F, R and the yellow bottom


def fig_step1_rule():
    """Draft: the Step 1 rule, step by step for the right side, and the back-edge cases."""
    seq = model.STEP1_RULE[("FR", "R")]
    start = model.run(model.inverse(seq))
    strip("step1-rule-side.svg", "Green on the right face, step by step, seen from the front right and a little "
          "below. Start: the green-yellow edge (orange) is on the front's right side, green on the right face. "
          "D moves the bottom so the front's bottom spot is under the right face. R' drops the edge into it, "
          "yellow down. D' turns the bottom back: the edge is in the front's bottom",
          start, seq.split(), SIDE, s=125, w=1000, colour=YELLOW_EDGES, track_piece="FD",
          notes=("start", "spot under R", "edge drops in", "bottom back"))
    for key, nm, txt in ((("RL", "L"), "back-left", "green on the left face"),
                         (("RL", "R"), "back-right", "green on the right face")):
        seq = model.STEP1_RULE[key]
        before = model.run(model.inverse(seq))
        assert model.where(before, "FD") == key
        after = model.run(seq, before)
        assert all(b in model.solved_edges(after) for b in model.BOTTOM)
        pair(f"step1-rule-{nm}.svg", f"From above the front: the green-yellow edge (orange) is the back top edge, "
             f"{txt}. After {seq} it is in the front's bottom",
             (before, TOP, dict(colour=YELLOW_EDGES, track=("RL",))),
             (after, TOP, dict(colour=YELLOW_EDGES, track=("FD",))), seq)


def fig_kick():
    # the green-yellow edge flipped in its own place: yellow on the front
    before = model.run("F'", model.run(model.inverse("D' L D")))
    assert model.where(before, "FD") == ("FD", "D")
    after = model.run("F", before)
    assert model.where(after, "FD") == ("FL", "L")
    pair("step1-kick.svg", "An edge in the bottom the wrong way round: F takes it up to the front left side. "
         "Left from the front and below, right from above the front",
         (before, LOW, dict(colour=YELLOW_EDGES, track=("FD",))),
         (after, TOP, dict(colour=YELLOW_EDGES, track=("FL",))), "F",
         notes=("before (from below)", "after F (from above the front)"))


def fig_step1_goal():
    pair("step1-goal.svg", "Goal of Step 1: the three yellow edges in the bottom, each matching the side above "
         "it. Left from the front and below, right from above the front; the top edges are grey",
         (model.SOLVED, LOW, dict(colour=YELLOW_EDGES)), (model.SOLVED, TOP, dict(colour=YELLOW_EDGES)),
         notes=("from the front, below", "from above the front"))
    no_arrow("step1-goal.svg")                              # two views of one state


def no_arrow(name):
    """Take the arrow out of a pair: the two sides are not before and after."""
    import re
    p = os.path.join(OUT, name)
    svg = open(p).read()
    svg = re.sub(r'<path d="M[^"]*" class="flow"[^>]*/>', "", svg)
    svg = re.sub(r'<path d="M[^"]*" class="flowhead"/>', "", svg)
    open(p, "w").write(svg)


def fig_step2_goal():
    """What 'in its place but the wrong way round' looks like: the front-left edge both ways."""
    flipped = model.run(model.inverse(model.ALG3))
    assert model.changed(flipped, model.SOLVED) == ["FL", "FR"]
    assert model.piece_at(flipped, "FL") == ("FL", True)   # same piece, same place, colours swapped
    pair("step2-goal.svg", "Two ways an edge can sit in its place, from above the front. Left: the front left "
         "edge the right way round, green on the front and red on the left. Right: the same edge "
         "in the same place the wrong way round (outlined), red on the front and green on the left; the front right "
         "edge is flipped too",
         (model.SOLVED, TOP, dict()), (flipped, TOP, dict(hot=("FL", "FR"))),
         notes=("right way round", "wrong way round (outlined)"), s=175)
    no_arrow("step2-goal.svg")


def fig_step2():
    for i, alg in ((1, model.ALG1), (2, model.ALG2)):
        before = model.run(model.inverse(alg))
        dest = "FL" if i == 1 else "RL"
        assert model.piece_at(before, "FR")[0] == dest
        after = model.run(alg, before)
        assert after == model.SOLVED
        others = [e for e in model.TOP if e != "FR"]
        pair(f"step2-alg{i}.svg",
             f"Step 2, algorithm {i}, from above the front: before, the three top edges are each in another edge's place; "
             f"the front right edge (orange) belongs {'on the front left' if i == 1 else 'at the back'}. "
             f"After {alg} all are home",
             (before, TOP, dict(hot=others, track=("FR",))),
             (after, TOP, dict(hot=[e for e in model.TOP if e != dest], track=(dest,))), alg)


def fig_step3():
    before = model.run(model.inverse(model.ALG3))
    assert model.changed(before, model.SOLVED) == ["FL", "FR"]
    pair("step3.svg", "Step 3, from above the front: before, the two front top edges are each the wrong way round "
         f"(outlined); the back one is right. After {model.ALG3} all is solved",
         (before, TOP, dict(hot=("FL", "FR"))), (model.SOLVED, TOP, dict(hot=("FL", "FR"))),
         "L' R L R'", seq2="F R' F' R")


def fig_icon(pitch=-19.5, yaw=60, name="icon.svg", size=64, margin=4, holes=0.3):
    """The menu icon: the puzzle seen straight at its front left tip, so green, red and yellow show
    equally, each with its hole. Fitted to the box."""
    rot = view(pitch, yaw)
    probe = Tet(Fig(1, 1, ""), 0, 0, 1, rot)
    xs, ys = [], []
    for f in "FRLD":
        c, centre, _, strips = face_parts(f)
        for poly in list(strips.values()) + [centre]:
            for p in dense(poly, 10):
                x, y = probe.pt(p)
                xs.append(x); ys.append(y)
    s = (size - 2 * margin) / max(max(xs) - min(xs), max(ys) - min(ys))
    ox = size / 2 - s * (max(xs) + min(xs)) / 2
    oy = size / 2 - s * (max(ys) + min(ys)) / 2
    f = Fig(size, size, "Void Cube Pyraminx")
    o = Tet(f, ox, oy, s, rot)
    o.hole_min = holes
    o.draw(model.SOLVED)
    svg = "\n".join(f.p)
    for a_, b_ in (('stroke-width="1.3"', 'stroke-width="0.7"'), ('stroke-width="1.2"', 'stroke-width="0.6"'),
                   ('stroke-width="2.4"', 'stroke-width="1.6"'), ('class="ln"', 'stroke="#1f1f1c"')):
        svg = svg.replace(a_, b_)
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" role="img" '
                 'aria-label="Void Cube Pyraminx">\n' + svg + "\n</svg>\n")
    print("wrote img/" + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_hold()
    fig_turns()
    fig_step1_goal()
    fig_step1()
    fig_kick()
    fig_step1_rule()
    fig_step2_goal()
    fig_step2()
    fig_step3()
    fig_icon()
