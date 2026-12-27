"""The Skewb guide's pictures with the realistic Skewb (real3d.py), #130. Run this INSTEAD of figures.py, which alone
would put the flat pictures back.

guides/skewb/figures.py draws every picture; this only swaps how a Skewb is drawn. Where figures.cube() would draw flat
fields, a Blender picture of the same Skewb goes in, from the guide's own view and at the same scale, so everything
figures.py draws on top (arrows, outlines, "front", the moves) stays where it was. A floating hidden face is five real
fields, seen from the inside of the Skewb, as the page says. Every field has a thin soft line round it, so that white
is seen on a white page and two grey fields are two. The players (anim.js) are drawn live: they get the real shape and
colours. The black-and-white pictures and the icon stay as figures.py draws them.

    pip install bpy pillow                                        # Blender as a Python package (Python 3.13)
    python3 -B tools/skewb/real3d_guide.py                        # everything, into guides/skewb/
    python3 -B tools/skewb/real3d_guide.py --out DIR [name.svg ...]   # into DIR, only these pictures
    python3 -B tools/skewb/real3d_guide.py --count                # how many Blender pictures it needs
    --share 0/3 draws only a third of them into the store (--store DIR, a folder of finished ones; nothing in it is
    drawn twice): run 0/3 to 2/3 together, then once without --share. All 57: about 3 minutes on 4 cores.
"""
import base64
import functools
import hashlib
import io
import math
import os
import re
import shutil
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ARGS = sys.argv[1:]


def option(name, default=None):
    if name not in ARGS:
        return default
    i = ARGS.index(name)
    ARGS.pop(i)
    return ARGS.pop(i)


OUT, SAMPLES, SHARE = option("--out"), int(option("--samples", 32)), option("--share")
STORE = option("--store", os.path.join(tempfile.gettempdir(), "skewb-real"))
COUNT = "--count" in ARGS
NAMES = [a for a in ARGS if a != "--count"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real3d as R  # noqa: E402
import figures as G  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from PIL import Image  # noqa: E402

M = R.M
GUIDE = os.path.dirname(os.path.abspath(G.__file__))
S0, SS = 50, 3            # the size a Skewb is drawn at, and picture pixels for each of its drawing units
LOOK = 1                  # raise it when the look changes: everything is drawn again
SEAM, LIP = 0.012, 0.022  # wider seams than the real ones: small pictures must show five fields, also grey or white ones
UNIT = 0.92               # figures.proj: one unit of the Skewb is 0.92 s drawing units


def look(e1, e2, box, at=(0, 0, 0)):
    """The guide's view as a Blender camera; box = (left, right, down, up) in units of the Skewb, round the point at."""
    e1, e2 = Vector(e1), Vector(e2)
    w, h = box[1] - box[0], box[3] - box[2]
    k = UNIT * S0 * SS
    R.setup(round(w * k), round(h * k), SAMPLES)
    cam = R.camera()
    mid = Vector(at) + e1 * (box[0] + box[1]) / 2 + e2 * (box[2] + box[3]) / 2
    x, y = R.turned(e1), R.turned(e2)
    cam.matrix_world = Matrix.Translation(R.turned(mid + e1.cross(e2) * 30)) @ Matrix((x, y, x.cross(y))).transposed().to_4x4()
    cam.data.type, cam.data.ortho_scale = "ORTHO", max(w, h)


def box_of(points, e1, e2, rim=0.04):
    xs, ys = [sum(a * b for a, b in zip(p, e1)) for p in points], [sum(a * b for a, b in zip(p, e2)) for p in points]
    return min(xs) - rim, max(xs) + rim, min(ys) - rim, max(ys) + rim


def view_of(key):
    """key -> what Blender needs: the two axes of the view and the box."""
    if key[0] == "cube":
        e1, e2 = (G.LOW_E1, G.LOW_E2) if key[2] == "low" else (G.FACE_E1, G.FACE_E2)
        return e1, e2, box_of([(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], e1, e2)
    n = key[2]
    e1, e2 = G.FACE_E1, G.OPEN_E2 if n == M.D else G.FACE_E2
    corners = [tuple(c * (n[i] == 0) for i, c in enumerate(p)) for p in M.CORNERS if G.m.dot(p, n) > 0]
    return e1, e2, box_of(corners, e1, e2)              # round the middle of the face


def file_of(key):
    name = hashlib.sha1(repr((key, S0, SS, SAMPLES, LOOK, SEAM, LIP)).encode()).hexdigest()[:16]
    return os.path.join(STORE, name + ".png")


def blender(key):
    """A whole Skewb, ("cube", colours of all places, view), or one floating face, ("face", its colours, face)."""
    path = file_of(key)
    if os.path.exists(path):
        return
    R.SEAM, R.LIP = SEAM, LIP
    e1, e2, box = view_of(key)
    look(e1, e2, box, (0, 0, 0) if key[0] == "cube" else key[2])
    if key[0] == "cube":
        colours = dict(zip(M.PLACES, key[1]))
        R.build({p: R.FACE_OF.get(c, M.U) for p, c in colours.items()}, grey={p for p, c in colours.items() if c == "grey"})
    else:
        R.build_face(key[2], key[1])
    os.makedirs(STORE, exist_ok=True)
    part = path[:-4] + f".{os.getpid()}.part.png"
    R.draw(part)
    os.replace(part, path)


# ---- figures.py, with the realistic Skewb ----------------------------------------------------
ORIG_CUBE, ORIG_POLY, ORIG_SHRINK, ORIG_SAVE = G.cube, G.sticker_poly, G.shrink, G.Fig.save
LINE = {"cube": 0.4, "face": 0.6}                 # how dark the thin line round a field is
FLAT = re.compile(r'fill="#[0-9a-f]{6}" class="ln" stroke-width="1"/>')
LIVE = {M.U: "#f8f03c", M.D: "#f1f0ea", M.F: "#58a2ce", M.B: "#7ccf3c", M.R_: "#c93a48", M.L_: "#ee6f30"}   # as drawn
NEED = {}


def real_poly(place):
    """A field's outline with its round ends: the orange and black outlines follow the real shape."""
    ring, _, (ax, i, j) = R.field(place)
    out = []
    for x, y, *_ in ring:
        v = [0, 0, 0]
        v[ax], v[i], v[j] = place[1][ax], x, y
        out.append(tuple(v))
    return out


def cube(f, st, ox, oy, s=40, view="front", hot=(), track=(), grey=(), tag=False, mark=True, shadows=()):
    if G.BW:
        return ORIG_CUBE(f, st, ox, oy, s, view, hot, track, grey, tag, mark, shadows)
    k = len(f.p)
    G.sticker_poly = real_poly
    # figures.py draws a field at 0.9, inside its thick black frame; here its line lies on the real edge
    G.shrink = lambda poly, by: ORIG_SHRINK(poly, (0.95 if tag else 0.995) if by == 0.9 else by)
    try:
        ORIG_CUBE(f, st, ox, oy, s, view, hot, track, grey, tag, mark, shadows)
    finally:
        G.sticker_poly, G.shrink = ORIG_POLY, ORIG_SHRINK
    if tag:                                             # a player
        return
    floating, kept = 5 * len(shadows), []
    for e in f.p[k:]:
        if 'class="body"/>' in e:
            continue
        if FLAT.search(e):                              # the floating faces come first
            e = FLAT.sub(f'fill="none" class="ln" stroke-width="0.8" stroke-opacity="{LINE["face" if floating > 0 else "cube"]}"/>', e)
            floating -= 1
        kept.append(e)
    f.p[k:] = kept
    colour = {p: "grey" if p in grey else R.COLOUR[st[p]] for p in M.PLACES}
    spots = []
    for name in shadows:
        n = G.HIDDEN[name]
        at = G.proj(tuple((1 + G.SHADOW_D[name]) * c for c in n), ox, oy, s)
        spots.append((("face", tuple(colour[p] for p in M.PLACES if p[1] == n), n), at))
    T = G.VIEWS[view]                                   # "back": the Skewb turned half round
    seen = {(T(p[0]), T(p[1])): c for p, c in colour.items()}
    spots.append((("cube", tuple(seen[p] for p in M.PLACES), G.CAM["mode"]), (ox, oy)))
    for i, (key, (x, y)) in enumerate(spots):
        NEED[key] = None
        f.p.insert(k + i, (key, x, y, s))


def save(self, name):
    if NAMES and name not in NAMES:
        return
    if G.BW:
        return ORIG_SAVE(self, name)
    WANT.append((name, self))


WANT = []


@functools.lru_cache(None)
def packed(key):
    buf = io.BytesIO()
    Image.open(file_of(key)).convert("RGBA").save(buf, "WEBP", quality=88, method=4)
    return base64.b64encode(buf.getvalue()).decode()


def finish(name, f):
    parts = []
    for e in f.p:
        if isinstance(e, str):
            parts.append(e)
            continue
        key, x, y, s = e
        _, _, box = view_of(key)
        k = UNIT * s
        parts.append(f'<image x="{x + box[0] * k:.1f}" y="{y - box[3] * k:.1f}" width="{(box[1] - box[0]) * k:.1f}" '
                     f'height="{(box[3] - box[2]) * k:.1f}" href="data:image/webp;base64,'
                     f'{packed(key)}"/>')
    f.p = parts
    with open(os.path.join(G.OUT, name), "w") as fh:
        fh.write(f.svg() + "\n")
    print("wrote", name, flush=True)


def main():
    G.cube, G.Fig.save = cube, save
    G.OUT = G.HERE = tempfile.mkdtemp()                 # figures.py never writes into the guide itself
    G.check_arrows()
    for fn in (G.fig_hold, G.fig_moves, G.fig_whole_turns, G.fig_goal1, G.fig_step1, G.fig_goal2, G.fig_step2, G.fig_sledge_steps,
               G.fig_step3, G.fig_step4, G.fig_cheat):
        fn()
    need = list(dict.fromkeys(e[0] for _, f in WANT for e in f.p if not isinstance(e, str)))
    missing = [k for k in need if not os.path.exists(file_of(k))]
    print(f"{len(WANT)} pictures of the guide, {len(need)} Blender pictures "
          f"({sum(k[0] == 'face' for k in need)} of them floating faces), {len(missing)} missing", flush=True)
    if SHARE and not COUNT:
        i, n = map(int, SHARE.split("/"))
        for k in missing[i::n]:
            blender(k)
    if SHARE or COUNT:
        return shutil.rmtree(G.OUT)
    for k in missing:
        blender(k)
    with ThreadPoolExecutor() as pool:
        list(pool.map(packed, need))
    for name, f in WANT:
        finish(name, f)
    if not NAMES:
        G.fig_icon()
        G.fig_bw()
        G.HEX.update(LIVE)
        G.GREY = "#b0afa9"
        G.animations()
    # the pictures and anim.js go where figures.py would have put them
    img = OUT or os.path.join(GUIDE, "img")
    os.makedirs(os.path.join(img, "bw"), exist_ok=True)
    for folder, _, files in os.walk(G.OUT):
        for name in files:
            to = os.path.join(img, os.path.relpath(folder, G.OUT))
            shutil.copy(os.path.join(folder, name), OUT or GUIDE if name == "anim.js" else to)
    shutil.rmtree(G.OUT)


if __name__ == "__main__":
    main()
