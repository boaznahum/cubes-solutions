"""The 2x2 guide's pictures with Boaz's real cube (#170, #181): shape and colours from guides/2x2/look.json, drawn by cube3d.py.

The guide's own figures.py draws every picture; this only swaps how a cube is drawn. Everything that figures.py draws on
top (arrows, outlines, "front", moves) stays where it was. The black-and-white sheet and the icon are not made here.

    pip install bpy pillow numpy scikit-image      # Blender as a Python package (Python 3.13)
    python3 -B tools/2x2/real3d_guide.py [--out DIR] [--samples N] [--count] [--keep-cubes] [name.svg ...]

Run it after every change to figures.py, in place of figures.py: it writes each picture into guides/2x2/img/ (or
DIR/img/), each cube inside as a WebP picture. With names, only those are drawn, and nothing else in img/ changes.
--count: draws nothing, says how many different cubes there are to draw.
--keep-cubes: only for a change of what lies on top (arrows, outlines, words): takes each cube from the picture that is
there, in seconds; a cube may stand in another place. It stops if the number or size of the cubes changed; it can't see changed stickers.
"""
import base64
import io
import math
import os
import re
import shutil
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GUIDE = os.path.join(ROOT, "guides", "2x2")
ARGS = sys.argv[1:]
OUT, SAMPLES, NAMES, COUNT, KEEP = None, "32", [], False, False
while ARGS:
    a = ARGS.pop(0)
    if a == "--out":
        OUT = os.path.abspath(ARGS.pop(0))
    elif a == "--samples":
        SAMPLES = ARGS.pop(0)
    elif a == "--count":
        COUNT = True
    elif a == "--keep-cubes":
        KEEP = True
    else:
        NAMES.append(a)
IMG = os.path.join(OUT, "img") if OUT else os.path.join(GUIDE, "img")

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), GUIDE]
import cube3d as R  # noqa: E402
import figures as G  # noqa: E402
from PIL import Image  # noqa: E402

G.HEX.update({"yellow": "#fbe949", "white": "#f0f2f1", "blue": "#4073c3", "green": "#5fc55a", "red": "#d54145", "orange": "#ff8d46",
              "grey": "#b0afac"})         # the colours that the rendered cubes come out in, on the top
FACE_BY_HEX = {v: k for k, v in G.HEX.items()}
SS = 3                                  # picture pixels per drawing unit (sharp when zoomed or on a phone)
S0 = 50                                 # the size the cubes are drawn at (the case pictures); other sizes are scaled
HALF = 1                                # half the cube's edge


def build(fills):
    """fills: ((corner, outward direction, colour name), ...). A side that isn't named doesn't show: grey."""
    known = {(tuple(p), tuple(n)): c for p, n, c in fills}
    R.cube({p: {n: known.get((p, n), "grey") for n in G.faces_of(p)} for p in G.CORNERS})


def build_plates(fills, plates):
    """The shadow faces, with the colours on the side that faces the cube; drawn without the cube."""
    for n in plates:
        R.plate(n, {p: c for p, m, c in fills if m == n}, HALF + G.SHADOW_D)


CACHE = {}


def picture(key):
    """key -> (RGBA picture, x, y, w, h in drawing units, relative to where figures.py put the cube)."""
    fills, size, plates = key
    if (fills, plates) not in CACHE:            # the cheat sheet's copy is the same cube at another size: drawn once
        e = (-HALF - 0.05, HALF + 0.05)
        xy = [G.proj((a, b, c), 0, 0, S0) for a in e for b in e for c in e]
        for n in plates:
            ax = G.axis(n)
            far = n[ax] * (HALF + 0.15 + G.SHADOW_D)
            xy += [G.proj((a, b)[:ax] + (far,) + (a, b)[ax:], 0, 0, S0) for a in e for b in e]
        rx, ry = max(abs(x) for x, _ in xy) + 2, max(abs(y) for _, y in xy) + 2
        img = None
        if not (COUNT or KEEP):
            big = size / S0 if size > 60 else 1             # a large cube gets more points, or it is blurred on a phone
            t, frame = time.time(), (2 * max(rx, ry) / (S0 * math.sqrt(1.5)), round(2 * rx * SS * big), round(2 * ry * SS * big))
            sc = R.scene(int(SAMPLES))
            build(fills)
            R.guide_view(sc, *frame)
            img = R.rim(R.render(sc))
            if plates:
                sc = R.scene(int(SAMPLES))
                build_plates(fills, plates)
                R.guide_view(sc, *frame)
                img = Image.alpha_composite(R.rim(R.render(sc)), img)
            print(f"  drawn: {img.size}, {time.time() - t:.0f} s", flush=True)
        CACHE[fills, plates] = (img, -rx, -ry, 2 * rx, 2 * ry)
    img, *box = CACHE[fills, plates]
    return (img, *(v * size / S0 for v in box))


# ---- figures.py, with the realistic cube --------------------------------------------------------
FLAT = re.compile(r'class="body"|fill="#[0-9a-f]{6}" class="ln" stroke-width="1"/>')
ORIG_CUBE = G.cube


def cube(f, st, ox, oy, s=52, hot=(), track=(), marks=(), show=None, shadows=(), small=13):
    k = len(f.p)
    ORIG_CUBE(f, st, ox, oy, s, hot=hot, track=track, marks=marks, show=show, shadows=shadows, small=small)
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
    old = re.findall(r"<image [^>]*/>", open(os.path.join(GUIDE, "img", name)).read()) if KEEP else []
    if KEEP and len(old) != len(getattr(self, "real", [])):
        sys.exit(f"{name}: another number of cubes than before; draw it without --keep-cubes")
    for e in self.p:
        m = re.fullmatch(r"<!--REAL(\d+)-->", e)
        if not m:
            parts.append(e)
            continue
        key, x, y = self.real[int(m[1])]
        img, dx, dy, w, h = picture(key)
        if COUNT:
            continue
        box = f'<image x="{x + dx:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="{h:.1f}" '
        if KEEP:
            size = re.search(r'width="[^"]*" height="[^"]*" ', box)[0]
            if size not in old[int(m[1])]:
                sys.exit(f"{name}: a cube has another size than before; draw it without --keep-cubes")
            parts.append(box + old[int(m[1])].split(size, 1)[1])
            continue
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=94, method=6)
        parts.append(box + f'href="data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}"/>')
    DONE.add(name)
    if COUNT:
        return
    with open(os.path.join(G.OUT, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                 f'aria-label="{self.label}">{G.STYLE}' + "\n".join(parts) + "</svg>\n")
    print(f"wrote img/{name}", flush=True)


if __name__ == "__main__":
    G.cube, G.Fig.save = cube, save
    G.OUT = tempfile.mkdtemp()                            # draw elsewhere, then copy
    for fn in (lambda: G.fig_notation(2, "notation.svg"), lambda: G.fig_notation(4, "notation-wide.svg"), G.fig_goals,
               G.fig_step1, G.fig_step2, G.fig_step3, G.fig_times, G.fig_swap):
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
