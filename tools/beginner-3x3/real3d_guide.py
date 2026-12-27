"""The 3x3 beginner guide's pictures with realistic cubes (2026-12-22, after the bandaged 5x5 guide's; the look is
from the photos of his own 3x3 that Boaz sent that day).

The guide's own figures.py draws every picture; this only swaps how a cube is drawn. Where figures.cube() would draw
the cube's body and stickers as flat polygons, a Blender picture of the same cube goes in: rounded black cubies with
square stickers inset by a black rim, as on Boaz's cube, the same colours, grey where the guide has grey. The camera
is orthographic and looks along the guide's own (1, 1, 1) direction at the same scale, so everything figures.py draws
on top (arrows, thick and orange outlines, "front", the moves) stays where it was. The flat top views (figures.top)
stay flat, in
the same colours. Same idea as tools/bandaged-5x5/real3d_guide.py, adapted to this figures.py.

    pip install bpy pillow             # Blender as a Python package (Python 3.13)
    python3 tools/beginner-3x3/real3d_guide.py [--out DIR] [--samples N] [--shadows] [name.svg ...]

Run it after every change to figures.py, in place of figures.py: it writes each picture into
guides/beginner-3x3/img/ (or DIR/img/), each cube inside as a WebP picture. With names, only those pictures are drawn
and nothing else in img/ changes. --shadows: all the shadow faces of figures.SHADOWS, also those that Boaz hasn't
approved; use it with --out, so that the guide's own pictures stay.
"""
import base64
import io
import math
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GUIDE = os.path.join(ROOT, "guides", "beginner-3x3")
ARGS = sys.argv[1:]
OUT, SAMPLES, NAMES, SHADOWS = None, "32", [], False
while ARGS:
    a = ARGS.pop(0)
    if a == "--out":
        OUT = os.path.abspath(ARGS.pop(0))
    elif a == "--samples":
        SAMPLES = ARGS.pop(0)
    elif a == "--shadows":
        SHADOWS = True
    else:
        NAMES.append(a)
IMG = os.path.join(OUT, "img") if OUT else os.path.join(GUIDE, "img")
os.makedirs(IMG, exist_ok=True)

sys.path.insert(0, GUIDE)
sys.argv = sys.argv[:1]
import model as M  # noqa: E402
import figures as G  # noqa: E402
if SHADOWS:
    G.APPROVED = set(G.SHADOWS)
import bpy  # noqa: E402
import bmesh  # noqa: E402
from mathutils import Vector  # noqa: E402
from PIL import Image  # noqa: E402

# Boaz's cube (photos 2026-12-22): near-black body, bright stickers, a light green, a deep red.
PLASTIC = {"yellow": "#f2e01c", "white": "#f1f1ee", "blue": "#2350c8", "green": "#46b84a",
           "red": "#c8202e", "orange": "#fb8a1c", "grey": "#a9a7a1"}
BODY = "#070708"
# The flat top views get the colours the rendered cubes come out in, so one page has one set of colours.
ICON_HEX = dict(G.HEX)
G.HEX.update({"yellow": "#f8e843", "white": "#fbfbfa", "blue": "#3d5dce", "green": "#52b85a",
              "red": "#cb3f48", "orange": "#fb923c", "grey": "#afaea9"})
FACE_BY_HEX = {v: k for k, v in G.HEX.items()}
K3 = math.sqrt(1.5)       # the guide's drawing: 1 model unit across the view = s * K3 drawing units
SS = 3                    # picture pixels per drawing unit (sharp when zoomed or on a phone)
S0 = 36                   # the size the cubes are drawn at (the guide's case pictures); other sizes are scaled
CUBIE = 0.485             # half a cubie (a little gap between cubies)
STICKER = 0.39            # half a sticker: a black rim of about a tenth of the cubie, as on Boaz's cube
CORNER = 0.07             # radius of a sticker's round corners


def linear(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def material(name, colour, rough, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = linear(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    return m


def turned(v):
    """Model (right, up, front) to Blender (right, back, up)."""
    return v[0], -v[2], v[1]


def rounded(lo, hi, mat, bevel):
    """A box with rounded edges, given by two corners in the model's axes."""
    a, b = turned(lo), turned(hi)
    bpy.ops.mesh.primitive_cube_add(size=1, location=[(x + y) / 2 for x, y in zip(a, b)])
    o = bpy.context.object
    o.scale = [abs(x - y) for x, y in zip(a, b)]
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    m = o.modifiers.new("round", "BEVEL")
    m.width, m.segments = bevel, 4
    o.data.materials.append(mat)
    for p in o.data.polygons:
        p.use_smooth = True
    o.modifiers.new("flat", "WEIGHTED_NORMAL")
    return o


def sticker(p, n, mat):
    """A flat square sticker with round corners, just proud of the cubie's face."""
    u, v = G.axes(n)
    ring = []
    for cu, cv, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for k in range(9):
            t = math.radians(a0 + k * 90 / 8)
            ring.append((cu * (STICKER - CORNER) + CORNER * math.cos(t), cv * (STICKER - CORNER) + CORNER * math.sin(t)))
    at = lambda a, b, d: turned([p[i] + a * u[i] + b * v[i] + d * n[i] for i in range(3)])
    k = len(ring)
    verts = [at(a, b, d) for d in (0.47, CUBIE + 0.012) for a, b in ring]
    faces = [list(range(k)), list(range(k, 2 * k))] + [[i, (i + 1) % k, k + (i + 1) % k, k + i] for i in range(k)]
    me = bpy.data.meshes.new("sticker")
    me.from_pydata(verts, [], faces)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = bpy.data.objects.new("sticker", me)
    bpy.context.collection.objects.link(o)
    m = o.modifiers.new("round", "BEVEL")
    m.width, m.segments = 0.008, 2
    return o


def aim(o, at):
    o.rotation_euler = (Vector(at) - o.location).to_track_quat("-Z", "Y").to_euler()


def light(kind, at, power, size):
    bpy.ops.object.light_add(type=kind, location=at)
    o = bpy.context.object
    o.data.energy, o.data.size = power, size
    aim(o, (0, 0, 0))


def setup(scale, w, h):
    """An empty scene (no floor, no table), soft lights, an orthographic camera along (1, 1, 1)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    # one big light square on to each face we see, so no side looks in shadow (Boaz, 2026-12-22: "remove the shadow")
    light("AREA", (-2, 2, 12), 900, 8)
    light("AREA", (-3, -12, 2), 950, 8)
    light("AREA", (12, 3, 2), 850, 8)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.93, 1, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.45
    bpy.ops.object.camera_add(location=turned((30, 30, 30)))
    cam = bpy.context.object
    aim(cam, (0, 0, 0))
    cam.data.type, cam.data.ortho_scale, cam.data.clip_end = "ORTHO", scale, 100
    sc.camera = cam
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", int(SAMPLES), True
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.film_transparent = "PNG", True


def build(fills):
    """fills: ((piece, normal, colour name), ...) for every sticker of the cube."""
    body = material("body", BODY, 0.3, 0.15)
    mm = {c: material(c, h, 0.35 if c != "grey" else 0.5, 0.2) for c, h in PLASTIC.items()}
    rounded([-1.45] * 3, [1.45] * 3, body, 0.1)           # the core, so no light shows through the gaps
    for p in M.PIECES:
        rounded([c - CUBIE for c in p], [c + CUBIE for c in p], body, 0.08)
    for p, n, c in fills:
        sticker(p, n, mm[c])


def build_plates(fills, plates):
    """The shadow faces: a black plate each, its stickers on the side that faces the cube. Drawn without the cube, which would
    put them in its shadow: a white sticker there would look grey."""
    body = material("body", BODY, 0.3, 0.15)
    mm = {c: material(c, h, 0.35 if c != "grey" else 0.5, 0.2) for c, h in PLASTIC.items()}
    for n in plates:
        ax, out = [i for i in range(3) if n[i]][0], 1.5 + G.SHADOW_D
        lo, hi = [-1.485] * 3, [1.485] * 3
        lo[ax], hi[ax] = sorted((n[ax] * out, n[ax] * (out + 0.12)))
        rounded(lo, hi, body, 0.05)
        for p, m, c in fills:
            if m == n:
                q = list(p)
                q[ax] = n[ax] * (out + 0.48)
                sticker(q, tuple(-k for k in n), mm[c])


def draw():
    path = os.path.join(G.OUT, "_tmp.png")
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    img = Image.open(path).convert("RGBA")
    img.load()
    os.remove(path)
    return img


CACHE = {}


def picture(key):
    """key -> (RGBA picture, x, y, w, h in drawing units, relative to where figures.py put the cube)."""
    fills, size, plates = key
    if (fills, plates) in CACHE:        # the cheat sheet's copy is the same cube at another size: drawn once
        img, *box = CACHE[fills, plates]
        return (img, *(v * size / S0 for v in box))
    s = S0
    xy = [G.proj((a, b, c), 0, 0, s) for a in (-1.6, 1.6) for b in (-1.6, 1.6) for c in (-1.6, 1.6)]
    for n in plates:
        ax = [i for i in range(3) if n[i]][0]
        far = n[ax] * (1.65 + G.SHADOW_D)
        xy += [G.proj((a, b)[:ax] + (far,) + (a, b)[ax:], 0, 0, s) for a in (-1.6, 1.6) for b in (-1.6, 1.6)]
    rx, ry = max(abs(x) for x, _ in xy) + 2, max(abs(y) for _, y in xy) + 2
    w, h = round(2 * rx * SS), round(2 * ry * SS)
    setup(2 * max(rx, ry) / (s * K3), w, h)
    build(fills)
    img = draw()
    if plates:
        setup(2 * max(rx, ry) / (s * K3), w, h)
        build_plates(fills, plates)
        img = Image.alpha_composite(draw(), img)
    res = (img, -rx, -ry, 2 * rx, 2 * ry)
    print(f"  drawn: {res[0].size}", flush=True)
    CACHE[fills, plates] = res
    return picture(key)


# ---- figures.py, with the realistic cube ------------------------------------------------------
FLAT = re.compile(r'class="body"|fill="#[0-9a-f]{6}" class="ln" stroke-width="1"/>')
ORIG_CUBE = G.cube


def cube(f, st, ox, oy, s=30, hot=(), track=(), show=None, shadows=()):
    k = len(f.p)
    ORIG_CUBE(f, st, ox, oy, s, hot=hot, track=track, show=show, shadows=shadows)
    for i in range(k, len(f.p)):
        if FLAT.search(f.p[i]):
            f.p[i] = re.sub(r"^<polygon", '<polygon data-flat="1"', f.p[i])
    fills = tuple((p, n, FACE_BY_HEX[G.sticker_colour(st, p, n, show)]) for p in M.PIECES for n in M.normals(p))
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
        if 'data-flat="1"' in e:
            continue
        m = re.fullmatch(r"<!--REAL(\d+)-->", e)
        if not m:
            parts.append(e)
            continue
        key, x, y = self.real[int(m.group(1))]
        img, dx, dy, w, h = picture(key)
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=88, method=6)
        data = base64.b64encode(buf.getvalue()).decode()
        parts.append(f'<image x="{x + dx:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="{h:.1f}" '
                     f'href="data:image/webp;base64,{data}"/>')
    with open(os.path.join(G.OUT, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" role="img" '
                 f'aria-label="{self.label}">{G.STYLE}' + "\n".join(parts) + "</svg>\n")
    print(f"wrote img/{name}", flush=True)
    DONE.add(name)


def main():
    G.os.makedirs(G.OUT, exist_ok=True)
    for fn in (lambda: G.fig_notation(2, "notation.svg"), lambda: G.fig_notation(4, "notation-wide.svg"),
               lambda: G.fig_steps(2, "steps.svg"), lambda: G.fig_steps(5, "steps-wide.svg"),
               G.fig_cross_goal, G.fig_goals, lambda: G.fig_cross_idea(2, "cross-idea.svg"),
               lambda: G.fig_cross_idea(4, "cross-idea-wide.svg"), G.fig_cross, G.fig_corners, G.fig_middle, G.fig_yellow_cross, G.fig_cross_sides,
               G.fig_corner_cycle, G.fig_twist, G.fig_twist_mess):
        fn()
    G.HEX.update(ICON_HEX)              # the menu icon stays as it was
    G.fig_icon()


if __name__ == "__main__":             # video/realistic.py imports the cube from here
    G.cube, G.Fig.save = cube, save
    G.OUT = tempfile.mkdtemp()          # figures may remove old files in its folder: draw elsewhere, then copy
    main()
    for name in os.listdir(G.OUT):
        if not NAMES or name in NAMES:
            shutil.copy(os.path.join(G.OUT, name), os.path.join(IMG, name))
    shutil.rmtree(G.OUT)
    if NAMES and set(NAMES) - DONE:
        print("not drawn:", sorted(set(NAMES) - DONE))
