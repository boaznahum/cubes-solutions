"""Draw the pictures for the Polaris Cube page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.

The face drawing is a sketch from Boaz's photo of one solved face (img/photo.jpg):
a 4-pointed star, 4 corner pieces and 8 triangles. The cut angles are
approximate.

corners.jpg is Boaz's photo of the turning position with the Left and Right
corners marked. The pictures for the leaves step (leaves-setup, elevator-0 to 3,
round-before, round-after) are also his photos, cropped and marked. These need
Pillow; without it they are skipped.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ink{fill:#161614}.cut{stroke:#161614}.lab{stroke:#161614;fill:none}
.star{fill:#f2c230}.corner{fill:#f6d75c}.tri{fill:#f9e48f}
.side{fill:#ecebe6}.go{fill:#c2255c}.gol{stroke:#c2255c;fill:none}.dim{fill:#77766f}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media (prefers-color-scheme: dark){.ink{fill:#f2f1ec}.cut{stroke:#f2f1ec}.lab{stroke:#f2f1ec}
.side{fill:#3a3a36}.go{fill:#ff8fb1}.gol{stroke:#ff8fb1}.dim{fill:#a9a8a0}}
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


def star_in(o, u, v, r=0.36, w=0.1):
    """A 4-pointed star in the middle of the face with corner o and edge vectors u, v."""
    pts = []
    for k in range(8):
        rad = r if k % 2 == 0 else w
        a = math.radians(k * 45)
        px, py = 0.5 + rad * math.cos(a), 0.5 + rad * math.sin(a)
        pts.append((o[0] + px * u[0] + py * v[0], o[1] + px * u[1] + py * v[1]))
    return pts


def arrow(body, a, b, away, bend=0.55, sw=4):
    """A curved arrow from a to b, bulging away from the point `away`."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    cx, cy = mx + (mx - away[0]) * bend, my + (my - away[1]) * bend
    tx, ty = b[0] - cx, b[1] - cy
    n = math.hypot(tx, ty)
    tx, ty = tx / n, ty / n
    e = (b[0] - tx * 9, b[1] - ty * 9)                       # the line stops inside the arrow head
    body.append(f'<path class="gol" d="M{a[0]:.1f},{a[1]:.1f} Q{cx:.1f},{cy:.1f} {e[0]:.1f},{e[1]:.1f}" '
                f'stroke-width="{sw}" stroke-linecap="round"/>')
    h = [(b[0], b[1]), (b[0] - tx * 15 - ty * 8, b[1] - ty * 15 + tx * 8), (b[0] - tx * 15 + ty * 8, b[1] - ty * 15 - tx * 8)]
    body.append('<polygon class="go" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in h) + '"/>')


def cube_move(body, x0, y0, s, right, down):
    """A cube seen from the front and a little from above and one side, with the 3 stars one turn moves."""
    d = (0.5 * s, -0.42 * s) if right else (-0.5 * s, -0.42 * s)
    fo = (x0, y0)                                            # front face: top-left corner
    side_x = x0 + s if right else x0                         # the edge shared with the side face
    faces = {"front": (fo, (s, 0), (0, s)),
             "top": ((x0 + d[0], y0 + d[1]), (s, 0), (-d[0], -d[1])),
             "side": ((side_x, y0), d, (0, s))}
    mid = {}
    for name, (o, u, v) in faces.items():
        quad = [o, (o[0] + u[0], o[1] + u[1]), (o[0] + u[0] + v[0], o[1] + u[1] + v[1]), (o[0] + v[0], o[1] + v[1])]
        body.append(poly("side", quad, 2.5))
        body.append(poly("star", star_in(o, u, v), 2))
        mid[name] = (o[0] + (u[0] + v[0]) / 2, o[1] + (u[1] + v[1]) / 2)
    c = (side_x, y0)                                         # the corner the turn goes around
    body.append(f'<circle class="go" cx="{c[0]}" cy="{c[1]}" r="9"/>')
    pull = lambda p, k=0.5: (c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k)
    t, f, sd = pull(mid["top"], 0.62), pull(mid["front"], 0.62), pull(mid["side"], 0.62)
    side = "right" if right else "left"
    if down:
        arrow(body, t, f, c, 0.25)                           # top -> front
        arrow(body, f, sd, c, 0.25)                          # front -> side
        arrow(body, sd, t, c, 0.25)                          # side -> top
        path = f"top → front → {side} → top"
    else:
        arrow(body, f, t, c, 0.25)                           # front -> top
        arrow(body, t, sd, c, 0.25)                          # top -> side
        arrow(body, sd, f, c, 0.25)                          # side -> front
        path = f"front → top → {side} → front"
    title = ("Right" if right else "Left") + (" down" if down else " up")
    mx = x0 + s / 2 + d[0] / 2                                # the middle of the whole drawing of this cube
    body.append(f'<text class="ink" x="{mx}" y="{y0 + s + 34}" font-size="23" font-weight="600" text-anchor="middle">{title}</text>')
    body.append(f'<text class="dim" x="{mx}" y="{y0 + s + 60}" font-size="17" text-anchor="middle">{path}</text>')
    body.append(f'<circle class="go" cx="{mx - 70}" cy="{y0 + s + 80}" r="7"/>')
    body.append(f'<text class="go" x="{mx - 56}" y="{y0 + s + 86}" font-size="17" font-weight="600">the {"Right" if right else "Left"} corner</text>')


def moves():
    body = []
    for row, down in enumerate((True, False)):
        cube_move(body, 85, 75 + row * 310, 140, False, down)
        cube_move(body, 280, 75 + row * 310, 140, True, down)
    write("moves.svg", 505, 630, "\n".join(body),
          "Four cubes, one for each move, seen from the front. Left down: around the top-left corner the top star goes "
          "to the front, the front star to the left side, the left star to the top. Right down: the same around the "
          "top-right corner, with the right side. Left up and Right up: the same turns the other way, so the front "
          "star goes to the top")


def cycle():
    """One run of the star algorithm, drawn as you see the puzzle: front star facing you, top above it."""
    x0, y0, s = 150, 205, 170
    d = (0.5 * s, -0.42 * s)
    faces = {"front": ((x0, y0), (s, 0), (0, s)),
             "top": ((x0 + d[0], y0 + d[1]), (s, 0), (-d[0], -d[1])),
             "side": ((x0 + s, y0), d, (0, s))}
    body, mid = [], {}
    for name, (o, u, v) in faces.items():
        quad = [o, (o[0] + u[0], o[1] + u[1]), (o[0] + u[0] + v[0], o[1] + u[1] + v[1]), (o[0] + v[0], o[1] + v[1])]
        body.append(poly("side", quad, 2.5))
        mid[name] = (o[0] + (u[0] + v[0]) / 2, o[1] + (u[1] + v[1]) / 2)
        if name != "side":
            body.append(poly("star", star_in(o, u, v), 2))
    # the back star is hidden behind the puzzle: draw it above the far edge, with a broken outline
    g = (x0 + d[0] + s / 2, y0 + d[1] - 62)
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in star_in((g[0] - 45, g[1] - 45), (90, 0), (0, 90), 0.5, 0.14))
    body.append(f'<polygon class="star cut" points="{pts}" stroke-width="2" stroke-dasharray="5 4" stroke-linejoin="round"/>')
    body.append(f'<text class="ink" x="{g[0] + 54}" y="{g[1] - 2}" font-size="17" font-weight="600">back star</text>')
    body.append(f'<text class="dim" x="{g[0] + 54}" y="{g[1] + 18}" font-size="15">(hidden)</text>')
    t, f = mid["top"], mid["front"]
    centre = (x0 + s / 2 + d[0] / 2, y0 + s / 2 + d[1] / 2)
    arrow(body, (g[0] - 4, g[1] + 34), (t[0] + 6, t[1] - 16), centre, 0)                        # back -> top
    arrow(body, (t[0] - 22, t[1] + 14), (f[0] - 4, f[1] - 52), centre, 0)                       # top -> front
    arrow(body, (f[0] - 56, f[1] + 6), (g[0] - 50, g[1] - 4), (x0 + s * 1.6, y0 + s * 0.9), 0.62)  # front -> back, round the outside
    body.append(f'<text class="go" x="{g[0] + 22}" y="{(g[1] + t[1]) / 2 + 12}" font-size="16" font-weight="600">1</text>')
    body.append(f'<text class="go" x="{t[0] - 62}" y="{(t[1] + f[1]) / 2 - 6}" font-size="16" font-weight="600">2</text>')
    body.append(f'<text class="go" x="{x0 - 14}" y="{y0 - 80}" font-size="16" font-weight="600">3</text>')
    ly = y0 + s + 34
    for i, line in enumerate(("1  the back star comes over to the top", "2  the top star comes down to the front", "3  the front star goes round to the back")):
        body.append(f'<text class="ink" x="{x0 - 60}" y="{ly + i * 24}" font-size="16">{line}</text>')
    write("cycle.svg", 470, y0 + s + 100, "\n".join(body),
          "The puzzle seen from the front and a little from above. The hidden back star comes over to the top, "
          "the top star comes down to the front, and the front star goes round to the back")


def turn_cut():
    """What one turn moves and what it leaves, seen looking straight at the rotation corner."""
    cx, cy, s = 260, 232, 190
    at = lambda deg: (cx + s * math.cos(math.radians(deg)), cy - s * math.sin(math.radians(deg)))
    o = (cx, cy)                                              # the rotation corner, nearest to you
    n1, n2, n3 = at(150), at(30), at(-90)                     # the 3 corners next to it
    vec = lambda p: (p[0] - cx, p[1] - cy)
    body = []
    for u, v in ((vec(n1), vec(n2)), (vec(n1), vec(n3)), (vec(n2), vec(n3))):      # the 3 faces around the corner
        pt = lambda a, b: (cx + a * u[0] + b * v[0], cy + a * u[1] + b * v[1])
        body.append(poly("corner", [pt(0, 0), pt(1, 0), pt(1, 1), pt(0, 1)], 2.5))  # the face: it turns ...
        body.append(poly("side", [pt(1, 1), pt(0.5, 1), pt(1, 0.5)], 2.5))          # ... but not its far corner
        body.append(poly("corner", [pt(0, 0), pt(0.5, 0), pt(0, 0.5)], 2))          # the rotation corner
        body.append(poly("corner", [pt(1, 0), pt(1, 0.5), pt(0.5, 0)], 2))          # the corners next to it
        body.append(poly("corner", [pt(0, 1), pt(0, 0.5), pt(0.5, 1)], 2))
        body.append(poly("star", star_in(o, u, v), 2))
        for a, b in ((0, 0), (1, 0), (0, 1)):                                       # leaves in the star's other gaps
            g = lambda da, db: pt(0.5 + (da if a else -da), 0.5 + (db if b else -db))
            body.append(poly("tri", [g(0.12, 0.12), g(0.30, 0.17), g(0.17, 0.30)], 1.5))
        leaf = [pt(0.62, 0.62), pt(0.82, 0.66), pt(0.66, 0.82)]                     # the leaf beside the far corner
        body.append('<polygon class="go" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in leaf) + '"/>')
        a, b = pt(0.5, 1), pt(1, 0.5)                                               # the cut
        body.append(f'<path class="gol" d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke-width="6" '
                    f'stroke-dasharray="11 7" stroke-linecap="round"/>')
    body.append(f'<circle class="go" cx="{cx}" cy="{cy}" r="10"/>')
    y = cy + s + 40
    key = [("corner", "turns"), ("side", "stays")]
    for i, (cls, word) in enumerate(key):
        x = 40 + i * 130
        body.append(f'<rect class="{cls} cut" x="{x}" y="{y - 15}" width="20" height="20" stroke-width="2"/>')
        body.append(f'<text class="ink" x="{x + 28}" y="{y + 2}" font-size="18">{word}</text>')
    body.append(f'<path class="gol" d="M300,{y - 5} L340,{y - 5}" stroke-width="6" stroke-dasharray="11 7" stroke-linecap="round"/>')
    body.append(f'<text class="ink" x="350" y="{y + 2}" font-size="18">the cut</text>')
    body.append(f'<circle class="go" cx="50" cy="{y + 30}" r="9"/>')
    body.append(f'<text class="ink" x="68" y="{y + 36}" font-size="18">the rotation corner</text>')
    body.append(f'<polygon class="go" points="290,{y + 38} 312,{y + 38} 301,{y + 20}"/>')
    body.append(f'<text class="ink" x="322" y="{y + 36}" font-size="18">a leaf that leaves its corner</text>')
    write("turn-cut.svg", 580, y + 55, "\n".join(body),
          "The puzzle seen straight at the corner you turn around. The corner, the three stars around it, the leaves "
          "in their gaps and the three corners next to it are coloured: they turn. A dashed cut on each face separates "
          "the far corner of that face, drawn grey: those three corners stay. One leaf beside each of them is marked: "
          "it sits in a turning star's gap and goes with the star")


def corners_photo():
    """Boaz's photo of the turning position, with the two corners the star algorithm uses."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("skipped corners.jpg (needs Pillow)")
        return
    src = os.path.join(HERE, "..", "..", "tools", "polaris-cube", "photos", "run2-turning-position-right-and-left-corners.jpg")
    im = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(im)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    except OSError:
        font = ImageFont.load_default()
    for (x, y), name in (((128, 352), "Left"), ((352, 372), "Right")):
        d.ellipse((x - 62, y - 62, x + 62, y + 62), outline=(194, 37, 92), width=7)
        d.text((x, y), name, font=font, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    im.crop((0, 200, 600, 800)).save(os.path.join(OUT, "corners.jpg"), quality=88)
    print("wrote corners.jpg")


# Step 3 pictures: Boaz's photos (600 x 800 in tools/polaris-cube/photos), cropped
# and marked. (output name, photo, crop box, [(x, y, radius, label)]); a mark may end with
# the label's own x, y, to keep the letter off what the ring shows.
LEAF_PHOTOS = [
    ("leaves-setup.jpg", "leaves-8-second-example-orange-star.jpg", (0, 130, 600, 800),
     [(119, 246, 91, "1"), (194, 690, 89, "2"), (433, 401, 79, "3")]),
    ("elevator-0.jpg", "leaves-9b-example2-before-turn-blue-star-at-source.jpg", (90, 330, 510, 750),
     [(348, 464, 78, "")]),
    ("elevator-1.jpg", "leaves-9c-example2-after-turn-white-star-at-source.jpg", (130, 370, 450, 690),
     [(332, 466, 62, "")]),
    ("elevator-2.jpg", "leaves-9d-example2-source-twisted.jpg", (160, 400, 460, 700),
     [(314, 478, 30, "")]),
    ("elevator-3.jpg", "leaves-9e-example2-turned-back-leaf-at-target.jpg", (150, 380, 450, 680),
     [(310, 534, 32, "")]),
    ("leaves-wrong-place.jpg", "leaves-12-own-leaf-in-wrong-place.jpg", (60, 0, 600, 520),
     [(276, 250, 58, "A", 205, 345), (434, 288, 58, "B", 515, 362)]),
    ("round-before.jpg", "leaves-11-0-before-correct-corner.jpg", (60, 160, 580, 700),
     [(312, 408, 52, "")]),
    ("round-after.jpg", "leaves-11-7-after-down-result.jpg", (80, 180, 600, 700),
     [(408, 408, 56, "")]),
]


def leaf_photos():
    """Boaz's photos for the leaves step, each cropped to the puzzle with a ring on what the caption names."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("skipped the leaves photos (needs Pillow)")
        return
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
    except OSError:
        font = ImageFont.load_default()
    for out, photo, box, marks in LEAF_PHOTOS:
        im = Image.open(os.path.join(HERE, "..", "..", "tools", "polaris-cube", "photos", photo)).convert("RGB")
        d = ImageDraw.Draw(im)
        for x, y, r, name, *at in marks:
            d.ellipse((x - r - 3, y - r - 3, x + r + 3, y + r + 3), outline=(255, 255, 255), width=12)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(194, 37, 92), width=6)
            if name:
                d.text(tuple(at) or (x, y), name, font=font, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
        im = im.crop(box)
        w = 560
        im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)
        im.save(os.path.join(OUT, out), quality=86)
        print("wrote", out)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    icon()
    face()
    moves()
    cycle()
    turn_cut()
    corners_photo()
    leaf_photos()
