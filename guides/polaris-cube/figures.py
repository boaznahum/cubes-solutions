"""Draw the flat drawings (img/*.svg) and the photo for the Polaris Cube page. The pictures of the whole puzzle are put
together here too, but drawn by tools/polaris-cube/real3d_guide.py: run that for turn, s1-*, s2-*, s3-* and sheet-*.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.

The outlines on a face are measured on the straight photos of the solved faces (tools/polaris-cube/photos/face-*.jpg):
a 4-pointed star, 4 corner pieces and 8 leaves.

photo.webp is Boaz's photo of one solved face, cut out of its background. The pictures corners, demo-*, leaves-setup,
elevator-*, leaves-wrong-place and round-* show the same as his other photos, drawn from the model:
tools/polaris-cube/photo_drawn.py. Pillow is needed; without it the photo is skipped.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ink{fill:#161614}.cut{stroke:#161614}.lab{stroke:#161614;fill:none}
.star{fill:#f2c230}.corner{fill:#f6d75c}.tri{fill:#f9e48f}
.side{fill:#ecebe6}.go{fill:#c2255c}.dim{fill:#77766f}
.way{fill:#8f35e6}.wayl{stroke:#8f35e6;fill:none}.edge{fill:#fff;stroke:#fff}.edgel{stroke:#fff;fill:none}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){.ink{fill:#f2f1ec}.cut{stroke:#f2f1ec}.lab{stroke:#f2f1ec}
.side{fill:#3a3a36}.go{fill:#ff8fb1}.dim{fill:#a9a8a0}}
</style>"""


BW_STYLE = """<style>
.ink,.go,.dim,.way{fill:#161614}.cut{stroke:#161614}.lab{stroke:#161614;fill:none}.star{fill:#fff}.side{fill:#dedcd6}
.wayl{stroke:#161614;fill:none;stroke-dasharray:9 6}.edge,.edgel{fill:none;stroke:none}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
</style>"""


# Purple with a white edge: every arrow, as in the apps and the other guides (Boaz, 2026-12-28). Pink: the marks that are no
# arrows (the dot on a rotation corner, the line of a name), so that the two are never one colour.
INK, MARK = (143, 53, 230), (194, 37, 92)                   # both black on the black-and-white sheet


# One quarter of the face, in half edges from its middle (x right, y up); the rest is this turned. The face is mirror
# symmetric: the two leaves at a corner are mirror images. (point, how far from it its rounding starts)
# The outlines and the colours of the flat faces are read from the realistic cube itself (tools/polaris-cube/real3d.py),
# so a flat face beside a drawing of the cube can never be another shape or colour (Boaz, 2026-12-29: "Why not the same
# component? ... It might be mismatch, no?"). Only the grooves are not taken over: on a flat face they are a line.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "polaris-cube"))
import real3d as REAL  # noqa: E402  (numbers and outlines only: Blender is not needed for them)


def _round(kind, x, y):
    return float(REAL.ROUND[kind](REAL.np.array([x, y, 1.0])))


STAR = [((REAL.TIP[0], 0), _round("star", REAL.TIP[0], 0)), (REAL.INNER_CORNER, _round("star", *REAL.INNER_CORNER))]
CORNER = [((1, 1), 0), ((1, 0.4), 0), ((0.25, 0.25), _round("corner", 0.25, 0.25)), ((0.4, 1), 0)]
LEAF = [((1, 0.4), 0), ((REAL.LEAF_END, 0.2 * (1 + REAL.LEAF_END)), _round("leaf", REAL.LEAF_END, 0.3)),
        ((REAL.LEAF_END, REAL.LEAF_BLUNT), _round("leaf", REAL.LEAF_END, REAL.LEAF_BLUNT)), ((1, REAL.LEAF_FOOT), 0)]   # on the right edge


def rounded(pts):
    """[(point, radius)] -> points, with round corners."""
    out = []
    for i, (v, r) in enumerate(pts):
        if not r:
            out.append(v)
            continue
        ends = []
        for w in (pts[i - 1][0], pts[(i + 1) % len(pts)][0]):
            n = math.hypot(w[0] - v[0], w[1] - v[1])
            ends.append((v[0] + (w[0] - v[0]) * r / n, v[1] + (w[1] - v[1]) * r / n))
        (ax, ay), (bx, by) = ends
        for t in (0, 0.2, 0.4, 0.6, 0.8, 1):
            out.append(((1 - t) ** 2 * ax + 2 * t * (1 - t) * v[0] + t * t * bx,
                        (1 - t) ** 2 * ay + 2 * t * (1 - t) * v[1] + t * t * by))
    return out


def turned(pts, k):
    """k quarter turns anticlockwise."""
    for _ in range(k):
        pts = [((-y, x), r) for (x, y), r in pts]
    return pts


def star_outline():
    return rounded([p for k in range(4) for p in turned(STAR, k)])


def face_parts(x0=0, y0=0, s=1.0):
    """Polygons for one face of edge 100 s: [('star', pts), ('corner', pts), ('tri', pts), ...]."""
    def tr(pts):
        return [(x0 + (50 + 50 * x) * s, y0 + (50 - 50 * y) * s) for x, y in pts]
    parts = [("star", tr(star_outline()))]
    mirrored = [((y, x), r) for (x, y), r in reversed(LEAF)]
    for k in range(4):
        parts += [(c, tr(rounded(turned(q, k)))) for c, q in (("corner", CORNER), ("tri", LEAF), ("tri", mirrored))]
    return parts


def poly(cls, pts, sw=2):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon class="{cls} cut" points="{d}" stroke-width="{sw}" stroke-linejoin="round"/>'


def write(name, w, h, body, label, style=STYLE):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
           f'aria-label="{label}">\n{style}\n{body}\n</svg>\n')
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
    label(x0 + 270, y0 + 118, 380, 190, "leaf (8)")
    body.append('<text class="ink" x="30" y="25" font-size="17" font-weight="600">One face, solved</text>')
    write("face.svg", 560, 360, "\n".join(body),
          "One solved face: a four-pointed star in the middle, a large piece in each corner, "
          "and two small leaves beside each corner piece")


def star_in(o, u, v, k=0.84):
    """The star in the middle of the face with corner o and edge vectors u, v; k: its size (1 = the real one)."""
    return [(o[0] + (0.5 + x * k / 2) * u[0] + (0.5 - y * k / 2) * v[0], o[1] + (0.5 + x * k / 2) * u[1] + (0.5 - y * k / 2) * v[1])
            for x, y in star_outline()]


def arrow(body, a, b, away, bend=0.55, sw=4):
    """A curved arrow from a to b, bulging away from the point `away`."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    cx, cy = mx + (mx - away[0]) * bend, my + (my - away[1]) * bend
    tx, ty = b[0] - cx, b[1] - cy
    n = math.hypot(tx, ty)
    tx, ty = tx / n, ty / n
    e = (b[0] - tx * 9, b[1] - ty * 9)                       # the line stops inside the arrow head
    h = [(b[0], b[1]), (b[0] - tx * 15 - ty * 8, b[1] - ty * 15 + tx * 8), (b[0] - tx * 15 + ty * 8, b[1] - ty * 15 - tx * 8)]
    line = f'd="M{a[0]:.1f},{a[1]:.1f} Q{cx:.1f},{cy:.1f} {e[0]:.1f},{e[1]:.1f}" stroke-linecap="round"'
    head = 'points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in h) + '"'
    body.append(f'<path class="edgel" {line} stroke-width="{sw + 4}"/>'                     # the white edge, under both
                f'<polygon class="edge" {head} stroke-width="4" stroke-linejoin="round"/>')
    body.append(f'<path class="wayl" {line} stroke-width="{sw}"/><polygon class="way" {head}/>')


def cube_move(body, x0, y0, s, right, down):
    """A cube seen from the front and right, a little from above, with the 3 stars one turn moves. The left face is
    hidden: for a Left move it floats at the left, as if you saw through the puzzle."""
    d = (0.5 * s, -0.42 * s)
    side_x = x0 + s if right else x0                         # the edge shared with the side face
    faces = {"front": ((x0, y0), (s, 0), (0, s)),
             "top": ((x0 + d[0], y0 + d[1]), (s, 0), (-d[0], -d[1])),
             "right": ((x0 + s, y0), d, (0, s))}
    if not right:
        faces["left"] = ((x0 - 0.72 * s, y0 + 0.1 * s), d, (0, s))
    mid = {}
    for name, (o, u, v) in faces.items():
        quad = [o, (o[0] + u[0], o[1] + u[1]), (o[0] + u[0] + v[0], o[1] + u[1] + v[1]), (o[0] + v[0], o[1] + v[1])]
        body.append(poly("side", quad, 2.5))
        if right or name != "right":
            body.append(poly("star", star_in(o, u, v), 2))
        mid[name] = (o[0] + (u[0] + v[0]) / 2, o[1] + (u[1] + v[1]) / 2)
    mid["side"] = mid["right" if right else "left"]
    c = (side_x, y0)                                         # the corner the turn goes around
    pull = lambda p, k=0.5: (c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k)
    t, f, sd = pull(mid["top"], 0.62), pull(mid["front"], 0.62), pull(mid["side"], 0.62 if right else 0.8)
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
    body.append(f'<circle class="go" cx="{c[0]}" cy="{c[1]}" r="9"/>')               # on top of the arrows
    title = ("Right" if right else "Left") + (" down" if down else " up")
    mx = x0 + s / 2 + d[0] / 2                                # the middle of the whole drawing of this cube
    body.append(f'<text class="dim" x="{x0 + s / 2}" y="{y0 + s + 18}" font-size="15" text-anchor="middle">front</text>')
    y0 += 16
    body.append(f'<text class="ink" x="{mx}" y="{y0 + s + 34}" font-size="23" font-weight="600" text-anchor="middle">{title}</text>')
    body.append(f'<text class="dim" x="{mx}" y="{y0 + s + 60}" font-size="17" text-anchor="middle">{path}</text>')
    body.append(f'<circle class="go" cx="{mx - 70}" cy="{y0 + s + 80}" r="7"/>')
    body.append(f'<text class="go" x="{mx - 56}" y="{y0 + s + 86}" font-size="17" font-weight="600">the {"Right" if right else "Left"} corner</text>')


def moves():
    body = []
    for row, down in enumerate((True, False)):
        cube_move(body, 112, 75 + row * 320, 140, False, down)
        cube_move(body, 372, 75 + row * 320, 140, True, down)
    os.makedirs(os.path.join(OUT, "bw"), exist_ok=True)
    for name, style in (("moves.svg", STYLE), ("bw/moves.svg", BW_STYLE)):
        write(name, 595, 650, "\n".join(body),
          "Four cubes, one for each move, seen from the front and right. For the Left moves the hidden left face floats "
          "at the left. Left down: around the top-left corner the top star goes "
          "to the front, the front star to the left side, the left star to the top. Right down: the same around the "
          "top-right corner, with the right side. Left up and Right up: the same turns the other way, so the front "
          "star goes to the top", style)


def clear_render(state, size=700, **kw):
    """render.py's drawing on a transparent background (drawn on white and on black), for light and dark mode."""
    import numpy as np
    from PIL import Image
    from render import draw
    w = np.asarray(draw(state, None, size=size, bg=(255, 255, 255), **kw).convert("RGB"), float)
    b = np.asarray(draw(state, None, size=size, bg=(0, 0, 0), **kw).convert("RGB"), float)
    a = (1 - (w - b).mean(axis=2) / 255).clip(0, 1)
    rgb = (b / np.maximum(a, 1e-3)[..., None]).clip(0, 255)
    return Image.fromarray(np.dstack([rgb, a * 255]).astype("uint8"), "RGBA")


def round_arrow(im, centre, frm, to, ink=INK, stop=16):
    """A thick round arrow about `centre` (picture pixels), from the point `frm` anticlockwise on the screen to
    the angle of `to`, ending `stop` degrees short of it, with a light rim so it shows on any colour."""
    from PIL import Image, ImageDraw
    big = Image.new("RGBA", (im.width * 4, im.height * 4), (0, 0, 0, 0))    # four times as large, then smoothed
    d = ImageDraw.Draw(big)
    w = big.width
    (cx, cy), frm, to = ((4 * x, 4 * y) for x, y in (centre, frm, to))
    R = math.hypot(frm[0] - cx, frm[1] - cy)
    a0 = math.degrees(math.atan2(cy - frm[1], frm[0] - cx))           # angles with y up: anticlockwise grows
    a1 = math.degrees(math.atan2(cy - to[1], to[0] - cx))
    sweep = (a1 - a0) % 360 - stop
    pts = [(cx + R * math.cos(math.radians(a0 + t)), cy - R * math.sin(math.radians(a0 + t)))
           for t in [0, sweep]]
    a = math.radians(a0 + sweep)
    tx, ty = -math.sin(a), -math.cos(a)                             # the way it goes at the tip, on the screen
    nx, ny = -ty, tx
    lw = max(36, w // 58)
    k = lw * 2.2
    tip = pts[-1]
    head = [(tip[0] + tx * k, tip[1] + ty * k), (tip[0] - nx * k * 0.75, tip[1] - ny * k * 0.75),
            (tip[0] + nx * k * 0.75, tip[1] + ny * k * 0.75)]
    rim = (255, 255, 255, 255)

    def arc(width, fill):
        r = R + width / 2
        d.arc([cx - r, cy - r, cx + r, cy + r], -(a0 + sweep), -a0, fill=fill, width=width)
    arc(lw + 32, rim)
    gx, gy = sum(x for x, _ in head) / 3, sum(y for _, y in head) / 3
    d.polygon([(gx + (x - gx) * 1.45, gy + (y - gy) * 1.45) for x, y in head], fill=rim)   # the head's rim
    r0 = lw * 0.9                                                   # a dot where it starts: the middle of white
    d.ellipse([pts[0][0] - r0 - 16, pts[0][1] - r0 - 16, pts[0][0] + r0 + 16, pts[0][1] + r0 + 16], fill=rim)
    arc(lw, ink)
    d.polygon(head, fill=ink)
    d.ellipse([pts[0][0] - r0, pts[0][1] - r0, pts[0][0] + r0, pts[0][1] + r0], fill=ink)
    im.alpha_composite(big.resize(im.size, Image.LANCZOS))
    return im


def swatches(im, colours, y, r=26, gap=34):
    """Round colour samples side by side, centred, at height y, with a "+" between them."""
    from PIL import Image, ImageDraw
    big = Image.new("RGBA", (im.width * 4, im.height * 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    n = len(colours)
    y, r, gap = 4 * y, 4 * r, 4 * gap
    x0 = big.width / 2 - (n * 2 * r + (n - 1) * gap) / 2 + r
    for i, c in enumerate(colours):
        x = x0 + i * (2 * r + gap)
        d.ellipse([x - r - 12, y - r - 12, x + r + 12, y + r + 12], fill=(22, 22, 20, 255))
        d.ellipse([x - r, y - r, x + r, y + r], fill=c + (255,))
        if i:
            xm, k = x - r - gap / 2, gap / 3.2
            for dx, dy in ((k, 0), (0, k)):                           # mid grey: seen in light and dark mode
                d.line([(xm - dx, y - dy), (xm + dx, y + dy)], fill=(140, 139, 134, 255), width=28)
    im.alpha_composite(big.resize(im.size, Image.LANCZOS))
    return im


def step1_order():
    """img/s1-order.webp, for Step 1. Left: the corner just done (now at the bottom front left), looked at straight,
    only it in colour. A round arrow outside it starts at its white and goes anticlockwise to the next colour.
    Middle: the same corner twisted one click: the arrow still ends on the same colour. Right: the result, the two
    colours to look for and the corner with them, in its place at the bottom front right. The colours come from the
    model (next_colour), so the arrow always ends where check_step1 says."""
    try:
        import numpy as np
        from PIL import Image
        from model import START, run, whole, shows, next_colour, round_anticlockwise, corner, faces_of, WHITE
        from render import draw, COLOUR
    except ImportError:
        print("skipped s1-order.webp (needs numpy and Pillow)")
        return
    held = whole(START, lambda v: (v[0], v[2], -v[1]))                 # white (B) at the bottom
    dlf = corner("DLF")
    look = dict(at="DLF", top="U", zoom=0.25, size=960, only=("DLF",))

    def panel(state):
        im = clear_render(state, **look)
        draw(state, None, **look)                             # for draw.spots
        sp = {f: draw.spots[("corner", dlf, f)] for f in faces_of(dlf)}
        white = next(f for f in sp if shows(state, dlf, f) == WHITE)
        want = next(f for f in sp if shows(state, dlf, f) == next_colour(state, dlf))
        centre = np.mean(list(sp.values()), axis=0)
        out = [centre + 1.75 * (np.array(sp[f]) - centre) for f in (white, want)]     # round the outside: no colour is covered
        return round_arrow(im, centre, *out), next_colour(state, dlf)

    (a, ca), (b, cb) = panel(held), panel(run("dlf", held))
    assert ca == cb
    # the result: the next corner in its place at the bottom front right, looked at straight
    c = clear_render(held, at="DRF", top="U", zoom=0.25, size=960, only=("DRF",))
    assert {WHITE, ca} <= set(round_anticlockwise(held, corner("DRF")))
    a, b, c = (round_cut(im, 0.21) for im in (a, b, c))
    top, gap = 124, 55
    sheet = Image.new("RGBA", (3 * a.width + 2 * gap, a.height + top), (0, 0, 0, 0))
    for i, im in enumerate((a, b, c)):
        sheet.paste(im, (i * (a.width + gap), top))
    tile = Image.new("RGBA", (a.width, top), (0, 0, 0, 0))
    swatches(tile, [COLOUR[WHITE], COLOUR[ca]], top / 2, 36, 46)
    sheet.alpha_composite(tile, (2 * (a.width + gap), 0))
    sheet.save(os.path.join(OUT, "s1-order.webp"), quality=88)
    print("wrote s1-order.webp")


def round_cut(im, share):
    """The middle of a drawing, cut out round, with a grey ring; share: its radius in widths of the drawing."""
    from PIL import Image, ImageChops, ImageDraw
    r, c = round(im.width * share), im.width // 2
    im = im.crop((c - r, c - r, c + r, c + r))
    disc = Image.new("L", (8 * r, 8 * r), 0)
    ImageDraw.Draw(disc).ellipse([4, 4, 8 * r - 5, 8 * r - 5], fill=255)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), disc.resize(im.size, Image.LANCZOS)))
    ring = Image.new("L", (8 * r, 8 * r), 0)
    ImageDraw.Draw(ring).ellipse([4, 4, 8 * r - 5, 8 * r - 5], outline=255, width=16)
    im.paste(Image.new("RGBA", im.size, (140, 139, 134, 255)), (0, 0), ring.resize(im.size, Image.LANCZOS))
    return im


def step1_ready():
    """img/s1-ready.webp, the first picture of Step 1: the cube shape, where nothing turns, and the turning position,
    with an arrow of half a click on the corners. Only with the realistic cube, as turn_and_twist."""
    from model import START
    view = VIEW
    half = [(c, "half", "") for c in ("ULF", "URF", "DLF", "DRF", "URB")]          # the corners you see well
    panels = [under_front(clear_render(START, size=860, cube=cube, axes=half if cube else (), **view), words=52, **view)
              for cube in (True, False)]
    row([im.crop(im.getchannel("A").getbbox()) for im in panels], "s1-ready.webp")


def turn_and_twist():
    """img/turn.webp and twist.webp: the same corner, top front right: before, with the arrow, and half way. In the turn half the
    puzzle goes along, in the twist only the corner and its 3 leaves; what stays is pale."""
    from model import START
    view = MOVE_VIEW
    for out, way, cells in (("turn.webp", "", (dict(fade="URF"), dict(fade="URF", turning=("URF", 45)))),
                            ("twist.webp", "twist", (dict(twisting=("URF", 0)), dict(twisting=("URF", -45))))):
        ims = [under_front(clear_render(START, size=1100, axes=[("URF", "cw", way)], **view, **kw), words=58, **view) for kw in cells]
        box = [min(v) if i < 2 else max(v) for i, v in enumerate(zip(*(im.getchannel("A").getbbox() for im in ims)))]
        side_by_side([titled(im.crop(box), t) for im, t in zip(ims, ("before", "half way"))], out)


def titled(im, text, size=66):
    """A drawing with words above it."""
    from PIL import Image, ImageDraw
    cell = Image.new("RGBA", (im.width, im.height + round(size * 1.6)), (0, 0, 0, 0))
    cell.alpha_composite(im, (0, round(size * 1.6)))
    ImageDraw.Draw(cell).text((im.width / 2, size * 0.7), text, fill=(140, 139, 134, 255), font=bold(size), anchor="mm")
    return cell


def side_arrow(w=90, h=60, ink=(140, 139, 134, 255)):
    """A plain arrow to the right, mid grey (seen in light and dark mode), between two drawings."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(6, h / 2), (w - 26, h / 2)], fill=ink, width=10)
    d.polygon([(w - 4, h / 2), (w - 34, h / 2 - 22), (w - 34, h / 2 + 22)], fill=ink)
    return im


EYE = dict(yaw=28, pitch=24)          # the one point of view of the page: the front star looks at the reader (Boaz, 2026-12-29: "Always B")
FAR = {"back": 4.9, "left": 2.7, "bottom": 2.95}                         # the middle of a shadow face from the middle of the cube, in half edges
SHADOW = {"back": ("B", (0.3, -1.24), "mm"), "left": ("L", (-0.3, -1.24), "mm"), "bottom": ("D", (-0.75, -0.45), "rm")}      # the side, and where the top of its name is from its middle
PLAIN, BODY = (184, 182, 176), (34, 34, 34)                             # a surface that doesn't matter, and the lines between the pieces


def flat_face(d, at, state, n, far=1.0, unit=300, plain=False, only=None, fade=None, twisting=None, outline=(), strong=False):
    """The side n of the closed cube as a flat drawing in plain colours, slid straight out to `far` half edges from the middle.
    at: point of the puzzle -> pixels. plain: an ordinary 2x2. The rest means what it does in the realistic drawing."""
    from model import AXIS, CORNERS, corner, cross, faces_of, shows
    from render import COLOUR, leaf_keys, polygons
    real = {tuple(c): REAL.COLOUR[k] for k, c in COLOUR.items()}                  # the colour of the realistic cube for each of render.py's
    out = [(far - 1) * v for v in n]
    slid = lambda p: at([a + b for a, b in zip(p, out)])                                      # noqa: E731
    a = next(v for v in AXIS.values() if sum(x * y for x, y in zip(v, n)) == 0)
    b = cross(n, a)
    on = lambda u, v: [n[i] + u * a[i] + v * b[i] for i in range(3)]                          # noqa: E731
    d.polygon([slid(on(*q)) for q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=BODY)
    names = [corner(c) for c in only or () if isinstance(c, str) and c not in ("stars", "corners") and not c.startswith("star ")]
    stars = [AXIS[c[5:]] for c in only or () if isinstance(c, str) and c.startswith("star ")]
    keep, ringed = leaf_keys(only or ()), leaf_keys(outline)
    half = corner(fade) if fade else None

    def ink(kind, q, colour):
        """The colour of a piece: q is its corner, its leaf key (corner, face) or its star's side."""
        colour = real.get(tuple(colour), colour)
        if only is not None and not (kind == "star" and ("stars" in only or q in stars) or kind == "corner" and ("corners" in only or q in names)
                                     or kind == "leaf" and q in keep):
            return PLAIN
        still = twisting and not (kind == "corner" and q == corner(twisting[0]))
        if half:                                                          # what stays when the half of this corner turns
            where = mid[(kind, q)] if kind == "leaf" else q
            still = sum(x * y for x, y in zip(where, half)) < 0
        if still and min(colour) > 200:                                   # pale white would look like white
            return 206, 205, 200
        return tuple(round(0.3 * x + 0.7 * y) for x, y in zip(colour, (236, 234, 228))) if still else tuple(colour)
    if plain:
        for c in CORNERS:
            if n in faces_of(c):
                u, v = (sum(x * y for x, y in zip(c, k)) for k in (a, b))
                lo, hi, r, pts = 0.045, 0.955, 0.12, []                    # a sticker with round corners
                for cx, cy, t0 in ((hi - r, hi - r, 0), (lo + r, hi - r, 90), (lo + r, lo + r, 180), (hi - r, lo + r, 270)):
                    pts += [(cx + r * math.cos(math.radians(t0 + t)), cy + r * math.sin(math.radians(t0 + t))) for t in range(0, 91, 10)]
                d.polygon([slid(on(u * x, v * y)) for x, y in pts], fill=ink("corner", c, COLOUR[shows(state, c, n)]))
        return
    mid = {}
    if half:                                                              # a leaf's middle in the turning position
        for pts, _, _, _, place, _, _ in polygons(state):
            if place and place[0] == "leaf":
                mid.setdefault(("leaf", place[1:3]), []).extend(tuple(q) for q in pts)
        mid = {k: [sum(q[i] for q in v) / len(v) for i in range(3)] for k, v in mid.items()}
    rims, line = [], max(2, round(0.022 * unit))
    parts = [(pts, colour, place) for pts, colour, _, _, place, _, _ in polygons(state, cube=True)
             if place and (place[1] if place[0] == "star" else place[-1]) == n]
    flat = [("leaf" if kind == "tri" else kind, [(x * 0.98, y * 0.98) for x, y in pts]) for kind, pts in face_parts(-1, -1, 0.02)]      # round corners
    middle = lambda pts: [sum(q[i] for q in pts) / len(pts) for i in (0, 1)]                  # noqa: E731
    done = set()
    for pts, colour, place in parts:
        q = place[1:3] if place[0] == "leaf" else place[1]
        if place in done:                                                  # the star comes in 8 parts
            continue
        done.add(place)
        x, y = (0, 0) if place[0] == "star" else middle([[sum(i * j for i, j in zip(p_, k)) for k in (a, b)] for p_ in pts])
        shape = min((f for kind, f in flat if kind == place[0]), key=lambda f: math.dist(middle(f), (x, y)))
        shape = [slid(on(*uv)) for uv in shape]
        d.polygon(shape, fill=ink(place[0], q, colour))
        d.line(shape + shape[:2], fill=BODY, width=line, joint="curve")
        if place[0] == "leaf" and q in ringed:
            rims.append(shape)
    for shape in rims:
        for w, c in ((5 if strong else 4, (255, 255, 255)), (3 if strong else 2, (214, 78, 0) if strong else (240, 120, 0))):
            d.line(shape + shape[:2], fill=c, width=line * w, joint="curve")


def disc(d, x, y, text, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill="white", outline=MARK, width=max(2, round(r / 7)))
    d.text((x, y), text, fill=(22, 22, 20, 255), font=bold(r * 1.3), anchor="mm")


def shadows(im, state, faces, view, words=0, cube=False, hold=("F", "U"), numbers=(), far=None, plain=False, **kw):
    """The hidden faces of `faces` (SHADOW), as in the 3x3 guide: each is a flat drawing that slides straight out of its own side. im: a
    drawing of clear_render, not cropped yet. far: {name: how far out}, where an arrow needs the room (default FAR). words: how large
    their names are. kw: as for the drawing itself (only, outline, strong, fade, twisting). numbers: [(corner place, text)], a disc on
    that corner of each shadow face. Returns a larger picture; shadows.at: the middle of each face in it, shadows.pad: how far the drawing was moved."""
    from PIL import Image, ImageDraw
    from model import AXIS, corner, cross
    from render import camera
    q, unit = 3, im.width * view["zoom"]
    pad = round(unit * 5.2 - im.width / 2)
    side = im.width + 2 * pad
    cam = camera(*hold, view["yaw"], view["pitch"])

    def at(p):
        c = cam @ p
        return (side / 2 + c[0] * unit) * q, (side / 2 - c[1] * unit) * q
    f, u = AXIS[hold[0]], AXIS[hold[1]]
    normal = {"back": tuple(-x for x in f), "bottom": tuple(-x for x in u), "left": tuple(-x for x in cross(u, f))}
    big = Image.new("RGBA", (side * q, side * q), (0, 0, 0, 0))
    d, shadows.at, shadows.pad = ImageDraw.Draw(big), {}, pad
    for name in faces:
        n, out = normal[name], (far or FAR).get(name, FAR[name])
        flat_face(d, at, state, n, out, unit * q, plain, **kw)
        shadows.at[name] = tuple(v / q for v in at([out * v for v in n]))
        for c, text in numbers:
            if sum(x * y for x, y in zip(corner(c), n)) > 0:
                disc(d, *at([out * k if k else (0.5 if plain else 0.62) * v for k, v in zip(n, corner(c))]), text, 0.2 * unit * q)
    big = big.resize((side, side), Image.LANCZOS)
    big.alpha_composite(im, (pad, pad))
    d = ImageDraw.Draw(big)
    for name, (x, y) in shadows.at.items() if words else ():
        (dx, dy), anchor = SHADOW[name][1:]
        d.text((x + dx * unit, y - dy * unit + 0.6 * words), name, fill=(140, 139, 134, 255), font=bold(words), anchor=anchor)
    return big


def star_panel(state, top="U", back="B", size=620, left=False, only=("stars", "corners"), words=28, behind=True, below=False, names=False, big=()):
    """One drawing for Step 2: the puzzle as a cube (every star can be seen), held with `top` on top and `back` at
    the back, seen from the front and right, a little above; stars and corners in colour, leaves grey. The back
    face floats at the upper left, as if you saw through the puzzle (drawn from behind, then mirrored); with
    left=True the left face floats too, at the left, lower down; with behind=False the back face is left out. star_panel.spots: where the three stars that a run
    moves are in the drawing. below=True: the bottom face floats too, at the lower right, its front edge towards the front;
    names=True: "back", "left" and "bottom" stand beside the floating faces."""
    from PIL import Image, ImageOps
    from model import OPP, AXIS, cross
    front = OPP[back]
    if big:                                                 # the hidden faces of `big` as in the 3x3 guide
        view = dict(EYE, zoom=0.22)
        main = clear_render(state, size=size, front=front, top=top, cube=True, only=only, **view)
        if names != "on it":                                # else the caller writes on the faces
            under_front(main, front, top, **view, words=words)
        out = shadows(main, state, [n for n in big if n in SHADOW], view, words, hold=(front, top), only=only)
        cut = out.getchannel("A").getbbox()
        seen = {"top": AXIS[top], "front": AXIS[front], "right": cross(AXIS[top], AXIS[front])}
        seen |= {"corner " + c: [AXIS[top][i] + AXIS[front][i] + k * seen["right"][i] for i in range(3)] for c, k in (("ULF", -1), ("URF", 1))}
        star_panel.spots = {n: tuple(k + shadows.pad - c for k, c in zip(on_picture(main, v, front, top, **view), cut)) for n, v in seen.items()}
        star_panel.spots |= {n: (x - cut[0], y - cut[1]) for n, (x, y) in shadows.at.items()}
        return out.crop(cut)
    main = clear_render(state, size=size, front=front, top=top, yaw=30, pitch=25, cube=True, zoom=0.22,
                        only=only)
    small, k = size // 2, 0.84                              # a floating face is drawn half as large: four times as fast
    rear = clear_render(state, size=small, front=back, top=top, yaw=0, pitch=0, cube=True, zoom=0.22,
                        only=only)

    def floating(img):
        img = ImageOps.mirror(img.crop(img.getchannel("A").getbbox()))
        img = img.resize((int(img.width * k), int(img.height * k)))
        img.putalpha(img.getchannel("A").point(lambda v: int(v * 0.85)))
        return img
    rear = floating(rear)
    under_front(main, front, top, 30, 25, 0.22, words)
    seen = {n: on_picture(main, AXIS[f], front, top, 30, 25, 0.22) for n, f in (("top", top), ("front", front))}
    seen["right"] = on_picture(main, cross(AXIS[top], AXIS[front]), front, top, 30, 25, 0.22)
    if (front, top) == ("F", "U"):                          # the two rotation corners, for the pictures of the moves
        seen |= {"corner " + c: on_picture(main, [AXIS["U"][i] + AXIS["F"][i] + AXIS[c[1]][i] for i in range(3)], front, top, 30, 25, 0.22) for c in ("ULF", "URF")}
    cut = main.getchannel("A").getbbox()
    main = main.crop(cut)
    pad = int(rear.height * 0.75)
    padx = pad + (int(rear.width * 0.5) if left else 0)
    out = Image.new("RGBA", (main.width + padx, main.height + pad), (0, 0, 0, 0))
    out.paste(main, (padx, pad))
    if behind:
        out.alpha_composite(rear, (padx - pad, 0))
    star_panel.spots = {n: (x - cut[0] + padx, y - cut[1] + pad) for n, (x, y) in seen.items()}
    star_panel.spots["back"] = (padx - pad + rear.width / 2, rear.height / 2)
    if left:
        right = cross(AXIS[top], AXIS[front])
        lf = next(f for f, v in AXIS.items() if v == tuple(-x for x in right))
        side = floating(clear_render(state, size=small, front=lf, top=top, yaw=0, pitch=0, cube=True, zoom=0.22,
                                     only=only))
        out.alpha_composite(side, (0, pad + int(main.height * 0.42)))
        star_panel.spots["side"] = (side.width / 2, pad + int(main.height * 0.42) + side.height / 2)
    if below:                                               # seen through the puzzle from above: the front edge is the lower one
        low = clear_render(state, size=small, front=OPP[top], top=front, yaw=0, pitch=0, cube=True, zoom=0.22, only=only)
        low = ImageOps.flip(low.crop(low.getchannel("A").getbbox()))
        low = low.resize((int(low.width * k), int(low.height * k)))
        low.putalpha(low.getchannel("A").point(lambda v: int(v * 0.85)))
        x, y = padx + int(main.width * 0.66), pad + int(main.height * 0.985)
        room = Image.new("RGBA", (max(out.width, x + low.width), max(out.height, y + low.height)), (0, 0, 0, 0))
        room.alpha_composite(out)
        room.alpha_composite(low, (x, y))
        star_panel.spots["bottom"] = (x + low.width / 2, y + low.height / 2)
        out = room
    if names:
        out = float_names(out, words, rear.height, left, below)
    return out


def bold(n):
    from PIL import ImageFont
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", round(n))


def float_names(im, words, edge, left, below):
    """"back", "left" and "bottom" beside the floating faces of star_panel, whose edge is `edge` long."""
    from PIL import Image, ImageDraw
    room = Image.new("RGBA", (im.width + 4 * words, im.height + 2 * words), (0, 0, 0, 0))
    room.alpha_composite(im, (0, 0))
    d, at, grey = ImageDraw.Draw(room), star_panel.spots, (140, 139, 134, 255)
    d.text((at["back"][0] + edge / 2 + words * 0.4, at["back"][1] - edge * 0.2), "back", fill=grey, font=bold(words), anchor="lm")
    if left:
        d.text((at["side"][0], at["side"][1] + edge / 2 + words * 0.8), "left", fill=grey, font=bold(words), anchor="mm")
    if below:
        d.text((at["bottom"][0], at["bottom"][1] + edge / 2 + words * 0.8), "bottom", fill=grey, font=bold(words), anchor="mm")
    return room.crop(room.getchannel("A").getbbox())


STAR_MOVES = ("R' L R L'", "half way", "round, then", "R' L R L'")


def moves_arrow(lines, words):
    """The arrow between before and after, with the moves above it, in mid grey as `side_arrow`."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", words)
    step = round(words * 1.2)
    w, h = round(max(font.getlength(x) for x in lines)) + words, step * len(lines) + 70
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, line in enumerate(lines):
        d.text((w / 2, step * (i + 0.5)), line, fill=(118, 117, 112, 255), font=font, anchor="mm")
    im.alpha_composite(side_arrow(170), ((w - 170) // 2, h - 60))
    return im


def with_run(panel):
    """The three stars' way in one run of the algorithm, as dashed arrows on the "before" just drawn by star_panel."""
    at = {n: star_panel.spots[n] for n in ("top", "front", "back")}
    mid = [sum(p[i] for p in at.values()) / 3 for i in (0, 1)]
    im = with_margin(panel)
    for a, b in (("back", "top"), ("top", "front"), ("front", "back")):
        dashed_arrow(im, at[a], at[b], mid, 0.3, INK, 34, 34)
    return im.crop(im.getchannel("A").getbbox())


def row(panels, out, lines=(), words=28):
    """Panels side by side with an arrow between each two (with the moves in `lines` above it), bottoms lined up."""
    from PIL import Image
    arrow = moves_arrow(lines, words) if lines else side_arrow()
    h = max(p.height for p in panels)
    w = sum(p.width for p in panels) + arrow.width * (len(panels) - 1)
    sheet = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    x = 0
    for i, p in enumerate(panels):
        if i:
            sheet.alpha_composite(arrow, (x, max(0, h // 2 - arrow.height // 2 + (0 if lines else 20))))
            x += arrow.width
        sheet.alpha_composite(p, (x, h - p.height))
        x += p.width
    sheet.save(os.path.join(OUT, out), quality=88)
    print("wrote", out)


def inverse(seq):
    return " ".join(m[:-1] if m.endswith("'") else m + "'" for m in reversed(seq.split()))


def step2_moves():
    """img/s2-moves.webp and s2-cycle.webp, with the realistic cube: the four moves with
    the three stars that each one moves, and one run of the star algorithm. Corners and leaves grey."""
    from PIL import Image, ImageDraw, ImageFont
    from model import START, LETTER_STARS
    global Z
    Z, size = 1.4, 735
    font = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", round(n))
    turns = {m: ({"L": "ULF", "R": "URF"}[m[0]], LETTER_STARS[m]) for m in ("L", "R'", "L'", "R")}
    where = {"U": "top", "F": "front", "L": "left", "R": "right"}
    cells = []
    for title, (c, way) in turns.items():
        im = star_panel(START, size=size, only=[f"star {x}" for x in way.split()], big=("left",) if c == "ULF" else ("none",), words=44)
        at = dict(star_panel.spots)
        way = way.split()
        mid = at["corner " + c]
        im = with_margin(im)
        for a, b in zip(way, way[1:] + way[:1]):
            dashed_arrow(im, at[where[a]], at[where[b]], mid, -0.16 if {a, b} == {"L", "U"} else 0.12, INK, 30, 30)      # off the front star's arm
        m = MARGIN * Z
        d = ImageDraw.Draw(im)
        d.ellipse([mid[0] + m - 17, mid[1] + m - 17, mid[0] + m + 17, mid[1] + m + 17], fill=MARK, outline="white", width=5)
        cut = im.getchannel("A").getbbox()
        im = im.crop(cut)
        n = [{"U": "top", "F": "front", "L": "left", "R": "right"}[x] for x in way + way[:1]]
        lines = [f"{n[0]} → {n[1]} →", f"{n[2]} → {n[3]}"]        # on two lines: 11 high on a phone 320 wide
        cell = Image.new("RGBA", (im.width, im.height + 180), (0, 0, 0, 0))
        cell.alpha_composite(im)
        d = ImageDraw.Draw(cell)
        x = (at["front"][0] + at["right"][0]) / 2 + m - cut[0]     # the middle of the cube
        d.text((x, im.height + 40), title, fill=(140, 139, 134, 255), font=font(57), anchor="mm")
        for i, line in enumerate(lines):
            d.text((x, im.height + 100 + 52 * i), line, fill=(140, 139, 134, 255), font=font(44), anchor="mm")
        cells.append(cell)
    gap, col = 50, [max(cells[i].width, cells[i + 2].width) for i in (0, 1)]
    rows = [max(cells[i].height, cells[i + 1].height) for i in (0, 2)]
    out = Image.new("RGBA", (sum(col) + gap, sum(rows) + gap), (0, 0, 0, 0))
    for i, cell in enumerate(cells):
        x, y = i % 2 * (col[0] + gap), i // 2 * (rows[0] + gap)
        out.alpha_composite(cell, (x + (col[i % 2] - cell.width) // 2, y + rows[i // 2] - cell.height))
    out.save(os.path.join(OUT, "s2-moves.webp"), quality=88)
    print("wrote s2-moves.webp", out.size)

    Z = 2.75
    im = with_margin(star_panel(START, size=1500, only=("star B", "star U", "star F"), words=70, big=("back",)))
    at, m = {n: star_panel.spots[n] for n in ("back", "top", "front")}, MARGIN * Z
    mid = [sum(p[i] for p in at.values()) / 3 for i in (0, 1)]
    for a, b, n, dx, dy in (("back", "top", "1", 110, -164), ("top", "front", "2", 175, 0), ("front", "back", "3", -211, 15)):
        dashed_arrow(im, at[a], at[b], mid, 0.3, INK, 34, 34)
        x, y = (at[a][0] + at[b][0]) / 2 + m + dx, (at[a][1] + at[b][1]) / 2 + m + dy
        ImageDraw.Draw(im).text((x, y), n, fill=INK, font=font(85), anchor="mm", stroke_width=9, stroke_fill="white")
    im = im.crop(im.getchannel("A").getbbox())
    print("s2-cycle.webp", im.size)
    im.save(os.path.join(OUT, "s2-cycle.webp"), quality=88)
    Z = 1


def step2_pictures():
    """img/s2-goal.webp, s2-three.webp, s2-corner-1.webp and s2-corner-2.webp: the goal of Step 2 and its two
    cases of three wrong stars, before and after, drawn from the model's own runs (STAR_ALG in each hold, as
    check_star_method). The corner case takes two runs, each drawn in its own hold."""
    try:
        import PIL                                                  # noqa: F401
        from model import START, run, STAR_ALG, in_hold, AXIS, OPP, cross
    except ImportError:
        print("skipped the Step 2 pictures (needs numpy and Pillow)")
        return
    stars = lambda s: {f: s[(AXIS[f], AXIS[f])].split()[1] for f in AXIS}     # noqa: E731
    wrong = lambda s: [f for f, x in stars(s).items() if x != f]               # noqa: E731
    star_panel(START, size=1240, words=56, names=True, **HIDDEN).save(os.path.join(OUT, "s2-goal.webp"), quality=88)
    print("wrote s2-goal.webp")
    # three wrong, two of them opposite: one run, held with U on top and B at the back
    before = run(inverse(STAR_ALG))
    assert sorted(wrong(before)) == ["B", "F", "U"] and stars(run(STAR_ALG, before)) == stars(START)
    words = 95
    look = dict(size=700, words=words, **HIDDEN)
    row([with_run(star_panel(before, **look)), star_panel(run(STAR_ALG, before), **look)], "s2-three.webp", STAR_MOVES, words)
    row([with_run(star_panel(START, only=None, **look)), star_panel(run(STAR_ALG), only=None, **look)], "s2-demo.webp", STAR_MOVES, words)
    # three wrong at a corner (U, F, R): hold a wrong star's home on top and the star at the back, run; that is the
    # case above, and one more run finishes
    s0 = None
    for t1 in AXIS:                                                  # find a corner case the model reaches
        for b1 in AXIS:
            if b1 in (t1, OPP[t1]):
                continue
            for t2 in AXIS:
                for b2 in AXIS:
                    if b2 in (t2, OPP[t2]) or s0:
                        continue
                    s = run(in_hold(STAR_ALG, t2, b2), run(in_hold(STAR_ALG, t1, b1)))
                    w = wrong(s)
                    if len(w) == 3 and not any(OPP[a] in w for a in w) and sorted(w) == ["F", "R", "U"]:
                        s0 = s
    assert s0
    st = stars(s0)
    # the page: "Hold a wrong star's home on top and the star at the back": take the star whose home is U
    where_u = next(f for f, x in st.items() if x == "U")
    hold1 = ("U", where_u)
    s1 = run(in_hold(STAR_ALG, *hold1), s0)
    w1 = wrong(s1)
    assert len(w1) == 3 and any(OPP[a] in w1 for a in w1)
    top2 = next(f for f in w1 if OPP[f] not in w1)                   # the third one on top
    hold2 = (top2, OPP[stars(s1)[top2]])                             # its home in front
    s2 = run(in_hold(STAR_ALG, *hold2), s1)
    assert stars(s2) == stars(START)
    lf = lambda t, b: next(f for f, v in AXIS.items() if v == tuple(-x for x in cross(AXIS[t], AXIS[OPP[b]])))  # noqa
    assert stars(s0)[lf(*hold1)] != lf(*hold1)                     # the third wrong star is on the left: it floats
    row([with_run(star_panel(s0, *hold1, **look)), star_panel(s1, *hold1, **look)],
        "s2-corner-1.webp", STAR_MOVES, words)
    row([with_run(star_panel(s1, *hold2, **look)), star_panel(s2, *hold2, **look)],              # held anew
        "s2-corner-2.webp", STAR_MOVES, words)
    return hold1, hold2


def on_picture(im, v, front, top, yaw, pitch, zoom):
    """Where the point v of the puzzle is in a drawing of this view."""
    from render import camera
    x, y, _ = camera(front, top, yaw, pitch) @ v
    return im.width / 2 + x * im.width * zoom, im.height / 2 - y * im.width * zoom


def under_front(im, front, top, yaw, pitch, zoom, words=28):
    """Writes "front" under the front face of a drawing, in mid grey. words: the height of the letters. On a phone 320
    wide a picture is 288 wide, and its words must be 11 there: words = 11 / 288 of the whole picture's width."""
    from PIL import ImageDraw, ImageFont
    from model import AXIS
    from render import camera
    x, _, _ = camera(front, top, yaw, pitch) @ [a - b for a, b in zip(AXIS[front], AXIS[top])]
    x = im.width / 2 + x * im.width * zoom
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", words)
    x -= 0.2 * im.width * zoom                               # clear of a number on the corner Down
    low = im.getchannel("A").point(lambda v: 255 * (v > 128)).crop((int(x) - 48, 0, int(x) + 48, im.height)).getbbox()[3]
    ImageDraw.Draw(im).text((x, low + 8 + words / 2), "front", fill=(140, 139, 134, 255), font=font, anchor="mm")
    return im


def step3_corners():
    """img/s3-corners.webp: the hold of Step 3 and its three corners."""
    from model import START, corner
    global Z
    corners = ("ULF", "DRF", "URB")
    Z = 2
    im = under_front(clear_render(START, size=1280, only=("stars",) + corners, **VIEW), words=56, **VIEW)
    at = [on_picture(im, [0.95 * q for q in corner(c)], **VIEW) for c in corners]
    im = with_margin(im)
    for (x, y), dx, dy, text in zip(at, (60, 60, -60), (-150, 150, -150), ("l: source", "d: target", "B: turns")):
        named(im, (x, y), (x + dx, y + dy), text, MARK)
    Z = 1
    im.crop(im.getchannel("A").getbbox()).save(os.path.join(OUT, "s3-corners.webp"), quality=88)
    print("wrote s3-corners.webp")


def step3_pictures():
    """img/s3-elevator.webp and s3-short.webp, all in one hold: source corner l, target corner d, the front
    star between them, turning corner B. From the model's own LETTER_LEAVES."""
    from model import START, run, spelled, corner, AXIS, DRF
    corners = ("ULF", "DRF", "URB")
    leaf = START[("leaf", DRF, AXIS["R"])]
    marks = [("ULF", "l"), ("URB", "B"), ("DRF", "d")]
    before = run(spelled("B l B'"))                                    # so the leaf waits in the front star's gap
    assert before[("leaf", corner("ULF"), AXIS["F"])] == leaf
    assert letter_story(before, "B l' B'", "s3-elevator.webp", "the leaf is home", ("stars",) + corners, [leaf], marks, hidden=("back", "left")) == START
    before = run(spelled("B d' B'"))
    assert before[("leaf", DRF, AXIS["R"])] == START[("leaf", DRF, AXIS["R"])]
    assert letter_story(before, "B d B'", "s3-short.webp", "the leaf is right", ("stars", "DRF", "URB"), [leaf], marks[1:], hidden=("back", "bottom")) == START


def step3_round():
    """img/s3-round.webp: ROUND on the solved puzzle, looked at straight on the corner ULB, with its three leaves
    outlined: before, with their way as arrows, and after. Only with the realistic cube."""
    from model import START, run, cname, ROUND
    view = dict(front="B", top="U", yaw=45, pitch=35.26, zoom=0.25)
    places = [("leaf", "ULB", f) for f in "ULB"]
    ours = [START[k] for k in START if k[0] == "leaf" and cname(k[1]) == "ULB"]
    after = run(ROUND)
    assert sorted(after[k] for k in after if k[0] == "leaf" and cname(k[1]) == "ULB") == sorted(ours)
    look = dict(size=760, only=("stars", "ULB") + tuple(places), outline=places, **view)
    before = round_arrows(clear_render(START, **look), view)
    row([round_cut(before, 0.21), round_cut(with_margin(clear_render(after, **look)), 0.21)], "s3-round.webp",
        ("B l B' l", "B l B'"), words=57)


def step3_goal():
    """img/s3-goal.webp: the goal of Step 3, every leaf home: the solved puzzle, all in colour, drawn as a cube like
    the Step 2 pictures, with the back face floating."""
    try:
        import PIL                                                  # noqa: F401
        from model import START
    except ImportError:
        print("skipped s3-goal.webp (needs numpy and Pillow)")
        return
    star_panel(START, size=1240, words=56, only=None, names=True, **HIDDEN).save(os.path.join(OUT, "s3-goal.webp"), quality=88)
    print("wrote s3-goal.webp")


# ---- The letters (#217): how the page writes the moves -------------------------
VIEW = dict(front="F", top="U", zoom=0.23, **EYE)                       # one point of view for the whole page (Boaz, 2026-12-29)
MOVE_VIEW = dict(VIEW, zoom=0.178)                                      # further away: room for the axis and the ring of a move
HIDDEN = dict(big=("back", "left", "bottom"))                          # all three hidden faces


def on_corner(im, name, text, r, out=0.92, view=None):
    """A white disc with a letter on a corner, on a drawing of clear_render."""
    from PIL import ImageDraw
    from model import corner
    x, y = on_picture(im, [out * q for q in corner(name)], **(view or VIEW))
    d = ImageDraw.Draw(im)
    half = r + (0.55 * r * (len(text) - 1) if len(text) > 1 else 0)
    d.rounded_rectangle([x - half, y - r, x + half, y + r], r, fill="white", outline=MARK, width=max(4, round(r / 8)))
    d.text((x, y), text, fill=(22, 22, 20, 255), font=bold(r * 1.25), anchor="mm")


def notation_front():
    """img/n-front.webp: which side is the front, the names of all six sides, the hidden ones floating."""
    from PIL import ImageDraw
    from model import START
    words = 56
    im = star_panel(START, size=1240, only=None, words=words, names="on it", **HIDDEN)
    d = ImageDraw.Draw(im)
    for n in ("top", "front", "right"):
        d.text(star_panel.spots[n], n, fill="white", font=bold(66), anchor="mm", stroke_width=9, stroke_fill=(22, 22, 20))
    im.save(os.path.join(OUT, "n-front.webp"), quality=88)
    print("wrote n-front.webp", im.size)


def notation_hold():
    """img/n-hold.webp: the front in the turning position, only the front star in colour; img/n-corners.webp: the four
    corners of the moves with their names."""
    from model import START
    im = under_front(clear_render(START, size=1480, only=("star F",), **VIEW), words=55, **VIEW)
    im.crop(im.getchannel("A").getbbox()).save(os.path.join(OUT, "n-hold.webp"), quality=88)
    im = under_front(clear_render(START, size=1400, only=("ULF", "URF", "URB", "DRF"), **VIEW), words=52, **VIEW)
    for c, text in (("ULF", "Left"), ("URF", "Right"), ("URB", "Back"), ("DRF", "Down")):
        on_corner(im, c, text, 53)
    im.crop(im.getchannel("A").getbbox()).save(os.path.join(OUT, "n-corners.webp"), quality=88)
    print("wrote n-hold.webp, n-corners.webp")


def notation_ways():
    """img/n-ways.webp: the corner R looked at straight, with the way of R (clockwise) and of R' (anticlockwise)."""
    from PIL import Image, ImageDraw
    from model import START, corner
    from render import draw
    look = dict(at="URF", top="U", zoom=0.25, size=1200, only=("URF",))
    cells = []
    for name, sign in (("R", -1), ("R'", 1)):
        im = clear_render(START, **look)
        x, y = im.width / 2, im.height / 2
        r = 0.135 * im.width
        at = lambda deg: (x + r * math.cos(math.radians(deg)), y - r * math.sin(math.radians(deg)))      # noqa: E731
        im = round_arrow(im, (x, y), at(200), at(170))                              # anticlockwise, nearly all the way round
        if sign < 0:                                                                # clockwise: the arrow alone, mirrored
            clean = clear_render(START, **look)
            layer = round_arrow(Image.new("RGBA", im.size, (0, 0, 0, 0)), (x, y), at(200), at(170))
            clean.alpha_composite(layer.transpose(Image.FLIP_LEFT_RIGHT))
            im = clean
        im = round_cut(im, 0.21)
        cell = Image.new("RGBA", (im.width, im.height + 230), (0, 0, 0, 0))
        cell.alpha_composite(im, (0, 140))
        d = ImageDraw.Draw(cell)
        d.text((im.width / 2, 65), name, fill=(140, 139, 134, 255), font=bold(120), anchor="mm")
        d.text((im.width / 2, im.height + 188), "clockwise" if sign < 0 else "anticlockwise", fill=(140, 139, 134, 255), font=bold(57), anchor="mm")
        cells.append(cell)
    assert corner("URF") == (1, 1, 1)
    side_by_side(cells, "n-ways.webp", 60)


def below(cells, out, gap=70):
    from PIL import Image
    sheet = Image.new("RGBA", (max(c.width for c in cells), sum(c.height for c in cells) + gap * (len(cells) - 1)), (0, 0, 0, 0))
    y = 0
    for c in cells:
        sheet.alpha_composite(c, ((sheet.width - c.width) // 2, y))
        y += c.height + gap
    sheet.save(os.path.join(OUT, out), quality=88)
    print("wrote", out, sheet.size)


def side_by_side(cells, out, gap=50):
    from PIL import Image
    sheet = Image.new("RGBA", (sum(c.width for c in cells) + gap * (len(cells) - 1), max(c.height for c in cells)), (0, 0, 0, 0))
    x = 0
    for c in cells:
        sheet.alpha_composite(c, (x, 0))
        x += c.width + gap
    sheet.save(os.path.join(OUT, out), quality=88)
    print("wrote", out, sheet.size)


AWAY = {"L": "left", "l": "left", "B": "back", "b": "back", "D": "bottom", "d": "bottom"}      # the shadow face that the arrow of a letter stands in front of


def far_for(letters):
    """Shadow faces further out where an arrow stands between them and the puzzle."""
    return {AWAY[m[0]]: {"left": 3.35, "back": 6.3, "bottom": 3.45}[AWAY[m[0]]] for m in letters if m[0] in AWAY}


HIDDEN_OF = {"R": (), "L": ("back", "left"), "l": ("left",), "B": ("back",), "d": ("bottom",)}


def move_cells(letters, size=1100, words=65):
    """One drawing for each letter: what the move takes along in full colour, the rest pale, and an arrow for the way."""
    from PIL import Image, ImageDraw
    from model import START, LETTERS
    ims = []
    for m in letters:
        c, way = LETTERS[m[0]], "ccw" if m.endswith("'") else "cw"
        kw = dict(fade=c.upper()) if m[0].isupper() else dict(twisting=(c.upper(), 0))
        view = MOVE_VIEW
        ims.append(under_front(clear_render(START, size=size, axes=[(c.upper(), way, "")], **view, **kw), words=words, **view))
        ims[-1] = shadows(ims[-1], START, HIDDEN_OF[m[0]], view, words, far=far_for(letters), **kw)
    box = [min(v) if i < 2 else max(v) for i, v in enumerate(zip(*(im.getchannel("A").getbbox() for im in ims)))]
    cells = []
    for m, im in zip(letters, ims):
        im = im.crop(box)
        cell = Image.new("RGBA", (im.width, im.height + 120), (0, 0, 0, 0))
        cell.alpha_composite(im, (0, 120))
        ImageDraw.Draw(cell).text((im.width / 2, 55), m, fill=(140, 139, 134, 255), font=bold(100), anchor="mm")
        cells.append(cell)
    return cells


def notation_moves():
    """img/n-L-l.webp: the same letter as a turn and as a twist; img/n-R.webp, n-L.webp, n-B.webp, n-l-small.webp and
    n-d.webp: every move that the page uses, with its arrow."""
    for letters, out in ((("L", "l"), "n-L-l.webp"), (("R", "R'"), "n-R.webp"), (("L", "L'"), "n-L.webp"), (("B", "B'"), "n-B.webp"),
                         (("l", "l'"), "n-l-small.webp"), (("d", "d'"), "n-d.webp")):
        if letters[0] == "L":                                               # two shadow faces: too wide for a phone, there one below the other
            cells = move_cells(letters)
            side_by_side(cells, out.replace(".webp", "-wide.webp"))
            below(cells, out)
        else:
            side_by_side(move_cells(letters, words=82 if letters[0] in "Bl" else 65), out)


def letter_story(start, letters, out, last, only, leaves=(), marks=(), cols=1, size=1080, view=None, hidden=(), wide=2):
    """The puzzle before each move of `letters`, with the arrow of that move, and once after the last. leaves: these pieces
    in colour with an outline; marks: [(corner, text)] on the first drawing. wide: also NAME-wide.webp for a computer, with so many in a row."""
    from PIL import Image, ImageDraw
    from model import run, spelled, cname, FACE, LETTERS
    moves, cells, s, view = letters.split(), [], start, view or MOVE_VIEW
    for m in moves + [None]:
        places = [("leaf", cname(k[1]), FACE[k[2]]) for k, v in s.items() if k[0] == "leaf" and v in leaves]
        axes = [(LETTERS[m[0]].upper(), "ccw" if m.endswith("'") else "cw", "twist" if m[0].islower() else "")] if m else ()
        im = clear_render(s, size=size, only=tuple(only) + tuple(places), outline=places, strong=True, axes=axes, **view)
        under_front(im, words=63, **view)
        if s is start:
            for c, text in marks:
                on_corner(im, c, text, 50, view=view)
        im = shadows(im, s, hidden, view, 63, far=far_for(moves), only=tuple(only) + tuple(places), outline=places, strong=True)
        cells.append((f"{len(cells) + 1}: {m}" if m else last, im))
        s = run(spelled(m), s) if m else s
    box = [min(v) if i < 2 else max(v) for i, v in enumerate(zip(*(im.getchannel("A").getbbox() for _, im in cells)))]
    top, gap, w, h = 120, 60, box[2] - box[0], box[3] - box[1]
    for out, cols in [(out, cols)] + ([(out.replace(".webp", "-wide.webp"), wide)] if wide else []):
        rows = (len(cells) + cols - 1) // cols
        sheet = Image.new("RGBA", (cols * w + (cols - 1) * gap, rows * (h + top) + (rows - 1) * gap), (0, 0, 0, 0))
        for i, (label, im) in enumerate(cells):
            free = rows * cols - len(cells) if i // cols == rows - 1 else 0             # a last row that isn't full stands in the middle
            x, y = (i % cols) * (w + gap) + free * (w + gap) // 2, (i // cols) * (h + top + gap)
            sheet.alpha_composite(im.crop(box), (x, y + top))
            ImageDraw.Draw(sheet).text((x + w / 2, y + top / 2), label, fill=(140, 139, 134, 255), font=bold(88), anchor="mm")
        sheet.save(os.path.join(OUT, out), quality=88)
        print("wrote", out, sheet.size)
    return s


def notation_read():
    """img/n-read.webp: R' L R L' letter by letter on the solved puzzle, only the stars in colour."""
    from model import START, star_moves, STARS_IN_LETTERS
    s = letter_story(START, STARS_IN_LETTERS, "n-read.webp", "after", ("stars",), hidden=("back", "left"), wide=3)
    assert star_moves(s) == {"F": "U", "U": "F", "L": "R", "R": "L"}


def simple_cube(state, size=900, only=None, numbers=(), words=0):
    """An ordinary 2x2 with the corners of `state`: the Polaris without its stars and leaves, with its three shadow faces. only: these corner
    places in colour, the rest grey (default all). numbers: [(corner place, text)], a disc on the corner, also on the shadow
    faces. words: also the names of the sides."""
    from PIL import Image, ImageDraw
    from model import AXIS
    from render import camera
    q, view, only = 3, dict(EYE, zoom=0.22), only or ("corners",)
    cam, S = camera("F", "U", **EYE), size * q
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    def at(p):
        c = cam @ p
        return S / 2 + c[0] * S * 0.22, S / 2 - c[1] * S * 0.22
    for f in "UFR":
        flat_face(ImageDraw.Draw(im), at, state, AXIS[f], plain=True, only=only)
    im = im.resize((size, size), Image.LANCZOS)
    if words:
        under_front(im, "F", "U", **view, words=words)
    for c, text in numbers:
        if c != "DLB":                                       # the one corner that can't be seen
            on_corner(im, c, text, 0.052 * size, out=1.0, view=dict(front="F", top="U", **view))
    out = shadows(im, state, ("back", "left", "bottom"), view, words, numbers=numbers, plain=True, only=only)
    return out.crop(out.getchannel("A").getbbox())


def step1_simple():
    """img/s1-simple.webp: an ordinary 2x2, white at the bottom, its hidden faces floating; img/s1-eight.webp: the Polaris with only its
    8 corners in colour, and beside it that 2x2; img/s1-next.webp: a corner on the 2x2 (1) and its neighbour at the right (2)."""
    from model import white_down
    s = white_down()
    simple_cube(s, 1000, words=52).save(os.path.join(OUT, "s1-simple.webp"), quality=90)
    star_and = [titled(star_panel(s, size=700, only=("corners",), words=74, **HIDDEN), "Polaris", 84), titled(simple_cube(s, 700, words=74), "simple cube", 84)]
    side_by_side(star_and, "s1-eight.webp", gap=60)
    simple_cube(s, 1000, only=("DLF", "DRF"), numbers=(("DLF", "1"), ("DRF", "2")), words=52).save(os.path.join(OUT, "s1-next.webp"), quality=90)
    print("wrote s1-simple.webp, s1-next.webp")


def step1_example_pictures():
    """img/s1-ex-2.webp, s1-ex-3.webp, s1-ex-4.webp: the example of model.py. Above, the simple cube: the corners done, and the next one.
    Below, the puzzle before the move, with its arrow, and after it. The same numbers on the same corners."""
    from PIL import Image
    from model import step1_example, white_down, whole
    held, left = white_down(), lambda v: (-v[2], v[1], v[0])
    for k, (before, after, m, place) in enumerate(step1_example()):
        done = [(c, str(k + 1 - i)) for i, c in enumerate(("DLF", "DLB", "DRB")[:k + 1])]
        new = str(k + 2)
        plan = titled(simple_cube(held, 900, words=92, only=[c for c, _ in done] + ["DRF"], numbers=done + [("DRF", new)]), f"next to {k + 1} comes {new}", 100)
        cells = []
        for s, c, axes, title in ((before, place, [("URF", "ccw" if m.endswith("'") else "cw", "")], f"before: {m}"), (after, "DRF", (), "after")):
            only = tuple(x for x, _ in done) + (c,)
            im = under_front(clear_render(s, size=1080, only=only, axes=axes, **MOVE_VIEW), words=92, **MOVE_VIEW)
            for x, t in [(done[0][0], done[0][1]), (c, new)]:
                on_corner(im, x, t, 46, out=0.98, view=MOVE_VIEW)
            im = shadows(im, s, ("back", "left", "bottom"), MOVE_VIEW, 92, only=only, numbers=done + [(c, new)])
            cells.append((im, title))
        box = [min(v) if i < 2 else max(v) for i, v in enumerate(zip(*(im.getchannel("A").getbbox() for im, _ in cells)))]
        cells = [titled(im.crop(box), t, 100) for im, t in cells]
        w = 2 * cells[0].width + 50
        sheet = Image.new("RGBA", (w, plan.height + 40 + cells[0].height), (0, 0, 0, 0))
        sheet.alpha_composite(plan, ((w - plan.width) // 2, 0))
        for i, cell in enumerate(cells):
            sheet.alpha_composite(cell, (i * (cell.width + 50), plan.height + 40))
        sheet.save(os.path.join(OUT, f"s1-ex-{k + 2}.webp"), quality=88)
        print("wrote", f"s1-ex-{k + 2}.webp", sheet.size)
        three = [plan] + cells                                   # for a computer: all three in a row
        sheet = Image.new("RGBA", (sum(c.width for c in three) + 160, max(c.height for c in three)), (0, 0, 0, 0))
        x = 0
        for cell in three:
            sheet.alpha_composite(cell, (x, 0))
            x += cell.width + 80
        sheet.save(os.path.join(OUT, f"s1-ex-{k + 2}-wide.webp"), quality=88)
        held = whole(held, left)


# ---- The cheat sheets' own pictures ------------------------------------------
Z = 1                   # how much larger than 640 a cheat sheet drawing is, with its arrows and names; sheet_pictures sets it
MARGIN = 120            # round a cheat sheet drawing, for the names beside the puzzle (times Z)


def with_margin(im):
    from PIL import Image
    m = round(MARGIN * Z)
    out = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0))
    out.paste(im, (m, m))
    return out


def dashed_arrow(im, a, b, away, bend, ink, start=24, stop=24):
    """A dashed arrow from a to b that bows away from the point `away`, with a white rim; it begins `start` after a and
    ends `stop` before b, so that the letters there can be read. The points are in the drawing without its margin."""
    from PIL import Image, ImageDraw
    a, b, away = ((x / Z + MARGIN, y / Z + MARGIN) for x, y in (a, b, away))      # all lengths below are of a drawing 640 large
    k = 3 * Z
    layer = Image.new("RGBA", (im.width * 3, im.height * 3), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    n = math.hypot(b[0] - a[0], b[1] - a[1])
    px, py = (b[1] - a[1]) / n, (a[0] - b[0]) / n
    if (mx - away[0]) * px + (my - away[1]) * py < 0:
        px, py = -px, -py
    cx, cy = mx + px * n * bend, my + py * n * bend
    pts = [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * cx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * cy + t * t * b[1])
           for t in (i / 200 for i in range(201))]
    pts = [p for p in pts if math.hypot(p[0] - a[0], p[1] - a[1]) >= start and math.hypot(p[0] - b[0], p[1] - b[1]) >= stop]
    tip, along = pts[-1], [0.0]
    for p, q in zip(pts, pts[1:]):
        along.append(along[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    end = along[-1] - 20                                            # the line stops inside the head
    count = max(1, round((end + 9) / 25))
    dash = (end + 9) / count
    lines = [[p for p, s in zip(pts, along) if i * dash <= s <= i * dash + dash - 9] for i in range(count)]
    base = next(p for p, s in zip(pts, along) if s >= end)
    ux, uy = tip[0] - base[0], tip[1] - base[1]
    m = math.hypot(ux, uy)
    ux, uy = ux / m, uy / m
    for rim, colour in ((5, (255, 255, 255, 255)), (0, tuple(ink) + (255,))):
        for line in lines:
            if len(line) > 1:
                half, sides = (7 + rim) / 2, ([], [])            # one clean shape: a thick bent line of Pillow has nicks
                for i, (x, y) in enumerate(line):
                    (x0, y0), (x1, y1) = line[max(0, i - 1)], line[min(len(line) - 1, i + 1)]
                    m = math.hypot(x1 - x0, y1 - y0)
                    vx, vy = (y1 - y0) / m * half, (x0 - x1) / m * half
                    sides[0].append(((x + vx) * k, (y + vy) * k))
                    sides[1].append(((x - vx) * k, (y - vy) * k))
                d.polygon(sides[0] + sides[1][::-1], fill=colour)
        head = [(tip[0] + ux * rim, tip[1] + uy * rim)] + [
            (tip[0] - ux * (26 + rim * 0.7) - uy * j * (13 + rim), tip[1] - uy * (26 + rim * 0.7) + ux * j * (13 + rim)) for j in (1, -1)]
        d.polygon([(x * k, y * k) for x, y in head], fill=colour)
    im.alpha_composite(layer.resize(im.size, Image.LANCZOS))
    return im


def named(im, point, at, text, ink):
    """A name beside the puzzle, with a line to `point`. Mid grey letters and a dark dot: seen in light and dark mode."""
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(im)
    point, at = ((x + MARGIN * Z, y + MARGIN * Z) for x, y in (point, at))
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", round(30 * Z))
    x0, y0, x1, y1 = d.textbbox(at, text, font=font, anchor="mm")
    near = (min(max(point[0], x0 - 10 * Z), x1 + 10 * Z), min(max(point[1], y0 - 8 * Z), y1 + 8 * Z))
    for w, c in ((10, (255, 255, 255, 255)), (4, tuple(ink) + (255,))):
        d.line([near, point], fill=c, width=round(w * Z))
    r = 8 * Z
    d.ellipse([point[0] - r - 3 * Z, point[1] - r - 3 * Z, point[0] + r + 3 * Z, point[1] + r + 3 * Z], fill=(255, 255, 255, 255))
    d.ellipse([point[0] - r, point[1] - r, point[0] + r, point[1] + r], fill=tuple(ink) + (255,))
    d.text(at, text, fill=(118, 117, 112, 255), font=font, anchor="mm")
    return im


def leaf_at(name):
    """Where the leaf place "DLF.F" is in the realistic cube's last drawing."""
    import render
    from model import corner, AXIS
    c, f = name.split(".")
    return render.draw.spots[("leaf", corner(c), AXIS[f])][:2]


def round_arrows(im, view):
    """The way of the three leaves in ROUND, on the drawing just made; -> the drawing with its margin."""
    from model import corner, ROUND, LEAF_CHECKS
    mid = on_picture(im, corner("ULB"), **view)
    im = with_margin(im)
    for to, frm in LEAF_CHECKS[ROUND].items():
        dashed_arrow(im, leaf_at(frm), leaf_at(to), mid, 0.62, INK, 30, 26)
    return im


def sheet_pictures():
    """img/sheet-*.webp for the cheat sheets: one "before" for each sequence, with dashed arrows for what it moves (the
    moves stand above it on the sheet). Only with the realistic cube, which also draws them in black and white.
    Every arrow comes from the model's own sequence."""
    from model import START, run, corner, AXIS, ROUND, STAR_ALG, LEAF_CHECKS
    global Z
    ink, Z = INK, 1.75                                          # 3 points for each one of its width on a phone
    size, words = round(640 * Z), round(28 * Z)

    def save(im, name):
        im.crop(im.getchannel("A").getbbox()).save(os.path.join(OUT, name), quality=88)
        print("wrote", name)

    # the hold and the two rotation corners
    view = dict(front="F", top="U", yaw=28, pitch=24, zoom=0.23)
    im = under_front(clear_render(START, size=size, only=("stars", "ULF", "URF"), **view), **view, words=words)
    at = [(on_picture(im, [0.9 * q for q in corner(c)], **view), *r) for c, *r in
          (("ULF", 0, 0, 0, -130, "Left"), ("URF", 62, 32, 330, 32, "Right"))]       # a dot that covers no letter
    im = with_margin(im)
    for (x, y), px, py, dx, dy, text in at:
        named(im, (x + px * Z, y + py * Z), (x + dx * Z, y + dy * Z), text, MARK)
    save(im, "sheet-hold.webp")
    # the star algorithm: three wrong, two of them opposite
    before = run(inverse(STAR_ALG))
    assert run(STAR_ALG, before) == START
    save(with_run(star_panel(before, size=round(620 * Z), words=words)), "sheet-stars.webp")
    # the elevator and the short one, held as in s3-elevator.webp
    view = dict(front="L", top="U", yaw=35, pitch=28, zoom=0.23)

    def leaf_picture(state, frm, to, corners, names, out):
        place = ("leaf",) + tuple(frm.split("."))
        im = clear_render(state, size=size, only=("stars",) + corners + (place,), outline=[place], **view)
        under_front(im, **view, words=words)
        at = [(on_picture(im, [0.95 * q for q in corner(c)], **view), *r) for c, *r in names]
        away = (im.width * 0.7, im.height * 0.4)
        im = with_margin(im)
        for (x, y), text, dx, dy in at:
            named(im, (x, y), (x + dx * Z, y + dy * Z), text, MARK)
        dashed_arrow(im, leaf_at(frm), leaf_at(to), away, 0.18, ink, 22, 0)
        save(im, out)
    elev = "URF ulb' URF'"
    assert LEAF_CHECKS[elev]["DLF.F"] == "ULB.L"
    leaf_picture(run("URF ulb URF'"), "ULB.L", "DLF.F", ("ULB", "DLF", "URF"),
                 (("ULB", "source", 0, -90), ("DLF", "target", 0, 75), ("URF", "rotation corner", -10, -80)), "sheet-elevator.webp")
    # short: the leaf waits in the gap of the rotation corner's star; its right place is the one that the twist brings there
    short = "URF dlf URF'"
    state = run(inverse(short))
    assert run(short, state) == START
    c, leaf = corner("DLF"), START[("leaf", corner("DLF"), AXIS["F"])]
    assert state[("leaf", c, AXIS["F"])] == leaf
    came = next(f for f in "LD" if state[(c, AXIS[f])] == START[(c, AXIS["F"])])
    assert came == "L", came
    leaf_picture(state, "DLF.F", "DLF.L", ("DLF", "URF"), (("DLF", "this corner", 0, 75), ("URF", "rotation corner", -10, -80)),
                 "sheet-short.webp")
    # Up twist, Down twist, Up twist, Down
    places = [("leaf",) + tuple(p.split(".")) for p in LEAF_CHECKS[ROUND]]
    view = dict(front="B", top="U", yaw=45, pitch=35.26, zoom=0.25)
    im = clear_render(START, size=size, only=("stars", "ULB") + tuple(places), outline=places, **view)
    im = round_arrows(im, view)
    save(round_cut(im, 0.21), "sheet-round.webp")             # only the corner and its leaves, close by
    Z = 1


# ---- Photos -----------------------------------------------------------------
# Boaz's photos (up to 800 high, in tools/polaris-cube/photos) are cut out of their
# background, so his hand does not show: he asked for that on 2026-12-04. Each
# outline was traced by hand, in the photo's own pixels, also around a finger that lies
# on the puzzle: nothing is painted in. (No filter for the colour of skin: white plastic
# in warm light has it too, and was painted over, 2026-12-27.)
PHOTOS = os.path.join(HERE, "..", "..", "tools", "polaris-cube", "photos")

OUTLINES = {
    "face-solved-yellow.jpg": [(244, 105), (251, 101), (258, 102), (380, 174), (451, 216), (459, 231), (458, 247), (533, 285), (656, 347), (664, 354), (664, 363), (603, 493), (566, 574), (552, 572), (507, 658), (450, 757), (437, 784), (429, 790), (418, 787), (309, 712), (230, 665), (219, 662), (133, 611), (7, 530), (5, 520), (79, 389), (125, 306), (184, 227)],
    "run2-turning-position-right-and-left-corners.jpg": [(27, 329), (135, 281), (198, 266), (210, 263), (231, 308), (276, 305), (300, 271), (354, 296), (444, 359), (459, 425), (459, 452), (420, 500), (414, 527), (445, 554), (396, 713), (336, 680), (288, 668), (247, 656), (207, 664), (196, 663), (125, 685), (42, 697), (24, 584), (12, 536), (51, 524), (30, 512), (57, 482), (15, 398)],
    "leaves-8-second-example-orange-star.jpg": [(57, 184), (180, 196), (252, 205), (243, 241), (309, 221), (330, 277), (357, 274), (372, 307), (402, 280), (441, 322), (492, 385), (447, 514), (408, 499), (402, 550), (360, 559), (384, 595), (342, 604), (288, 592), (333, 646), (269, 678), (159, 735), (111, 646), (81, 583), (48, 589), (51, 550), (0, 544), (0, 328), (33, 328), (36, 268)],
    "leaves-9b-example2-before-turn-blue-star-at-source.jpg": [(187, 404), (241, 410), (262, 387), (300, 370), (336, 357), (363, 393), (371, 431), (399, 433), (394, 456), (413, 456), (476, 511), (451, 572), (424, 607), (384, 592), (380, 653), (363, 656), (317, 653), (337, 678), (300, 695), (296, 704), (235, 718), (195, 649), (193, 624), (169, 622), (174, 592), (140, 582), (109, 540), (145, 492), (170, 452), (176, 412)],
    "leaves-9c-example2-after-turn-white-star-at-source.jpg": [(216, 415), (252, 418), (271, 400), (284, 392), (324, 381), (335, 404), (348, 421), (350, 442), (368, 442), (365, 463), (378, 463), (420, 506), (376, 570), (354, 559), (351, 597), (309, 591), (314, 623), (284, 632), (236, 645), (221, 613), (210, 591), (212, 575), (191, 573), (199, 552), (175, 541), (144, 511), (172, 466), (188, 445), (210, 450)],
    "leaves-9d-example2-source-twisted.jpg": [(247, 446), (280, 448), (292, 432), (301, 428), (337, 420), (358, 450), (358, 470), (376, 470), (370, 490), (382, 487), (420, 523), (409, 556), (384, 582), (370, 568), (367, 586), (360, 606), (324, 596), (330, 624), (304, 634), (260, 646), (247, 595), (242, 583), (223, 582), (230, 564), (214, 554), (184, 529), (205, 496), (222, 475), (241, 476)],
    "leaves-9e-example2-turned-back-leaf-at-target.jpg": [(220, 434), (234, 418), (273, 420), (279, 420), (294, 425), (324, 418), (342, 452), (364, 456), (366, 461), (378, 470), (414, 500), (381, 542), (384, 562), (368, 564), (357, 638), (345, 626), (300, 590), (302, 604), (273, 608), (246, 617), (234, 587), (212, 596), (192, 575), (164, 542), (189, 494), (202, 476), (219, 470)],
    "leaves-12-own-leaf-in-wrong-place.jpg": [(192, 76), (281, 81), (300, 59), (325, 57), (333, 68), (454, 19), (497, 127), (522, 192), (549, 213), (554, 254), (514, 300), (519, 335), (527, 359), (506, 410), (492, 453), (470, 447), (445, 447), (415, 451), (395, 456), (344, 469), (341, 454), (319, 455), (311, 452), (297, 437), (268, 453), (244, 405), (206, 427), (163, 389), (90, 327), (125, 259), (149, 208), (152, 189), (190, 167)],
    "leaves-11-0-before-correct-corner.jpg": [(219, 240), (272, 210), (362, 171), (405, 245), (418, 292), (460, 291), (469, 302), (462, 332), (566, 395), (568, 410), (505, 488), (499, 518), (460, 532), (442, 612), (432, 665), (318, 645), (252, 634), (215, 625), (205, 570), (160, 555), (130, 550), (72, 452), (115, 342), (140, 310), (185, 305), (182, 280), (225, 268)],
    "leaves-11-7-after-down-result.jpg": [(272, 276), (317, 245), (408, 186), (493, 287), (491, 305), (512, 301), (522, 346), (580, 363), (600, 376), (600, 448), (585, 476), (594, 495), (590, 499), (574, 495), (574, 513), (584, 514), (588, 520), (574, 531), (573, 560), (579, 666), (573, 675), (447, 676), (444, 681), (371, 679), (369, 692), (304, 682), (275, 627), (236, 596), (202, 617), (111, 528), (137, 398), (161, 388), (200, 398), (202, 339), (210, 323), (288, 320), (298, 297)],
    "start-cube-white-red-green.jpg": [(318, 174), (384, 296), (436, 416), (496, 572), (336, 637), (289, 651), (291, 625), (288, 600), (279, 578), (262, 563), (240, 555), (200, 556), (160, 559), (140, 561), (112, 567), (80, 572), (0, 520), (0, 448), (32, 376), (104, 288), (200, 240)],
    "result-2-orange-star-on-yellow-face.jpg": [(232, 320), (460, 364), (472, 576), (416, 672), (332, 799), (322, 794), (290, 773), (257, 750), (245, 742), (240, 722), (232, 707), (215, 693), (195, 688), (176, 687), (104, 632), (48, 552), (24, 472), (96, 408), (144, 376)],
    "run2-before-2-hold-white-face-in-front.jpg": [(44, 128), (152, 138), (280, 148), (372, 156), (420, 232), (496, 352), (448, 472), (428, 520), (400, 552), (288, 552), (216, 624), (152, 632), (40, 636), (0, 512), (0, 200), (24, 176)],
}


def cutout(photo):
    """The photo as RGBA: the puzzle inside its traced outline, everything else transparent."""
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.open(os.path.join(PHOTOS, photo)).convert("RGB")
    k = 4
    mask = Image.new("L", (im.width * k, im.height * k), 0)
    ImageDraw.Draw(mask).polygon([(x * k, y * k) for x, y in OUTLINES[photo]], fill=255)
    mask = mask.resize(im.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    im = im.convert("RGBA")
    im.putalpha(mask)
    return im


def save_photo(im, out, box):
    im = im.crop(box)
    im.save(os.path.join(OUT, out), quality=88, method=6)
    print("wrote", out)


def around(photo, marks=(), pad=14):
    """The crop box that just holds the outline and the marks."""
    from PIL import Image
    w, h = Image.open(os.path.join(PHOTOS, photo)).size
    xs, ys = [x for x, _ in OUTLINES[photo]], [y for _, y in OUTLINES[photo]]
    for m in marks:
        xs += [m[0] - m[2], m[0] + m[2]] + list(m[4:5])
        ys += [m[1] - m[2], m[1] + m[2]] + list(m[5:6])
    return (max(0, min(xs) - pad), max(0, min(ys) - pad), min(w, max(xs) + pad), min(h, max(ys) + pad))


# (output name, photo, [(x, y, radius, label)]); a mark may end with the label's own
# x, y, to keep the letter off what the ring shows. Only the first is a photo on the page; tools/polaris-cube/photo_drawn.py
# draws the others from the model and takes the rings from here.
PAGE_PHOTOS = [
    ("photo.webp", "face-solved-yellow.jpg", []),
    ("corners.webp", "run2-turning-position-right-and-left-corners.jpg",
     [(128, 352, 62, "Left"), (352, 372, 62, "Right")]),
    ("demo-before.webp", "start-cube-white-red-green.jpg", []),
    ("demo-after-1.webp", "result-2-orange-star-on-yellow-face.jpg", []),
    ("demo-after-2.webp", "run2-before-2-hold-white-face-in-front.jpg", []),
    ("leaves-setup.webp", "leaves-8-second-example-orange-star.jpg",
     [(119, 246, 91, "1"), (194, 690, 89, "2"), (433, 401, 79, "3")]),
    ("elevator-0.webp", "leaves-9b-example2-before-turn-blue-star-at-source.jpg", [(348, 464, 78, "")]),
    ("elevator-1.webp", "leaves-9c-example2-after-turn-white-star-at-source.jpg", [(332, 466, 62, "")]),
    ("elevator-2.webp", "leaves-9d-example2-source-twisted.jpg", [(314, 478, 30, "")]),
    ("elevator-3.webp", "leaves-9e-example2-turned-back-leaf-at-target.jpg", [(310, 534, 32, "")]),
    ("leaves-wrong-place.webp", "leaves-12-own-leaf-in-wrong-place.jpg",
     [(276, 250, 58, "A", 205, 345), (434, 288, 58, "B", 515, 362)]),
    ("round-before.webp", "leaves-11-0-before-correct-corner.jpg", [(312, 408, 52, "")]),
    ("round-after.webp", "leaves-11-7-after-down-result.jpg", [(408, 408, 56, "")]),
]


def page_photos():
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("skipped the photos (needs Pillow)")
        return
    out, photo, _ = PAGE_PHOTOS[0]                                # the only one; photo_drawn.py draws the others
    save_photo(cutout(photo), out, around(photo))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    icon()
    face()
    moves()
    page_photos()                   # the pictures of the whole puzzle: tools/polaris-cube/real3d_guide.py
