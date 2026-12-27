"""The Polaris guide's drawings with the realistic cube (real3d.py), #120. For these 12 pictures run this INSTEAD of
figures.py, which alone would put the flat drawings back.

guides/polaris-cube/figures.py composes every picture; this only swaps render.draw, which draws one cube: the same
state, view and size, but by Blender. The arrows, labels, floating faces and colour samples stay where figures.py puts
them. Grey surfaces, the pale half and the orange outline are made as render.py makes them.

    pip install bpy shapely pillow numpy scipy                    # Blender as a Python package
    python3 -B tools/polaris-cube/real3d_guide.py                 # all 12, into guides/polaris-cube/img/
    python3 -B tools/polaris-cube/real3d_guide.py --out DIR [name.webp ...]    # into DIR, only these pictures
    python3 -B tools/polaris-cube/real3d_guide.py --count [name.webp ...]      # how many single drawings; draws nothing
    --samples N (32); --store DIR: finished single drawings, nothing in it is drawn twice; --share 1/2: draws only half
    of them into the store, to run two programs together, then once without it.
"""
import hashlib
import math
import os
import shutil
import sys
import tempfile
import time

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_dilation, label

ARGS = sys.argv[1:]


def option(name, default=None):
    if name not in ARGS:
        return default
    i = ARGS.index(name)
    ARGS.pop(i)
    return ARGS.pop(i)


OUT, SAMPLES, SHARE = option("--out"), int(option("--samples", 32)), option("--share")
STORE = option("--store", os.path.join(tempfile.gettempdir(), "polaris-real"))
COUNT = "--count" in ARGS
NAMES = [a for a in ARGS if a != "--count"]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import real3d as R  # noqa: E402  (it puts guides/polaris-cube on the path)
import figures as G  # noqa: E402
import render as FLAT  # noqa: E402
from model import AXIS, corner  # noqa: E402

LOOK = hashlib.sha1(open(R.__file__, "rb").read()).hexdigest()[:8]          # a change of real3d.py: everything anew
SS = 2                                                      # drawn at twice the size, as render.py does
PINK, WHITE, ORANGE = (194, 37, 92), (255, 255, 255), (240, 120, 0)
PIECES = list(R.OUTLINES)
SIDES = [(q, i) for q in PIECES for i in range(len(R.OUTLINES[q]))]      # one coloured side of a piece; its number + 1
PICTURES = {"turn.webp": "turn_render", "s1-order.webp": "step1_order",
            "s1-ready.webp": "step1_ready", "s1-turn.webp": "turn_and_twist", "s1-twist.webp": "turn_and_twist", "s2-goal.webp": "step2_pictures",
            "s2-three.webp": "step2_pictures", "s2-corner-1.webp": "step2_pictures", "s2-corner-2.webp": "step2_pictures",
            "s3-elevator.webp": "step3_pictures", "s3-round.webp": "step3_pictures", "s3-goal.webp": "step3_goal"}


def grey_pieces(only):
    """The pieces that render.draw(only=...) shows grey."""
    if only is None:
        return ()
    keep = FLAT.leaf_keys(only)
    names = [corner(c) for c in only if isinstance(c, str) and c not in ("stars", "corners")]
    return tuple(q for q in PIECES if not (q[0] == "star" and "stars" in only
                                           or q[0] == "corner" and ("corners" in only or q[1] in names)
                                           or q[0] == "leaf" and q[1:] in keep))


def numbers(path, **view):
    """Draws every side of every piece in a flat colour of its own; -> an array of side numbers (0: nothing, 255: the
    skirts, plates and the dark inside)."""
    import bpy
    scene, old = bpy.context.scene, []

    def flat(n):
        m = bpy.data.materials.get(f"number {n}")
        if not m:
            m = bpy.data.materials.new(f"number {n}")
            m.use_nodes = True
            t = m.node_tree
            t.nodes.clear()
            e, o = t.nodes.new("ShaderNodeEmission"), t.nodes.new("ShaderNodeOutputMaterial")
            e.inputs["Color"].default_value = (n / 255, n / 255, n / 255, 1)
            t.links.new(e.outputs[0], o.inputs["Surface"])
        return m
    for o in scene.objects:
        if o.type == "MESH":
            q = next((q for q in PIECES if R.build.pieces[q] == o), None)
            for i in range(len(o.data.materials)):
                old.append((o, i, o.data.materials[i]))
                o.data.materials[i] = flat(SIDES.index((q, i)) + 1 if q else 255)
    try:
        R.render(path, raw=True, **view)
    finally:
        for o, i, m in old:
            o.data.materials[i] = m
    a = np.array(Image.open(path).convert("RGBA"))
    return np.where(a[..., 3] > 127, a[..., 0], 0)


def shot(state, turning, grey, pale, view, px, scale):
    """One Blender picture and its side numbers, from the store or drawn now."""
    key = repr((sorted(map(repr, state.items())), turning, grey, pale, sorted(view.items()), px, scale, SAMPLES, LOOK))
    path = os.path.join(STORE, hashlib.sha1(key.encode()).hexdigest()[:16])
    shot.asked[path] = None
    if COUNT:
        return Image.new("RGBA", (px, px), (128, 128, 128, 255)), None
    if not os.path.exists(path + ".npy"):
        if SHARE:
            i, n = map(int, SHARE.split("/"))
            if (len(shot.asked) - 1) % n != i - 1:
                return Image.new("RGBA", (px, px), (128, 128, 128, 255)), None
        t0 = time.time()
        os.makedirs(STORE, exist_ok=True)
        if not hasattr(R.build, "pieces"):
            R.build()
            print(f"cube built in {time.time() - t0:.0f} s", flush=True)
            t0 = time.time()
        R.paint(state, grey, pale)
        R.pose(view["twist"], (turning[0], -turning[1]) if turning else None)
        where = {k: v for k, v in view.items() if k != "twist"}
        R.render(path + ".png", px=px, samples=SAMPLES, scale=scale, **where)
        np.save(path + ".part.npy", numbers(path + ".id.png", px=px, scale=scale, **where))
        os.replace(path + ".part.npy", path + ".npy")
        print(f"drawn in {time.time() - t0:.0f} s", flush=True)
    return Image.open(path + ".png").convert("RGBA"), np.load(path + ".npy").astype(int)


shot.asked = {}


def grown(mask, r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return binary_dilation(mask, x * x + y * y <= r * r)


def draw(state=None, out=None, front="F", top="U", yaw=None, pitch=None, at=None, cube=False, size=640, axes=(),
         turning=None, twisting=None, zoom=None, fade=None, bg=(251, 250, 247), dist=None, only=None, outline=()):
    """render.draw with the realistic cube; only what the guide's pictures use. The eye is far away (no perspective).
    axes: as render.draw's, with the cut, where a half is pale or caught in a turn. Else only a round arrow for a click that
    is done: "cw", "ccw", or "half" for the half click into the turning position. twisting: (corner, degrees anticlockwise): that corner is caught in the middle of a twist, all the rest is pale."""
    state = state or R.START
    yaw = (0.0 if at else -28.0) if yaw is None else yaw
    pitch = (0.0 if at else 24.0) if pitch is None else pitch
    zoom = zoom or (0.155 if axes else 0.27)
    S = size * SS
    pale = tuple(q for q in PIECES if R.side(q, fade) < 0) if fade else ()
    if twisting:
        pale = tuple(q for q in PIECES if q[0] == "star" or q[1] != corner(twisting[0]))
        view_twist = {R.cname(c): 60 + (twisting[1] if R.cname(c) == twisting[0] else 0) for c in R.CORNERS}
    else:
        view_twist = 0 if cube else 60
    view = dict(front=front, top=top, yaw=yaw, pitch=pitch, at=at, twist=view_twist)
    im, ident = shot(state, turning, grey_pieces(only), pale, view, S, 1 / zoom)
    cam = FLAT.camera(front, top, yaw, pitch, 0, at)

    def project(v):
        c = cam @ np.asarray(v, float)
        return S / 2 + c[0] * S * zoom, S / 2 - c[1] * S * zoom
    blank = ident is None                                    # --count, or another program's share
    im, ident = im.copy(), np.zeros((S, S), int) if blank else ident

    def lay(mask, ink):                                      # a line on the picture, with a soft edge
        soft = Image.fromarray((mask * 255).astype("uint8"))
        im.paste(Image.new("RGBA", im.size, ink + (255,)), (0, 0), soft)

    turn = (turning[0], -turning[1]) if turning else None
    place = R.matrices(view_twist, turn)
    for ax in axes:                                          # the cut between the two halves
        if not ax[1] or cube or twisting or not (fade or turning):
            continue
        half = np.zeros(256, int)
        for n, (q, _) in enumerate(SIDES):
            half[n + 1] = 1 if R.side(q, ax[0]) > 0 else -1
        h = half[ident]
        a, b = grown(h > 0, 4), grown(h < 0, 4)             # the pieces don't touch: where both are near
        cut = a & b
        lay(grown(cut, 4), WHITE)
        lay(grown(cut, 1), axis_ink(ax))
    if outline:                                              # round the biggest visible part of each leaf's bigger side
        mask = np.zeros(ident.shape, bool)
        for c, f in FLAT.leaf_keys(outline):
            n = max((i + 1 for i, (q, _) in enumerate(SIDES) if q == ("leaf", c, f)), key=lambda i: int((ident == i).sum()))
            parts, k = label(ident == n)
            if k:
                mask |= parts == 1 + int(np.argmax(np.bincount(parts.ravel())[1:]))
        lay(grown(mask, 9) & ~mask, WHITE)
        lay(grown(mask, 6) & ~mask, ORANGE)
    d = ImageDraw.Draw(im)

    def stroke(pts, width, ink):
        pts = [project(q) for q in pts]
        d.line(pts, fill=WHITE + (255,), width=width + 8, joint="curve")
        d.line(pts, fill=ink + (255,), width=width, joint="curve")

    def head(tip, back, width, ink):
        (x, y), (bx, by) = project(tip), project(back)
        n = math.hypot(x - bx, y - by) or 1.0
        ux, uy = (x - bx) / n * width * 3.2, (y - by) / n * width * 3.2
        d.polygon([(x + ux, y + uy), (x - ux * 0.3 - uy * 0.75, y - uy * 0.3 + ux * 0.75),
                   (x - ux * 0.3 + uy * 0.75, y - uy * 0.3 - ux * 0.75)], fill=ink + (255,), outline=WHITE + (255,))
    for ax in axes:                                          # the arrow out of the corner, and the round one about it
        p, ink = np.array(corner(ax[0]), float), axis_ink(ax)
        k = p / math.sqrt(3)
        if not (fade or turning or twisting):                # what has just moved: only a round arrow, as long as the
            to_eye = cam[2] - (cam[2] @ k) * k               # way it went (a click 120 degrees), on the reader's side
            to_eye /= np.linalg.norm(to_eye)
            sign, way = -1 if ax[1] == "cw" else 1, math.radians(60 if ax[1] == "half" else 120)
            arc = [p * 1.02 + 0.5 * (math.cos(t) * to_eye + sign * math.sin(t) * np.cross(k, to_eye))
                   for t in np.linspace(-way / 2, way / 2 - 0.15, 30)]
            stroke(arc, 11, ink)
            head(arc[-1], arc[-4], 9, ink)
            continue
        stroke([p * 0.98, p * 1.62], 12, ink)
        head(p * 1.62, p * 1.5, 12, ink)
        if ax[1] and not cube:
            e1 = np.cross(k, (0.3, 1, 0.1))
            e1 /= np.linalg.norm(e1)
            e2, sign = np.cross(k, e1), -1 if ax[1] == "cw" else 1
            arc = [p * 1.30 + 0.48 * (math.cos(sign * t) * e1 + math.sin(sign * t) * e2) for t in np.linspace(0.2, 5.9, 60)]
            stroke(arc, 8, ink)
            head(arc[-1], arc[-3], 9, ink)

    draw.spots = {}                                          # the middle of each corner side that is seen
    for n, (q, i) in enumerate(SIDES):
        if q[0] == "corner" and (blank or (ident == n + 1).any()):
            letter, pts = R.OUTLINES[q][i]
            x, y = project(place[q] @ np.mean(pts, axis=0))
            draw.spots[("corner", q[1], AXIS[letter])] = (x / SS, y / SS)
    im = im.resize((size, size), Image.LANCZOS)
    back = Image.new("RGBA", im.size, tuple(bg) + (255,))
    back.alpha_composite(im)
    return back.convert("RGB")


def axis_ink(ax):
    return tuple(ax[3]) if len(ax) > 3 else PINK


def main():
    names = NAMES or list(PICTURES)
    FLAT.draw = draw                                         # figures.py imports it when it draws
    FLAT.COLOUR = dict(R.COLOUR)                             # the colour samples, as on the cube
    G.OUT = tempfile.mkdtemp()                               # figures.py never writes into the guide itself
    story = G.leaf_story                                     # its two pictures come from one function: only the wanted
    G.leaf_story = lambda start, steps, pieces, out, *a, **k: out in names and story(start, steps, pieces, out, *a, **k)
    t0 = time.time()
    for fn in dict.fromkeys(PICTURES[n] for n in names):
        getattr(G, fn)()
    print(f"{len(names)} pictures, {len(shot.asked)} single drawings, {time.time() - t0:.0f} s", flush=True)
    to = OUT or os.path.join(G.HERE, "img")
    if not COUNT and not SHARE:
        os.makedirs(to, exist_ok=True)
        for n in names:
            shutil.copy(os.path.join(G.OUT, n), os.path.join(to, n))
            print("wrote", os.path.join(to, n))
    shutil.rmtree(G.OUT)


if __name__ == "__main__":
    main()
