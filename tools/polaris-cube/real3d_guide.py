"""The Polaris guide's drawings with the realistic cube (real3d.py), #120.

guides/polaris-cube/figures.py composes every picture; this only swaps render.draw, which draws one cube: the same
state, view and size, but by Blender. The arrows, labels, floating faces and colour samples stay where figures.py puts
them. Grey surfaces, the pale half and the orange outline are made as render.py makes them.

    pip install bpy shapely pillow numpy scipy                    # Blender as a Python package
    python3 -B tools/polaris-cube/real3d_guide.py                 # all, into guides/polaris-cube/img/
    python3 -B tools/polaris-cube/real3d_guide.py --out DIR [name.webp ...]    # into DIR, only these pictures
    python3 -B tools/polaris-cube/real3d_guide.py --count [name.webp ...]      # how many single drawings; draws nothing
    python3 -B tools/polaris-cube/real3d_guide.py --bw            # the black-and-white sheet's, into img/bw/: seconds each
    --draft: half as large, to look at the layout; give it its own --store and --out.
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
from PIL import Image, ImageDraw, ImageFont, ImageOps

ARGS = sys.argv[1:]


def option(name, default=None):
    if name not in ARGS:
        return default
    i = ARGS.index(name)
    ARGS.pop(i)
    return ARGS.pop(i)


OUT, SAMPLES, SHARE = option("--out"), int(option("--samples", 32)), option("--share")
STORE = option("--store", os.path.join(tempfile.gettempdir(), "polaris-real"))
DRAFT = "--draft" in ARGS
COUNT, BW, GPU = "--count" in ARGS, "--bw" in ARGS, "--gpu" in ARGS
NAMES = [a for a in ARGS if a not in ("--count", "--bw", "--gpu", "--draft")]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import real3d as R  # noqa: E402  (it puts guides/polaris-cube on the path)
import arrows3d as A  # noqa: E402
import figures as G  # noqa: E402
import render as FLAT  # noqa: E402
from model import AXIS, corner  # noqa: E402

LOOK = hashlib.sha1(open(R.__file__, "rb").read()).hexdigest()[:8]          # a change of real3d.py: everything anew
ARROWS = A.VERSION                                        # of arrows3d.py: only what has such an arrow
BODY, EDGE = 253, 254                                        # an arrow in the picture of numbers
SS = 1 if DRAFT else 2                                                      # drawn at twice the size, as render.py does
PINK, WHITE = G.MARK, (255, 255, 255)
PIECES = list(R.OUTLINES)
SIDES = [(q, i) for q in PIECES for i in range(len(R.OUTLINES[q]))]      # one coloured side of a piece; its number + 1
PICTURES = {"turn.webp": "turn_and_twist", "twist.webp": "turn_and_twist",
            "s1-order.webp": "step1_order", "s1-ready.webp": "step1_ready",
            **{f"s1-{n}.webp": "step1_simple" for n in ("simple", "eight", "next", "map-3", "map-4")},
            **{f"s1-ex-{n}.webp": "step1_example_pictures" for n in range(1, 8)}, **{f"s1-hid-{n}.webp": "step1_example_pictures" for n in range(1, 6)},
            **{f"s2-{n}.webp": "step2_pictures" for n in ("goal", "demo", "check", "white-1", "white-2", *(f"st-{i}" for i in range(1, 10)))},
            **{f"s1-{n}.webp": "step1_case_pictures" for n in ("already", "down", "twisted")},
            **{f"s3-{n}.webp": "step3_pictures" for n in ("front", "ready", "elevator", "swap", "last", "ring")}, "s3-round-2.webp": "step3_round",
            **{f"s2-{n}.webp": "step2_moves" for n in ("cycle", "run-1", "run-2")},
            "s4-close.webp": "the_end", "s4-wrong.webp": "the_end",
            "s3-corners.webp": "step3_corners",
            "s3-round.webp": "step3_round", "s3-goal.webp": "step3_goal",
            "n-front.webp": "notation_front", "n-hold.webp": "notation_hold", "n-corners.webp": "notation_hold", "n-gaps.webp": "notation_hold", "n-ways.webp": "notation_ways",
            **{f"m-{n}.webp": "move_pictures" for n in G.MOVES.values()}, "n-R-r.webp": "move_pictures", "n-read.webp": "notation_read",
            **{f"sheet-{n}.webp": "sheet_pictures" for n in ("hold", "stars", "elevator", "round")}}
BW_PICTURES = {n: PICTURES[n] for n in PICTURES if n.startswith("sheet-")} | {"s1-order.webp": "step1_order"}
BLACK, LIGHT, INSIDE = (22, 22, 20), (222, 220, 214), (170, 168, 162)
LETTER = {rgb: n for rgb, n in zip((R.COLOUR[f] for f in "UDFBRL"), "ORYWGB")}


def grey_pieces(only):
    """The pieces that render.draw(only=...) shows grey."""
    if only is None:
        return ()
    stars = [AXIS[c[5:]] for c in only if isinstance(c, str) and c.startswith("star ")]      # "star F": that one alone
    only = [c for c in only if not (isinstance(c, str) and c.startswith("star "))]
    keep = FLAT.leaf_keys(only)
    names = [corner(c) for c in only if isinstance(c, str) and c not in ("stars", "corners")]
    return tuple(q for q in PIECES if not (q[0] == "star" and ("stars" in only or q[1] in stars)
                                           or q[0] == "corner" and ("corners" in only or q[1] in names)
                                           or q[0] == "leaf" and q[1:] in keep))


def numbers(path, **view):
    """Draws every side of every piece in a flat colour of its own; -> an array of side numbers (0: nothing, 255: the
    skirts, plates and the dark inside; BODY and EDGE: an arrow of arrows3d.py)."""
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
        if o.type == "MESH" and "arrow" in o:
            old.append((o, 0, o.data.materials[0]))
            o.data.materials[0] = A.material("number", (), edge=o["arrow"] == EDGE, flat=o["arrow"])
        elif o.type == "MESH":
            q = next((q for q in PIECES if R.build.pieces[q] == o), None)
            for i in range(len(o.data.materials)):
                old.append((o, i, o.data.materials[i]))
                o.data.materials[i] = flat(SIDES.index((q, i)) + 1 if q else 255)
    try:
        R.render(path, raw=True, gpu=GPU, **view)
    finally:
        for o, i, m in old:
            o.data.materials[i] = m
    a = np.array(Image.open(path).convert("RGBA"))
    return np.where(a[..., 3] > 127, a[..., 0], 0)


def axis_end(name):
    """Where the arrow of a move stands: at its corner, or over the top star for a turn of the whole puzzle ("y")."""
    return (0, 1.3, 0) if name == "y" else corner(name)


def solid_arrows(arrows, view):
    """Puts the arrows (corner, way, wide, ink) into the scene, in place of the old ones."""
    A.clear()
    eye = FLAT.camera(view["front"], view["top"], view["yaw"], view["pitch"], 0, view["at"])[2]
    for c, way, wide, ink in arrows:
        A.put(axis_end(c), way, wide, eye, ink)


def arrow_key(arrows, view):
    """What the arrows add to the name of a finished drawing."""
    eye = FLAT.camera(view["front"], view["top"], view["yaw"], view["pitch"], 0, view["at"])[2]
    leans = (("leans", A.TILT),) if any(A.edge_on(axis_end(a[0]), eye) for a in arrows) else ()
    return (arrows, ARROWS) + leans if arrows else ()


def shot(state, turning, grey, pale, view, px, scale, arrows=()):
    """One Blender picture, its side numbers and those with the arrows, from the store or drawn now."""
    key = repr((sorted(map(repr, state.items())), turning, grey, pale, sorted(view.items()), px, scale, SAMPLES, LOOK) + arrow_key(arrows, view))
    path = os.path.join(STORE, hashlib.sha1(key.encode()).hexdigest()[:16])
    shot.asked[path] = None
    if COUNT:
        return Image.new("RGBA", (px, px), (128, 128, 128, 255)), None, None
    if not os.path.exists(path + ".npy"):
        if SHARE:
            i, n = map(int, SHARE.split("/"))
            if (len(shot.asked) - 1) % n != i - 1:
                return Image.new("RGBA", (px, px), (128, 128, 128, 255)), None, None
        t0 = time.time()
        os.makedirs(STORE, exist_ok=True)
        if not hasattr(R.build, "pieces"):
            R.build()
            print(f"cube built in {time.time() - t0:.0f} s", flush=True)
            t0 = time.time()
        R.paint(state, grey, pale)
        R.pose(view["twist"], (turning[0], -turning[1]) if turning else None)
        where = {k: v for k, v in view.items() if k != "twist"}
        solid_arrows(arrows, view)
        R.render(path + ".png", px=px, samples=SAMPLES, scale=scale, gpu=GPU, **where)
        if arrows:
            np.save(path + ".arrow.npy", numbers(path + ".id.png", px=px, scale=scale, **where))
            A.clear()
        np.save(path + ".part.npy", numbers(path + ".id.png", px=px, scale=scale, **where))
        os.replace(path + ".part.npy", path + ".npy")
        print(f"drawn in {time.time() - t0:.0f} s", flush=True)
    ident = np.load(path + ".npy").astype(int)
    return Image.open(path + ".png").convert("RGBA"), ident, np.load(path + ".arrow.npy").astype(int) if arrows else ident


shot.asked = {}


def lined(state, turning, grey, view, px, scale, mirrored, arrows=()):
    """The black-and-white picture, from the side numbers alone: a black line round every side, white with its colour's
    letter for a piece that matters, light grey for one that doesn't. mirrored: the letters are written the other way
    round, for a floating face, which figures.py mirrors."""
    path = os.path.join(STORE, "bw" + hashlib.sha1(repr((turning, sorted(view.items()), px, scale, LOOK) + arrow_key(arrows, view)).encode()).hexdigest()[:16])
    if not os.path.exists(path + ".npy"):
        os.makedirs(STORE, exist_ok=True)
        if not hasattr(R.build, "pieces"):
            R.build()
        R.paint(state)
        R.pose(view["twist"], (turning[0], -turning[1]) if turning else None)
        where = {k: v for k, v in view.items() if k != "twist"}
        solid_arrows(arrows, view)
        if arrows:
            np.save(path + ".arrow.npy", numbers(path + ".id.png", px=px, scale=scale, **where))
            A.clear()
        np.save(path + ".npy", numbers(path + ".id.png", px=px, scale=scale, **where))
    ident = np.load(path + ".npy").astype(int)
    paint = np.zeros((256, 4), "uint8")
    paint[255] = INSIDE + (255,)
    for n, (q, _) in enumerate(SIDES):
        paint[n + 1] = (LIGHT if q in grey else WHITE) + (255,)
    a = paint[ident]
    edge = np.zeros(ident.shape, bool)
    edge[1:] |= ident[1:] != ident[:-1]
    edge[:, 1:] |= ident[:, 1:] != ident[:, :-1]
    a[grown(edge, 2)] = BLACK + (255,)
    im = Image.fromarray(a, "RGBA")
    for n, (q, i) in enumerate(SIDES):
        mask = ident == n + 1
        if q in grey or not mask.any():
            continue
        from scipy.ndimage import distance_transform_edt     # only for black and white
        room = distance_transform_edt(np.pad(mask, 1))[1:-1, 1:-1]
        y, x = np.unravel_index(int(room.argmax()), room.shape)
        r = room[y, x]
        if r < 13:                                           # no room for a letter
            continue
        font = ImageFont.truetype(G.FONT, int(min(64, r * 1.45)))
        tile = Image.new("L", (160, 160))
        ImageDraw.Draw(tile).text((80, 80), LETTER[tuple(R.piece_colours(state, q)[i])], fill=255, font=font, anchor="mm")
        if mirrored:
            tile = ImageOps.mirror(tile)
        im.paste(Image.new("RGBA", tile.size, BLACK + (255,)), (int(x) - 80, int(y) - 80), tile)
    seen = np.load(path + ".arrow.npy").astype(int) if arrows else ident
    a = np.array(im)
    a[seen == EDGE], a[seen == BODY] = WHITE + (255,), BLACK + (255,)
    return Image.fromarray(a, "RGBA"), ident, seen


def grown(mask, r):
    """The mask and all within r pixels of it: row by row of the disc, only where the mask is."""
    ys, xs = np.nonzero(mask)
    out = np.zeros_like(mask)
    if not len(ys):
        return out
    H, W = mask.shape
    y0, y1, x0, x1 = max(ys.min() - r, 0), min(ys.max() + r + 1, H), max(xs.min() - r, 0), min(xs.max() + r + 1, W)
    m = np.pad(mask[y0:y1, x0:x1], r)
    h, w = m.shape
    far = np.zeros((h, w), bool)
    count = np.pad(np.cumsum(m, axis=1, dtype=np.int32), ((0, 0), (1, 0)))
    for dy in range(-r, r + 1):
        k = int(math.sqrt(r * r - dy * dy))
        hit = np.zeros((h, w), bool)
        hit[:, k:w - k] = count[:, 2 * k + 1:] - count[:, :w - 2 * k] > 0
        far[r:h - r] |= hit[r + dy:h - r + dy]
    out[y0:y1, x0:x1] = far[r:h - r, r:w - r]
    return out


def biggest_part(mask):
    """The biggest connected part of a mask (joined along the sides of the pixels)."""
    runs, parent, before = [], [], []

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for y in np.nonzero(mask.any(axis=1))[0]:
        edge = np.flatnonzero(np.diff(np.pad(mask[y].astype(np.int8), 1)))
        here = []
        for a, b in zip(edge[::2], edge[1::2]):              # a run a..b-1, joined with those that touch it in the row above
            i = len(runs)
            runs.append((y, a, b))
            parent.append(i)
            here.append(i)
            for j in before:
                if runs[j][0] == y - 1 and runs[j][1] < b and a < runs[j][2]:
                    parent[root(i)] = root(j)
        before = here
    size = {}
    for i, (_, a, b) in enumerate(runs):
        size[root(i)] = size.get(root(i), 0) + b - a
    out = np.zeros_like(mask)
    if size:
        best = max(size, key=size.get)
        for i, (y, a, b) in enumerate(runs):
            if root(i) == best:
                out[y, a:b] = True
    return out


def draw(state=None, out=None, front="F", top="U", yaw=None, pitch=None, at=None, cube=False, size=640, axes=(),
         turning=None, twisting=None, zoom=None, fade=None, bg=(251, 250, 247), dist=None, only=None, outline=(), home=(), strong=False):
    """render.draw with the realistic cube; only what the guide's pictures use. The eye is far away (no perspective).
    axes: [(corner, way, "")], a round arrow about that corner; way: "cw", "ccw", "half" for the half click into the
    turning position, "halfback" for the one back; "cw" and "ccw" stand in the scene as solid things, the axis with a ring round it (arrows3d.py); "bow": clockwise, a flat arrow across the corner, for turn.webp, where a ring would be only a line. the third is "twist" for one corner alone. Where a half is pale, or caught in a turn (not both), also the cut between the halves. twisting: (corner, degrees anticlockwise): that corner is caught in the middle of a twist, all the rest is pale.
    outline: pieces, home: places, both ("leaf", "ULB", "B") or ("star", "U"): in the apps' colours, pink the piece and cyan its place."""
    state = state or R.START
    yaw = (0.0 if at else -28.0) if yaw is None else yaw
    pitch = (0.0 if at else 24.0) if pitch is None else pitch
    zoom = zoom or (0.155 if axes else 0.27)
    S = size * SS
    u = max(1, S / 1400)                                     # lines grow with the picture
    pale = tuple(q for q in PIECES if R.side(q, fade) < 0) if fade else ()
    if twisting:
        pale = tuple(q for q in PIECES if q[0] == "star" or q[1] != corner(twisting[0]))
        view_twist = {R.cname(c): 60 + (twisting[1] if R.cname(c) == twisting[0] else 0) for c in R.CORNERS}
    else:
        view_twist = 0 if cube else 60
    view = dict(front=front, top=top, yaw=yaw, pitch=pitch, at=at, twist=view_twist)
    solid = tuple((ax[0], ax[1], A.TWIST if ax[2] == "twist" or twisting else A.WHOLE if ax[0] == "y" else A.TURN, axis_ink(ax)) for ax in axes if ax[1] in ("cw", "ccw"))
    if BW and not COUNT:
        im, ident, seen = lined(state, turning, grey_pieces(only), view, S, 1 / zoom, cube and yaw == 0 and pitch == 0, solid)
    else:
        im, ident, seen = shot(state, turning, grey_pieces(only), pale, view, S, 1 / zoom, solid)
    cam = FLAT.camera(front, top, yaw, pitch, 0, at)

    def project(v):
        c = cam @ np.asarray(v, float)
        return S / 2 + c[0] * S * zoom, S / 2 - c[1] * S * zoom
    blank = ident is None                                    # --count, or another program's share
    im, ident = im.copy(), np.zeros((S, S), int) if blank else ident
    clear_of = np.ones((S, S), bool) if blank else (seen != BODY) & (seen != EDGE)      # no line crosses a solid arrow

    def lay(mask, ink):                                      # a line on the picture, with a soft edge
        soft = Image.fromarray(((mask & clear_of) * 255).astype("uint8"))
        im.paste(Image.new("RGBA", im.size, ink + (255,)), (0, 0), soft)

    turn = (turning[0], -turning[1]) if turning else None
    place = R.matrices(view_twist, turn)
    for ax in axes:                                          # the cut between the two halves
        if not ax[1] or cube or twisting or bool(fade) == bool(turning):      # pale and caught in a turn: no line
            continue
        half = np.zeros(256, int)
        for n, (q, _) in enumerate(SIDES):
            half[n + 1] = 1 if R.side(q, ax[0]) > 0 else -1
        h = half[ident]
        a, b = grown(h > 0, round(4 * u)), grown(h < 0, round(4 * u))             # the pieces don't touch: where both are near
        cut = a & b
        lay(grown(cut, round(4 * u)), WHITE)
        lay(grown(cut, round(u)), PINK)
    for names, rim, ink in ((() if BW else home, G.RIM_DARK, G.CYAN), (outline, WHITE, BLACK if BW else G.PINK)):
        mask = np.zeros(ident.shape, bool)
        for key in G.ring_keys(names):                       # the star, or the biggest visible part of the leaf's bigger side
            sides = [i + 1 for i, (q, _) in enumerate(SIDES) if q == key]
            seen_part = biggest_part(np.isin(ident, sides) if key[0] == "star" else ident == max(sides, key=lambda i: size_of(ident, i)))
            if key[0] == "leaf" or seen_part.sum() > 0.004 * S * S:       # not the slivers of a star on a hidden side, seen through a gap
                mask |= seen_part
        if mask.any():
            lay(grown(mask, round((14 if strong else 9) * u)) & ~mask, rim)      # strong: seen also on a leaf, star and corner of one colour
            lay(grown(mask, round((10 if strong else 6) * u)) & ~mask, ink)
    d = ImageDraw.Draw(im)

    def stroke(pts, width, ink):
        pts = [project(q) for q in pts]
        d.line(pts, fill=WHITE + (255,), width=round((width + 8) * u), joint="curve")
        d.line(pts, fill=ink + (255,), width=round(width * u), joint="curve")

    def head(tip, back, width, ink, edge):
        (x, y), (bx, by) = project(tip), project(back)
        n = (math.hypot(x - bx, y - by) or 1.0) / u
        ux, uy = (x - bx) / n * width * 3.2, (y - by) / n * width * 3.2
        pts = [(x + ux, y + uy), (x - ux * 0.3 - uy * 0.75, y - uy * 0.3 + ux * 0.75),
               (x - ux * 0.3 + uy * 0.75, y - uy * 0.3 - ux * 0.75)]
        if edge:                                             # half of it outside; before the line, which it would cross
            d.line(pts + pts[:2], fill=WHITE + (255,), width=round(8 * u), joint="curve")
        else:
            d.polygon(pts, fill=ink + (255,))

    for ax in axes:                                          # which way it goes: a round arrow about the corner's axis,
        if ax[0] == "y":
            continue
        p, ink = np.array(corner(ax[0]), float), axis_ink(ax)    # on the reader's side
        k = p / math.sqrt(3)
        to_eye = cam[2] - (cam[2] @ k) * k
        to_eye /= np.linalg.norm(to_eye)
        if ax[1] in ("cw", "ccw"):                           # a turn or a twist: solid, in the scene already
            continue
        sign = -1 if ax[1] in ("bow", "halfback") else 1
        way, out, width = (math.radians(250), 1.2, 12) if ax[1] == "bow" else (math.radians(60), 1.02, 11)      # half a click: as long as the way it goes
        arc = [p * out + 0.5 * (math.cos(t) * to_eye + sign * math.sin(t) * np.cross(k, to_eye))
               for t in np.linspace(-way / 2, way / 2 - 0.15, 40)]
        if abs(cam[2] @ k) < 0.2:                            # seen from the side it is a line: only its near half
            arc = [q for q in arc if (q - p * out) @ to_eye > 0.05]
        if abs(cam[2] @ k) < 0.42:                           # and it lies across the corner, not in the air beside it
            arc = [q - p * (out - ON_CORNER) for q in arc]
            if abs(cam[2] @ k) >= 0.2:                       # a bent one is shorter: its tip stays off the leaves
                arc = arc[2:-9]
        head(arc[-1], arc[-4], 9, ink, True)
        stroke(arc, width, ink)
        head(arc[-1], arc[-4], 9, ink, False)

    draw.spots = {}                                          # the middle of each corner side that is seen
    for n, (q, i) in enumerate(SIDES):
        if q[0] == "corner" and (blank or (ident == n + 1).any()):
            letter, pts = R.OUTLINES[q][i]
            x, y = project(place[q] @ np.mean(pts, axis=0))
            draw.spots[("corner", q[1], AXIS[letter])] = (x / SS, y / SS)
        elif q[0] == "leaf":                                 # the middle of a leaf's bigger side
            count = size_of(ident, n + 1)
            if count > draw.spots.get(q, (0, 0, -1))[2]:
                x, y = project(place[q] @ np.mean(R.OUTLINES[q][i][1], axis=0))
                draw.spots[q] = (x / SS, y / SS, count)
    im = im.resize((size, size), Image.LANCZOS)
    back = Image.new("RGBA", im.size, tuple(bg) + (255,))
    back.alpha_composite(im)
    return back.convert("RGB")


ON_CORNER = 0.78           # how far out along the corner's axis an arrow seen from the side lies; 1 is the corner's tip


def axis_ink(ax):
    return tuple(ax[3]) if len(ax) > 3 else G.INK


def letters_for_swatches(im, colours, y, r=26, gap=34):
    """figures.swatches in black and white: the two letters with a plus."""
    font = ImageFont.truetype(G.FONT, 52)
    ImageDraw.Draw(im).text((im.width / 2, y), " + ".join(LETTER[tuple(c)] for c in colours), fill=BLACK + (255,), font=font, anchor="mm")
    return im


def size_of(ident, n):
    """How much of side n is seen. A leaf's two sides are often as large as each other: then the one of its own star's face counts more, so that the
    leaves round a corner that is looked at straight are all marked on the same side."""
    q, i = SIDES[n - 1]
    return int((ident == n).sum()) * (1.1 if q[0] == "leaf" and AXIS[R.OUTLINES[q][i][0]] == q[2] else 1)


def main():
    pictures = BW_PICTURES if BW else PICTURES
    names = NAMES or list(pictures)
    if BW:
        arrow = G.round_arrow
        G.INK, G.MARK, G.swatches, G.BW = BLACK, BLACK, letters_for_swatches, True
        G.round_arrow = lambda *a, **k: arrow(*a, ink=BLACK, **k)
    FLAT.draw = draw                                         # figures.py imports it when it draws
    FLAT.COLOUR = dict(R.COLOUR)                             # the colour samples, as on the cube
    G.OUT = tempfile.mkdtemp()                               # figures.py never writes into the guide itself
    t0 = time.time()
    for fn in dict.fromkeys(pictures[n] for n in names):
        getattr(G, fn)()
    print(f"{len(names)} pictures, {len(shot.asked)} single drawings, {time.time() - t0:.0f} s", flush=True)
    to = OUT or os.path.join(G.HERE, "img", *(["bw"] if BW else []))
    if not COUNT and not SHARE:
        os.makedirs(to, exist_ok=True)
        for n in names:
            shutil.copy(os.path.join(G.OUT, n), os.path.join(to, n))
            w = n.replace(".webp", "-wide.webp")                      # its layout for a computer, if it has one
            if os.path.exists(os.path.join(G.OUT, w)):
                shutil.copy(os.path.join(G.OUT, w), os.path.join(to, w))
            print("wrote", os.path.join(to, n))
    shutil.rmtree(G.OUT)


if __name__ == "__main__":
    main()
