"""Draw the pictures for the Polaris Cube page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.

The face drawing is a sketch from Boaz's photo of one solved face (img/photo.jpg):
a 4-pointed star, 4 corner pieces and 8 triangles. The cut angles are
approximate.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ink{fill:#161614}.cut{stroke:#161614}.lab{stroke:#161614;fill:none}
.star{fill:#f2c230}.corner{fill:#f6d75c}.tri{fill:#f9e48f}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media (prefers-color-scheme: dark){.ink{fill:#f2f1ec}.cut{stroke:#f2f1ec}.lab{stroke:#f2f1ec}}
</style>"""


def rot90(p, k):
    """Turn point p (in a 0..100 square) k quarter turns clockwise about the middle."""
    x, y = p
    for _ in range(k):
        x, y = 100 - y, x
    return x, y


# One quarter of the face (the top-right corner region); the rest is this turned.
TIP = (58, 0)          # star tip on the top edge
INNER = (63, 37)       # star's inner corner between the top and right tips
CUT_TOP = (76, 0)      # where the corner piece meets the top edge
CUT_RIGHT = (100, 36)  # where the corner piece meets the right edge


def face_parts(x0=0, y0=0, s=1.0):
    """Polygons for one face: [('star', pts), ('corner', pts), ('tri', pts), ...]."""
    def tr(p):
        return (x0 + p[0] * s, y0 + p[1] * s)

    parts, star = [], []
    for k in range(4):
        r = lambda p: tr(rot90(p, k))
        tip, inner = r(TIP), r(INNER)
        tip2 = r(rot90(TIP, 1))
        parts.append(("corner", [r(CUT_TOP), r((100, 0)), r(CUT_RIGHT), inner]))
        parts.append(("tri", [tip, r(CUT_TOP), inner]))
        parts.append(("tri", [r(CUT_RIGHT), tip2, inner]))
        star += [tip, inner]
    parts.insert(0, ("star", star))
    return parts


def poly(cls, pts, sw=2):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon class="{cls} cut" points="{d}" stroke-width="{sw}" stroke-linejoin="round"/>'


def write(name, w, h, body, label):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
           f'aria-label="{label}">\n{STYLE}\n{body}\n</svg>\n')
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)
    print("wrote", name)


def icon():
    body = "\n".join(poly(c, p, 2.2) for c, p in face_parts(4, 4, 0.56))
    write("icon.svg", 64, 64, body, "Polaris Cube")


def face():
    x0, y0, s = 30, 40, 3.0
    parts = face_parts(x0, y0, s)
    body = [poly(c, p, 2.5) for c, p in parts]

    def label(px, py, tx, ty, text):
        body.append(f'<line class="lab" x1="{px}" y1="{py}" x2="{tx}" y2="{ty}" stroke-width="1.5"/>')
        body.append(f'<text class="ink" x="{tx + 6}" y="{ty + 5}" font-size="15">{text}</text>')

    label(x0 + 150, y0 + 150, 380, 120, "star centre (1)")
    label(x0 + 285, y0 + 15, 380, 50, "corner piece (4)")
    label(x0 + 264, y0 + 135, 380, 190, "triangle (8)")
    body.append('<text class="ink" x="30" y="25" font-size="17" font-weight="600">One face, solved</text>')
    write("face.svg", 560, 360, "\n".join(body),
          "One solved face: a four-pointed star in the middle, a large piece in each corner, "
          "and two small triangles beside each corner piece")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    icon()
    face()
