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
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")
FONT = os.path.join(HERE, "..", "..", "tools", "fonts", "DejaVuSans-Bold.ttf")      # also on the computer at home
FONT_L = os.path.join(HERE, "..", "..", "tools", "fonts", "DejaVuSansMono-Bold.ttf")   # only for the move l: its l has a tail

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
    half = [(c, "half", "") for c in ("ULF", "URF", "DLF", "DRF", "ULB")]          # the corners you see well
    ims = [under_front(clear_render(START, size=1700, cube=cube, axes=half if cube else (), **view), words=62, **view) for cube in (True, False)]
    pair([titled(im, t, 88) for im, t in zip(cut(ims), ("before: the cube", "after: it turns"))], "s1-ready.webp")


def turn_and_twist():
    """img/turn.webp and twist.webp: the same corner, top front right: before, with the arrow, and half way. In the turn half the
    puzzle goes along, in the twist only the corner and its 3 leaves; what stays is pale."""
    from model import START
    view = MOVE_VIEW
    for out, way, cells in (("turn.webp", "", (dict(fade="URF"), dict(fade="URF", turning=("URF", 45)))),
                            ("twist.webp", "twist", (dict(twisting=("URF", 0)), dict(twisting=("URF", -45))))):
        ims = [under_front(clear_render(START, size=SIZE, axes=[("URF", "cw", way)], **view, **kw), words=62, **view) for kw in cells]
        pair([titled(im, t, 88) for im, t in zip(cut(ims), ("before", "half way"))], out)


def titled(im, text, size=66):
    """A drawing with words above it."""
    from PIL import Image, ImageDraw
    cell = Image.new("RGBA", (im.width, im.height + round(size * 1.6)), (0, 0, 0, 0))
    cell.alpha_composite(im, (0, round(size * 1.6)))
    write(ImageDraw.Draw(cell), im.width / 2, size * 0.7, text, size, (140, 139, 134, 255))
    return cell


def write(d, x, y, text, size, ink):
    """Bold words with their middle at x, y. The move l has a tail there: without it, it reads as a capital I or a 1, and a twist as a turn."""
    from PIL import ImageFont
    parts = [(t, ImageFont.truetype(FONT_L, round(size)) if t == "l" else bold(size)) for t in re.split(r"(?<![A-Za-z])(l)(?![A-Za-z])", text) if t]
    x -= sum(f.getlength(t) for t, f in parts) / 2
    for t, f in parts:
        d.text((x, y), t, fill=ink, font=f, anchor="lm")
        x += f.getlength(t)


EYE = dict(yaw=REAL.VIEW[0], pitch=REAL.VIEW[1])      # the one point of view of the page, view D: front, left and top are seen
# A shadow face: its middle from the middle of the cube, on the picture: (direction in degrees, how far in half edges, size). Boaz's choice "C" (2026-12-30), the same
# numbers as in the app: near the cube, and only the back one, the farthest, is smaller. They come from shadow_places.py.
PLACE = {"right": (12, 1.9, 1), "back": (126, 2.42, 0.8), "bottom": (-90, 1.88, 1)}
SHADOW = {"back": (-0.35, -1.04), "right": (0.34, 1.3), "bottom": (0.95, -0.45)}      # where the middle of its name is, from its own middle
FRONT = (1.38, -1.46)                                                  # and of the word "front": beside the cube, below the front side
PINK, CYAN, RIM_DARK = (255, 43, 214), (0, 200, 255), (26, 26, 26)     # as in the apps (apps/shared/marks.js): the piece that moves, and its place
BW = False                                                             # real3d_guide.py --bw: white pieces with the letter of their colour
PLAIN, BODY = (158, 156, 150), (34, 34, 34)                             # a surface that doesn't matter, and the lines between the pieces


def ring_keys(names):
    """("leaf", "ULB", "B") and ("star", "U") of a list -> the keys of the pieces: ("leaf", corner point, face vector), ("star", face vector)."""
    from model import AXIS, corner
    return [("leaf", corner(n[1]), AXIS[n[2]]) if n[0] == "leaf" else ("star", AXIS[n[1]]) for n in names]


def flat_face(d, at, state, n, slide=None, unit=300, plain=False, only=None, fade=None, twisting=None, outline=(), home=(), strong=False):
    """The side n of the closed cube as a flat drawing in plain colours, moved to where `slide` says: a point of the side -> its new place.
    at: point of the puzzle -> pixels. plain: an ordinary 2x2. The rest means what it does in the realistic drawing."""
    from model import AXIS, CORNERS, corner, cross, faces_of, shows
    from render import COLOUR, leaf_keys, polygons
    real = {tuple(c): REAL.COLOUR[k] for k, c in COLOUR.items()}                  # the colour of the realistic cube for each of render.py's
    slid = lambda p: at(slide(p) if slide else p)                                             # noqa: E731
    a = next(v for v in AXIS.values() if sum(x * y for x, y in zip(v, n)) == 0)
    b = cross(n, a)
    on = lambda u, v: [n[i] + u * a[i] + v * b[i] for i in range(3)]                          # noqa: E731
    d.polygon([slid(on(*q)) for q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=BODY)
    names = [corner(c) for c in only or () if isinstance(c, str) and c not in ("stars", "corners") and not c.startswith("star ")]
    stars = [AXIS[c[5:]] for c in only or () if isinstance(c, str) and c.startswith("star ")]
    keep, ringed = leaf_keys(only or ()), {k: False for k in ring_keys(() if BW else home)} | {k: True for k in ring_keys(outline)}
    half = corner(fade) if fade else None

    def ink(kind, q, colour):
        """The colour of a piece: q is its corner, its leaf key (corner, face) or its star's side."""
        colour = real.get(tuple(colour), colour)
        if only is not None and not (kind == "star" and ("stars" in only or q in stars) or kind == "corner" and ("corners" in only or q in names)
                                     or kind == "leaf" and q in keep):
            return PLAIN
        still = twisting and corner(twisting[0]) != (q if kind == "corner" else q[0] if kind == "leaf" else None)      # a twist takes the corner and its 3 leaves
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
    done, letters = set(), []
    for pts, colour, place in parts:
        q = place[1:3] if place[0] == "leaf" else place[1]
        if place in done:                                                  # the star comes in 8 parts
            continue
        done.add(place)
        x, y = (0, 0) if place[0] == "star" else middle([[sum(i * j for i, j in zip(p_, k)) for k in (a, b)] for p_ in pts])
        shape = min((f for kind, f in flat if kind == place[0]), key=lambda f: math.dist(middle(f), (x, y)))
        shape = [slid(on(*uv)) for uv in shape]
        paint = ink(place[0], q, colour)
        if BW:
            grey = paint == PLAIN
            letter = {tuple(REAL.COLOUR[f_]): t for f_, t in zip("UDFBRL", "ORYWGB")}.get(tuple(paint), "")
            d.polygon(shape, fill=(222, 220, 214) if grey else (255, 255, 255))
            if not grey and place[0] != "leaf":                              # a corner's letter near its tip
                letters.append((slid(on(*(0.74 * math.copysign(1, v) if place[0] == "corner" else 0 for v in (x, y)))), letter))
        else:
            d.polygon(shape, fill=paint)
        d.line(shape + shape[:2], fill=BODY, width=line, joint="curve")
        key = ("leaf", *q) if place[0] == "leaf" else (place[0], q)
        if key in ringed:
            rims.append((ringed[key], shape))
    for xy, letter in letters:
        d.text(xy, letter, fill=(22, 22, 20), font=bold(0.26 * unit), anchor="mm")
    for piece, shape in sorted(rims):                                      # the piece above its place
        for w, c in ((5 if strong else 4, (255, 255, 255) if piece else RIM_DARK), (3 if strong else 2, (22, 22, 20) if BW else PINK if piece else CYAN)):
            d.line(shape + shape[:2], fill=c, width=line * w, joint="curve")


def disc(d, x, y, text, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill="white", outline=MARK, width=max(2, round(r / 7)))
    d.text((x, y), text, fill=(22, 22, 20, 255), font=bold(r * 1.3), anchor="mm")


def shadows(im, state, faces, view, words=0, cube=False, hold=("F", "U"), numbers=(), far=None, plain=False, **kw):
    """The hidden faces of `faces` (SHADOW), each a flat drawing near its own side (PLACE). im: a
    drawing of clear_render, not cropped yet. far: {name: how far out}, where an arrow needs the room (default PLACE). words: how large
    their names are. kw: as for the drawing itself (only, outline, home, strong, fade, twisting). numbers: [(corner place, text)], a disc on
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
    normal = {"back": tuple(-x for x in f), "bottom": tuple(-x for x in u), "right": cross(u, f)}
    big = Image.new("RGBA", (side * q, side * q), (0, 0, 0, 0))
    d, shadows.at, shadows.pad = ImageDraw.Draw(big), {}, pad
    for name in faces:
        n, (way, out, k) = normal[name], PLACE[name]
        out = (far or {}).get(name, out)
        mid = out * math.cos(math.radians(way)) * cam[0] + out * math.sin(math.radians(way)) * cam[1]
        slide = lambda p, n=n, k=k, mid=mid: [k * (a - b) + c for a, b, c in zip(p, n, mid)]  # noqa: E731
        flat_face(d, at, state, n, slide, unit * q * k, plain, **kw)
        shadows.at[name] = tuple(v / q for v in at(mid))
        for c, text in numbers:
            if sum(x * y for x, y in zip(corner(c), n)) > 0:
                disc(d, *at(slide([a if a else (0.5 if plain else 0.62) * v for a, v in zip(n, corner(c))])), text, 0.17 * unit * q)
    big = big.resize((side, side), Image.LANCZOS)
    big.alpha_composite(im, (pad, pad))
    d = ImageDraw.Draw(big)
    for name, (x, y) in shadows.at.items() if words else ():
        dx, dy = SHADOW[name]
        d.text((x + dx * unit, y - dy * unit), name, fill=(140, 139, 134, 255), font=bold(words), anchor="mm")
    return big


def star_panel(state, top="U", back="B", size=620, only=("stars", "corners"), words=28, names=True, big=(), piece=None, place=None, badges={}):
    """The puzzle as a cube (every star can be seen), held with `top` on top and `back` at the back, in the page's point of view, with the
    hidden faces of `big` beside it; stars and corners in colour, leaves grey. names="on it": the caller writes on the faces.
    piece: the face whose star is outlined in pink; place: the face whose star's place is outlined in cyan.
    badges: {"left": "safe", "top": "yes" ...}, a badge on the star at that side.
    star_panel.spots: where the sides and the upper front corners are in the drawing."""
    from PIL import ImageDraw
    from model import OPP, AXIS, cross
    front, view = OPP[back], dict(EYE, zoom=0.22)
    rings = dict(outline=[("star", piece)] if piece else (), home=[("star", place)] if place else (), strong=True)
    main = clear_render(state, size=size, front=front, top=top, cube=True, only=only, **rings, **view)
    if names != "on it":
        under_front(main, front, top, **view, words=words)
    out = shadows(main, state, big, view, words, hold=(front, top), only=only, **rings)
    cut_ = out.getchannel("A").getbbox()
    seen = {"top": AXIS[top], "front": AXIS[front], "right": cross(AXIS[top], AXIS[front])}
    seen["left"] = [-x for x in seen["right"]]
    star_panel.spots = {n: tuple(k + shadows.pad - c for k, c in zip(on_picture(main, v, front, top, **view), cut_)) for n, v in seen.items()}
    star_panel.spots |= {n: (x - cut_[0], y - cut_[1]) for n, (x, y) in shadows.at.items()}
    out = out.crop(cut_)
    for n, kind in badges.items():
        badge(ImageDraw.Draw(out), *star_panel.spots[n], kind)
    return out


def bold(n):
    from PIL import ImageFont
    return ImageFont.truetype(FONT, round(n))


def inverse(seq):
    return " ".join(m[:-1] if m.endswith("'") else m + "'" for m in reversed(seq.split()))


def star_arrows(panel, numbers=False, first=False):
    """The way of the three stars in one run of the algorithm, as dashed arrows on the drawing just made by star_panel. first: only the one from
    the back to the top."""
    from PIL import ImageDraw
    global Z
    Z = 2.2
    at = {n: star_panel.spots[n] for n in ("top", "front", "back")}
    mid = [sum(p[i] for p in at.values()) / 3 for i in (0, 1)]
    im, m = with_margin(panel), MARGIN * Z
    for k, (a, b) in enumerate((("back", "top"), ("top", "front"), ("front", "back"))[:1 if first else 3]):
        dashed_arrow(im, at[a], at[b], mid, 0.3, INK, 34, 34)
        if numbers:                                                    # beside the middle of the bow, outside
            (ax, ay), (bx, by) = at[a], at[b]
            x, y = (ax + bx) / 2, (ay + by) / 2
            nx, ny = by - ay, ax - bx
            if (x - mid[0]) * nx + (y - mid[1]) * ny < 0:
                nx, ny = -nx, -ny
            far = 0.15 + 75 / math.hypot(nx, ny)
            ImageDraw.Draw(im).text((x + nx * far + m, y + ny * far + m), str(k + 1), fill=INK, font=bold(80), anchor="mm", stroke_width=9, stroke_fill="white")
    Z = 1
    return im.crop(im.getchannel("A").getbbox())


def badge(d, x, y, kind, r=50):
    """On a star: "safe" a small lock (it doesn't move), "yes" a green tick (in place), "no" a red cross."""
    ink = {"safe": "#1a1a1a", "yes": "#14833b", "no": "#c4161c"}[kind]
    d.ellipse((x - r - 7, y - r - 7, x + r + 7, y + r + 7), fill="white")
    d.ellipse((x - r, y - r, x + r, y + r), fill="white" if kind == "safe" else ink, outline=ink, width=7)
    if kind == "safe":
        d.arc((x - 0.3 * r, y - 0.62 * r, x + 0.3 * r, y + 0.06 * r), 180, 360, fill=ink, width=9)
        for k in (-1, 1):
            d.line((x + k * (0.3 * r - 4), y - 0.3 * r, x + k * (0.3 * r - 4), y), fill=ink, width=9)
        d.rounded_rectangle((x - 0.47 * r, y - 0.1 * r, x + 0.47 * r, y + 0.56 * r), 6, fill=ink)
    else:
        lines = [((-0.45, 0.02), (-0.12, 0.36), (0.46, -0.34))] if kind == "yes" else [((-0.36, -0.36), (0.36, 0.36)), ((-0.36, 0.36), (0.36, -0.36))]
        for line in lines:
            d.line([(x + a * r, y + b * r) for a, b in line], fill="white", width=15, joint="curve")


def step2_pictures():
    """img/s2-goal.webp: the goal of Step 2; s2-cycle.webp: where the star moves send three stars, and the three safe places;
    s2-run-1.webp, s2-run-2.webp: the ten moves, the star outlined; s2-demo.webp: the star moves on the solved puzzle; s2-check.webp:
    a star in place and one that isn't; s2-st-*: the example of model.py from start to end; s2-white-*: white opposite its own face.
    All as a cube, so that every star is seen."""
    from model import START, run, STAR_ALG, STAR_DEMO, STAR_RUN, STAR_STORY, star_example, star_places

    def save(im, name):
        im.save(os.path.join(OUT, name), quality=88)
        print("wrote", name, im.size)
    look = dict(size=1240, words=62, **HIDDEN)
    save(star_panel(START, **look), "s2-goal.webp")

    s0, s1, top, back = star_example(STAR_DEMO)[0]
    assert (top, back) == ("U", "B") and star_places(s0)["B"] == "U"
    ours = dict(look, piece="B", place="U", badges=dict(left="safe", right="safe", bottom="safe"))
    save(star_arrows(star_panel(s0, only=("star B", "star U", "star F"), **ours), True), "s2-cycle.webp")
    half = STAR_RUN[:len(STAR_RUN) // 2].strip()                          # the ten moves, the star outlined all the way
    assert STAR_RUN == f"{half} {half}"
    line = dict(only=("stars",), pieces=["star U"], hidden=("back", "right"), wide=3, last=None, home=[("star", "U")] * 5)
    middle = letter_story(s0, half, "s2-run-1.webp", **line)
    assert letter_story(middle, half, "s2-run-2.webp", first=6, **line) == s1
    pair([titled(star_arrows(star_panel(START, only=None, **look)), "before", 88), titled(star_panel(run(STAR_ALG), only=None, **look), "after", 88)], "s2-demo.webp")

    _, state, top, back = star_example(STAR_STORY)[0]                     # white is in place on top, the star in front isn't
    st = star_places(state)
    assert st[top] == top and st[OPP_OF[back]] != OPP_OF[back]
    save(star_panel(state, top, back, size=1240, words=62, badges=dict(top="yes", front="no")), "s2-check.webp")
    star_story()


OPP_OF = dict(zip("UDFBLR", "DUBFRL"))


def star_story():
    """img/s2-st-1.webp ... -9.webp: Step 2 from start to end, one picture for each moment: before the star moves, after them, held anew;
    s2-white-1.webp, -2.webp: white just opposite its own face. The locks are on the stars that the text calls safe."""
    from model import FACE, AXIS, STAR_STORY, STAR_WHITE, cross, star_example, star_places

    def one(name, state, top, back, title, safe=(), arrows=False, tick=None):
        """safe: the faces with a lock; tick: a face with a tick. The star that comes home is pink and its place cyan (arrows), or it has come (tick)."""
        front = OPP_OF[back]
        right = FACE[cross(AXIS[top], AXIS[front])]
        side = {"top": top, "front": front, "back": back, "right": right, "left": OPP_OF[right], "bottom": OPP_OF[top]}
        at, st = {f: n for n, f in side.items()}, star_places(state)
        assert all(st[f] == f for f in safe) and (tick is None or st[tick] == tick)
        rings = {}
        if arrows:
            a, b = next((side[a], side[b]) for a, b in (("back", "top"), ("front", "back")) if st[side[a]] == side[b])
            rings = dict(piece=a, place=b)
        im = star_panel(state, top, back, size=1240, words=62, badges={at[f]: "safe" for f in safe} | ({at[tick]: "yes"} if tick else {}), **rings, **HIDDEN)
        im = titled(star_arrows(im) if arrows else im, title, 88)
        im.save(os.path.join(OUT, f"s2-{name}.webp"), quality=88)
        print("wrote", f"s2-{name}.webp", im.size)

    go = "next: the star moves"
    ((s0, s1, *h1), (_, s2, *h2), (_, s3, *h3), (_, s4, *h4)), w, y = star_example(STAR_STORY), "B", "F"
    fixed = OPP_OF[h4[0]]                                                 # the one of the last four that is in place after the third time
    one("st-1", s0, *h1, go, arrows=True)
    one("st-2", s1, *h1, "after", tick=w)
    one("st-3", s1, *h2, go, safe=(w,), arrows=True)
    one("st-4", s2, *h2, "after", safe=(w,), tick=y)
    one("st-5", s2, *h3, go, safe=(w, y), arrows=True)
    one("st-6", s3, *h3, "after", safe=(w, y), tick=fixed)
    one("st-7", s3, h4[0], OPP_OF[h4[1]], "next: y2", safe=(w, y, fixed))
    one("st-8", s3, *h4, go, safe=(w, y, fixed), arrows=True)
    one("st-9", s4, *h4, "all in place")
    before, after, *hold = star_example(STAR_WHITE)[0]
    one("white-1", before, *hold, go, arrows=True)
    one("white-2", after, *hold, "after", tick=w)


def on_picture(im, v, front, top, yaw, pitch, zoom):
    """Where the point v of the puzzle is in a drawing of this view."""
    from render import camera
    x, y, _ = camera(front, top, yaw, pitch) @ v
    return im.width / 2 + x * im.width * zoom, im.height / 2 - y * im.width * zoom


def under_front(im, front, top, yaw, pitch, zoom, words=28, at=None):
    """Writes "front" beside the cube, below its front side (FRONT, or `at`), in mid grey. words: the height of the letters. On a phone 320
    wide a picture is 288 wide, and its words must be 11 there: words = 11 / 288 of the whole picture's width."""
    from PIL import ImageDraw
    unit = im.width * zoom
    ImageDraw.Draw(im).text((im.width / 2 + (at or FRONT)[0] * unit, im.height / 2 - (at or FRONT)[1] * unit), "front", fill=(140, 139, 134, 255), font=bold(words), anchor="mm")
    return im


def step3_corners():
    """img/s3-corners.webp: the hold of Step 3 and its three corners."""
    from model import START
    tags = (("ULF", "l"), ("DRF", "d"), ("URB", "B"))
    im = under_front(clear_render(START, size=1400, only=("stars",) + tuple(c for c, _ in tags), **VIEW), words=62, **VIEW)
    for c, text in tags:
        on_corner(im, c, text, 62, out=0.98)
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
    assert letter_story(before, "B l' B'", "s3-elevator.webp", "the leaf is home", ("stars",) + corners, [leaf], marks, hidden=("back", "right"), home=way_of_place(("leaf", "DRF", "R"), "B l' B'")) == START
    before = run(spelled("B d' B'"))
    assert before[("leaf", DRF, AXIS["R"])] == START[("leaf", DRF, AXIS["R"])]
    way = way_of_place(("leaf", "DRF", "F"), "B d", True)                       # it comes to the leaf, not with it
    assert way[-1] == ("leaf", "DRF", "R")
    assert letter_story(before, "B d B'", "s3-short.webp", "the leaf is right", ("stars", "DRF", "URB"), [leaf], marks[1:], hidden=("back", "right", "bottom"), home=way) == START


ROUND_VIEW = dict(front="F", top="U", yaw=-45, pitch=35.26, zoom=0.25)      # straight at the Left corner
ROUND_LETTERS, ROUND_BACK = "B l B' l B l B'", "B l' B' l' B l' B'"


def round_before(size, letters=ROUND_LETTERS):
    """The Left corner looked at straight, its three leaves outlined, with the way that `letters` sends them; and how to draw it."""
    from model import START
    places = [("leaf", "ULF", f) for f in "ULF"]
    look = dict(size=size, only=("stars", "ULF") + tuple(places), outline=places, **ROUND_VIEW)
    return round_arrows(clear_render(START, **look), ROUND_VIEW, letters), look


def step3_more():
    """The other cases of Step 3: img/s3-ready.webp: the source and the target get ready, up to where s3-elevator.webp begins;
    img/s3-elevator-2.webp: the leaf waits in the left star's gap; img/s3-short-2.webp: the right place is in the bottom star's gap;
    img/s3-hold.webp: the corner that must be unfinished is finished: another hold with the same corner at d."""
    from model import START, play, whole, corner, AXIS, DRF, GET_READY, ROTATIONS
    corners, leaf = ("ULF", "DRF", "URB"), START[("leaf", DRF, AXIS["R"])]
    marks = [("ULF", "l"), ("URB", "B"), ("DRF", "d")]
    ready = play("B l B'")
    before = play("d' l'", ready)
    assert play(GET_READY, before) == ready
    where = next(k for k, v in before.items() if v == leaf)
    assert where[1:] == (corner("ULF"), AXIS["U"])                                   # in the top star's gap: not ready
    way = next(w for f in "FRD" for w in [way_of_place(("leaf", "DRF", f), GET_READY, True)] if w[-1] == ("leaf", "DRF", "R"))
    letter_story(before, GET_READY, "s3-ready.webp", "ready", ("stars",) + corners, [leaf], marks[2:], hidden=("right", "bottom"), wide=3, home=way)
    before = play("B l' B'")
    assert before[("leaf", corner("ULF"), AXIS["L"])] == leaf
    assert letter_story(before, "B l B'", "s3-elevator-2.webp", "the leaf is home", ("stars",) + corners, [leaf], marks, hidden=("back", "right"),
                        home=way_of_place(("leaf", "DRF", "R"), "B l B'")) == START
    # the far corner: the leaf belongs at the bottom back left
    far, before = START[("leaf", corner("DLB"), AXIS["B"])], play("B' l B")
    assert before[("leaf", corner("ULF"), AXIS["F"])] == far
    assert letter_story(before, "B' l' B", "s3-far.webp", "the leaf is home", ("stars", "ULF", "DLB", "URB"), [far], marks[:2], hidden=("back", "right"),
                        home=way_of_place(("leaf", "DLB", "B"), "B' l' B")) == START
    leaf_ring()
    before = play("B d B'")
    assert before[("leaf", DRF, AXIS["R"])] == leaf
    way = way_of_place(("leaf", "DRF", "D"), "B d'", True)
    assert way[-1] == ("leaf", "DRF", "R")
    assert letter_story(before, "B d' B'", "s3-short-2.webp", "the leaf is right", ("stars", "DRF", "URB"), [leaf], marks[1:], hidden=("back", "right", "bottom"), home=way) == START
    # another hold: the same corner at d, another star in front
    other = play("B d' B'")                                  # the corner at the bottom back left is unfinished, the one at Back finished
    state = whole(other, next(r for r in ROTATIONS if r(DRF) == DRF and r(corner("URB")) == corner("DLB")))
    cells = []
    for s, c, away, title in ((state, "DLB", 1.2, "not like this"), (other, "URB", 1.35, "like this")):      # the name stands beside its corner
        own = tuple(("leaf", c, f) for f in c)
        cells.append((title, now(s, None, ("right", "bottom"), marks=((c, "finished", away), ("DRF", "d")), only=("stars", "DRF", c) + own)))
    names, ims = zip(*cells)
    pair([titled(im, t, 88) for t, im in zip(names, cut(ims))], "s3-hold.webp")


def leaf_ring():
    """img/s3-ring.webp: the three leaves that one elevator moves, with numbered arrows; here all three go home, so it fixes both corners."""
    from PIL import ImageDraw
    from model import START, play, corner, AXIS
    global Z
    letters, state = "B l' B'", play("B l B'")
    assert play(letters, state) == START
    ring = [("ULF.F", "DRF.R"), ("DRF.R", "ULF.U"), ("ULF.U", "ULF.F")]     # as in the text: the sent leaf, the one from the target, the one in the gap
    # places by the corner's own faces: the source corner is twisted once in `state`, so its leaves are right where play("l") has them
    key, own = (lambda a: ("leaf", corner(a[:3]), AXIS[a[4]])), play("l")
    assert {k for k in state if k[0] == "leaf" and state[k] != own[k]} == {key(a) for a, _ in ring}
    assert all(state[key(a)] == own[key(b)] for a, b in ring)
    places = [("leaf", *a.split(".")) for a, _ in ring]
    im = under_front(clear_render(state, size=1300, only=("stars", "ULF", "DRF", "URB", *places), outline=places, strong=True, **VIEW), words=62, **VIEW)
    spots = {a: leaf_at(a) for a, _ in ring}
    for c, text in (("ULF", "l"), ("DRF", "d"), ("URB", "B")):
        on_corner(im, c, text, 50, out=1.0 if c != "ULF" else 0.8)
    w, h = im.size
    Z = 2.2
    im = with_margin(im)
    for k, ((a, b), away, bend) in enumerate(zip(ring, ((w * 0.75, h * 0.1), (w * 0.3, h * 0.95), (w * 0.9, h * 0.5)), (0.22, 0.22, 0.5))):
        im = dashed_arrow(im, spots[a], spots[b], away, bend, INK, 24, 6)
        (x0, y0), (x1, y1) = spots[a], spots[b]
        n = math.hypot(x1 - x0, y1 - y0)
        px, py = (y1 - y0) / n, (x0 - x1) / n
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        if (mx - away[0]) * px + (my - away[1]) * py < 0:
            px, py = -px, -py
        out = n * bend / 2 + 44
        ImageDraw.Draw(im).text((mx + px * out + MARGIN * Z, my + py * out + MARGIN * Z), str(k + 1), fill=INK, font=bold(72), anchor="mm", stroke_width=8, stroke_fill="white")
    Z = 1
    im.crop(im.getchannel("A").getbbox()).save(os.path.join(OUT, "s3-ring.webp"), quality=88)
    print("wrote s3-ring.webp")


def the_end():
    """img/s4-close.webp: the last half click, from the turning position to the cube; img/s4-wrong.webp: a corner that closed with the wrong
    colours, and one more click."""
    from model import START, play
    back = [(c, "halfback", "") for c in ("ULF", "URF", "DLF", "DRF", "ULB")]
    ims = [under_front(clear_render(START, size=1700, cube=cube, axes=() if cube else back, **VIEW), words=62, **VIEW) for cube in (False, True)]
    pair([titled(im, t, 88) for im, t in zip(cut(ims), ("before", "after: solved"))], "s4-close.webp")
    ims = [under_front(clear_render(s, size=SIZE, cube=True, axes=axes, **MOVE_VIEW), words=62, **MOVE_VIEW)
           for s, axes in ((play("l'"), [("ULF", "cw", "twist")]), (START, ()))]
    pair([titled(im, t, 88) for im, t in zip(cut(ims), ("before", "after: solved"))], "s4-wrong.webp")


def step3_round():
    """img/s3-round.webp and, for the other way round, s3-round-2.webp: the sequence for the last corners on the solved puzzle, looked at straight on the Left corner, with its three
    leaves outlined: before, with their way as arrows, and after."""
    from model import START, play, corner
    names = {ROUND_LETTERS: "s3-round.webp", ROUND_BACK: "s3-round-2.webp"}
    ours = lambda t: sorted(v for k, v in t.items() if k[0] == "leaf" and k[1] == corner("ULF"))      # noqa: E731
    for letters, name in names.items():
        after = play(letters)
        assert ours(after) == ours(START)
        before, look = round_before(2200, letters)
        pair([titled(round_cut(before, 0.21), "before", 88), titled(round_cut(with_margin(clear_render(after, **look)), 0.21), "after", 88)], name)


def step3_goal():
    """img/s3-goal.webp: the goal of Step 3, every leaf home: the solved puzzle, all in colour, drawn as a cube like
    the Step 2 pictures, with the back face floating."""
    try:
        import PIL                                                  # noqa: F401
        from model import START
    except ImportError:
        print("skipped s3-goal.webp (needs numpy and Pillow)")
        return
    star_panel(START, size=1240, words=62, only=None, **HIDDEN).save(os.path.join(OUT, "s3-goal.webp"), quality=88)
    print("wrote s3-goal.webp")


# ---- The letters (#217): how the page writes the moves -------------------------
VIEW = dict(front="F", top="U", zoom=0.23, **EYE)                       # one point of view for the whole page (Boaz, 2026-12-29)
MOVE_VIEW = dict(VIEW, zoom=0.178)                                      # further away: room for the axis and the ring of a move
HIDDEN = dict(big=("back", "right", "bottom"))                         # all three hidden faces
SIZE = 1600                                                            # a drawing of a move: 3 points for each one of its width on a phone


def on_corner(im, name, text, r, out=0.92, view=None):
    """A white disc with a letter on a corner, on a drawing of clear_render."""
    from PIL import ImageDraw
    from model import corner
    x, y = on_picture(im, [out * q for q in corner(name)], **(view or VIEW))
    d = ImageDraw.Draw(im)
    half = r + (0.55 * r * (len(text) - 1) if len(text) > 1 else 0)
    assert half < x < im.width - half and r < y < im.height - r, f"{text} is cut off at the edge"
    d.rounded_rectangle([x - half, y - r, x + half, y + r], r, fill="white", outline=MARK, width=max(4, round(r / 8)))
    write(d, x, y, text, r * 1.25, (22, 22, 20, 255))


def notation_front():
    """img/n-front.webp: which side is the front, the names of all six sides, the hidden ones floating."""
    from PIL import ImageDraw
    from model import START
    words = 56
    im = star_panel(START, size=1240, only=None, words=words, names="on it", **HIDDEN)
    d = ImageDraw.Draw(im)
    for n in ("top", "front", "left"):
        d.text(star_panel.spots[n], n, fill="white", font=bold(66), anchor="mm", stroke_width=9, stroke_fill=(22, 22, 20))
    im.save(os.path.join(OUT, "n-front.webp"), quality=88)
    print("wrote n-front.webp", im.size)


def notation_hold():
    """img/n-hold.webp: the front in the turning position, only the front star in colour; img/n-corners.webp: the four
    corners of the moves with their names."""
    from model import START
    im = under_front(clear_render(START, size=SIZE, only=("star F",), **VIEW), words=55, **VIEW)
    im.crop(im.getchannel("A").getbbox()).save(os.path.join(OUT, "n-hold.webp"), quality=88)
    im = under_front(clear_render(START, size=SIZE, only=("ULF", "URF", "URB", "DRF"), **VIEW), words=52, **VIEW)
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


OUTER = {"right": 2.65, "back": 2.7, "bottom": 2.4}                   # a shadow face further out: the arrow of a move stands before it
HIDDEN_OF = {"R": ("right",), "L": (), "l": (), "B": ("back", "right"), "d": ("right", "bottom"), "y": ("back", "right")}
BEFORE = {"R": ("right",), "d": ("right", "bottom"), "y": ("back",)}      # ... and which ones
FRONT_D = (0.5, -1.58)                                                # the word "front" where the arrow of d stands at its place


def far_for(letters):
    return {f: OUTER[f] for m in letters for f in BEFORE.get(m[0], ())}


def arrow_of(m):
    """The arrow of a letter, for `axes` of a drawing: (corner, way, wide)."""
    from model import LETTERS
    return ("y" if m[0] == "y" else LETTERS[m[0]].upper(), "ccw" if m.endswith("'") else "cw", "twist" if m[0].islower() and m[0] != "y" else "")


def now(state, m=None, hidden=(), numbers=(), marks=(), words=62, far=None, **kw):
    """The puzzle as the reader holds it now, with the arrow of the next move `m`; not cropped. numbers: [(corner place, text)], also on
    the shadow faces; marks: only on the puzzle, [(corner place, text)] or with how far out from the middle it stands (0.98)."""
    far = far or (far_for([m]) if m else {})
    im = under_front(clear_render(state, size=SIZE, axes=[arrow_of(m)] if m else (), **MOVE_VIEW, **kw), words=words, at=FRONT_D if "bottom" in far else None, **MOVE_VIEW)
    for c, text in numbers:                                                # a little further out and smaller: the colours of the corner show
        if c != "DRB":                                                     # the one corner that can't be seen
            on_corner(im, c, text, 58, out=1.08, view=MOVE_VIEW)
    for c, text, *out in marks:
        on_corner(im, c, text, 74 if len(text) < 3 else 48, out=(out or [0.98])[0], view=MOVE_VIEW)
    return shadows(im, state, hidden, MOVE_VIEW, words, numbers=numbers, far=far, **kw)


def cut(ims):
    """All of the same width, each as high as it needs."""
    boxes = [im.getchannel("A").getbbox() for im in ims]
    x0, x1 = min(b[0] for b in boxes), max(b[2] for b in boxes)
    return [im.crop((x0, b[1], x1, b[3])) for im, b in zip(ims, boxes)]


def pair(cells, out):
    """Two drawings: one below the other for a phone (Boaz, 2026-12-30: side by side they are too small on an iPhone), side by side for
    a computer (NAME-wide.webp)."""
    side_by_side(cells, out.replace(".webp", "-wide.webp"), 90)
    below(cells, out, 60)


MOVES = {"R": "right", "R'": "right-p", "L": "left", "L'": "left-p", "B": "back", "B'": "back-p", "l": "twist-left", "l'": "twist-left-p",
         "d": "twist-down", "d'": "twist-down-p", "y": "whole", "y2": "whole-2"}


def what_moves(m):
    """The part of the puzzle that a letter takes along, for the drawing: the rest is pale."""
    c = arrow_of(m)[0]
    return {} if c == "y" else dict(fade=c) if m[0].isupper() else dict(twisting=(c, 0))


def move_pictures():
    """img/m-*.webp: every move of the page, before with its arrow and after (Boaz, 2026-12-30: "reader need to know before and after");
    img/n-L-l.webp: the same letter as a turn and as a twist."""
    from model import START, play
    for m, name in MOVES.items():
        hidden, far = HIDDEN_OF[m[0]], far_for([m])
        ims = cut([now(START, m, hidden, **what_moves(m)), now(play(m), None, hidden, far=far, **what_moves(m))])
        pair([titled(im, t, 88) for im, t in zip(ims, (f"before {m}", f"after {m}"))], f"m-{name}.webp")
    pair([titled(im, m, 110) for m, im in zip("Ll", cut([now(START, m, (), **what_moves(m)) for m in "Ll"]))], "n-L-l.webp")


def way_of_place(place, letters, twists=False):
    """[place, where it is after the first letter, ...]: a gap goes along with its star; with `twists` also with its corner when that is twisted."""
    from model import START, play, cname, corner, AXIS, FACE
    way = [place]
    for m in letters.split():
        c, f = corner(place[1]), AXIS[place[2]]
        if m[0].isupper() or twists:
            _, c, f = next(k for k, v in play(m).items() if v == START[("leaf", c, f)])
        place = ("leaf", cname(c), FACE[f])
        way.append(place)
    return way


def letter_story(start, letters, out, last, only, pieces=(), marks=(), hidden=(), wide=2, home=None, first=1):
    """The puzzle before each move of `letters`, with the arrow of that move, and once after the last (last: its title; None:
    not). pieces: these leaves or stars in colour with an outline, home: for each drawing the place to outline; first: the number of the first move; marks: [(corner, text)] on the first drawing. NAME.webp has them one below the other, NAME-wide.webp for a
    computer `wide` in a row."""
    from PIL import Image
    from model import play, cname, FACE
    moves, cells, s = letters.split(), [], start
    for m in moves + [None] * (last is not None):
        places = [("leaf", cname(k[1]), FACE[k[2]]) if k[0] == "leaf" else ("star", FACE[k[0]]) for k, v in s.items() if v in pieces]
        to = [p for p in home[len(cells):len(cells) + 1] if p not in places] if home else []
        im = now(s, m, hidden, marks=marks if s is start else (), far=far_for(moves), only=tuple(only) + tuple(places), outline=places, home=to, strong=True)
        cells.append((f"{len(cells) + first}: {m}" if m else last, im))
        s = play(m, s) if m else s
    names, ims = zip(*cells)
    cells = [titled(im, t, 88) for t, im in zip(names, cut(ims))]
    below(cells, out, 60)
    rows = [cells[i:i + wide] for i in range(0, len(cells), wide)]
    gap, w, h = 60, cells[0].width, [max(c.height for c in r) for r in rows]
    sheet = Image.new("RGBA", (wide * w + (wide - 1) * gap, sum(h) + gap * (len(rows) - 1)), (0, 0, 0, 0))
    for k, r in enumerate(rows):
        for i, c in enumerate(r):                                                      # a last row that isn't full stands in the middle
            sheet.alpha_composite(c, (i * (w + gap) + (wide - len(r)) * (w + gap) // 2, sum(h[:k]) + k * gap))
    sheet.save(os.path.join(OUT, out.replace(".webp", "-wide.webp")), quality=88)
    return s


def notation_read():
    """img/n-read.webp: R' L R L' letter by letter on the solved puzzle, only the stars in colour."""
    from model import START, star_moves, STARS_IN_LETTERS
    s = letter_story(START, STARS_IN_LETTERS, "n-read.webp", "after", ("stars",), hidden=("back", "right"), wide=3)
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
    for f in "UFL":
        flat_face(ImageDraw.Draw(im), at, state, AXIS[f], plain=True, only=only)
    im = im.resize((size, size), Image.LANCZOS)
    if words:
        under_front(im, "F", "U", **view, words=words)
    for c, text in numbers:
        if c != "DRB":                                       # the one corner that can't be seen
            on_corner(im, c, text, 0.052 * size, out=1.0, view=dict(front="F", top="U", **view))
    out = shadows(im, state, HIDDEN["big"], view, words, numbers=numbers, plain=True, only=only)
    return out.crop(out.getchannel("A").getbbox())


def step1_simple():
    """img/s1-simple.webp: an ordinary 2x2, white at the bottom, its hidden faces floating; img/s1-eight.webp: the Polaris with only its
    8 corners in colour, and that 2x2; img/s1-next.webp, s1-map-3.webp, s1-map-4.webp: on the 2x2 the corners that are done and the next one,
    held as in the example of Step 1."""
    from model import white_down, play
    s = white_down()
    simple_cube(s, 1200, words=62).save(os.path.join(OUT, "s1-simple.webp"), quality=90)
    pair([titled(star_panel(s, size=1200, only=("corners",), words=62, **HIDDEN), "Polaris", 88), titled(simple_cube(s, 1200, words=62), "simple cube", 88)],
         "s1-eight.webp")
    done = ("DLF", "DLB", "DRB")
    for k, out in ((1, "s1-next.webp"), (2, "s1-map-3.webp"), (3, "s1-map-4.webp")):
        at = [(c, str(k - i)) for i, c in enumerate(done[:k])] + [("DRF", str(k + 1))]
        simple_cube(s, 1200, only=[c for c, _ in at], numbers=at, words=62).save(os.path.join(OUT, out), quality=90)
        s = play("y", s)
    print("wrote s1-simple.webp, s1-next.webp, s1-map-3.webp, s1-map-4.webp")


def step1_case_pictures():
    """The other cases of Step 1: img/s1-already.webp: all corners in place, some twisted where they sit; img/s1-down.webp: the next corner is
    at Down already; img/s1-twisted.webp: a corner that came in with its white to the side."""
    from model import white_down, play, home_or_none, step1_chain, STAR_RUN
    s = play("l d' " + STAR_RUN, white_down())
    s = play("y2 l' y2", s)
    assert home_or_none(s)

    def save(im, name, title=None):
        im = im.crop(im.getchannel("A").getbbox())
        im = titled(im, title, 88) if title else im
        im.save(os.path.join(OUT, name), quality=88)
        print("wrote", name, im.size)
    save(now(s, None, HIDDEN["big"], only=("corners",)), "s1-already.webp")
    chain = step1_chain()
    at = [("DLF", "2"), ("DRF", "3"), ("DLB", "1")]
    save(now(chain[4][0], "y", HIDDEN["big"], numbers=at, only=tuple(c for c, _ in at)), "s1-down.webp", "next: y")
    at = [("DLF", "1"), ("DRF", "2")]
    save(now(play("d'", chain[2][0]), None, ("right", "bottom"), numbers=at, only=tuple(c for c, _ in at)), "s1-twisted.webp")


def corner_sides(place):
    """The sides that a corner place touches: "DRF" -> {"D", "R", "F"}."""
    from model import FACE, corner, faces_of
    return {FACE[f] for f in faces_of(corner(place))}


def step1_example_pictures():
    """img/s1-ex-1.webp ... s1-ex-7.webp: the example of Step 1, one picture for each moment, with the arrow of the next move: what is after
    one move is before the next (Boaz, 2026-12-30). The corners have the numbers of the simple cube. img/s1-hid-1.webp ... s1-hid-5.webp:
    the same for the special case, corner 2 at the bottom back left ("I want to see to see examples, not just text"). A hidden face is there only when one of the numbered corners has a side on it: so the
    puzzle is as large as a phone allows."""
    from model import step1_chain, step1_hidden, white_down, piece_at, corner, cname, CORNERS
    solved = white_down()
    number = {piece_at(solved, corner(c)): str(i + 1) for i, c in enumerate(("DLF", "DRF", "DRB", "DLB"))}
    known = (1, 2, 2, 3, 3, 4, 4)                                       # the corners that count so far: a new one after each y
    for name, i, s, m, n in [("ex", i, *x, known[i]) for i, x in enumerate(step1_chain())] + [("hid", i, *x, 2) for i, x in enumerate(step1_hidden())]:
        at = sorted(((cname(c), number[piece_at(s, c)]) for c in CORNERS if piece_at(s, c) in number), key=lambda q: q[1])[:n]
        shown = [f for f, v in (("back", "B"), ("right", "R"), ("bottom", "D")) if any(v in corner_sides(c) for c, _ in at)]
        im = now(s, m, shown, numbers=at, only=tuple(c for c, _ in at))
        im = im.crop(im.getchannel("A").getbbox())
        titled(im, f"next: {m}" if m else "done", 88).save(os.path.join(OUT, f"s1-{name}-{i + 1}.webp"), quality=88)
        print("wrote", f"s1-{name}-{i + 1}.webp", im.size, at)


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


def leaf_at(name):
    """Where the leaf place "DLF.F" is in the realistic cube's last drawing."""
    import render
    from model import corner, AXIS
    c, f = name.split(".")
    return render.draw.spots[("leaf", corner(c), AXIS[f])][:2]


def round_arrows(im, view, letters):
    """The way of the three leaves in `letters`, on the drawing just made; -> the drawing with its margin."""
    from model import corner, LETTER_LEAVES
    mid = on_picture(im, corner("ULF"), **view)
    im = with_margin(im)
    for to, frm in LETTER_LEAVES[letters].items():
        dashed_arrow(im, leaf_at(frm), leaf_at(to), mid, 0.62, INK, 30, 26)
    return im


def sheet_pictures():
    """img/sheet-*.webp for the cheat sheets, in the page's one point of view and with its letters: the hold with the four corners, and one
    "before" for each sequence, with dashed arrows for what it moves. real3d_guide.py also draws them in black and white. Every state
    comes from the model's own sequence."""
    from model import START, run, play, corner, STAR_ALG, LETTER_LEAVES
    global Z

    def save(im, name):
        im.crop(im.getchannel("A").getbbox()).save(os.path.join(OUT, name), quality=88)
        print("wrote", name)
    corners = {"ULF": "Left", "URF": "Right", "URB": "Back", "DRF": "Down"}
    im = under_front(clear_render(START, size=1300, only=("stars",) + tuple(corners), **VIEW), words=62, **VIEW)
    for c, text in corners.items():
        on_corner(im, c, text, 50)
    save(im, "sheet-hold.webp")
    # the star algorithm: three wrong, two of them opposite, all home after it
    before = run(inverse(STAR_ALG))
    assert run(STAR_ALG, before) == START
    save(star_arrows(star_panel(before, size=1240, words=62, big=("back",), piece="B", place="U")), "sheet-stars.webp")

    def leaf_picture(letters, undo, frm, to, marks, out):
        """Before `letters`, a leaf at `frm` that belongs at `to`; undo: the sequence that makes this state from the solved puzzle."""
        global Z
        state, place = play(undo), ("leaf",) + tuple(frm.split("."))
        assert play(letters, state) == START
        assert frm[:3] == to[:3] or LETTER_LEAVES[letters][to] == frm          # at its own corner: check_letters of model.py
        look = dict(only=("stars",) + tuple(marks) + (place,), outline=[place], home=[("leaf",) + tuple(to.split("."))], strong=True)
        im = under_front(clear_render(state, size=1300, **VIEW, **look), words=62, **VIEW)
        a, b = leaf_at(frm), leaf_at(to)
        for c, text in marks.items():
            on_corner(im, c, text, 50)
        Z = 2.2
        im = dashed_arrow(with_margin(im), a, b, (im.width * 0.75, im.height * 0.25), 0.25, INK, 24, 6)
        Z = 1
        save(im, out)
    leaf_picture("B l' B'", "B l B'", "ULF.F", "DRF.R", {"ULF": "l", "DRF": "d", "URB": "B"}, "sheet-elevator.webp")
    leaf_picture("B d B'", "B d' B'", "DRF.R", "DRF.F", {"DRF": "d", "URB": "B"}, "sheet-short.webp")
    save(round_cut(round_before(1300)[0], 0.21), "sheet-round.webp")          # only the corner and its leaves, close by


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
    page_photos()                   # the pictures of the whole puzzle: tools/polaris-cube/real3d_guide.py
