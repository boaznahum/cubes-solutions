"""The 2x2 guide's pictures with realistic cubes (Boaz, 2026-12-27, #170), in the look of the realistic 3x3.

The guide's own figures.py draws every picture; this only swaps how a cube is drawn, as tools/beginner-3x3/real3d_guide.py
does it, and takes the plastic, stickers, colours, lights and camera from there: both guides look alike. Everything that
figures.py draws on top (arrows, outlines, "front", moves) stays where it was. The views from above stay flat, in the
colours of the rendered cubes. The black-and-white sheet and the icon don't change.

    pip install bpy pillow             # Blender as a Python package (Python 3.13)
    python3 -B tools/2x2/real3d_guide.py [--out DIR] [--samples N] [--count] [name.svg ...]

Run it after every change to figures.py, in place of figures.py: it writes each picture into guides/2x2/img/ (or
DIR/img/), each cube inside as a WebP picture. With names, only those are drawn, and nothing else in img/ changes.
--count: draws nothing, says how many different cubes there are to draw.
"""
import base64
import io
import os
import re
import shutil
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GUIDE = os.path.join(ROOT, "guides", "2x2")
ARGS = sys.argv[1:]
OUT, SAMPLES, NAMES, COUNT = None, "32", [], False
while ARGS:
    a = ARGS.pop(0)
    if a == "--out":
        OUT = os.path.abspath(ARGS.pop(0))
    elif a == "--samples":
        SAMPLES = ARGS.pop(0)
    elif a == "--count":
        COUNT = True
    else:
        NAMES.append(a)
IMG = os.path.join(OUT, "img") if OUT else os.path.join(GUIDE, "img")

# The 3x3's drawing first, with its own model.py and figures.py; then those two of the 2x2, which have the same names.
sys.path.insert(0, os.path.join(ROOT, "tools", "beginner-3x3"))
sys.argv = [sys.argv[0], "--samples", SAMPLES, "--out", tempfile.mkdtemp()]        # it makes an img/ folder: not in the guide
import real3d_guide as R  # noqa: E402
shutil.rmtree(R.OUT)
for name in ("model", "figures"):
    del sys.modules[name]
sys.path.insert(0, GUIDE)
import figures as G  # noqa: E402
from PIL import Image  # noqa: E402

ICON_HEX = dict(G.HEX)
G.HEX.update(R.G.HEX)                   # the colours that the rendered cubes come out in
FACE_BY_HEX = {v: k for k, v in G.HEX.items()}
SS = R.SS
S0 = 50                                 # the size the cubes are drawn at (the case pictures); other sizes are scaled
HALF = 1                                # half the cube's edge; a corner's edge is 1, as a piece's in the 3x3


def paint():
    mm = {c: R.material(c, h, 0.35 if c != "grey" else 0.5, 0.2) for c, h in R.PLASTIC.items()}
    return R.material("body", R.BODY, 0.3, 0.15), mm


def build(fills):
    body, mm = paint()
    R.rounded([-HALF + 0.05] * 3, [HALF - 0.05] * 3, body, 0.1)     # the core, so no light shows through the gaps
    for p in G.CORNERS:
        R.rounded([c / 2 - R.CUBIE for c in p], [c / 2 + R.CUBIE for c in p], body, 0.08)
    for p, n, c in fills:
        R.sticker([k / 2 for k in p], n, mm[c])


def build_plates(fills, plates):
    """The shadow faces: a black plate each, its stickers on the side that faces the cube; drawn without the cube."""
    body, mm = paint()
    for n in plates:
        ax, out = G.axis(n), HALF + G.SHADOW_D
        lo, hi = [-HALF + 0.015] * 3, [HALF - 0.015] * 3
        lo[ax], hi[ax] = sorted((n[ax] * out, n[ax] * (out + 0.12)))
        R.rounded(lo, hi, body, 0.05)
        for p, m, c in fills:
            if m == n:
                q = [k / 2 for k in p]
                q[ax] = n[ax] * (out + 0.48)
                R.sticker(q, tuple(-k for k in n), mm[c])


CACHE = {}


def picture(key):
    """key -> (RGBA picture, x, y, w, h in drawing units, relative to where figures.py put the cube)."""
    fills, size, plates = key
    if (fills, plates) not in CACHE:            # the cheat sheet's copy is the same cube at another size: drawn once
        e = (-HALF - 0.1, HALF + 0.1)
        xy = [G.proj((a, b, c), 0, 0, S0) for a in e for b in e for c in e]
        for n in plates:
            ax = G.axis(n)
            far = n[ax] * (HALF + 0.15 + G.SHADOW_D)
            xy += [G.proj((a, b)[:ax] + (far,) + (a, b)[ax:], 0, 0, S0) for a in e for b in e]
        rx, ry = max(abs(x) for x, _ in xy) + 2, max(abs(y) for _, y in xy) + 2
        img = None
        if not COUNT:
            t, frame = time.time(), (2 * max(rx, ry) / (S0 * R.K3), round(2 * rx * SS), round(2 * ry * SS))
            R.setup(*frame)
            build(fills)
            img = R.draw()
            if plates:
                R.setup(*frame)
                build_plates(fills, plates)
                img = Image.alpha_composite(R.draw(), img)
            print(f"  drawn: {img.size}, {time.time() - t:.0f} s", flush=True)
        CACHE[fills, plates] = (img, -rx, -ry, 2 * rx, 2 * ry)
    img, *box = CACHE[fills, plates]
    return (img, *(v * size / S0 for v in box))


# ---- figures.py, with the realistic cube --------------------------------------------------------
FLAT = re.compile(r'class="body"|fill="#[0-9a-f]{6}" class="ln" stroke-width="1"/>')
ORIG_CUBE = G.cube


def cube(f, st, ox, oy, s=52, hot=(), track=(), marks=(), show=None, shadows=()):
    k = len(f.p)
    ORIG_CUBE(f, st, ox, oy, s, hot=hot, track=track, marks=marks, show=show, shadows=shadows)
    f.p[k:] = [e for e in f.p[k:] if not FLAT.search(e)]            # the flat body and stickers go; outlines and words stay
    seen = list(G.VIEW) + [G.HIDDEN[name] for name in shadows]      # only what shows, so that equal pictures are drawn once
    fills = tuple((p, n, FACE_BY_HEX[G.fill(st, p, n, show)]) for p in G.CORNERS for n in G.faces_of(p) if n in seen)
    if not hasattr(f, "real"):
        f.real = []
    f.real.append(((fills, s, tuple(G.HIDDEN[name] for name in shadows)), ox, oy))
    f.p.insert(k, f"<!--REAL{len(f.real) - 1}-->")


DONE = set()


def save(self, name):
    if NAMES and name not in NAMES:
        return
    parts = []
    for e in self.p:
        m = re.fullmatch(r"<!--REAL(\d+)-->", e)
        if not m:
            parts.append(e)
            continue
        key, x, y = self.real[int(m[1])]
        img, dx, dy, w, h = picture(key)
        if COUNT:
            continue
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=88, method=6)
        parts.append(f'<image x="{x + dx:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="{h:.1f}" '
                     f'href="data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}"/>')
    DONE.add(name)
    if COUNT:
        return
    with open(os.path.join(G.OUT, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                 f'aria-label="{self.label}">{G.STYLE}' + "\n".join(parts) + "</svg>\n")
    print(f"wrote img/{name}", flush=True)


if __name__ == "__main__":
    G.cube, G.Fig.save = cube, save
    R.G.OUT = G.OUT = tempfile.mkdtemp()                            # draw elsewhere, then copy
    for fn in (lambda: G.fig_notation(2, "notation.svg"), lambda: G.fig_notation(4, "notation-wide.svg"), G.fig_goals,
               G.fig_step1, G.fig_step2, G.fig_step3):
        fn()
    if COUNT:
        print(f"{len(DONE)} pictures, {len(CACHE)} different cubes to draw, {sum(bool(p) for _, p in CACHE)} of them with shadow faces")
    else:
        os.makedirs(IMG, exist_ok=True)
        for name in os.listdir(G.OUT):
            shutil.copy(os.path.join(G.OUT, name), os.path.join(IMG, name))
    shutil.rmtree(G.OUT)
    if set(NAMES) - DONE:
        sys.exit(f"not drawn: {sorted(set(NAMES) - DONE)}")
