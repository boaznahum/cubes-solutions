"""Draw the pictures for the 3x3 Octahedron page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
The octahedron is drawn in 3D and projected; tips are on the x, y, z axes
(x = right, y = up, z = towards you), the same axes as model.py.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.face{fill:#f2f1ec}.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.cap{fill:#b9d3f0}
.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.face{fill:#3a3a36}.ln{stroke:#ecebe6}.ink{fill:#ecebe6}.cap{fill:#3f6696}
.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""

# Sticker colours seen in Boaz's photos.
YELLOW, ORANGE, PINK, BLUE = "#e3ec1c", "#f08236", "#f07ac0", "#2f7fd0"

TIP = {"R": (1, 0, 0), "L": (-1, 0, 0), "U": (0, 1, 0), "D": (0, -1, 0),
       "F": (0, 0, 1), "B": (0, 0, -1)}
FACES = [(a, b, c) for a in "UD" for b in "RL" for c in "FB"]
CUT = 0.36        # where the turning part ends, as a fraction from tip to centre
TIPCUT = 0.72     # size of the tip piece's stickers (drawing only)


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

    def body(self, colours=None, thick_tip=False):
        """Draw the visible faces. colours: {face: (face colour, tip sticker colour)}.
        thick_tip: a thick outline on the tip's stickers (the piece the sequence moves)."""
        colours = colours or {}
        for fc in self.vis:
            pts = [TIP[k] for k in fc]
            if fc in colours:
                face, tip = colours[fc]
                self.poly(pts, "ln", face)
                self.poly(clip(pts, TIP["U"], TIPCUT), "ln", tip, 5 if thick_tip else 2)
            else:
                self.poly(pts, "face ln")

    def cap(self, tip):
        for fc in self.vis:
            c = clip([TIP[k] for k in fc], TIP[tip], CUT)
            if len(c) >= 3:
                self.poly(c, "cap ln")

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
        self.f.add(f'<path d="{d}" class="arrow" stroke-width="5" marker-end="url(#ah)"/>')

    def dot(self, tip, label, dx, dy, anchor):
        x, y = self.pt(TIP[tip])
        self.f.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" class="ink"/>')
        if label:
            self.f.text(x + dx, y + dy, label, anchor=anchor)


# The two upper faces you see when you hold it as on the page, and the tip stickers on them.
WRONG = {("U", "L", "F"): (YELLOW, BLUE), ("U", "R", "F"): (ORANGE, PINK)}
RIGHT = {("U", "L", "F"): (YELLOW, YELLOW), ("U", "R", "F"): (ORANGE, ORANGE)}


def fig_hold():
    f = Fig(460, 360, "How to hold it: the tip to fix points up, any other tip towards you")
    o = Octa(f, 230, 185, 120)
    o.body(WRONG)
    o.dot("U", "up: the tip to fix", 0, -14, "middle")
    o.dot("L", "left", -10, 5, "end")
    o.dot("R", "right", 10, 5, "start")
    o.dot("F", "any tip towards you", 10, 24, "start")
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
        o.body()
        o.cap(t)
        o.turn_arrow(t)
        f.text(x, y + 40, t, size=30, bold=True)
    f.save(name)


def fig_fix():
    f = Fig(720, 330, "Before: the top tip's stickers don't match the faces. After the fix they do.")
    for k, (cols, name) in enumerate(((WRONG, "before"), (RIGHT, "after the fix"))):
        o = Octa(f, 180 + 360 * k, 185, 115)
        o.body(cols, thick_tip=True)
        f.text(180 + 360 * k, 36, name, size=20, bold=True)
    f.add('<path d="M330,190 L382,190" class="arrow" stroke-width="5" marker-end="url(#ah)"/>')
    f.save("fix.svg")


def fig_icon():
    f = Fig(64, 64, "3x3 Octahedron")
    o = Octa(f, 32, 33, 27, view(18, -8))
    o.f.parts = []
    for fc in o.vis:
        pts = [TIP[k] for k in fc]
        col = {("U", "L", "F"): YELLOW, ("U", "R", "F"): ORANGE,
               ("D", "L", "F"): PINK, ("D", "R", "F"): BLUE}[fc]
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
    fig_icon()
