"""The realistic Five Axis 5x5 in Blender, after the photos of Boaz's own one (photos/, #111): stickerless plastic,
every face bulges (shape.py), thin seams, small dark holes where the fields meet, a grey core in the hole of the top.

    pip install bpy pillow numpy                             # Blender as a Python package (Python 3.13)
    python3 tools/shengshou-five-axis-5x5/real3d.py OUT.png  # a look at the solved puzzle, in the guide's hold

Axes are the guide's (model.py): x right, y away, z up; the same as Blender's.
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

import shape as S

M = S.M
import figures as G  # noqa: E402

# Each colour from several photos: his light was uneven.
PLASTIC = {"U": "#f2cf05", "D": "#f1efe6", "L": "#3aab22", "R": "#c4182a", "B": "#1c55ab", None: "#aeaca6"}
INSIDE = "#101012"
SEAM = 0.0002             # from the cut to the field: the fields touch, so a seam has their own colour, no black line (Boaz, 2026-12-27)
LIP = 0.014               # how round a field's edge is along a seam
EDGE = 0.016              # how round the puzzle's own edges are
ROUND = 0.038             # radius of a field's corners where four fields meet
DEEP = 0.13               # how far the coloured walls go in


def linear(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def material(name, colour, rough=0.36, coat=0.12):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = linear(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.2
    return m


# ---- one field ---------------------------------------------------------------------------------
def flat_axes(face):
    """The face's plane: an origin and two axes, anticlockwise seen from outside."""
    if face in "UD":
        s = 1 if face == "U" else -1
        return np.array([0, 0, s * M.ZH / 2]), np.array([1.0, 0, 0]), np.array([0, s * 1.0, 0])
    n = np.array([*M.NORM[face], 0])
    return n * M.RIN, np.array([-n[1], n[0], 0]), np.array([0, 0, 1.0])


def on_rim(face, a, b):
    """Is the side a-b of a field (points of the flat prism) on an edge of the puzzle?"""
    mid = (a + b) / 2
    if face in "UD":
        return min(M.dist(f, *mid[:2]) for f in M.SIDES) < 1e-6
    return abs(abs(mid[2]) - M.ZH / 2) < 1e-6 or min(M.dist(f, *mid[:2]) for f in M.SIDES if f != face) < 1e-6


def outline(place):
    """The field's outline in its flat plane, with round corners, as rows (x, y, inner x, inner y, rim): inner = where the round
    edge begins. It keeps half a seam from its cuts, and reaches the puzzle's own edges."""
    face = place[0]
    o, e1, e2 = flat_axes(face)
    p3 = [np.array(q, float) for q in G.OUTLINE[place]]
    poly = [np.array([(q - o) @ e1, (q - o) @ e2]) for q in p3]
    if sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(poly, poly[1:] + poly[:1])) < 0:
        poly, p3 = poly[::-1], p3[::-1]
    keep = [(p, q) for p, q, z in zip(poly, p3, poly[1:] + poly[:1]) if np.linalg.norm(p - z) > 1e-6]
    poly, p3 = [k[0] for k in keep], [k[1] for k in keep]
    n = len(poly)
    rim = [float(on_rim(face, p3[i], p3[(i + 1) % n])) for i in range(n)]
    lines = []                                              # every side, moved in by half a seam: point, direction
    for i in range(n):
        d = poly[(i + 1) % n] - poly[i]
        d /= np.linalg.norm(d)
        lines.append((poly[i] - np.array([d[1], -d[0]]) * (0 if rim[i] else SEAM), d))
    out = []
    for i in range(n):
        (a, da), (b, db) = lines[i - 1], lines[i]
        t = np.linalg.solve(np.array([da, -db]).T, b - a)[0]
        c = a + t * da
        r1, r2 = rim[i - 1], rim[i]
        turn = math.acos(np.clip(da @ db, -1, 1))
        r = 0.001 if r1 or r2 else ROUND * (0.45 if turn > 1.8 else 1)
        away = r / math.cos(turn / 2)
        n1, n2 = math.atan2(-da[0], da[1]), math.atan2(-db[0], db[1])
        half = n1 + turn / 2
        mid = c - away * np.array([math.cos(half), math.sin(half)])
        l1, l2 = (EDGE if r1 else LIP), (EDGE if r2 else LIP)
        s_ = np.linalg.solve(np.array([da, -db]).T, (b - np.array([db[1], -db[0]]) * l2) - (a - np.array([da[1], -da[0]]) * l1))[0]
        sharp = a - np.array([da[1], -da[0]]) * l1 + s_ * da
        chord = (da + db) / np.linalg.norm(da + db) * 0.002    # keeps the inner points of a sharp corner apart
        steps = 10 if r > 0.002 else 3
        for k in range(steps + 1):
            a_ = n1 + turn * k / steps
            nn = np.array([math.cos(a_), math.sin(a_)])
            out.append((*(mid + r * nn), *(mid + (r - LIP) * nn if r > LIP else sharp + chord * (k / steps - 0.5)), r1 + (r2 - r1) * k / steps))
    dense = []                                              # more points along the straight sides, for the bulge
    for a, b in zip(out, out[1:] + out[:1]):
        a, b = np.array(a), np.array(b)
        m = max(1, int(np.linalg.norm(b[:2] - a[:2]) / 0.02))
        dense += [a + (b - a) * k / m for k in range(m)]
    return np.array(dense), (o, e1, e2)


def real(flat, axes):
    """Points of the flat plane -> (points on the real surface, the way out)."""
    o, e1, e2 = axes
    q = o + flat[:, :1] * e1 + flat[:, 1:2] * e2
    q[:, 2] = S.real_z(q[:, 2])
    return S.on_body(q)


def field(place, mat, mirror=None):
    """One field of the puzzle. mirror: a function that moves its points and directions (the floating back face)."""
    ring, axes = outline(place)
    xy, inner, rim = ring[:, :2], ring[:, 2:4], ring[:, 4:5]
    r = LIP + (EDGE - LIP) * rim
    centre = inner.mean(0)
    edge, way = real(xy, axes)
    p0, _ = real(inner, axes)
    # the round edge: a curve from p0 past the edge; along a seam it ends straight down, on the puzzle's own edge half way
    down = edge - way * r
    drop = ((edge - p0) * way).sum(1, keepdims=True) * 0.5
    half = edge - way * np.maximum(drop, 0.1 * r)
    end = down * (1 - rim) + half * rim
    ctrl = edge * (1 - rim) + (p0 + edge) / 2 * rim
    rings = []
    for k in np.linspace(0, 1, 9)[1:-1] ** 0.8:              # the face itself, from its middle out
        rings.append(real(centre + (inner - centre) * k, axes)[0])
    rings.append(p0)
    flats = len(rings)
    for t in np.linspace(0, 1, 7)[1:]:
        rings.append(p0 * (1 - t) ** 2 + ctrl * 2 * t * (1 - t) + end * t * t)
    rings.append(end - way * DEEP)
    # how the light falls: the surface's own direction on the face, turning sideways round the edge
    n0 = S.normals(place[0], p0)
    aside = edge - p0
    aside = S._unit(aside - (aside * n0).sum(1, keepdims=True) * n0)
    dirs = [S.normals(place[0], q) for q in rings[:flats]]
    far = math.pi / 2 * (1 - rim) + math.pi / 4 * rim
    dirs += [n0 * np.cos(far * t) + aside * np.sin(far * t) for t in np.linspace(0, 1, 7)[1:]] + [aside]
    n = len(xy)
    mid = real(centre[None], axes)[0]
    verts, dirs = np.concatenate([mid, *rings]), np.concatenate([S.normals(place[0], mid), *dirs])
    if mirror:
        verts, dirs = mirror(verts, dirs)
    faces = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]
    for k in range(len(rings) - 1):
        a, b = 1 + k * n, 1 + (k + 1) * n
        faces += [(a + i, b + i, b + (i + 1) % n, a + (i + 1) % n) for i in range(n)]
    if mirror:
        faces = [f[::-1] for f in faces]
    me = bpy.data.meshes.new("field")
    me.from_pydata(verts.tolist(), [], faces)
    for p in me.polygons:
        p.use_smooth = True
    me.normals_split_custom_set_from_vertices(dirs.tolist())
    me.materials.append(mat)
    ob = bpy.data.objects.new("field", me)
    bpy.context.collection.objects.link(ob)
    return ob


def core():
    """The dark inside, and the grey core that shows in the middle hole of the top and the bottom."""
    k = 0.88
    v = [(x * k, y * k, z * S.HEIGHT / 2 * 0.86) for z in (-1, 1) for x, y in G.TRI]
    me = bpy.data.meshes.new("core")
    me.from_pydata(v, [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)])
    me.materials.append(material("inside", INSIDE, 0.7, 0))
    bpy.context.collection.objects.link(bpy.data.objects.new("core", me))
    grey = material("hub", "#8b8a86", 0.5, 0)
    for s in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=0.02, location=(0, 0, s * (S.HEIGHT / 2 * 0.86 + 0.02)))
        bpy.context.object.data.materials.append(grey)


def build(colours, faces="UDLRB"):
    """colours: place -> U, D, L, R, B or None (grey). faces: only the fields of these faces."""
    mats = {c: material(str(c), h) for c, h in PLASTIC.items()}
    core()
    for place in M.PLACES:
        if place[0] in faces:
            field(place, mats[colours[place]])


def build_back(colours, d):
    """The back face floating d behind the puzzle, its fields looking at the reader, as if seen through the puzzle."""
    mats = {c: material(str(c), h) for c, h in PLASTIC.items()}
    y = 2 * M.RIN + d

    def mirror(v, n):
        return v * [1, -1, 1] + [0, y, 0], n * [1, -1, 1]
    for place in M.PLACES:
        if place[0] == "B":
            field(place, mats[colours[place]], mirror)
    plate = material("plate", INSIDE, 0.7, 0)                # dark in the small holes only, never past the fields
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, y - M.RIN + 0.07, 0))
    o = bpy.context.object
    o.scale = (M.W * 0.75, 0.02, S.HEIGHT * 0.75)
    o.data.materials.append(plate)


# ---- the picture -------------------------------------------------------------------------------
def light(at, power, size):
    bpy.ops.object.light_add(type="AREA", location=at)
    o = bpy.context.object
    o.data.energy, o.data.size = power, size
    o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()


def setup(w, h, samples=32, up=1):
    """An empty scene with soft light, a clear background and no camera. up = -1: lit for a look from below."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    light((-1.2, 0.8, up * 5), 88, 3)
    light((-4, -3.5, up * 1.6), 115, 3)
    light((4, -3.5, up * 1.2), 115, 3)
    light((0, 5, up * 1.5), 80, 3)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    back = sc.world.node_tree.nodes["Background"]
    back.inputs[0].default_value, back.inputs[1].default_value = (0.97, 0.98, 1, 1), 0.5
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", samples, True
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.film_transparent = "PNG", True


def camera(right, up, at, span):
    """A camera without perspective: the ways right and up in the picture, the point in its middle, its longer side."""
    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    bpy.context.collection.objects.link(cam)
    x, y = Vector(right).normalized(), Vector(up).normalized()
    z = x.cross(y)
    cam.matrix_world = Matrix.Translation(Vector(at) + z * 10) @ Matrix((x, y, z)).transposed().to_4x4()
    cam.data.type, cam.data.ortho_scale = "ORTHO", span
    bpy.context.scene.camera = cam
    return cam


GUIDE_RIGHT, GUIDE_UP = (1, 0, 0), (0, math.sin(G.ELEV), math.cos(G.ELEV))     # figures.proj


def draw(path):
    bpy.context.scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    setup(800, 800)
    camera(GUIDE_RIGHT, GUIDE_UP, (0, 0, 0), 1.7)
    build(M.SOLVED)
    draw(sys.argv[1])
