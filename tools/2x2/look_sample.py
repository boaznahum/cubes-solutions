"""The sample of the look (#170): the photo, and beside it the drawn cube from the same place; under it a cube as in the guide.

    pip install bpy pillow numpy scipy scikit-image
    python3 -B tools/2x2/look_sample.py [--samples N] [--out FILE]        # tools/2x2/review/look-sample.png

The place of the camera is worked out from points of the photo (POINTS: corners of the cube, read off by eye).
"""
import argparse
import math
import os
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "2x2")]
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
import cube3d as C  # noqa: E402
import figures as G  # noqa: E402
import model as M  # noqa: E402

OPT = argparse.ArgumentParser()
OPT.add_argument("--samples", type=int, default=64)
OPT.add_argument("--out", default=os.path.join(HERE, "review", "look-sample.png"))
OPT = OPT.parse_args()
TMP = tempfile.mkdtemp()
F, B, U, D, RI, L = (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0)


def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.95, 0.96, 1, 1)
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", OPT.samples, True
    r.resolution_percentage = 100
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.film_transparent = "PNG", True
    return sc


def light(at, power, size):
    bpy.ops.object.light_add(type="AREA", location=at)
    o = bpy.context.object
    o.data.energy, o.data.size = power, size
    o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()


def render(sc):
    sc.render.filepath = os.path.join(TMP, "x.png")
    bpy.ops.render.render(write_still=True)
    return Image.open(sc.render.filepath).convert("RGBA")


# ---- the photos ------------------------------------------------------------------------------------------------------
def solve(points, size, layer=None):
    """points: {(corner of the cube, in the turned layer or not): pixel}. Gives camera rotation, place, focal length, angle."""
    w, h = size
    world = np.array([p for (p, _), _ in points], float)
    moved = np.array([m for (_, m), _ in points])
    pix = np.array([q for _, q in points], float)

    def shot(x):
        rot = Rotation.from_rotvec(x[:3]).as_matrix()              # not Blender's: its numbers are too coarse to solve with
        pts = world.copy()
        if layer:
            pts[moved] = pts[moved] @ Rotation.from_rotvec(-np.radians(x[7]) * np.array(layer)).as_matrix().T
        c = pts @ rot.T + x[3:6]
        return np.stack([w / 2 + x[6] * 1000 * c[:, 0] / -c[:, 2], h / 2 - x[6] * 1000 * c[:, 1] / -c[:, 2]], 1)

    best = None
    for f in (1.0, 1.6):
        for a in ((-45, 45) if layer else (0,)):
            r = least_squares(lambda x: np.append((shot(x) - pix).ravel(), (x[6] - 1.3) * 3), [0.02, 0.02, 0, 0, 0, -5, f, a], x_scale=[.1, .1, .1, 1, 1, 1, 1, 30])
            if best is None or r.cost < best.cost:
                best = r
    print("  off by", np.abs(shot(best.x) - pix).mean().round(1), "pixels; angle", best.x[7].round(1), "focal", best.x[6].round(2))
    return best.x


def beside(name, pieces, points, layer=None):
    photo = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    x = solve(points, photo.size, layer)
    sc = scene()
    C.cube(pieces, (layer, x[7]) if layer else None)
    rot = Matrix.Rotation(np.linalg.norm(x[:3]) + 1e-12, 3, Vector(x[:3]))
    m = (C.TURN @ rot.transposed()).to_4x4()
    m.translation = C.TURN @ rot.transposed() @ -Vector(x[3:6])
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.collection.objects.link(cam)
    cam.matrix_world, sc.camera = m, cam
    cam.data.sensor_fit, cam.data.sensor_width, cam.data.lens = "HORIZONTAL", 36, x[6] * 1000 * 36 / photo.width
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.75
    light(C.TURN @ rot.transposed() @ Vector((-3, 6, 9)), 480, 5)
    sc.render.resolution_x, sc.render.resolution_y = photo.size
    sc.render.resolution_percentage = 63
    img = render(sc).resize(photo.size, Image.LANCZOS)
    back = Image.new("RGBA", photo.size, "#d9d7d3")
    back.alpha_composite(img)
    return photo, back.convert("RGB")


def rim(img):
    """A fine line round it, so that white can be seen on a white page."""
    wide = Image.new("RGBA", img.size, C.LOOK["rim"])
    wide.putalpha(img.getchannel("A").filter(ImageFilter.MaxFilter(5)))
    wide.alpha_composite(img)
    return wide


# ---- as in the guide: the camera and lights of the guide's pictures, the drawn outline on top -------------------------
def in_guide(st, show, hot, track, shadows):
    """The same picture twice: on white, and as on a phone in the dark look."""
    s, k = 150, 1                                               # drawing units a piece edge, pixels a unit
    e = 1.0
    xy = [G.proj((a, b, c), 0, 0, s) for a in (-e, e) for b in (-e, e) for c in (-e, e)]
    for name in shadows:
        n = G.HIDDEN[name]
        i = G.axis(n)
        xy += [G.proj((a, b)[:i] + (n[i] * (1.13 + G.SHADOW_D),) + (a, b)[i:], 0, 0, s) for a in (-e, e) for b in (-e, e)]
    rx, ry = max(abs(x) for x, _ in xy) + 12, max(abs(y) for _, y in xy) + 22
    col = lambda p, n: M.col(st, p, n) if show(st, p) else "grey"

    def shoot(fill):
        sc = scene()
        sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.93, 1, 1)
        sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.45
        light((-2, 2, 12), 900, 8), light((-3, -12, 2), 950, 8), light((12, 3, 2), 850, 8)
        fill()
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
        bpy.context.collection.objects.link(cam)
        cam.location = C.TURN @ Vector((30, 30, 30))
        cam.rotation_euler = (-cam.location).to_track_quat("-Z", "Y").to_euler()
        cam.data.type, cam.data.ortho_scale, cam.data.clip_end = "ORTHO", 2 * max(rx, ry) / (s * math.sqrt(1.5)), 100
        sc.camera = cam
        sc.render.resolution_x, sc.render.resolution_y = round(2 * rx * k), round(2 * ry * k)
        return render(sc)

    def plates():
        for name in shadows:
            n = G.HIDDEN[name]
            C.plate(n, {p: col(p, n) for p in G.CORNERS if G.on(p, n)}, 1 + G.SHADOW_D)

    drawn = rim(shoot(plates))
    drawn.alpha_composite(rim(shoot(lambda: C.cube({p: {n: col(p, n) for n in G.faces_of(p)} for p in G.CORNERS}))))

    def ring(p, n, out):                                        # follows the piece: small rounds outside, the big one inside
        i = G.axis(n)
        a, b = [q for q in range(3) if q != i]
        pts = []
        for ca, cb, r in ((0, 0, C.R), (1, 0, C.OUT), (1, 1, C.OUT), (0, 1, C.OUT)):
            lo, hi = 0.02, 0.985
            ma, mb = (hi - r if ca else lo + r), (hi - r if cb else lo + r)
            t0 = {(0, 0): 180, (1, 0): 270, (1, 1): 0, (0, 1): 90}[ca, cb]
            for j in range(13):
                t = math.radians(t0 + j * 7.5)
                q = [0.0] * 3
                q[a], q[b], q[i] = p[a] * (ma + r * math.cos(t)), p[b] * (mb + r * math.sin(t)), n[i] * out
                x, y = G.proj(q, rx, ry, s)
                pts.append((x * k, y * k))
        return pts + pts[:2]

    faces = [(n, 1) for n in G.VIEW] + [(G.HIDDEN[q], 1 + G.SHADOW_D) for q in shadows]
    x0, y0, x1, y1 = drawn.getbbox()
    both = []
    for dark in (False, True):
        img = Image.new("RGBA", drawn.size, "#16171a" if dark else "#ffffff")
        img.alpha_composite(drawn)
        d = ImageDraw.Draw(img)
        for who, colour, w in ((hot, "#ecebe6" if dark else "#1f1f1c", 6), (track, "#1f1f1c", 12), (track, "#f08a24", 7)):
            for p in who:
                for n, out in faces:
                    if G.on(p, n) and (out == 1 or who is track):
                        d.line(ring(p, n, out), fill=colour, width=w, joint="curve")
        for name in shadows:
            x, y = G.proj([v * (1 + G.SHADOW_D) for v in G.HIDDEN[name]], rx, ry, s)
            dx, dy = {"left": (0.5, 1.35), "back": (-0.5, 1.35), "bottom": (-1.2, 0.95)}[name]
            d.text(((x + dx * s) * k, (y + dy * s) * k), name, font=font(24), fill="#a6a49b" if dark else "#6b6a64", anchor="mm")
        both.append(img.convert("RGB").crop((max(x0 - 20, 0), max(y0 - 20, 0), min(x1 + 20, img.width), min(y1 + 20, img.height))))
    return both


def font(size):
    for f in ("DejaVuSans.ttf", "LiberationSans-Regular.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


SCRAMBLED = {(-1, 1, 1): {F: "green", U: "red", L: "white"}, (1, 1, 1): {F: "red", U: "blue", RI: "yellow"},
             (-1, -1, 1): {F: "yellow", L: "red", D: "green"}, (1, -1, 1): {F: "orange", RI: "blue", D: "white"}}
SCRAMBLED.update({(a, b, -1): {(a, 0, 0): SCRAMBLED[a, b, 1][a, 0, 0], (0, b, 0): SCRAMBLED[a, b, 1][0, b, 0], B: "red"}
                  for a in (-1, 1) for b in (-1, 1)})           # the back isn't in the photo
FACES = {F: "red", L: "blue", RI: "green", U: "yellow", D: "white", B: "orange"}
SOLVED = {(a, b, c): {n: FACES[n] for n in ((a, 0, 0), (0, b, 0), (0, 0, c))} for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)}
ED = 0.985                                                      # the rounded corners lie a little inside the box
POINTS = {
    "scrambled-face-1": [(((-ED, ED, 1), False), (378, 303)), (((ED, ED, 1), False), (1261, 306)), (((ED, -ED, 1), False), (1262, 1192)),
                         (((-ED, -ED, 1), False), (372, 1190)), (((0, 0, 1), False), (822, 743)), (((0, ED, 1), False), (821, 300)),
                         (((-ED, 0, 1), False), (375, 744)), (((ED, 0, 1), False), (1262, 742))],
    "turning-1": [(((-ED, ED, 1), False), (248, 190)), (((ED, ED, 1), False), (1262, 155)), (((-ED, 0, 1), False), (270, 693)),
                  (((ED, 0, 1), False), (1297, 645)), (((0, ED, 1), False), (764, 172)),
                  (((ED, 0, 1), True), (592, 670)), (((ED, -ED, 1), True), (618, 1220)), (((-ED, 0, 1), True), (167, 765)),
                  (((-ED, -ED, 1), True), (183, 1190)), (((ED, 0, -1), True), (1396, 675)), (((ED, -ED, -1), True), (1435, 1140))]}


def guide_picture():
    """The last cube of the guide's corner-4.svg: the state, what is grey, the outline and the hidden faces, all from figures.py."""
    seen = []
    G.cube = lambda f, st, ox, oy, s=52, **k: seen.append((st, k))
    G.Fig.save = lambda f, name: seen.append(name)
    G.fig_step1()
    st, k = seen[seen.index("corner-4.svg") - 1]
    return in_guide(st, k["show"], k.get("hot", ()), k["track"], k["shadows"])


def main():
    a = beside("scrambled-face-1", SCRAMBLED, POINTS["scrambled-face-1"])
    b = beside("turning-1", SOLVED, POINTS["turning-1"], layer=D)
    g = guide_picture()
    w = 1000
    fit = lambda im: im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    rows = [("Photo", "Drawn, from the same place", [fit(i) for i in a]), ("Photo", "Drawn, the same turn", [fit(i) for i in b]),
            ("As in the guide", "The same on a dark phone", [fit(i) for i in g])]
    page = Image.new("RGB", (2 * w + 60, sum(max(i.height for i in r[2]) + 80 for r in rows) + 20), "white")
    d, y = ImageDraw.Draw(page), 0
    for left, right, pair in rows:
        for t, im, x in ((left, pair[0], 20), (right, pair[1], w + 40)):
            d.text((x, y + 44), t, font=font(34), fill="#1f1f1c", anchor="lm")
            page.paste(im, (x, y + 80))
        y += max(i.height for i in pair) + 80
    os.makedirs(os.path.dirname(OPT.out) or ".", exist_ok=True)
    page.save(OPT.out, optimize=True)
    print("wrote", OPT.out, page.size)


if __name__ == "__main__":
    main()
