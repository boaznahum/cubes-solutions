"""The Polaris Cube drawn by Blender: realistic pictures from a model.py state, a pose and a point of view.

Made once for the whole cube: the guide's real3d_guide.py, the app and the videos all import this file, so there is
one look. Each piece is one solid body of coloured plastic, as on Boaz's stickerless puzzle.

The shape follows from the cuts (video and QA, 2026-12-26): every cut goes through the centre of the puzzle, so a
piece is its part of the cube's surface coned towards the centre (cut short at CORE_IN inside).
  - A corner with its 3 leaves (a cap) is the part of the cube inside a round cone about the cube's diagonal,
    half angle CONE = 33.2 degrees (35.26 would touch the middle of the edges; 33.2 fits the straight photos:
    star's inner corner at 0.28, arm half width 0.16 at 0.44).
  - Inside a cap the flat cuts z = 0.2 (x + y) (and the same for the other two edges) part the corner from its
    leaves: they meet the edge at 0.4 from the corner, as on the photos (0.30 of the whole edge).
  - A star is what is left of its face outside the four cones, its tips cut at TIP = 0.87 and rounded.
Half edge = 1. The pieces are built once, in the cube shape; pose() only moves them.

    pip install bpy pillow numpy shapely      # Blender as a Python package
    python3 tools/polaris-cube/real3d.py OUT_DIR [--samples N] [--px N] [--gpu]

Without other arguments it draws the sample for Boaz: the solved cube, the turning position, and the turning position
with a corner half way through a turn, white in front and red on top as in his photos. From Python:

    import real3d
    real3d.build(state)                                    # once: a model.py state (turning position) -> pieces
    real3d.pose(twist=60, turn=("URF", 120))               # each frame: only moves the pieces
    real3d.render("out.png", front="F", top="U", px=1200)
    real3d.picture(state, "out.png", turning=("URF", 60))  # all three at once, for one still

pose(): twist = degrees the corners are twisted from the cube shape, one number for all (0 = cube shape, 60 = the
turning position) or {"URF": degrees, ...} added to 60; turn = (corner, degrees). Both count anticlockwise, seen
from outside that corner (so "Right down", URF', is turn=("URF", 120)). picture()'s `turning` counts clockwise, as
render.py's. Settings as the other guides': orthographic camera, three area lights, one square on to each face that
is seen, a weak bluish world, no floor and no shadow, a see-through background, Cycles with denoising, "Standard"
colours. --gpu switches the graphics card on (graphics_card(): OptiX, else CUDA), for the hardware session.
"""
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "guides", "polaris-cube")
sys.path.insert(0, GUIDE)

from model import AXIS, CORNERS, FACE, START, corner, faces_of, rot, run  # noqa: E402

# Colours of Boaz's puzzle, from the faces turned to the light in start-cube-white-red-green.jpg,
# start-turning-white.jpg and midturn-2-yellow-star-front.jpg (the straight photos are washed out).
COLOUR = {"U": (240, 98, 30), "D": (212, 40, 52), "F": (236, 212, 44),
          "B": (234, 234, 230), "R": (104, 212, 80), "L": (28, 92, 168)}
GREY = (169, 167, 161)
CONE = 33.2          # the caps' round cone: half angle, degrees
SPLIT = 0.2          # corner / leaf cut: z = SPLIT (x + y)
TIP = 0.87           # a star's tips are cut here
CORE_IN = 0.35       # the pieces stop at this part of the way to the centre
SHRINK = 0.992       # each piece a little smaller than its place
ROUND = 0.025        # rounded edges, in half-edges
CORE = 0.85          # the dark ball inside, its radius
LIGHT = 0.22         # the lights of the 3x3 (900, 950, 850), for a puzzle of half-edge 1
HALF = 60.0          # turning position = cube shape twisted this far


def _v(*p):
    return np.array(p, dtype=float)


def _spin(axis, deg):
    """Matrix: turn `deg` anticlockwise about `axis`, seen from outside."""
    k = _v(*axis) / np.linalg.norm(axis)
    t = math.radians(deg)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * (K @ K)


def _colours(piece):
    """'corner URF.F' -> F's colour; 'leaf URF.F' -> (F's colour, the next face's colour)."""
    kind, name = piece.split()
    c, f = name.split(".") if "." in name else (None, name)
    if kind == "leaf":
        return COLOUR[f], COLOUR[FACE[rot(corner(c), AXIS[f])]]
    return COLOUR[f]


# ---------- the shape: patches on the cube's surface ----------

def _in_cone(P, p):
    return np.dot(P, p) / (np.linalg.norm(P) * np.linalg.norm(p)) > math.cos(math.radians(CONE))


def _cone_curve(N, a, b, p, n=40):
    """The cone of corner p on face N (2D, axes a, b): the curve from one edge of the face to the other, as points
    (u, v); its ends are exactly on the two edges, so that the next face finds the same points."""
    sa, sb = np.dot(p, a), np.dot(p, b)
    out = []
    for k in range(n + 1):
        t = math.radians(180 + 90 * k / n)            # rays from the corner into the face
        d = _v(math.cos(t), math.sin(t))
        lo, hi = 0.0, 2.0
        for _ in range(60):
            m = (lo + hi) / 2
            u, v = 1 + m * d[0], 1 + m * d[1]          # in the corner's own coordinates (corner at (1, 1))
            if _in_cone(N + sa * u * a + sb * v * b, p):
                lo = m
            else:
                hi = m
        out.append((sa * (1 + lo * d[0]), sb * (1 + lo * d[1])))
    return out


def patches():
    """{piece name: [(3D outline points, face letter), ...]} for every piece, in the cube shape (twist 0).
    Pieces: 'star F', 'corner URF', 'leaf URF.F' (the leaf that goes with star F in the turning position)."""
    from shapely.geometry import Polygon, box
    from shapely.ops import unary_union

    out = {}
    for f, n in AXIS.items():
        N = _v(*n)
        a, b = [_v(*x) for x in AXIS.values() if np.dot(x, n) == 0 and sum(x) > 0]
        square = box(-1, -1, 1, 1)
        cones = {}
        for p in CORNERS:
            if np.dot(p, n) <= 0:
                continue
            sa, sb = np.dot(p, a), np.dot(p, b)
            cones[p] = Polygon(_cone_curve(N, a, b, _v(*p)) + [(sa, sb)])
        star = square.difference(unary_union(list(cones.values()))).intersection(box(-TIP, -TIP, TIP, TIP))
        star = star.buffer(-0.035, join_style="round").buffer(0.035, join_style="round")
        star = star.buffer(0.03, join_style="round").buffer(-0.03, join_style="round")
        out.setdefault(f"star {f}", []).append((star, N, a, b, f))
        for p, cone in cones.items():
            sa, sb = np.dot(p, a), np.dot(p, b)
            cname = "".join(FACE[x] for x in faces_of(p))

            corner_ = cone
            for (A, B) in ((1, 0), (0, 1)):
                # A u' + B v' >= SPLIT (B u' + A v' + 1)  <=>  (A - SPLIT B) u' + (B - SPLIT A) v' >= SPLIT
                cu, cv = A - SPLIT * B, B - SPLIT * A
                corner_ = corner_.intersection(_halfplane(cu * sa, cv * sb, SPLIT))
            rest = cone.difference(corner_)
            near_a = rest.intersection(_halfplane(sa, -sb, 0.0))    # u' >= v': the leaf on the edge towards a
            near_b = rest.difference(near_a)
            out.setdefault(f"corner {cname}", []).append((corner_, N, a, b, f))
            for other, part in ((a, near_a), (b, near_b)):
                # the leaf on edge n-other goes with star g: g = n if rot(p, n) == other else other
                o = tuple(int(x) for x in other * np.dot(p, other))
                g = n if rot(p, n) == o else o
                out.setdefault(f"leaf {cname}.{FACE[g]}", []).append((part, N, a, b, f))
    return out


def _halfplane(cu, cv, c0, big=4.0):
    """The part {cu * u + cv * v >= c0} of a big square, as a shapely polygon."""
    from shapely.geometry import LineString, Polygon
    from shapely.ops import split
    sq = Polygon([(-big, -big), (big, -big), (big, big), (-big, big)])
    d = _v(-cv, cu)
    p0 = _v(cu, cv) * c0 / (cu * cu + cv * cv)
    line = LineString([tuple(p0 - 10 * big * d), tuple(p0 + 10 * big * d)])
    for g in split(sq, line).geoms:
        c = g.representative_point()
        if cu * c.x + cv * c.y >= c0:
            return g
    return sq


def _rings(geom):
    if geom.is_empty:
        return []
    polys = [geom] if geom.geom_type == "Polygon" else [g for g in geom.geoms if g.geom_type == "Polygon"]
    return [list(g.exterior.coords)[:-1] for g in polys if g.area > 1e-6]


def solids(state=START, grey=()):
    """Every piece once, in the cube shape: {name: (outer faces [(3D points, colour)], home vector, kind)}.
    grey: places to draw grey: ('star', 'F'), ('corner', 'URF'), ('leaf', 'URF', 'F')."""
    out = {}
    for name, parts in patches().items():
        kind, what = name.split()
        faces = []
        for geom, N, a, b, f in parts:
            if kind == "star":
                col = _colours(state[(AXIS[what], AXIS[what])])
                home = AXIS[what]
                if ("star", what) in grey:
                    col = GREY
            elif kind == "corner":
                p = corner(what)
                col = _colours(state[(p, AXIS[f])])
                home = p
                if ("corner", what) in grey:
                    col = GREY
            else:
                c, g = what.split(".")
                p = corner(c)
                cf, cg = _colours(state[("leaf", p, AXIS[g])])
                col = cf if f == g else cg
                home = AXIS[g]
                if ("leaf", c, g) in grey:
                    col = GREY
            for ring in _rings(geom):
                faces.append(([N + u * a + v * b for u, v in ring], col))
        out[name] = (faces, home, kind)
    return out


# ---------- Blender ----------

_SCENE = {}


def graphics_card(scene):
    """Switch the graphics card on, for the hardware session: OptiX, else CUDA. False if there is none."""
    import bpy
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = kind
            prefs.get_devices()
        except TypeError:
            continue
        cards = [d for d in prefs.devices if d.type == kind]
        if cards:
            for d in prefs.devices:
                d.use = d.type == kind
            scene.cycles.device = "GPU"
            return True
    return False


def _linear(c):
    return tuple((x / 255) / 12.92 if x / 255 <= 0.04045 else ((x / 255 + 0.055) / 1.055) ** 2.4 for x in c)


def build(state=START, grey=()):
    """Make the pieces in a new Blender scene, once. Then pose() and render()."""
    import bpy
    import bmesh

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    mats = {}

    def material(col):
        if col not in mats:
            m = bpy.data.materials.new(f"plastic{len(mats)}")
            m.use_nodes = True
            bsdf = m.node_tree.nodes["Principled BSDF"]
            bsdf.inputs["Base Color"].default_value = (*_linear(col), 1)
            bsdf.inputs["Roughness"].default_value = 0.5 if col == GREY else 0.35
            bsdf.inputs["Coat Weight"].default_value = 0.2
            mats[col] = m
        return mats[col]

    objects = {}
    for name, (faces, home, kind) in solids(state, grey).items():
        pts = [x for f, _ in faces for x in f]
        centre = np.mean(pts, axis=0)
        index, verts, polys = {}, [], []
        for f, col in faces:
            ids = []
            for x in f:
                key = tuple(np.round(x, 5))
                if key not in index:
                    index[key] = len(verts)
                    verts.append(np.array(x))
                ids.append(index[key])
            polys.append((ids, col))
        count = {}
        for ids, _ in polys:
            for i in range(len(ids)):
                e = frozenset((ids[i], ids[(i + 1) % len(ids)]))
                count[e] = count.get(e, 0) + 1
        k = len(verts)
        allv = verts + [CORE_IN * v for v in verts]              # the inner copy
        faces_out = []
        for ids, col in polys:
            faces_out.append((ids, col))
            faces_out.append(([i + k for i in reversed(ids)], col))
            for i in range(len(ids)):                             # walls on the open edges
                s, t = ids[i], ids[(i + 1) % len(ids)]
                if count[frozenset((s, t))] == 1:
                    faces_out.append(([t, s, s + k, t + k], col))
        bm = bmesh.new()
        bv = [bm.verts.new(tuple(centre + SHRINK * (v - centre))) for v in allv]
        palette = []
        for ids, col in faces_out:
            if col not in palette:
                palette.append(col)
            try:
                fc = bm.faces.new([bv[i] for i in ids])
            except ValueError:
                continue
            fc.material_index = palette.index(col)
            fc.smooth = True
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(name, me)
        scene.collection.objects.link(ob)
        for col in palette:
            ob.data.materials.append(material(col))
        bev = ob.modifiers.new("round", "BEVEL")
        bev.width, bev.segments, bev.limit_method, bev.angle_limit = ROUND, 4, "ANGLE", math.radians(30)
        bev.harden_normals = True
        objects[name] = (ob, home, kind)

    core = bpy.data.materials.new("core")
    core.use_nodes = True
    core.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.03, 0.03, 0.035, 1)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=CORE)
    bpy.context.object.data.materials.append(core)
    _SCENE.clear()
    _SCENE.update(objects=objects, scene=scene)
    pose()


def pose(twist=HALF, turn=None):
    """Move the pieces: twist (all corners, or {corner: extra degrees} on top of 60), turn = (corner, degrees)."""
    from mathutils import Matrix
    T = None
    if turn:
        k = corner(turn[0])
        T = (k, _spin(k, turn[1]))
    for name, (ob, home, kind) in _SCENE["objects"].items():
        M = np.eye(3)
        if kind in ("corner", "leaf"):
            c = name.split()[1].split(".")[0]
            p = corner(c)
            deg = float(twist) if isinstance(twist, (int, float)) else HALF + next(
                (d for x, d in (twist or {}).items() if set(x) == set(c)), 0.0)
            M = _spin(p, deg)
        if T and np.dot(home, T[0]) > 0:
            M = T[1] @ M
        W = np.eye(4)
        W[:3, :3] = M
        ob.matrix_world = Matrix(W.tolist())


def render(out, front="F", top="U", yaw=-28.0, pitch=24.0, px=1200, samples=32, gpu=False, scale=4.2):
    """Draw the scene into `out` (PNG, see-through background). Returns the seconds it took."""
    import bpy
    from mathutils import Matrix
    sys.path.insert(0, GUIDE)
    from render import camera

    t0 = time.time()
    scene = _SCENE["scene"]
    for ob in [o for o in scene.objects if o.type in ("CAMERA", "LIGHT")]:
        bpy.data.objects.remove(ob)
    R = camera(front, top, yaw, pitch)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    scene.collection.objects.link(cam)
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = R[0], R[1], R[2], R[2] * 10
    cam.matrix_world = Matrix(M.tolist())
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = scale
    scene.camera = cam

    seen = sorted(AXIS, key=lambda f: -float(np.dot(AXIS[f], R[2])))[:3]   # the faces you see
    for face, energy in zip(seen, (LIGHT * 900, LIGHT * 950, LIGHT * 850)):
        d = _v(*AXIS[face])
        ld = bpy.data.lights.new(face, "AREA")
        ld.energy, ld.size = energy, 8
        ob = bpy.data.objects.new(face, ld)
        scene.collection.objects.link(ob)
        x = np.cross(_v(0, 1, 0) if abs(d[1]) < 0.9 else _v(1, 0, 0), d)
        x /= np.linalg.norm(x)
        L = np.eye(4)
        L[:3, 0], L[:3, 1], L[:3, 2], L[:3, 3] = x, np.cross(d, x), d, d * 6
        ob.matrix_world = Matrix(L.tolist())

    if not scene.world:
        world = bpy.data.worlds.new("w")
        world.use_nodes = True
        world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.8, 0.86, 1.0, 1)
        world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.45
        scene.world = world

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    if gpu and not graphics_card(scene):
        print("no graphics card: CPU")
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = scene.render.resolution_y = px
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Standard"
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = os.path.abspath(out)
    bpy.ops.render.render(write_still=True)
    return time.time() - t0


def picture(state=START, out="polaris.png", cube=False, turning=None, grey=(), twist=None, **view):
    """One still: build, pose and render. turning = (corner, degrees) clockwise, as render.py's."""
    t0 = time.time()
    build(state, grey)
    pose(0 if cube else (HALF if twist is None else twist), (turning[0], -turning[1]) if turning else None)
    render(out, **view)
    return time.time() - t0


def sample(outdir, px=1200, samples=32, gpu=False):
    os.makedirs(outdir, exist_ok=True)
    build(START)
    shots = [("sample-cube.png", dict(twist=0)),
             ("sample-turning.png", dict()),
             ("sample-half-turn.png", dict(turn=("RDB", -60)))]
    for name, kw in shots:
        pose(**kw)
        # white in front and red on top, as in Boaz's photos start-cube-white-red-green.jpg and start-turning-white.jpg
        s = render(os.path.join(outdir, name), front="B", top="D", px=px, samples=samples, gpu=gpu)
        print(f"wrote {os.path.join(outdir, name)} in {s:.0f} s")


if __name__ == "__main__":
    args = sys.argv[1:]
    outdir = args.pop(0) if args and not args[0].startswith("--") else "."
    gpu = "--gpu" in args
    args = [a for a in args if a != "--gpu"]
    opts = dict(zip(args[::2], args[1::2]))
    sample(outdir, px=int(opts.get("--px", 1200)), samples=int(opts.get("--samples", 32)), gpu=gpu)
