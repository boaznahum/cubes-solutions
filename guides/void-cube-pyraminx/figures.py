"""Draw the pictures for the Void Cube Pyraminx page into img/*.svg, from model.py states.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
The tetrahedron is drawn in 3D (model.py's vertices) and projected. Two views:
TOP looks down from above the front, so you see F (bottom of the picture),
L (upper left) and R (upper right); LOW looks from the front, a little below,
so you see F and the yellow bottom D.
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
.shade{fill:#1f1f1c;fill-opacity:.55}.flow{stroke:#c0392b;fill:none}.flowhead{fill:#c0392b}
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


TOP = view(90)       # from above the front: F, L, R
LOW = view(-28)      # from the front, a little below: F and D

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


INNER = 0.47      # size of the centre piece, as a fraction of the face


def face_parts(f):
    """3D polygons of face f: the centre, the hole, and each edge's strip {edge name: polygon}."""
    vs = model.FACES[f]
    c = tuple(sum(V[v][i] for v in vs) / 3 for i in range(3))
    inner = {v: lerp(c, V[v], INNER) for v in vs}
    strips = {}
    for a, b in ((vs[0], vs[1]), (vs[1], vs[2]), (vs[2], vs[0])):
        strips[model.edge_name({a, b})] = [V[a], V[b], inner[b], inner[a]]
    centre = [inner[v] for v in vs]
    # the hole: a circle in the face plane
    u = lerp(c, V[vs[0]], 1)
    e1 = tuple(x - y for x, y in zip(u, c))
    k = math.sqrt(model.dot(e1, e1)); e1 = mulk(1 / k, e1)
    e2 = model.cross(model.normal(f), e1)
    r = 0.16
    hole = [add(c, add(mulk(r * math.cos(t), e1), mulk(r * math.sin(t), e2)))
            for t in (2 * math.pi * i / 36 for i in range(36))]
    return c, centre, hole, strips


class Tet:
    def __init__(self, fig, ox, oy, s, rot=TOP):
        self.f, self.ox, self.oy, self.s, self.rot = fig, ox, oy, s, rot
        self.vis = [f for f in "FRLD" if rot(model.normal(f))[2] > 0.05]

    def pt(self, v):
        x, y, _ = self.rot(v)
        return self.ox + self.s * x, self.oy - self.s * y

    def d(self, poly):
        return "M" + " L".join("%.1f,%.1f" % self.pt(p) for p in poly) + " Z"

    def draw(self, st, colour=None, hot=(), track=(), shade=None, centres=True):
        """colour: piece names to draw in colour (others grey); None = all.
        hot: edge slots to outline thick; track: edge slots to outline in orange.
        shade: a face whose turning part is darkened (for the notation picture)."""
        layer = set(e for e in model.EDGES if shade and shade in e)
        for f in self.vis:
            c, centre, hole, strips = face_parts(f)
            for e, poly in strips.items():
                piece = model.piece_at(st, e)[0]
                fill = COL[st[(e, f)]] if (colour is None or piece in colour) else GREY
                self.f.p.append(f'<path d="{self.d(poly)}" fill="{fill}" class="ln" stroke-width="1.5" '
                                'stroke-linejoin="round"/>')
                if e in layer:
                    self.f.p.append(f'<path d="{self.d(poly)}" class="shade"/>')
            fill = COL[f] if centres else GREY
            self.f.p.append(f'<path d="{self.d(centre)}" fill="{fill}" class="ln" stroke-width="1.5" '
                            'stroke-linejoin="round"/>')
            if f == shade:
                self.f.p.append(f'<path d="{self.d(centre)}" class="shade"/>')
            self.f.p.append(f'<path d="{self.d(hole)}" class="hole" stroke-width="1.2"/>')
        # outlines on top, so neighbours don't cover them
        for e, cls, w in [(e, "hot", 4) for e in hot] + [(e, "ln", 9) for e in track] + \
                         [(e, "track", 5) for e in track]:
            for f in self.vis:
                strips = face_parts(f)[3]
                if e in strips:
                    self.f.p.append(f'<path d="{self.d(strips[e])}" class="{cls}" fill="none" '
                                    f'stroke-width="{w}" stroke-linejoin="round"/>')

    def turn_arrow(self, f):
        """A curved arrow round face f's centre: the clockwise turn. We see the face from
        outside, so clockwise on the page is clockwise seen from outside."""
        cx, cy = self.pt(face_parts(f)[0])
        r = 0.2 * self.s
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

    def label(self, f, s, size=22, dist=0.62):
        """The face's letter, outside the puzzle, beside that face."""
        cx, cy = self.pt(face_parts(f)[0])
        nx, ny, _ = self.rot(model.normal(f))
        k = math.hypot(nx, ny) or 1
        ox, oy = self.pt((0, 0, 0))
        x, y = ox + (cx - ox) * 0 + nx / k * dist * self.s, oy - ny / k * dist * self.s
        self.f.text(x, y + size * 0.35, s, size, True)


def extent(rot):
    """Top and bottom of the drawing, in units of the size s (screen y goes down)."""
    ys = [-rot(V[v])[1] for v in "TABC"]
    return min(ys), max(ys)


def pair(name, label, left, right, seq=None, notes=("before", "after"), w=560, s=100, seq2=None):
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


# ---------------------------------------------------------------- the pictures

def fig_hold():
    f = Fig(640, 330, "How to hold it. Left, from the front and a little below: green in front, yellow "
                      "underneath. Right, from above: green in front, red on the back left (L), blue on "
                      "the back right (R)")
    a = Tet(f, 160, 150, 120, LOW)
    a.draw(model.SOLVED)
    for face, txt in (("F", "F"), ("D", "D")):
        x, y = a.pt(face_parts(face)[0])
        f.text(x - 1.0 * 120, y + 8, txt, 22, True)
    f.text(160, 310, "from the front: yellow down", 16, cls="muted")
    b = Tet(f, 480, 150, 120, TOP)
    b.draw(model.SOLVED)
    for k in "FRL":
        b.label(k, k)
    f.text(480, 310, "from above: F, L, R", 16, cls="muted")
    f.save("hold.svg")


def fig_turns():
    f = Fig(900, 250, "The three turns F, R and L, each a third of a turn clockwise seen from outside "
                      "the face. The shaded part turns: the face's centre and its three edges")
    for k, t in enumerate("FRL"):
        o = Tet(f, 150 + 300 * k, 150, 115, TOP)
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
             f"Step 1 case {i}, from above: before, the green-yellow edge (orange) is at {e}; after {seq} "
             "it is in the bottom, green on the front",
             (before, TOP, dict(colour=YELLOW_EDGES, track=(e,))),
             (after, TOP, dict(colour=YELLOW_EDGES, track=("FD",))), seq)


def fig_kick():
    # the green-yellow edge flipped in its own place: yellow on the front
    before = model.run("F'", model.run(model.inverse("D' L D")))
    assert model.where(before, "FD") == ("FD", "D")
    after = model.run("F", before)
    assert model.where(after, "FD") == ("FL", "L")
    pair("step1-kick.svg", "An edge in the bottom the wrong way round: F takes it up to the front left side. "
         "Left from the front and below, right from above",
         (before, LOW, dict(colour=YELLOW_EDGES, track=("FD",))),
         (after, TOP, dict(colour=YELLOW_EDGES, track=("FL",))), "F",
         notes=("before (from below)", "after F (from above)"))


def fig_step1_goal():
    pair("step1-goal.svg", "Goal of Step 1: the three yellow edges in the bottom, each matching the side above "
         "it. Left from the front and below, right from above; the top edges are grey",
         (model.SOLVED, LOW, dict(colour=YELLOW_EDGES)), (model.SOLVED, TOP, dict(colour=YELLOW_EDGES)),
         notes=("from the front, below", "from above"))
    p = os.path.join(OUT, "step1-goal.svg")                 # no arrow: these are two views of one state
    svg = open(p).read()
    import re
    svg = re.sub(r'<path d="M[^"]*" class="flow"[^>]*/>', "", svg)
    svg = re.sub(r'<path d="M[^"]*" class="flowhead"/>', "", svg)
    open(p, "w").write(svg)


def fig_step2():
    for i, alg in ((1, model.ALG1), (2, model.ALG2)):
        before = model.run(model.inverse(alg))
        dest = "FL" if i == 1 else "RL"
        assert model.piece_at(before, "FR")[0] == dest
        after = model.run(alg, before)
        assert after == model.SOLVED
        others = [e for e in model.TOP if e != "FR"]
        pair(f"step2-alg{i}.svg",
             f"Step 2, algorithm {i}, from above: before, the three top edges are each in another edge's place; "
             f"the front right edge (orange) belongs {'on the front left' if i == 1 else 'at the back'}. "
             f"After {alg} all are home",
             (before, TOP, dict(hot=others, track=("FR",))),
             (after, TOP, dict(hot=[e for e in model.TOP if e != dest], track=(dest,))), alg)


def fig_step3():
    before = model.run(model.inverse(model.ALG3))
    assert model.changed(before, model.SOLVED) == ["FL", "FR"]
    pair("step3.svg", "Step 3, from above: before, the two front top edges are each the wrong way round "
         f"(outlined); the back one is right. After {model.ALG3} all is solved",
         (before, TOP, dict(hot=("FL", "FR"))), (model.SOLVED, TOP, dict(hot=("FL", "FR"))),
         "L' R L R'", seq2="F R' F' R")


def fig_icon():
    f = Fig(64, 64, "Void Cube Pyraminx")
    o = Tet(f, 32, 34, 27, view(10, -40))
    o.draw(model.SOLVED)
    svg = "\n".join(f.p).replace('stroke-width="1.5"', 'stroke-width="1"').replace('class="ln"', 'stroke="#1f1f1c"')
    svg = svg.replace('class="hole" stroke-width="1.2"', 'fill="#fbfaf7" stroke="#1f1f1c" stroke-width="1"')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
                 'aria-label="Void Cube Pyraminx">\n' + svg + "\n</svg>\n")
    print("wrote img/icon.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_hold()
    fig_turns()
    fig_step1_goal()
    fig_step1()
    fig_kick()
    fig_step2()
    fig_step3()
    fig_icon()
