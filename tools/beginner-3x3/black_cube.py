"""The old 3x3 of the guide's pictures: a black cube with square stickers (Boaz's cube in the photos of 2026-12-22).

The guide draws his GAN cube now (cube3d.py, #185). This one stays as it was for the videos (video/realistic.py) and for the
app's test photos (apps/beginner-3x3/test/make_photos.py): the app must go on reading black cubes. pip install bpy pillow
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "beginner-3x3"))
import model as M  # noqa: E402
import figures as G  # noqa: E402
import bpy  # noqa: E402
import bmesh  # noqa: E402
from mathutils import Vector  # noqa: E402

# Boaz's cube (photos 2026-12-22): near-black body, bright stickers, a light green, a deep red.
PLASTIC = {"yellow": "#f2e01c", "white": "#f1f1ee", "blue": "#2350c8", "green": "#46b84a",
           "red": "#c8202e", "orange": "#fb8a1c", "grey": "#a9a7a1"}
BODY = "#070708"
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


def setup(scale, w, h, samples=32):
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
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", samples, True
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
