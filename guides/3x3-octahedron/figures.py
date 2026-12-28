"""Draw the pictures for the 3x3 Octahedron page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
The octahedron is drawn in 3D and projected; tips are on the x, y, z axes
(x = right, y = up, z = towards you), the same axes as model.py.
"""
import math
import os

import model

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.face{fill:#f2f1ec}.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.cap{fill:#b9d3f0}
.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
.body{fill:#1b1b1a;stroke:#1b1b1a}.mv{fill:none;stroke:#fff}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.face{fill:#3a3a36}.ln{stroke:#ecebe6}.ink{fill:#ecebe6}.cap{fill:#3f6696}
.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}.body{stroke:#8a8a84}}
</style>"""

# Sticker colours seen in Boaz's photos.
YELLOW, ORANGE, PINK, BLUE = "#e3ec1c", "#f08236", "#f07ac0", "#2f7fd0"
PURPLE, WHITE, RED, GREEN = "#8b4fb8", "#f7f7f4", "#a8383c", "#6cc24a"
GREY = "#cfcec8"
MOVE, HALO = "#8f35e6", "#ffffff"   # movement arrows: purple with a white edge, as in the apps
# Solved colours, read off the photos. Upper half, clockwise seen from above:
# orange, yellow, pink, blue. Under orange is purple; lower half, clockwise seen
# from below: purple, white, red, green.
SOLVED = {("U", "L", "F"): YELLOW, ("U", "L", "B"): PINK,
          ("U", "R", "B"): BLUE, ("U", "R", "F"): ORANGE,
          ("D", "R", "F"): PURPLE, ("D", "R", "B"): WHITE,
          ("D", "L", "B"): RED, ("D", "L", "F"): GREEN}
A = 0.21          # where the 3x3 cuts are, as a fraction from a face edge to the opposite tip
GAP = 1.6         # black plastic between stickers, in pixels at size 100

TIP = {"R": (1, 0, 0), "L": (-1, 0, 0), "U": (0, 1, 0), "D": (0, -1, 0),
       "F": (0, 0, 1), "B": (0, 0, -1)}
FACES = [(a, b, c) for a in "UD" for b in "RL" for c in "FB"]


def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def mulk(k, a): return tuple(k * x for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def view(pitch=20, yaw=-8):
    p, y = math.radians(pitch), math.radians(yaw)
    def rot(v):
        x, yy, z = v
        yy, z = yy*math.cos(p) - z*math.sin(p), yy*math.sin(p) + z*math.cos(p)
        x, z = x*math.cos(y) + z*math.sin(y), -x*math.sin(y) + z*math.cos(y)
        return (x, yy, z)
    return rot


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.parts = w, h, label, []

    def add(self, s): self.parts.append(s)

    def text(self, x, y, s, size=15, bold=False, anchor="middle"):
        b = ' font-weight="600"' if bold else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{b} class="ink" text-anchor="{anchor}">{s}</text>')

    def save(self, name):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{self.label}">{STYLE}'
                '<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" '
                'markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="head"/></marker></defs>')
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n".join(self.parts) + "</svg>\n")
        print("wrote img/" + name)


def cubie(letters):
    """model.py position of the piece named by its tips: "U" a tip, "UR" an edge, "URF" a face."""
    v = (0, 0, 0)
    for k in letters:
        v = add(v, TIP[k])
    return v


def face_of(n):
    return ("U" if n[1] > 0 else "D", "R" if n[0] > 0 else "L", "F" if n[2] > 0 else "B")


def clip(poly, ax, c):
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        pin, qin = dot(p, ax) > c, dot(q, ax) > c
        if pin: out.append(p)
        if pin != qin:
            t = (c - dot(p, ax)) / dot(sub(q, p), ax)
            out.append(add(p, mulk(t, sub(q, p))))
    return out


class Octa:
    def __init__(self, fig, cx, cy, size, rot=None):
        self.f, self.cx, self.cy, self.s = fig, cx, cy, size
        self.rot = rot or view()
        self.vis = [f for f in FACES
                    if self.rot(add(add(TIP[f[0]], TIP[f[1]]), TIP[f[2]]))[2] > 0]

    def pt(self, v):
        x, y, _ = self.rot(v)
        return self.cx + self.s * x, self.cy - self.s * y

    def poly(self, pts, cls, fill=None, width=2):
        d = "M" + " L".join("%.1f,%.1f" % self.pt(p) for p in pts) + " Z"
        f = f' fill="{fill}"' if fill else ""
        self.f.add(f'<path d="{d}" class="{cls}"{f} stroke-width="{width}" stroke-linejoin="round"/>')

    def stickers(self, fc):
        """The 7 stickers on face fc, as (piece, 3D points). Each face is cut by the
        three 3x3 cuts into: a rhombus at each tip (a centre), a strip along each edge
        (an edge piece) and a triangle in the middle (a corner piece)."""
        T = [TIP[k] for k in fc]
        P = lambda b: tuple(sum(b[i] * T[i][c] for i in range(3)) for c in range(3))
        a, out = A, []
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            def bc(bi, bj, bk):
                b = [0, 0, 0]; b[i], b[j], b[k] = bi, bj, bk; return P(b)
            out.append((("tip", fc[i]), [bc(1, 0, 0), bc(1 - a, a, 0), bc(1 - 2 * a, a, a), bc(1 - a, 0, a)]))
            out.append((("edge", fc[j] + fc[k]), [bc(0, a, 1 - a), bc(0, 1 - a, a), bc(a, 1 - 2 * a, a), bc(a, a, 1 - 2 * a)]))
        out.append((("corner", "".join(fc)), [P((1 - 2 * a, a, a)), P((a, 1 - 2 * a, a)), P((a, a, 1 - 2 * a))]))
        return out

    def inset(self, pts3):
        """Screen points of a sticker, pulled in from each side to leave a black gap."""
        q = [self.pt(p) for p in pts3]
        n, g = len(q), GAP * self.s / 100
        area = sum(q[i][0] * q[(i + 1) % n][1] - q[(i + 1) % n][0] * q[i][1] for i in range(n))
        sg = 1 if area > 0 else -1
        lines = []
        for i in range(n):
            (x1, y1), (x2, y2) = q[i], q[(i + 1) % n]
            dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
            nx, ny = -dy / L * sg, dx / L * sg          # inward normal
            lines.append(((x1 + nx * g, y1 + ny * g), (dx, dy)))
        res = []
        for i in range(n):
            (p1, d1), (p2, d2) = lines[i - 1], lines[i]
            den = d1[0] * d2[1] - d1[1] * d2[0]
            t = ((p2[0] - p1[0]) * d2[1] - (p2[1] - p1[1]) * d2[0]) / den
            res.append((p1[0] + t * d1[0], p1[1] + t * d1[1]))
        return res

    def body(self, st=None, show=lambda home: True, outline=()):
        """Draw the puzzle like the real one: black plastic, 7 stickers per face.
        st: a model.py state (default solved); each sticker's colour comes from it.
        show(home): False draws that piece grey (pieces the reader can ignore).
        outline: cubie positions whose stickers get a thick white outline."""
        st = st or model.SOLVED
        for fc in self.vis:
            d = "M" + " L".join("%.1f,%.1f" % self.pt(TIP[k]) for k in fc) + " Z"
            self.f.add(f'<path d="{d}" class="body" stroke-width="2" stroke-linejoin="round"/>')
        for fc in self.vis:
            normal = cubie(fc)
            for piece, pts in self.stickers(fc):
                p = cubie(piece[1])
                home, o = st[p]
                if show(home):
                    g = tuple(sum(o[r][c] * normal[r] for r in range(3)) for c in range(3))  # o^T n
                    col = SOLVED[face_of(g)]
                else:
                    col = GREY
                d = "M" + " L".join("%.1f,%.1f" % q for q in self.inset(pts)) + " Z"
                self.f.add(f'<path d="{d}" fill="{col}" stroke-linejoin="round"/>')
                if p in outline:
                    self.f.add(f'<path d="{d}" class="mv" stroke-width="3" stroke-linejoin="round"/>')

    def turn_arrow(self, tip):
        """Arrow for a 90 deg clockwise turn, seen from outside the tip."""
        a = TIP[tip]
        e1 = cross(a, (0.3, 0.5, 0.8)); n = math.sqrt(dot(e1, e1)); e1 = mulk(1 / n, e1)
        e2 = cross(a, e1)
        r, cc = 0.62, mulk(0.68, a)
        circ = lambda t: add(cc, add(mulk(r * math.cos(t), e1), mulk(r * math.sin(t), e2)))
        ts = [2 * math.pi * k / 360 for k in range(360)]
        t0 = max(ts, key=lambda t: self.rot(circ(t))[2])     # the side nearest you
        pts = [self.pt(circ(t0 + 1.25 - 2.5 * k / 59)) for k in range(60)]  # clockwise
        d = "M" + " L".join("%.1f,%.1f" % p for p in pts)
        (ax, ay), (bx, by) = pts[-6], pts[-1]
        n = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / n, (by - ay) / n
        tip = (bx + ux * 10, by + uy * 10)
        head = "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (*tip, bx - ux * 8 - uy * 10, by - uy * 8 + ux * 10,
                                                      bx - ux * 8 + uy * 10, by - uy * 8 - ux * 10)
        move_arrow(self.f, d, head, 5)

    def dot(self, tip, label, dx, dy, anchor):
        x, y = self.pt(TIP[tip])
        self.f.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" class="ink"/>')
        if label:
            self.f.text(x + dx, y + dy, label, anchor=anchor)


TOP_TIP_TURNED = model.run(model.FIX)      # everything solved, the top tip turned 180 deg
TOP = [(0, 1, 0)]


def fig_hold():
    f = Fig(460, 360, "How to hold it: the tip to fix points up, any other tip towards you")
    o = Octa(f, 230, 185, 120)
    o.body(TOP_TIP_TURNED)
    o.dot("U", "up: the tip to fix", 0, -14, "middle")
    o.dot("L", "left", -10, 5, "end")
    o.dot("R", "right", 10, 5, "start")
    o.dot("F", "", 0, 0, "start")
    fx, fy = o.pt(TIP["F"])
    f.add(f'<path d="M{fx:.1f},{fy:.1f} L{fx + 95:.1f},{fy + 70:.1f}" class="ln" stroke-width="1.5"/>')
    f.text(fx + 99, fy + 84, "any tip towards you", anchor="start")
    o.dot("D", "down", 0, 26, "middle")
    f.save("hold.svg")


def cell(i, n, cols, w, h):
    """Centre x and top y of picture i of n, laid out cols to a row in cells w wide and h high.
    A short last row is centred."""
    row = i // cols
    in_row = min(cols, n - row * cols)
    return w // 2 + w * (i % cols) + w * (cols - in_row) // 2, h * row


def rows(n, cols):
    return -(-n // cols)


def fig_turns(cols, name):
    """cols = pictures per row (2 for phones, 3 for wide screens)."""
    f = Fig(300 * cols, 360 * rows(3, cols), "The three turns U, R and L, each 90 degrees clockwise seen from its tip")
    for k, t in enumerate("URL"):
        x, y = cell(k, 3, cols, 300, 360)
        o = Octa(f, x, y + 195, 115)
        ax, sg = model.TIPS[t]
        o.body(outline=[p for p in model.CUBIES if p[ax] == sg])
        o.turn_arrow(t)
        f.text(x, y + 40, t, size=30, bold=True)
    f.save(name)


def fig_fix():
    f = Fig(720, 330, "Before: the top tip's stickers don't match the faces. After the fix they do.")
    for k, (st, name) in enumerate(((TOP_TIP_TURNED, "before"), (None, "after the fix"))):
        o = Octa(f, 180 + 360 * k, 185, 115)
        o.body(st, outline=TOP)
        f.text(180 + 360 * k, 36, name, size=20, bold=True)
    f.add('<path d="M330,190 L382,190" class="arrow" stroke-width="5" marker-end="url(#ah)"/>')
    f.save("fix.svg")


def fig_colours():
    """The solved puzzle seen from above and from below: where every colour goes."""
    f = Fig(720, 330, "The solved puzzle seen from above and from below")
    for k, (pitch, name) in enumerate(((62, "seen from above"), (-62, "seen from below"))):
        o = Octa(f, 180 + 360 * k, 180, 120, view(pitch, -8))
        o.body()
        f.text(180 + 360 * k, 30, name, size=18, bold=True)
    f.save("colours.svg")


SIDE_TIPS = [(1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1)]
CROSS = model.TOP_EDGES + TOP + SIDE_TIPS      # what is in colour while fixing the side tips
FRONT = (0, 0, 1)


def fig_sides():
    """Step 2 as one flow, the tip to fix in front: F2, D, then a fork (F, F2 or F'
    until the tip is upside down) that joins again, then D', F2.
    Moves are written on the arrows; the words under a picture say what you see.
    Common frames draw the front tip grey (its turn depends on the case).
    White outline: the cross edge being parked. Blue ring: the front tip."""
    W, size = 240, 88
    f = Fig(3 * W, 1060, "Fixing the tip in front: F2, D, turn the tip until it is upside down, D prime, F2")
    starts = [model.run(model.inverse(q)) for q in model.SIDE]
    prime = lambda m: m.replace("'", "\u2032")

    def pic(st, x, y, label, tip_in_colour=True):
        o = Octa(f, x, y, size, view(16, 0))
        edge = [p for p in st if st[p][0] == (0, 1, 1)][0]
        keep = CROSS if tip_in_colour else [p for p in CROSS if p != FRONT]
        o.body(st, lambda home: home in keep, [edge])
        tx, ty = o.pt(TIP["F"])
        f.add(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{size * 0.36:.1f}" class="arrow" stroke-width="2.5"/>')
        if label:
            f.text(x, y + size + 30, label, size=22)

    def arrow(x1, y1, x2, y2, move=None, dx=0, dy=-14):
        f.add(f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" class="arrow" stroke-width="4" marker-end="url(#ah)"/>')
        if move:
            f.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, prime(move), size=28, bold=True)

    # Row 1: the same for every case.
    y = 110
    row = (("tip in front", "", None), ("edge under the tip", "F2", "F2"), ("edge out of the way", "F2 D", "D"))
    for i, (label, seq, move) in enumerate(row):
        pic(model.run(seq, starts[0]) if seq else starts[0], W // 2 + W * i, y, label, False)
        if move:
            arrow(W * i - 30, y, W * i + 18, y, move)
    # Row 2: the fork: what the tip can look like now.
    y = 470
    f.text(3 * W // 2, y - size - 40, "now look at the tip: one of three", size=22)
    for i, m in enumerate(model.MIDDLE):
        pic(model.run(model.PARK, starts[i]), W // 2 + W * i, y, "")
    # Row 3: joined again.
    y = 880
    joined = model.run(model.MIDDLE[0], model.run(model.PARK, starts[0]))
    for i, m in enumerate(model.MIDDLE):
        x1, y1 = W // 2 + W * i, 470 + size + 14
        arrow(x1, y1, W // 2 + (i - 1) * 30, y - size - 20)
        f.text(x1 + 34, y1 + 36, prime(m), size=28, bold=True)
    row = (("tip upside down", "", None), ("edge back under", "D'", "D'"), ("done", "D' F2", "F2"))
    for i, (label, seq, move) in enumerate(row):
        pic(model.run(seq, joined) if seq else joined, W // 2 + W * i, y, label)
        if move:
            arrow(W * i - 30, y, W * i + 18, y, move)
    f.save("sides.svg")


def move_arrow(f, d, head, w):
    """Purple with a white edge. d: the path of the body, w wide; head: the path of its head."""
    f.add(f'<path d="{d}" fill="none" stroke="{HALO}" stroke-width="{w + 5}" stroke-linecap="round"/>')
    f.add(f'<path d="{head}" fill="{HALO}" stroke="{HALO}" stroke-width="5" stroke-linejoin="round"/>')
    f.add(f'<path d="{d}" fill="none" stroke="{MOVE}" stroke-width="{w}" stroke-linecap="round"/>')
    f.add(f'<path d="{head}" fill="{MOVE}"/>')


def piece_arrow(f, x0, y0, x1, y1):
    """The tracked piece's path, ending at (x1, y1)."""
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    x0, y0 = x0 + ux * 16, y0 + uy * 16              # start clear of the piece
    hl, hw = 18, 11                                  # head length and half width
    bx, by = x1 - ux * hl, y1 - uy * hl
    head = f"M{x1:.1f},{y1:.1f} L{bx - uy * hw:.1f},{by + ux * hw:.1f} L{bx + uy * hw:.1f},{by - ux * hw:.1f} Z"
    move_arrow(f, f"M{x0:.1f},{y0:.1f} L{bx + ux * 2:.1f},{by + uy * 2:.1f}", head, 8)


def fig_corner():
    before = model.run(model.inverse(model.CORNER_IN))
    after = model.run(model.CORNER_IN, before)
    f = Fig(720, 300, "A top-layer triangle goes up from the face right under its place")
    show = lambda home: home in CROSS + model.TOP_FACES
    track = (1, 1, 1)                                    # the triangle that goes up, by its home
    src = [p for p in before if before[p][0] == track][0]
    dst = [p for p in after if after[p][0] == track][0]
    for j, st in enumerate((before, None)):
        o = Octa(f, 180 + 360 * j, 160, 110)
        o.body(st, show, [src] if j == 0 else [dst])
        if j == 0:                                       # arrow from its triangle to its place, from the model
            mid = lambda p: o.pt(mulk(1 / 3, p))          # centre of the face triangle at p
            piece_arrow(f, *mid(src), *mid(dst))
    f.add('<path d="M330,165 L382,165" class="arrow" stroke-width="5" marker-end="url(#ah)"/>')
    f.text(180, 28, "below its place", size=18, bold=True)
    f.text(540, 28, "after D′ R′ D R", size=18, bold=True)
    f.save("corner.svg")


def fig_icon():
    f = Fig(64, 64, "3x3 Octahedron")
    o = Octa(f, 32, 33, 27, view(18, -8))
    o.f.parts = []
    for fc in o.vis:
        pts = [TIP[k] for k in fc]
        col = SOLVED[fc]
        d = "M" + " L".join("%.1f,%.1f" % o.pt(p) for p in pts) + " Z"
        f.add(f'<path d="{d}" fill="{col}" stroke="#1f1f1c" stroke-width="2.5" stroke-linejoin="round"/>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
                 'aria-label="3x3 Octahedron">\n' + "\n".join(f.parts) + "\n</svg>\n")
    print("wrote img/icon.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_hold()
    fig_turns(2, "turns.svg")
    fig_turns(3, "turns-wide.svg")
    fig_fix()
    fig_colours()
    fig_sides()
    fig_corner()
    fig_icon()
