"""The 3x3 beginner guide's pictures with Boaz's real GAN cube (#185): shape and colours from guides/beginner-3x3/look.json,
drawn by cube3d.py. (Until 2026-12-27 a black cube with stickers: black_cube.py, still used by the test photos.)

The guide's own figures.py draws every picture; this only swaps how a cube is drawn. The camera is orthographic and looks
along the guide's own (1, 1, 1) direction at the same scale, so everything figures.py draws on top (arrows, outlines,
"front", the moves) stays where it was. The flat top views (figures.top) stay flat, in the colours the rendered cubes
come out in.

    pip install bpy pillow numpy scikit-image      # Blender as a Python package (Python 3.13)
    python3 -B tools/beginner-3x3/real3d_guide.py [--out DIR] [--samples N] [--count] [--part K/N] [--store DIR] [name.svg ...]

Run it after every change to figures.py or look.json, in place of figures.py: it writes each picture into
guides/beginner-3x3/img/ (or DIR/img/), each cube inside as a WebP picture. With names, only those pictures are drawn
and nothing else in img/ changes. --count: draws nothing, says how many cubes there are to draw. --part 0/4: only a
quarter of the pictures; run 0/4 to 3/4 side by side. --store: a folder that keeps every drawn cube, so that a second
run, or a change of arrows and words only, doesn't draw it again (a change of the look or the samples does).
--keep: only arrows, outlines or words changed: the cubes are taken from the pictures that are there (seconds, no Blender
drawing). It stops if a cube has another place or size than there; it can't see that a cube has other colours.
"""
import base64
import hashlib
import io
import math
import os
import re
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "beginner-3x3")
ARGS = sys.argv[1:]
OUT, SAMPLES, NAMES, COUNT, PART, STORE, KEEP = None, 32, [], False, (0, 1), None, False
while ARGS:
    a = ARGS.pop(0)
    if a == "--out":
        OUT = os.path.abspath(ARGS.pop(0))
    elif a == "--samples":
        SAMPLES = int(ARGS.pop(0))
    elif a == "--count":
        COUNT = True
    elif a == "--keep":
        KEEP = True
    elif a == "--store":
        STORE = os.path.abspath(ARGS.pop(0))
        os.makedirs(STORE, exist_ok=True)
    elif a == "--part":
        PART = tuple(map(int, ARGS.pop(0).split("/")))
    else:
        NAMES.append(a)
IMG = os.path.join(OUT or GUIDE, "img")

sys.path[:0] = [HERE, GUIDE]
import model as M  # noqa: E402
import figures as G  # noqa: E402
import cube3d as C  # noqa: E402
from PIL import Image  # noqa: E402

# The flat top views get the colours the rendered cubes come out in on the top, so one page has one set of colours.
ICON_HEX = dict(G.HEX)
G.HEX.update({"yellow": "#efed45", "white": "#f3f3f1", "blue": "#4769c0", "green": "#51ba4e",
              "red": "#d54545", "orange": "#ff7e4a", "grey": "#b0b0ad"})        # from top_colours.py
FACE_BY_HEX = {v: k for k, v in G.HEX.items()}
SS = 3                    # picture pixels per drawing unit (sharp when zoomed or on a phone)
FINER = {"twist-mess.svg": 5, "times-twist.svg": 4, **{f"{n}-goal.svg": 4 for n in ("cross", "corners", "middle", "yellow-cross", "places", "twist")}}
#                           shown larger on the page: more pixels, until tools/pictures-sharp.cjs finds nothing
S0 = 36                   # the size the cubes are drawn at (the guide's case pictures); other sizes are scaled
CACHE = {}


def kept(key, frame):
    """Where the drawing of this cube lies in the store: its name knows the cube, the size, the look and the drawing code."""
    code = open(C.__file__).read() + open(C.B.__file__).read()
    return os.path.join(STORE, hashlib.sha1(repr((key, frame, SAMPLES, C.LOOK, code)).encode()).hexdigest()[:16] + ".png")


def shoot(fill, frame, ss):
    sc = C.B.scene(SAMPLES)
    fill()
    C.B.guide_view(sc, *frame)
    return C.B.rim(C.B.render(sc), round(2 * ss / SS))


def picture(key, ss=SS):
    """key -> (RGBA picture, x, y, w, h in drawing units, relative to where figures.py put the cube)."""
    fills, size, plates = key
    if (fills, plates, ss) not in CACHE:            # the cheat sheet's copy is the same cube at another size: drawn once
        e = (-1.55, 1.55)
        xy = [G.proj((a, b, c), 0, 0, S0) for a in e for b in e for c in e]
        for n in plates:
            ax = C.B.axis_of(n)
            far = n[ax] * (1.65 + G.SHADOW_D)
            xy += [G.proj((a, b)[:ax] + (far,) + (a, b)[ax:], 0, 0, S0) for a in e for b in e]
        rx, ry = max(abs(x) for x, _ in xy) + 2, max(abs(y) for _, y in xy) + 2
        img = None
        if not (COUNT or KEEP):
            t, frame = time.time(), (2 * max(rx, ry) / (S0 * math.sqrt(1.5)), round(2 * rx * ss), round(2 * ry * ss))
            path = STORE and kept((fills, plates), frame)
            if path and os.path.exists(path):
                img = Image.open(path).convert("RGBA")
        if not (COUNT or KEEP) and not img:
            sides = {p: {n: "grey" for n in M.normals(p)} for p in C.PIECES}        # a side that isn't in fills doesn't show
            for p, n, c in fills:
                sides[p][n] = c
            img = shoot(lambda: C.cube(sides), frame, ss)
            if plates:                          # drawn without the cube, which would put them in its shadow
                back = shoot(lambda: [C.plate(n, {p: c for p, m, c in fills if m == n}, 1.5 + G.SHADOW_D) for n in plates], frame, ss)
                back.alpha_composite(img)
                img = back
            if path:
                img.save(f"{path}.{os.getpid()}.png")           # other parts read here too: never half a file
                os.replace(f"{path}.{os.getpid()}.png", path)
            print(f"  drawn: {img.size}, {time.time() - t:.0f} s", flush=True)
        CACHE[fills, plates, ss] = (img, -rx, -ry, 2 * rx, 2 * ry)
    img, *box = CACHE[fills, plates, ss]
    return (img, *(v * size / S0 for v in box))


# ---- figures.py, with the realistic cube ------------------------------------------------------
FLAT = re.compile(r'class="body"|fill="#[0-9a-f]{6}" class="ln" stroke-width="1"/>')
ORIG_CUBE = G.cube


def cube(f, st, ox, oy, s=30, hot=(), track=(), show=None, shadows=(), **more):
    k = len(f.p)
    ORIG_CUBE(f, st, ox, oy, s, hot=hot, track=track, show=show, shadows=shadows, **more)
    for i in range(k, len(f.p)):
        if FLAT.search(f.p[i]):
            f.p[i] = re.sub(r"^<polygon", '<polygon data-flat="1"', f.p[i])
    seen = list(G.VIEW) + [G.HIDDEN[name] for name in shadows]      # only what shows, so that equal cubes are drawn once
    fills = tuple((p, n, FACE_BY_HEX[G.sticker_colour(st, p, n, show)]) for p in M.PIECES for n in M.normals(p) if n in seen)
    if not hasattr(f, "real"):
        f.real = []
    f.real.append(((fills, s, tuple(G.HIDDEN[name] for name in shadows)), ox, oy))
    f.p.insert(k, f"<!--REAL{len(f.real) - 1}-->")


DONE, TURN = set(), [0, ""]


def save(self, name):
    if NAMES and name not in NAMES:
        return
    base = name.removeprefix("cheat-").replace("-wide", "")     # a picture, its wide one and its copy for the sheet show the
    if base != TURN[1]:                                         # same cubes: one part draws them all
        TURN[:] = TURN[0] + 1, base
    if TURN[0] % PART[1] != PART[0]:
        return
    parts = []
    there = re.findall(r'<image [^>]*/>', open(os.path.join(GUIDE, "img", name)).read()) if KEEP and hasattr(self, "real") else []
    assert not KEEP or len(there) == len(getattr(self, "real", ())), name
    for e in self.p:
        if 'data-flat="1"' in e:
            continue
        m = re.fullmatch(r"<!--REAL(\d+)-->", e)
        if not m:
            parts.append(e)
            continue
        key, x, y = self.real[int(m.group(1))]
        img, dx, dy, w, h = picture(key, FINER.get(name, SS))
        if COUNT:
            continue
        place = f'<image x="{x + dx:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="{h:.1f}" '
        if KEEP:
            old = there[int(m.group(1))]
            assert old.startswith(place), f"{name}: the cube is not where it was; draw it without --keep"
            parts.append(old)
            continue
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=92, method=6)
        data = base64.b64encode(buf.getvalue()).decode()
        parts.append(place + f'href="data:image/webp;base64,{data}"/>')
    DONE.add(name)
    if COUNT:
        return
    with open(os.path.join(G.OUT, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" role="img" '
                 f'aria-label="{self.label}">{G.STYLE}' + "\n".join(parts) + "</svg>\n")
    print(f"wrote img/{name}", flush=True)


def main():
    for fn in (lambda: G.fig_notation(2, "notation.svg"), lambda: G.fig_notation(4, "notation-wide.svg"),
               lambda: G.fig_steps(2, "steps.svg"), lambda: G.fig_steps(5, "steps-wide.svg"),
               G.fig_cross_goal, G.fig_goals, lambda: G.fig_cross_idea(2, "cross-idea.svg"),
               lambda: G.fig_cross_idea(4, "cross-idea-wide.svg"), G.fig_cross, G.fig_corners, G.fig_middle, G.fig_yellow_cross, G.fig_cross_sides,
               G.fig_corner_cycle, G.fig_twist, G.fig_times, G.fig_twist_mess):
        fn()
    G.HEX.update(ICON_HEX)              # the menu icon stays as it was
    G.fig_icon()


if __name__ == "__main__":
    G.cube, G.Fig.save = cube, save
    G.OUT = tempfile.mkdtemp()          # figures may remove old files in its folder: draw elsewhere, then copy
    main()
    if COUNT:
        print(f"{len(DONE)} pictures, {len(CACHE)} different cubes to draw, {sum(bool(p) for _, p, _ in CACHE)} of them with shadow faces")
    else:
        os.makedirs(IMG, exist_ok=True)
        for name in [n for n in os.listdir(G.OUT) if not NAMES or n in NAMES]:
            shutil.copy(os.path.join(G.OUT, name), os.path.join(IMG, name))
    shutil.rmtree(G.OUT)
    if set(NAMES) - DONE and PART[1] == 1:
        sys.exit(f"not drawn: {sorted(set(NAMES) - DONE)}")
