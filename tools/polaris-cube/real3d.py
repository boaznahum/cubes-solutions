"""The Polaris Cube drawn by Blender: one realistic picture from a model.py state and a point of view.

Made once for the whole cube: the guide's real3d_guide.py, the app and the videos all import this file, so there is
one look. Each piece is one solid body of coloured plastic, as on Boaz's stickerless puzzle
(tools/polaris-cube/photos/face-solved-*-straight.jpg): a star is its outline on the face and a point inside; a
corner is its three faces and a point inside; a leaf is its two triangles and the same point. The shapes are the
ones of guides/polaris-cube/render.py (V_IN, CUT, APEX, HALF), so the realistic pictures show what the drawn ones
show. The edges are rounded, so a thin groove shows between two pieces, and in a gap the plastic of the
neighbouring pieces shows.

    pip install bpy pillow numpy        # Blender as a Python package
    python3 tools/polaris-cube/real3d.py OUT_DIR [--samples N] [--px N] [--gpu]

Without a state it draws the sample for Boaz (2026-12-26): the solved cube, the turning position, and the turning
position with the corner at the top right in front half way through a turn, white in front and red on top as in
his photos. From Python:

    from real3d import picture
    picture(state, "out.png", cube=False, turning=("URF", 60), grey=set_of_places)

Settings as the other guides' (tools/beginner-3x3/real3d_guide.py): orthographic camera, three area lights, one
square on to each face that is seen, a weak bluish world, no floor and no shadow, a see-through background, Cycles
with denoising, "Standard" colours. --gpu switches the graphics card on (graphics_card(): OptiX, else CUDA), for the
hardware session; without it everything runs on the CPU.
"""
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "guides", "polaris-cube")
sys.path.insert(0, GUIDE)

from model import AXIS, CORNERS, FACE, START, corner, faces_of, rot  # noqa: E402
from render import APEX, CUT, HALF, V_IN, _spin, camera  # noqa: E402

# By eye from the six straight photos (median of each star), lifted so that white is white.
COLOUR = {"U": (250, 112, 62), "D": (236, 72, 108), "F": (250, 210, 52),
          "B": (236, 236, 232), "R": (84, 214, 98), "L": (72, 140, 228)}
GREY = (169, 167, 161)
SHRINK = 0.985      # each piece a little smaller than its place
ROUND = 0.035       # rounded edges, in half-edges
LIGHT = 0.30        # the lights of the 3x3 (900, 950, 850), for a puzzle of half-edge 1
STAR_IN = 0.35      # how deep a star goes: its inner point is STAR_IN * its face's normal


def _v(*p):
    return np.array(p, dtype=float)


def _colours(piece):
    """'corner URF.F' -> F's colour; 'leaf URF.F' -> (F's colour, the next face's colour)."""
    kind, name = piece.split()
    c, f = name.split(".") if "." in name else (None, name)
    if kind == "leaf":
        return COLOUR[f], COLOUR[FACE[rot(corner(c), AXIS[f])]]
    return COLOUR[f]


def solids(state=START, cube=False, turning=None, grey=(), twist=None):
    """Every piece as (name, [(triangle or polygon points, colour), ...]), a closed surface.

    turning: (corner, degrees) turns that half part of the way, clockwise seen from outside the corner.
    twist: how far the corners are twisted from the cube shape, anticlockwise, in degrees: one number for all
    corners (0 = cube shape, HALF = 60 = turning position), or {"URF": degrees, ...} added to the others.
    grey: places to draw grey, as in render.py: ('star', 'F'), ('corner', 'URF'), ('leaf', 'URF', 'F')."""
    out = []
    turn = None
    if turning:
        k = corner(turning[0])
        turn = (k, _spin(k, -turning[1]))

    def moved(home, pts):
        if turn and np.dot(home, turn[0]) > 0:
            return [turn[1] @ q for q in pts]
        return pts

    for n in AXIS.values():                                       # the 6 stars
        a, b = [f for f in AXIS.values() if np.dot(f, n) == 0 and sum(f) > 0]
        if np.dot(np.cross(a, b), n) < 0:
            a, b = b, a
        n_, a_, b_ = _v(*n), _v(*a), _v(*b)
        rim = []
        for k in range(4):
            c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
            c2, s2 = [(1, 1), (-1, 1), (-1, -1), (1, -1)][k]
            rim += [n_ + c * a_ + s * b_, n_ + V_IN * (c2 * a_ + s2 * b_)]
        col = GREY if ("star", FACE[n]) in grey else _colours(state[(n, n)])
        inner = STAR_IN * n_
        faces = [(rim, col)] + [([rim[(k + 1) % 8], rim[k], inner], col) for k in range(8)]
        out.append((f"star {FACE[n]}", [(moved(n, p), c) for p, c in faces]))

    for p in CORNERS:                                             # the 8 caps: a corner and its 3 leaves
        fs = faces_of(p)
        cname = "".join(FACE[f] for f in fs)
        deg = 0.0 if cube else HALF
        if isinstance(twist, (int, float)):
            deg = float(twist)
        elif twist:
            deg += next((d for c, d in twist.items() if set(c) == set(cname)), 0.0)
        M = _spin(p, deg)
        p_ = _v(*p)
        q = APEX * p_
        corner_faces, leaves = [], {}
        for n in fs:
            a, b = [f for f in fs if f != n]
            n_, a_, b_ = _v(*n), _v(*a), _v(*b)
            v = n_ + V_IN * (a_ + b_)
            ea, eb = n_ + a_ + (1 - CUT) * b_, n_ + b_ + (1 - CUT) * a_
            gc = GREY if ("corner", cname) in grey else _colours(state[(p, n)])
            corner_faces += [([p_, ea, v, eb], gc), ([v, ea, q], gc), ([eb, v, q], gc)]
            for other, e, t in ((a, ea, n_ + a_), (b, eb, n_ + b_)):
                f = n if rot(p, n) == other else other
                cf, cg = _colours(state[("leaf", p, f)])
                lc = cf if f == n else cg
                if ("leaf", cname, FACE[f]) in grey:
                    lc = GREY
                leaves.setdefault(f, []).extend([([e, t, v], lc), ([t, v, q], lc), ([v, e, q], lc)])
        out.append((f"corner {cname}", [(moved(p, [M @ x for x in pts]), c) for pts, c in corner_faces]))
        for f, faces in leaves.items():                           # a leaf turns with its star
            out.append((f"leaf {cname}.{FACE[f]}", [(moved(f, [M @ x for x in pts]), c) for pts, c in faces]))
    return out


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


def picture(state=START, out="polaris.png", cube=False, turning=None, grey=(), front="F", top="U", yaw=-28.0,
            pitch=24.0, px=1200, samples=32, gpu=False, scale=4.2, twist=None):
    """Draw one picture into `out` (PNG, see-through background). Returns the seconds it took."""
    import bpy
    import bmesh
    from mathutils import Matrix

    t0 = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    mats = {}

    def material(col):
        if col not in mats:
            m = bpy.data.materials.new(f"plastic{len(mats)}")
            m.use_nodes = True
            b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Base Color"].default_value = (*_linear(col), 1)
            b.inputs["Roughness"].default_value = 0.5 if col == GREY else 0.35
            b.inputs["Coat Weight"].default_value = 0.2
            mats[col] = m
        return mats[col]

    for name, faces in solids(state, cube, turning, grey, twist):
        allp = np.array([x for pts, _ in faces for x in pts])
        centre = allp.mean(axis=0)
        bm = bmesh.new()
        verts = {}

        def vert(x):
            key = tuple(np.round(x, 6))
            if key not in verts:
                verts[key] = bm.verts.new(tuple(centre + SHRINK * (np.array(x) - centre)))
            return verts[key]

        cols = []
        for pts, col in faces:
            if col not in cols:
                cols.append(col)
            f = bm.faces.new([vert(x) for x in pts])
            f.material_index = cols.index(col)
            f.smooth = True
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(name, me)
        scene.collection.objects.link(ob)
        for col in cols:
            ob.data.materials.append(material(col))
        bev = ob.modifiers.new("round", "BEVEL")
        bev.width, bev.segments, bev.limit_method, bev.angle_limit = ROUND, 4, "ANGLE", math.radians(20)
        bev.harden_normals = True                              # flat faces stay flat, the rounding is smooth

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
        z = d
        x = np.cross(_v(0, 1, 0) if abs(d[1]) < 0.9 else _v(1, 0, 0), z)
        x /= np.linalg.norm(x)
        y = np.cross(z, x)
        L = np.eye(4)
        L[:3, 0], L[:3, 1], L[:3, 2], L[:3, 3] = x, y, z, d * 6
        ob.matrix_world = Matrix(L.tolist())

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


def sample(outdir, px=1200, samples=32, gpu=False):
    os.makedirs(outdir, exist_ok=True)
    shots = [("sample-cube.png", dict(cube=True)),
             ("sample-turning.png", dict()),
             ("sample-half-turn.png", dict(turning=("RDB", 60)))]
    for name, kw in shots:
        # white in front and red on top, as in Boaz's photos start-cube-white-red-green.jpg and start-turning-white.jpg
        s = picture(START, os.path.join(outdir, name), front="B", top="D", px=px, samples=samples, gpu=gpu, **kw)
        print(f"wrote {os.path.join(outdir, name)} in {s:.0f} s")


if __name__ == "__main__":
    args = sys.argv[1:]
    outdir = args.pop(0) if args and not args[0].startswith("--") else "."
    gpu = "--gpu" in args
    args = [a for a in args if a != "--gpu"]
    opts = dict(zip(args[::2], args[1::2]))
    sample(outdir, px=int(opts.get("--px", 1200)), samples=int(opts.get("--samples", 32)), gpu=gpu)
