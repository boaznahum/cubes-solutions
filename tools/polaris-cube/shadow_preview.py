"""One picture for Boaz to look at before the guide changes (2026-12-29): Figure 20 with the shadow faces as in the 3x3 guide.
The cube stands as there (45 degrees round, 35.26 up), and each hidden face slides straight out of its own side: the back up to the
right, the left up to the left, the bottom straight down. The shadows are flat drawings.
python3 -B tools/polaris-cube/shadow_preview.py OUT.png [--plan]        (--plan: only the simple cube, a second)
"""
import os
import sys

out, plan_only = sys.argv[1], "--plan" in sys.argv
sys.argv = sys.argv[:1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "polaris-cube")]
import real3d_guide as T                                                                 # noqa: E402
import figures as G                                                                      # noqa: E402
from model import AXIS, CORNERS, corner, faces_of, shows, cross, step1_example, white_down     # noqa: E402
from PIL import Image, ImageDraw                                                         # noqa: E402

T.FLAT.draw, T.FLAT.COLOUR = T.draw, dict(T.R.COLOUR)
ISO = dict(front="F", top="U", yaw=45, pitch=35.26)
CAM = T.FLAT.camera("F", "U", 45, 35.26)
FAR = 3.17                                    # the middle of a shadow face from the middle of the cube, in half edges: as in the 3x3 guide
GREY, BODY, Q = (184, 182, 176), (34, 34, 34), 3
WORD = (140, 139, 134, 255)
NAME = {"back": ("B", (0.3, -1.3)), "left": ("L", (-0.3, -1.3)), "bottom": ("D", (-1.35, -0.55))}


def flat(d, at, state, f, only, polaris, far=1.0, unit=100):
    """One face as a flat drawing on its own plane; at: point of the puzzle -> pixels. far: how far out the plane is."""
    n = AXIS[f]
    a = next(v for v in AXIS.values() if sum(x * y for x, y in zip(v, n)) == 0)
    b = cross(n, a)

    def put(u, v):
        return at([far * n[i] + u * a[i] + v * b[i] for i in range(3)])
    d.polygon([put(*p) for p in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=BODY)
    colour = {}
    for c in CORNERS:
        if n in faces_of(c):
            uv = tuple(sum(x * y for x, y in zip(c, k)) for k in (a, b))
            colour[uv] = T.FLAT.COLOUR[shows(state, c, n)] if c in only else GREY
    if polaris:
        for kind, pts in G.face_parts(-50, -50, 1.0):
            pts = [(x / 50 * 0.97, -y / 50 * 0.97) for x, y in pts]
            mx, my = (sum(p[k] for p in pts) / len(pts) for k in (0, 1))
            ink = colour[(1 if mx > 0 else -1, 1 if my > 0 else -1)] if kind == "corner" else GREY
            pts = [put(*p) for p in pts]
            d.polygon(pts, fill=ink)
            d.line(pts + pts[:2], fill=BODY, width=round(0.022 * unit), joint="curve")
    else:
        for (u, v), ink in colour.items():
            lo, hi, r, pts = 0.045, 0.955, 0.12, []
            for cx, cy, t0 in ((hi - r, hi - r, 0), (lo + r, hi - r, 90), (lo + r, lo + r, 180), (hi - r, lo + r, 270)):
                pts += [(cx + r * G.math.cos(G.math.radians(t0 + t)), cy + r * G.math.sin(G.math.radians(t0 + t))) for t in range(0, 91, 10)]
            d.polygon([put(u * x, v * y) for x, y in pts], fill=ink)


def disc(d, x, y, text, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill="white", outline=G.MARK, width=max(2, round(r / 7)))
    d.text((x, y), text, fill=(22, 22, 20, 255), font=G.bold(r * 1.3), anchor="mm")


def whole(state, only, numbers, unit, words, main=None, far=FAR):
    """A cube with its three shadow faces. main: the drawing of the puzzle itself (transparent, square, half an edge = unit); else a 2x2."""
    side = round(unit * 9.6)
    big = Image.new("RGBA", (side * Q, side * Q), (0, 0, 0, 0))
    only = [corner(c) for c in only]

    def at(p):
        c = CAM @ p
        return (side / 2 + c[0] * unit) * Q, (side / 2 - c[1] * unit) * Q
    d = ImageDraw.Draw(big)
    for name, (f, _) in NAME.items():
        flat(d, at, state, f, only, main is not None, far, unit * Q)
        for c, text in numbers:
            if AXIS[f] in faces_of(corner(c)):
                n = AXIS[f]
                disc(d, *at([far * n[i] if n[i] else (0.6 if main is not None else 0.5) * corner(c)[i] for i in range(3)]), text, 0.2 * unit * Q)
    if main is None:
        for f in "UFR":
            flat(d, at, state, f, only, False, 1.0, unit * Q)
    big = big.resize((side, side), Image.LANCZOS)
    if main is not None:
        big.alpha_composite(main, ((side - main.width) // 2,) * 2)
    d = ImageDraw.Draw(big)
    for c, text in numbers:
        if any(AXIS[f] in faces_of(corner(c)) for f in "UFR"):
            x, y = (v / Q for v in at([1.0 * v for v in corner(c)]))
            disc(d, x, y, text, 0.24 * unit)
    for name, (f, (dx, dy)) in NAME.items():
        x, y = (v / Q for v in at([far * v for v in AXIS[f]]))
        d.text((x + dx * unit, y - dy * unit), name, fill=WORD, font=G.bold(words), anchor="mm")
    x, y = (v / Q for v in at((0, -1, 1)))
    d.text((x - 0.25 * unit, y + 0.42 * unit), "front", fill=WORD, font=G.bold(words), anchor="mm")
    return big.crop(big.getchannel("A").getbbox())


before, after, m, place = next(iter(step1_example()))
plan = G.titled(whole(white_down(), ("DLF", "DRF"), (("DLF", "1"), ("DRF", "2")), 150, 46), "next to 1 comes 2", 60)
rows = [[plan]]
if not plan_only:
    zoom = 0.2
    cells = []
    for s, c, axes, title in ((before, place, [("URF", "ccw" if m.endswith("'") else "cw", "")], f"before: {m}"), (after, "DRF", (), "after")):
        im = G.clear_render(s, size=750, only=("DLF", c), axes=axes, zoom=zoom, **ISO)
        cells.append(G.titled(whole(s, ("DLF", c), (("DLF", "1"), (c, "2")), 150, 46, im), title, 60))
    rows.append(cells)
gap = 60
w = max(sum(c.width for c in r) + gap * (len(r) - 1) for r in rows)
sheet = Image.new("RGBA", (w + 60, sum(max(c.height for c in r) for r in rows) + gap * (len(rows) - 1) + 60), (251, 250, 247, 255))
y = 30
for r in rows:
    x = 30 + (w - sum(c.width for c in r) - gap * (len(r) - 1)) // 2
    for c in r:
        sheet.alpha_composite(c, (x, y))
        x += c.width + gap
    y += max(c.height for c in r) + gap
sheet.convert("RGB").save(out)
print("wrote", out, sheet.size)
