"""The realistic Skewb in Blender, after the photos of Boaz's own one (photos/, #130): a stickerless QiYi. Every field
is coloured plastic down to the inside, the seams are thin, and in the middle of each edge there is a small hole.

    pip install bpy pillow                  # Blender as a Python package (Python 3.13)
    python3 tools/skewb/real3d.py OUT.png   # a look at the solved Skewb, in the guide's hold

Axes are the guide's (model.py): right, up, front; the Skewb reaches from -1 to 1. A field is a cone from the middle
of the Skewb to its outline on the face, because all four cuts go through the middle. So the walls that show in a
hole or during a turn have the field's own colour, as on the real one. Seen from outside, the shape needs no more.
"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "skewb"))
import model as M  # noqa: E402

# Each colour from several photos, against the white beside it: his light was uneven.
PLASTIC = {"yellow": "#f1e806", "white": "#f0eee7", "blue": "#4fa3d2", "green": "#74cc1c", "red": "#cb1c34",
           "orange": "#f56c08", "grey": "#a9a7a1"}
COLOUR = dict(zip((M.U, M.D, M.F, M.B, M.R_, M.L_), ("yellow", "white", "blue", "green", "red", "orange")))
FACE_OF = {c: n for n, c in COLOUR.items()}
INSIDE = "#17171a"
SEAM = 0.003              # from the cut to the field: half a seam
TIP = 0.20                # radius of a centre's four round ends
ACUTE = 0.075             # radius of a corner field's two sharp ends
EDGE = 0.042               # radius of the Skewb's own edges
LIP = 0.008               # radius of a field's edge along a seam
DEEP = 0.42               # where the coloured walls end, as a part of the way out


def linear(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def material(name, colour, rough=0.42, coat=0.05):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = linear(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.25
    return m


def turned(v):
    """Model (right, up, front) to Blender (right, back, up)."""
    return Vector((v[0], -v[2], v[1]))


def outline(poly, radii, steps=10):
    """A polygon (anticlockwise) with round corners: points (x, y, nx, ny, side), side = the edge it belongs to (a point
    on a round corner between edges i and j has the part of the way from i to j)."""
    n, out = len(poly), []
    for i, (p, r) in enumerate(zip(poly, radii)):
        a, b = poly[i - 1], poly[(i + 1) % n]
        d1 = math.atan2(p[1] - a[1], p[0] - a[0]) - math.pi / 2          # the outward normals of both edges
        d2 = math.atan2(b[1] - p[1], b[0] - p[0]) - math.pi / 2
        turn = (d2 - d1) % (2 * math.pi)
        half = d1 + turn / 2
        away = r / math.cos(turn / 2)
        c = (p[0] - away * math.cos(half), p[1] - away * math.sin(half))
        for k in range(steps + 1):
            t = d1 + turn * k / steps
            out.append((c[0] + r * math.cos(t), c[1] + r * math.sin(t), math.cos(t), math.sin(t), (i - 1) % n, i, k / steps))
    return out


def field(place):
    """(outline, which edges lie on an edge of the Skewb, the face's two axes) of a sticker (piece, face)."""
    piece, n = place
    ax = next(i for i in range(3) if n[i])
    i, j = [k for k in range(3) if k != ax]
    if piece == n:
        w = 1 - SEAM * math.sqrt(2)
        return outline([(w, 0), (0, w), (-w, 0), (0, -w)], [TIP] * 4, 16), (False,) * 4, (ax, i, j)
    a, b = piece[i], piece[j]
    w = SEAM * math.sqrt(2)
    poly, radii, rim = [(a, b), (w * a, b), (a, w * b)], [EDGE, ACUTE, ACUTE], (True, False, True)
    if a * b < 0:                                      # keep it anticlockwise
        poly, rim = [poly[0], poly[2], poly[1]], (True, False, True)
    return outline(poly, radii), rim, (ax, i, j)


def tile(place, mat, inward=False):
    """One coloured field: its flat face, the round edges, and the walls that run to the middle of the Skewb.
    inward: a thin field that looks to the middle of the Skewb, for a floating face that is seen through it."""
    ring, rim, (ax, i, j) = field(place)
    sign = place[1][ax]
    levels = 6
    verts, faces = [], []

    def put(x, y, z):
        v = [0, 0, 0]
        v[ax], v[i], v[j] = sign * (2 - z if inward else z), x, y
        verts.append(turned(v))
    for k in range(levels + 1):
        for x, y, nx, ny, e, f, part in ring:
            r, full = [], []
            for side in (e, f):                        # a quarter round along a seam, half of it on the Skewb's edge,
                r.append(EDGE if rim[side] else LIP)   # where the next field of the same corner brings the other half
                full.append(math.pi / 4 if rim[side] else math.pi / 2)
            rad = r[0] + (r[1] - r[0]) * part
            t = (full[0] + (full[1] - full[0]) * part) * k / levels
            inset, z = rad * (1 - math.sin(t)), 1 - rad * (1 - math.cos(t))
            put(x - inset * nx, y - inset * ny, z)
    n = len(ring)
    last = verts[-n:]
    if inward:
        back = turned([0.05 * c for c in place[1]])
        verts += [v + back for v in last]
    else:
        verts += [v * DEEP for v in last]
    faces.append(list(range(n)))
    for k in range(levels + 1):
        for q in range(n):
            a, b = k * n + q, k * n + (q + 1) % n
            faces.append([a, b, b + n, a + n])
    me = bpy.data.meshes.new("field")
    me.from_pydata(verts, [], faces)
    me.validate()
    for p in me.polygons:
        p.use_smooth = p.index > 0 and p.index <= levels * n
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.faces.active is None:
        bm.faces.ensure_lookup_table()
    if bm.faces[0].normal.dot(turned(place[1])) * (-1 if inward else 1) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = bpy.data.objects.new("field", me)
    bpy.context.collection.objects.link(o)
    return o


def ball(at, r, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=turned(at), segments=48, ring_count=24)
    o = bpy.context.object
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.materials.append(mat)
    return o


def build(state, grey=(), corner=None, angle=0.0):
    """The Skewb in a state of model.py; places in grey are grey. corner: the half round it is turned by angle
    (radians, seen in the model's own axes, right-handed round the corner's direction)."""
    mats = {c: material(c, h) for c, h in PLASTIC.items()}
    ball((0, 0, 0), 0.62, material("inside", INSIDE, 0.6, 0))
    spin = Matrix.Rotation(angle, 4, turned(corner)) if corner else None
    for piece in M.CORNERS + M.FACES:
        places = [p for p in M.PLACES if p[0] == piece]
        paint = {p: mats["grey" if p in grey else COLOUR[state[p]]] for p in places}
        made = [tile(p, paint[p]) for p in places]
        if len(places) == 3:                           # the round tip of a corner, where its three fields meet
            made.append(ball([c * (1 - EDGE) for c in piece], EDGE * 0.999, paint[places[0]]))
        if corner and sum(a * b for a, b in zip(piece, corner)) > 0:
            for o in made:
                o.matrix_world = spin @ o.matrix_world


def build_face(n, colours):
    """The five fields of the face n, seen from the inside of the Skewb; colours in the order of model.PLACES."""
    mats = {c: material(c, h) for c, h in PLASTIC.items()}
    for p, c in zip([p for p in M.PLACES if p[1] == n], colours):
        tile(p, mats[c], inward=True)


def aim(o, at=(0, 0, 0)):
    o.rotation_euler = (Vector(at) - o.location).to_track_quat("-Z", "Y").to_euler()


def light(at, power, size):
    bpy.ops.object.light_add(type="AREA", location=turned(at))
    o = bpy.context.object
    o.data.energy, o.data.size = power, size
    aim(o)


def setup(w, h, samples=48):
    """An empty scene with soft light on every side that is seen, a clear background and no camera yet."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    light((-2, 9, 1), 420, 6)
    light((-3, 3, 9), 430, 6)
    light((9, 3, 2), 390, 6)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    back = sc.world.node_tree.nodes["Background"]
    back.inputs[0].default_value, back.inputs[1].default_value = (0.97, 0.98, 1, 1), 0.45
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", samples, True
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.film_transparent = "PNG", True


def camera():
    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    bpy.context.collection.objects.link(cam)
    cam.data.clip_end = 200
    bpy.context.scene.camera = cam
    return cam


def draw(path):
    bpy.context.scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    import figures as G
    setup(700, 700)
    cam = camera()
    e1, e2 = Vector(G.FACE_E1), Vector(G.FACE_E2)      # the guide's own view of the front face
    cam.location = turned(e1.cross(e2).normalized() * 30)
    x, y = turned(e1).normalized(), turned(e2).normalized()
    cam.rotation_euler = Matrix((x, y, x.cross(y))).transposed().to_euler()
    cam.data.type, cam.data.ortho_scale = "ORTHO", 3.7
    build(M.SOLVED)
    draw(sys.argv[1])
