"""Boaz's 2x2 as a Blender drawing: coloured plastic, no stickers, no black border (#170). All numbers of the look are in
guides/2x2/look.json, measured on the photos in photos/.

    import cube3d as C
    sc = C.scene(32); C.cube(pieces); C.guide_view(sc, scale, w, h); C.render(sc)     # pieces: {corner: {outward direction: colour name}}, corner = (±1, ±1, ±1)

Axes as in guides/2x2/model.py: right, up, front. pip install bpy pillow numpy scikit-image
"""
import json
import math
import os
import tempfile

import bpy
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageFilter

LOOK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "2x2", "look.json")))
R, GAP, OUT, IN, CAP = (LOOK[k] for k in ("round", "gap", "outer_edge", "inner_edge", "cap"))
SCREW = LOOK["screw"]
TURN = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))               # model (right, up, front) to Blender (right, back, up)
GRID = 0.0085                                                   # the step of the net a piece is made on


def linear(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def material(name):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    colour = {"inside": LOOK["inside"], "screw": SCREW["colour"], "slot": "#4b4842"}.get(name) or LOOK["colours"][name]
    b.inputs["Base Color"].default_value = linear(colour)
    b.inputs["Roughness"].default_value = {"inside": 0.6, "screw": 0.45}.get(name, LOOK["roughness"])
    b.inputs["Metallic"].default_value = 0.4 if name == "screw" else 0
    return m


# ---- one piece: how far a point is from its surface (below 0: inside) ------------------------------------------------
def joined(a, b, r):
    """Where two surfaces meet, an edge rounded by r."""
    return np.minimum(np.maximum(a, b), -r) + np.hypot(np.maximum(a + r, 0), np.maximum(b + r, 0))


def outline(a, b):
    """The piece's side seen straight on: a square, a small round outside, smaller ones next to the other pieces, the big round at the middle of the cube's side."""
    lo, hi = GAP / 2, 1
    d = np.maximum(np.maximum(a - hi, lo - a), np.maximum(b - hi, lo - b))
    for sa, sb, r in ((0, 0, R), (1, 0, IN), (0, 1, IN), (1, 1, OUT)):
        p = (a - hi if sa else lo - a) + r
        q = (b - hi if sb else lo - b) + r
        d = np.where((p > 0) & (q > 0), np.hypot(p, q) - r, d)
    return d


def distance(x, y, z):
    slab = lambda t: np.maximum(t - 1, GAP / 2 - t)
    return np.maximum.reduce([joined(outline(x, y), slab(z), IN), joined(outline(y, z), slab(x), IN), joined(outline(x, z), slab(y), IN)])


_net = {}


def net(thick=None):
    """(points, triangles, slot of each triangle, normals). thick: only the outer skin of the z side, for a floating face."""
    if thick not in _net:
        from skimage.measure import marching_cubes              # here, so that the videos, with their saved nets, do without it
        t = np.arange(-2 * GRID, 1 + 3 * GRID, GRID)
        f = lambda x, y, z: distance(x, y, z) if thick is None else np.maximum(joined(outline(x, y), np.maximum(z - 1, 1 - thick - z), IN), -9)
        v, tri, _, _ = marching_cubes(f(*np.meshgrid(t, t, t, indexing="ij")).astype(np.float32), 0, spacing=(GRID,) * 3)
        v = v + t[0]
        e = 2e-3
        n = np.stack([f(*(v + e * k).T) - f(*(v - e * k).T) for k in np.eye(3)], 1)
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        a, b, c = (v[tri[:, k]] for k in range(3))
        if (np.einsum("ij,ij->i", np.cross(b - a, c - a), n[tri[:, 0]]) < 0).mean() > 0.5:
            tri = tri[:, ::-1]
        mid = (a + b + c) / 3
        slot = np.where(mid.max(1) > 1 - CAP, mid.argmax(1), 3) if thick is None else np.zeros(len(tri), int)
        _net[thick] = v, tri, slot, n
    return _net[thick]


def add(name, v, tri, slot, normals, mats, at):
    me = bpy.data.meshes.new(name)
    me.from_pydata(v.tolist(), [], tri.tolist())
    for m in mats:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", slot.astype(np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(tri), bool))
    me.update()
    me.normals_split_custom_set_from_vertices(normals.tolist())
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.matrix_world = at
    return o


def turned(v):
    """Model (right, up, front) to Blender (right, back, up)."""
    return v[0], -v[2], v[1]


def layer(axis, deg):
    """A turn of a layer, seen from outside clockwise; axis = its outward direction."""
    return Matrix.Rotation(-math.radians(deg), 3, axis)


def axis_of(n):
    return next(i for i in range(3) if n[i])


def piece(p, colours, turn=None):
    v, tri, slot, n = net()
    s = np.array(p, float)
    if s.prod() < 0:                                            # a mirrored net: its triangles the other way round
        tri = tri[:, ::-1]
    mats = [material(colours[tuple(int(p[i]) if k == i else 0 for k in range(3))]) for i in range(3)] + [material("inside")]
    return add("piece", v * s, tri, slot, n * s, mats, (TURN @ (turn or Matrix.Identity(3))).to_4x4())


def frame(n):
    """A rotation that brings z to n."""
    return Vector((0, 0, 1)).rotation_difference(Vector(n)).to_matrix()


def solid(kind, mat, at, **size):
    getattr(bpy.ops.mesh, f"primitive_{kind}_add")(**size)
    o = bpy.context.object
    o.data.materials.append(material(mat))
    for f in o.data.polygons:
        f.use_smooth = kind == "uv_sphere" or len(f.vertices) == 4 and kind == "cylinder"
    o.matrix_world = at
    return o


def middle(turn=None):
    """The dark core, and a screw in the middle of each side."""
    solid("uv_sphere", "inside", Matrix.Identity(4), radius=0.6, segments=64, ring_count=32)
    for n in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        a = (TURN @ (turn or Matrix.Identity(3)) @ frame(n)).to_4x4()
        top = 1 - SCREW["depth"]
        up = lambda z: a @ Matrix.Translation((0, 0, z))
        solid("cylinder", "inside", up(top / 2 - 0.03), radius=0.2, depth=top - 0.06, vertices=64)
        solid("cylinder", "screw", up(top - 0.05), radius=SCREW["radius"], depth=0.1, vertices=64)
        for w, h, t in ((SCREW["cross"] * 2, SCREW["cross_width"], 0.004), (SCREW["cross_width"], SCREW["cross"] * 2, 0.008)):
            solid("cube", "slot", up(top) @ Matrix.Diagonal((w, h, t, 1)), size=1)


def cube(pieces, turn=None):
    """turn: (outward direction of the layer, degrees clockwise): that layer is on its way, and the middle with it if its
    corner is in that layer (look.json)."""
    side, m = turn and turn[0], turn and layer(*turn)
    for p, colours in pieces.items():
        moving = turn and p[axis_of(side)] == side[axis_of(side)]
        piece(p, colours, m if moving else None)
    fixed = [p for p, colours in pieces.items() if set(colours.values()) == set(LOOK["middle"]["corner"])]
    middle(m if turn and any(p[axis_of(side)] == side[axis_of(side)] for p in fixed) else None)


def plate(n, colours, out):
    """A floating face: the four coloured sides of face n, out from the middle, with the colour towards the cube.
    colours: {corner: colour name}."""
    thick = 0.12
    v, tri, slot, nn = net(thick)
    i = axis_of(n)
    j, k = [q for q in range(3) if q != i]
    for p, c in colours.items():
        s = lambda x, dz: np.stack([{j: x[:, 0] * p[j], k: x[:, 1] * p[k], i: -n[i] * x[:, 2] + dz}[q] for q in range(3)], 1)
        w = s(v, n[i] * (out + 1))
        t = tri
        a, b, d = (w[t[:, q]] for q in range(3))
        normals = s(nn, 0)
        if (np.einsum("ij,ij->i", np.cross(b - a, d - a), normals[t[:, 0]]) < 0).mean() > 0.5:
            t = t[:, ::-1]
        add("plate", w, t, slot, normals, [material(c)], TURN.to_4x4())
    dark = [0.0] * 3                                            # behind it, so that the gaps and the hole are dark
    dark[i] = n[i] * (out + thick + 0.01)
    size = [1.88] * 3
    size[i] = 0.02
    solid("cube", "inside", TURN.to_4x4() @ Matrix.Translation(dark) @ Matrix.Diagonal((*size, 1)), size=1)


# ---- the picture -----------------------------------------------------------------------------------------------------
def scene(samples):
    """An empty scene, nothing round the cube."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.93, 1, 1)
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", samples, True
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.film_transparent = "PNG", True
    return sc


def light(at, power, size):
    bpy.ops.object.light_add(type="AREA", location=at)
    o = bpy.context.object
    o.data.energy, o.data.size = power, size
    o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()


def camera(sc, w, h):
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.collection.objects.link(cam)
    sc.camera = cam
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
    return cam


def guide_view(sc, scale, w, h):
    """The camera and the light of the guide's pictures: along (1, 1, 1), one big light square on to each side that shows."""
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.45
    for at, power in (((-2, 2, 12), 900), ((-3, -12, 2), 950), ((12, 3, 2), 850)):
        light(at, power, 8)
    cam = camera(sc, w, h)
    cam.location = turned((30, 30, 30))
    cam.rotation_euler = (-cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.type, cam.data.ortho_scale, cam.data.clip_end = "ORTHO", scale, 100


def render(sc):
    with tempfile.TemporaryDirectory() as d:
        sc.render.filepath = os.path.join(d, "x.png")
        bpy.ops.render.render(write_still=True)
        return Image.open(sc.render.filepath).convert("RGBA")


def rim(img, wide=2):
    """A fine line round it, so that white can be seen on a white page."""
    back = Image.new("RGBA", img.size, LOOK["rim"])
    back.putalpha(img.getchannel("A").filter(ImageFilter.MaxFilter(2 * wide + 1)))
    back.alpha_composite(img)
    return back
