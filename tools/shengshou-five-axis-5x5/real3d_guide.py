"""The Five Axis 5x5 guide's pictures with the realistic puzzle (real3d.py), #111. Run this INSTEAD of figures.py, which
alone would put the flat pictures back.

guides/shengshou-five-axis-5x5/figures.py draws every picture; this only swaps how a puzzle is drawn. Where it would draw
flat fields, a Blender picture of the same puzzle goes in, from the guide's own view and at the same scale; arrows, orange
outlines and white rings follow the real, bulged shape (shape.py). The black-and-white pictures and the icon stay as
figures.py draws them.

    pip install bpy pillow numpy                                                 # Blender as a Python package (Python 3.13)
    python3 -B tools/shengshou-five-axis-5x5/real3d_guide.py                     # everything, into the guide's img/
    python3 -B tools/shengshou-five-axis-5x5/real3d_guide.py --out DIR [name.svg ...]    # into DIR, only these pictures
    --count: how many Blender pictures it needs. --samples N: finer or quicker. --store DIR: a folder of finished ones;
    nothing in it is drawn twice. --share 0/3 draws only a third of them into the store.
"""
import base64
import functools
import hashlib
import io
import os
import shutil
import sys
import tempfile

ARGS = sys.argv[1:]


def option(name, default=None):
    if name not in ARGS:
        return default
    i = ARGS.index(name)
    ARGS.pop(i)
    return ARGS.pop(i)


OUT, SAMPLES, SHARE = option("--out"), int(option("--samples", 32)), option("--share")
STORE = option("--store", os.path.join(tempfile.gettempdir(), "five-axis-5x5-real"))
COUNT = "--count" in ARGS
NAMES = [a for a in ARGS if a != "--count"]
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

import real3d as R  # noqa: E402

G, M, S = R.G, R.M, R.S
SS = 2.5                  # picture pixels for each drawing unit
LOOK = 3                  # raise it when the look changes: everything is drawn again
VIEWS = {"front": (R.GUIDE_RIGHT, R.GUIDE_UP, 1), "U": ((1, 0, 0), (0, 1, 0), 1), "D": ((1, 0, 0), (0, -1, 0), -1)}


def file_of(key):
    return os.path.join(STORE, hashlib.sha1(repr((key, SAMPLES, LOOK)).encode()).hexdigest()[:16] + ".png")


def blender(key):
    """view, the colours of all places, how far the back face floats behind (0: not drawn), the box (left, right, down, up; in units of the puzzle),
    pixels for a unit."""
    path = file_of(key)
    if os.path.exists(path):
        return
    view, colours, shadow, (x0, x1, y0, y1), k = key
    right, up, side = VIEWS[view]
    R.setup(round((x1 - x0) * k), round((y1 - y0) * k), SAMPLES, side)
    at = np.array(right) * (x0 + x1) / 2 + np.array(up) * (y0 + y1) / 2
    R.camera(right, up, at, max(x1 - x0, y1 - y0))
    colours = dict(zip(M.PLACES, colours))
    R.build(colours, "ULR" if view == "front" else view)
    if shadow:
        R.build_back(colours, shadow)
    os.makedirs(STORE, exist_ok=True)
    part = path[:-4] + f".{os.getpid()}.part.png"
    R.draw(part)
    os.replace(part, path)


# ---- figures.py, with the realistic puzzle --------------------------------------------------
ORIG_PUZZLE, ORIG_FLAT, ORIG_SAVE, ORIG_BULGE, ORIG_FLAT_BULGE = G.puzzle, G.flat, G.Fig.save, G.bulge, G.flat_bulge
WANT = []


def real_bulge(p):
    return S.bulge(tuple(round(float(c), 6) for c in p))


def real_flat_bulge(x, y):
    return real_bulge((x, y, M.ZH / 2))[:2]


def drawn_flat(e):
    """Is this part of the drawing the flat puzzle itself (its body, fields and shine), and not something on top of it?"""
    return (f'fill="{G.BODY}" stroke="{G.BODY}"' in e or f'stroke="{G.LINE}"' in e or "shine" in e
            or f'fill="none" stroke="{G.BODY}"' in e)


def swap(f, k, key, x, y, s):
    """Take the flat puzzle drawn since part k away and put the real one there."""
    f.p[k:] = [(key, x, y, s)] + [e for e in f.p[k:] if not drawn_flat(e)]


def box_round(points, rim=0.015):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    return tuple(round(v, 3) for v in (min(xs) - rim, max(xs) + rim, min(ys) - rim, max(ys) + rim))


def puzzle(f, st, ox, oy, s=120, hot=(), track=(), grey=lambda home: False, thin=False, turn=0, shadow=0):
    if G.BW:
        return ORIG_PUZZLE(f, st, ox, oy, s, hot, track, grey, thin, turn, shadow)
    k = len(f.p)
    ORIG_PUZZLE(f, st, ox, oy, s, hot, track, grey, thin, turn, shadow)
    colour = {}
    for place in M.PLACES:                              # drawn turned: every field at the place where it is seen
        (x, y, z), = G._rot_pts([place[1:]], turn)
        colour[M.snap(G._turned(place[0], turn), x, y, z)] = None if grey(st[place]) else st[place][0]
    if f.clip:                                          # a close-up: only what its frame shows
        x0, y0, x1, y1 = f.clip
        box = tuple(round(v, 4) for v in ((x0 - ox) / s, (x1 - ox) / s, (oy - y1) / s, (oy - y0) / s))
    else:
        pts = [G.proj(real_bulge(q), 0, 0, 1) for p, poly in G.OUTLINE.items() if p[0] in G.VISIBLE for q in G.dense(poly)]
        box = box_round([(x, -y) for x, y in pts])
    seen = set(G.VISIBLE) | ({"B"} if shadow else set())   # what isn't seen makes no other picture
    colours = tuple(colour[p] if p[0] in seen else None for p in M.PLACES)
    swap(f, k, ("front", colours, shadow, box, round(s * SS)), ox, oy, s)


def flat(f, st, face, cx, cy, size, grey, rim=False, sides=False):
    if G.BW:
        return ORIG_FLAT(f, st, face, cx, cy, size, grey, rim, sides)
    k = len(f.p)
    assert not rim
    out = ORIG_FLAT(f, st, face, cx, cy, size, grey, rim, sides)
    strips = [e for e in f.p[k:] if 'stroke-width="1.6"' in e]
    s = size / M.W
    colours = tuple((None if grey(st[p]) else st[p][0]) if p[0] == face else None for p in M.PLACES)
    down = 1 if face == "U" else -1
    pts = [real_flat_bulge(*q) for q in [(x, y) for x, y, _ in G.dense([(*v, 0) for v in G.TRI], 20)]]
    y = cy if face == "U" else cy + M.H * s / 3
    swap(f, k, (face, colours, 0, box_round([(a, b * down) for a, b in pts]), round(s * SS)), cx, y, s)
    f.p[k:] = f.p[k:] + strips
    return out


def save(self, name):
    if not NAMES or name in NAMES:
        ORIG_SAVE(self, name) if G.BW else WANT.append((name, self))


@functools.lru_cache(None)
def packed(key):
    buf = io.BytesIO()
    Image.open(file_of(key)).convert("RGBA").save(buf, "WEBP", quality=88, method=4)
    return base64.b64encode(buf.getvalue()).decode()


def finish(name, f):
    for i, e in enumerate(f.p):
        if not isinstance(e, str):
            key, x, y, s = e
            x0, x1, y0, y1 = key[3]
            f.p[i] = (f'<image x="{x + x0 * s:.1f}" y="{y - y1 * s:.1f}" width="{(x1 - x0) * s:.1f}" '
                      f'height="{(y1 - y0) * s:.1f}" href="data:image/webp;base64,{packed(key)}"/>')
    ORIG_SAVE(f, name)


def real(on):
    G.bulge, G.flat_bulge = (real_bulge, real_flat_bulge) if on else (ORIG_BULGE, ORIG_FLAT_BULGE)
    G.box_point = real_bulge if on else (lambda v: v)


def main():
    G.puzzle, G.flat, G.Fig.save = puzzle, flat, save
    G.OUT = tempfile.mkdtemp()                          # figures.py never writes into the guide itself
    icon, G.icon = G.icon, lambda: None
    real(True)
    G.main()
    need = list(dict.fromkeys(e[0] for _, f in WANT for e in f.p if not isinstance(e, str)))
    missing = [k for k in need if not os.path.exists(file_of(k))]
    print(f"{len(WANT)} pictures of the guide, {len(need)} Blender pictures, {len(missing)} missing", flush=True)
    if SHARE and not COUNT:
        i, n = map(int, SHARE.split("/"))
        for k in missing[i::n]:
            blender(k)
    if SHARE or COUNT:
        return shutil.rmtree(G.OUT)
    for k in missing:
        blender(k)
    for name, f in WANT:
        finish(name, f)
    if not NAMES:                                       # the icon and the black-and-white sheet stay drawn flat
        real(False)
        G.puzzle = ORIG_PUZZLE
        icon()
        G.BW = True
        G.main()
    img = OUT or os.path.join(os.path.dirname(os.path.abspath(G.__file__)), "img")
    shutil.copytree(G.OUT, img, dirs_exist_ok=True)
    shutil.rmtree(G.OUT)


if __name__ == "__main__":
    main()
