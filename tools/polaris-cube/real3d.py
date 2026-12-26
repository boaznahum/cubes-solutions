"""The Polaris Cube drawn by Blender: realistic pictures and clips from a model.py state, a pose and a point of view.

Made once for the whole cube (the guide's pictures, the app and the videos), so there is one look. The pieces are
video's stand-in (tools/polaris-cube/video/standin.py, 9f11373a), chosen by the QA on 2026-12-26: whole solid pieces
of coloured plastic, as on Boaz's stickerless puzzle, a dark core, checked against model.py. Colours and light are
the guide's, from the photos taken in good light.

Every cut of the puzzle goes through its centre, so each piece is a cone from the centre over its outline on the
cube's surface (half edge = 1). The outlines, on the face z = 1 with the middle at (0, 0):
  - corner / leaf: the plane y = 0.2 (1 + x). After the half twist it is the plane of a turn, so no leaf stands in a cut;
  - the star's tips and inner corners and the leaf's third side: read on the straight photos of the solved faces. The
    star's sides are straight there. A corner with its leaves stays inside a round cone about the diagonal, so it can twist.

    pip install bpy pillow numpy           # Blender as a Python package
    python3 real3d.py                      # checks shapes and poses against the guide's model.py, draws nothing
    python3 real3d.py OUT_DIR [--px N] [--samples N] [--gpu]    # also draws the sample stills

    import real3d
    real3d.build(state, grey=())           # once: the 38 pieces in the colours of a model.py state (turning position)
    real3d.pose(twist=60, turn=("URF", 120))   # each frame: degrees, anticlockwise seen from outside that corner
    real3d.render("out.png", front="F", top="U", yaw=-28, pitch=24, px=900)
    real3d.picture(state, "out.png", turning=("URF", 60))   # one still; turning counts clockwise, as render.py's

twist: one number for all 8 corners (0 = cube shape, 60 = turning position) or {corner: degrees}. "Right down" (URF')
is turn=("URF", 120). grey: places drawn grey, as model.py names them: ("star", n), ("corner", p), ("leaf", p, f).
Render settings as the other guides': orthographic camera, three area lights, one square on to each face that is seen,
a weak bluish world, no floor and no shadow, a see-through background, Cycles with denoising, "Standard" colours.
--gpu switches the graphics card on (graphics_card(): OptiX, else CUDA), for the hardware session.
"""
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "polaris-cube")
sys.path.insert(0, GUIDE)
from model import AXIS, CORNERS, FACE, START, cname, corner, faces_of, rot, run  # noqa: E402

GAP = 0.003                                # half the gap between corner and leaf, as a change of the slope 0.2: a hairline
INNER = 0.38                               # the pieces end here, on the dark core
STAR_DEPTH = 0.12                          # the star is a thin plate; below it the inside is open
TIP, INNER_CORNER = (0.98, 0.0), (0.25, 0.25)      # the star's outer edge: straight arms between its tips and its
#   inner bends, measured by the QA on the white and the red photo (star_leaf_measure.py); tips rounded from 0.20,
#   bends from 0.13. The bend is the point where the sides of the corner meet too.
LEAF_END, LEAF_BLUNT, LEAF_FOOT = 0.43, 0.195, 0.02   # the leaf, measured by the QA on face-solved-white-straight.jpg:
#   its blunt end at x = LEAF_END, from the cut line down to LEAF_BLUNT, and its foot this far from the edge's middle
SKIRT = 34.45        # degrees: a corner with its leaves fills this round cone about its diagonal (its leaves' feet are
#   on it). Below the star plates the cone is filled too, a skirt of the same colour: no background through the gaps
# Colours of Boaz's puzzle, from the faces turned to the light in start-cube-white-red-green.jpg,
# start-turning-white.jpg and midturn-2-yellow-star-front.jpg (the straight photos are washed out).
# Yellow and orange a little stronger (2026-12-26), so a clip needs no extra light on the front.
COLOUR = {"U": (244, 90, 16), "D": (212, 40, 52), "F": (242, 210, 16),
          "B": (234, 234, 230), "R": (104, 212, 80), "L": (28, 92, 168)}
GREY = (169, 167, 161)
DARK = (20, 20, 22)
LIGHT = 0.22         # the lights of the 3x3 (900, 950, 850), for a puzzle of half-edge 1


def vec(*v):
    return np.array(v, float)


def outlines():
    """{piece: [(face letter, its outline on that face)]}, in the cube shape. A piece: ("star", face), ("corner", corner)
    or ("leaf", corner, face): the same names as the places of model.py."""
    out = {}
    for n in AXIS.values():
        a = next(vec(*f) for f in AXIS.values() if np.dot(f, n) == 0)
        b = np.cross(n, a)
        quarter = [TIP, INNER_CORNER]
        pts = [vec(*n) + x * u + y * w for u, w in ((a, b), (b, -a), (-a, -b), (-b, a)) for x, y in quarter]
        out[("star", n)] = [(FACE[n], pts)]
    k = 0.2 + GAP
    for p in CORNERS:
        for n in faces_of(p):
            a, b = [vec(*f) for f in faces_of(p) if f != n]
            tip = k / (1 - k)
            shape = [(1, 1), (1, 2 * k), (tip, tip), (2 * k, 1)]
            out.setdefault(("corner", p), []).append((FACE[n], [vec(*n) + x * a + y * b for x, y in shape]))
    k = 0.2 - GAP
    shape = [(1, 2 * k), (LEAF_END, k * (1 + LEAF_END)), (LEAF_END, LEAF_BLUNT), (1, LEAF_FOOT)]
    for p in CORNERS:
        for f in faces_of(p):
            g = rot(p, f)                                      # the leaf (p, f) lies on the edge of the faces f and g
            third = next(vec(*h) for h in faces_of(p) if h not in (f, g))
            out[("leaf", p, f)] = [(FACE[n], [vec(*n) + x * vec(*o) + y * third for x, y in shape])
                                   for n, o in ((f, g), (g, f))]
    return out


def spin(axis, deg):
    """Matrix: anticlockwise about `axis`, seen from outside."""
    k = vec(*axis) / np.linalg.norm(axis)
    t, K = math.radians(deg), np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * (K @ K)


OUTLINES = outlines()
MIDDLE = {q: np.mean([v for _, pts in faces for v in pts], axis=0) for q, faces in OUTLINES.items()}


def side(piece, name):
    """> 0: this piece turns with the half of corner `name`, when every corner is twisted half a click anticlockwise."""
    v = MIDDLE[piece]
    return float(np.dot(v if piece[0] == "star" else spin(piece[1], 60) @ v, corner(name)))


def matrices(twist=None, turn=None):
    """{piece: its 3 x 3 matrix}. twist: {corner: degrees}, or a number for all 8. turn: (corner, degrees)."""
    if not isinstance(twist, dict):
        twist = {cname(p): twist or 0 for p in CORNERS}
    if turn and turn[1]:
        stuck = [c for c in map(cname, CORNERS) if twist.get(c, 0) != 60]
        assert not stuck, f"nothing turns while these corners aren't twisted half a click: {stuck}"
    out = {}
    for q in OUTLINES:
        m = np.eye(3) if q[0] == "star" else spin(q[1], twist.get(cname(q[1]), 0))
        if turn and side(q, turn[0]) > 0:
            m = spin(corner(turn[0]), turn[1]) @ m
        out[q] = m
    return out


def check():
    """The shapes and poses against model.py."""
    for p in CORNERS:                                          # after the half twist no piece stands in any cut
        for q, faces in OUTLINES.items():
            m = np.eye(3) if q[0] == "star" else spin(q[1], 60)
            d = [np.dot(m @ v, p) for _, pts in faces for v in pts]
            assert min(d) > -1e-9 or max(d) < 1e-9, f"{q} stands in the cut of {cname(p)}"
    base, places = matrices(60), {}                            # every coloured surface: where it is, and which way it looks
    key = lambda m, q, i: tuple(np.round(np.r_[m @ np.mean(OUTLINES[q][i][1], axis=0),  # noqa: E731
                                               m @ AXIS[OUTLINES[q][i][0]]], 4) + 0.0)
    for q, faces in OUTLINES.items():
        for i in range(len(faces)):
            place = (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[faces[i][0]]) if q[0] == "corner" else q
            places[key(base[q], q, i)] = place, i
    for name in map(cname, CORNERS):
        for deg, move in ((120, name + "'"), (-120, name)):
            now, end = matrices(60, (name, deg)), run(move)
            for q, faces in OUTLINES.items():
                for i in range(len(faces)):
                    place, j = places[key(now[q], q, i)]
                    home = (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[faces[i][0]]) if q[0] == "corner" else q
                    assert end[place] == START[home] and i * (q[0] == "leaf") == j * (q[0] == "leaf"), (move, q)
    print("standin.py: ok, no piece stands in a cut, and all 16 turns end as in model.py")


# --- Blender -----------------------------------------------------------------------------------------------------------

def to_blender(v):
    """Model (right, up, front) to Blender (right, back, up)."""
    return float(v[0]), float(-v[2]), float(v[1])


def linear(rgb):
    c = [x / 255 for x in rgb]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def piece_colours(state, q, grey=()):
    """The colour of each face of piece q (in the order of OUTLINES[q]) in `state`."""
    if q in grey:
        return [GREY] * len(OUTLINES[q])
    if q[0] == "star":
        return [COLOUR[state[(q[1], q[1])].split()[1]]]
    if q[0] == "corner":
        return [COLOUR[state[(q[1], AXIS[letter])].split()[1].split(".")[1]] for letter, _ in OUTLINES[q]]
    c, f = state[q].split()[1].split(".")
    return [COLOUR[f], COLOUR[FACE[rot(corner(c), AXIS[f])]]]


def material(name, colour, rough=0.35, coat=0.2):
    import bpy
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = linear(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    return m


def rounded(pts, radius):
    """An outline with rounded corners; the points on the cube's own edges stay. radius: a function of the point."""
    out = []
    for i, v in enumerate(pts):
        r = 0 if np.sum(np.abs(v) > 0.9999) > 1 else radius(v)
        if not r:
            out.append(v)
            continue
        u, w = pts[i - 1] - v, pts[(i + 1) % len(pts)] - v
        u, w = u / np.linalg.norm(u), w / np.linalg.norm(w)
        a, b = v + u * r, v + w * r
        out += [(1 - t) ** 2 * a + 2 * t * (1 - t) * v + t * t * b for t in np.linspace(0, 1, 9)]
    return out


ROUND = {"star": lambda v: 0.20 if np.sum(np.abs(v) > 0.8) > 1 else 0.13,     # how far from a point of an
         "corner": lambda v: 0.15, "leaf": lambda v: 0.045}                       # outline its rounding starts


def skirts():
    """{(corner, face): [outlines]}: the parts of a star's outline that lie inside the round cone about the corner's
    diagonal. Below the star plate the corner with its leaves fills them."""
    from shapely.geometry import Polygon
    out = {}
    cos = math.cos(math.radians(SKIRT))
    for n in AXIS.values():
        a = next(vec(*f) for f in AXIS.values() if np.dot(f, n) == 0)
        b = np.cross(n, a)
        star = Polygon([(v @ a, v @ b) for v in rounded(OUTLINES[("star", n)][0][1], ROUND["star"])])
        for p in CORNERS:
            if np.dot(p, n) < 0:
                continue
            d = vec(*p) / math.sqrt(3)
            ring = []
            for phi in np.linspace(0, 2 * math.pi, 180, endpoint=False):   # the cone meets the face in an ellipse
                lo, hi, u = 0.0, 4.0, math.cos(phi) * a + math.sin(phi) * b
                for _ in range(40):
                    t = (lo + hi) / 2
                    v = vec(*p) + t * u
                    lo, hi = (t, hi) if v @ d / np.linalg.norm(v) > cos else (lo, t)
                ring.append((v @ a, v @ b))
            part = star.intersection(Polygon(ring))
            parts = [part] if part.geom_type == "Polygon" else list(part.geoms)
            out[(p, n)] = [[vec(*n) + x * a + y * b for x, y in g.exterior.coords[:-1]] for g in parts if g.area > 1e-5]
    return out


def build(state=START, grey=()):
    """Makes the pieces and the core in a new scene, in the colours of `state`. Returns {piece: object}, also kept
    for pose()."""
    import bpy
    import bmesh
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cache = {}

    def mat(c):
        if c not in cache:
            cache[c] = material(f"plastic {len(cache)}", c, 0.5 if c == GREY else 0.35, 0 if c == GREY else 0.2)
        return cache[c]
    dark = material("inside", DARK, 0.6, 0)
    build.pieces = {}
    for q, faces in OUTLINES.items():
        faces = [(letter, rounded(pts, ROUND[q[0]])) for letter, pts in faces]
        bm, known = bmesh.new(), {}
        soft = bm.edges.layers.float.new("bevel_weight_edge")     # 1 on the cube's edges, less round a piece's top
        deep = 1 - STAR_DEPTH if q[0] == "star" else INNER

        def vertex(v):
            k = tuple(np.round(v, 5))
            if k not in known:
                known[k] = bm.verts.new(to_blender(v))
            return known[k]
        used = {}
        for i, (letter, pts) in enumerate(faces):
            fan = [[vertex(v) for v in pts]]
            if q[0] == "star":                                 # hollow outline: triangles round its middle
                fan = [[vertex(vec(*q[1])), vertex(a), vertex(b)] for a, b in zip(pts, pts[1:] + pts[:1])]
            for vs in fan:
                bm.faces.new(vs).material_index = i
            for a, b in zip(pts, pts[1:] + pts[:1]):
                e = frozenset((tuple(np.round(a, 5)), tuple(np.round(b, 5))))
                used.setdefault(e, []).append((a, b, i))
        nxt = {}
        for lst in used.values():
            a, b, i = lst[0]
            if len(lst) == 2:                                  # two faces of one piece meet on the cube's edge
                bm.edges.get([vertex(a), vertex(b)])[soft] = 1.0
            if len(lst) == 1:                                  # an edge of the outline: a wall down to the core
                f = bm.faces.new([vertex(a), vertex(b), vertex(b * deep), vertex(a * deep)])
                f.material_index = i
                bm.edges.get([vertex(a), vertex(b)])[soft] = 0.45
                for s, t in ((a, b), (b, a)):
                    nxt.setdefault(tuple(np.round(s * deep, 5)), []).append(tuple(np.round(t * deep, 5)))
        ring, last = [next(iter(nxt))], None                   # the bottom
        while True:
            step = next(t for t in nxt[ring[-1]] if t != last)
            last = ring[-1]
            if step == ring[0]:
                break
            ring.append(step)
        middle = bm.verts.new(to_blender(MIDDLE[q] * deep))
        for s, t in zip(ring, ring[1:] + ring[:1]):
            bm.faces.new([known[s], known[t], middle])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh = bpy.data.meshes.new("-".join(map(str, q)))
        bm.to_mesh(mesh)
        bm.free()
        for c in piece_colours(state, q, grey):
            mesh.materials.append(mat(c))
        for f in mesh.polygons:
            f.use_smooth = True
        o = bpy.data.objects.new(mesh.name, mesh)
        bpy.context.collection.objects.link(o)
        b = o.modifiers.new("round", "BEVEL")
        b.width, b.segments, b.limit_method = 0.05, 4, "WEIGHT"
        b.use_clamp_overlap = True
        o.modifiers.new("flat", "WEIGHTED_NORMAL")
        build.pieces[q] = o
    for (p, n), parts in skirts().items():                     # below the star plates, round about the diagonal
        top = 1 - STAR_DEPTH - 0.004
        corner_obj = build.pieces[("corner", p)]
        i = [AXIS[f] for f, _ in OUTLINES[("corner", p)]].index(n)
        for k, pts in enumerate(parts):
            bm = bmesh.new()
            up = [bm.verts.new(to_blender(v * top)) for v in pts]
            down = [bm.verts.new(to_blender(v * INNER)) for v in pts]
            bm.faces.new(up)
            bm.faces.new(down[::-1])
            for j in range(len(pts)):
                bm.faces.new([up[j - 1], down[j - 1], down[j], up[j]])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            mesh = bpy.data.meshes.new(f"skirt-{cname(p)}-{FACE[n]}-{k}")
            bm.to_mesh(mesh)
            bm.free()
            mesh.materials.append(corner_obj.data.materials[i])
            o = bpy.data.objects.new(mesh.name, mesh)
            bpy.context.collection.objects.link(o)
            o.parent = corner_obj                              # it twists and turns with its corner
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1 - STAR_DEPTH - 0.02)   # the dark inside,
    #   just under the star plates: seen through the gaps, never through to the other side
    bpy.context.object.data.materials.append(dark)
    pose(60)
    return build.pieces


def pose(twist=None, turn=None):
    """Puts the built pieces in place: see matrices()."""
    from mathutils import Matrix
    to = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    for q, m in matrices(twist, turn).items():
        build.pieces[q].matrix_world = Matrix((to @ m @ to.T).tolist()).to_4x4()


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
            scene.cycles.denoising_use_gpu = True             # the noise removal on the card too: on hw's card
            return True                                       # 3.15 -> 1.37 s a picture, at most 3 of 255 different
    return False


def render(out, front="F", top="U", yaw=-28.0, pitch=24.0, px=1200, samples=32, gpu=False, scale=4.2):
    """Draw the scene into `out` (PNG, see-through background). Returns the seconds it took."""
    import bpy
    from mathutils import Matrix
    from render import camera
    to = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)    # model to Blender, as pose()

    t0 = time.time()
    scene = bpy.context.scene
    for ob in [o for o in scene.objects if o.type in ("CAMERA", "LIGHT")]:
        bpy.data.objects.remove(ob)
    R = camera(front, top, yaw, pitch) @ to.T                   # rows: right, up, towards the eye, in Blender
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    scene.collection.objects.link(cam)
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = R[0], R[1], R[2], R[2] * 10
    cam.matrix_world = Matrix(M.tolist())
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = scale
    scene.camera = cam

    seen = sorted(AXIS, key=lambda f: -float(np.dot(to @ np.array(AXIS[f], float), R[2])))[:3]   # the faces you see
    for face, energy in zip(seen, (LIGHT * 900, LIGHT * 950, LIGHT * 850)):
        d = to @ np.array(AXIS[face], float)
        ld = bpy.data.lights.new(face, "AREA")
        ld.energy, ld.size = energy, 8
        ob = bpy.data.objects.new(face, ld)
        scene.collection.objects.link(ob)
        x = np.cross(np.array([0, 0, 1.0]) if abs(d[2]) < 0.9 else np.array([1, 0, 0.0]), d)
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
    pose(0 if cube else (60 if twist is None else twist), (turning[0], -turning[1]) if turning else None)
    render(out, **view)
    return time.time() - t0


def sample(outdir, px=900, samples=32, gpu=False):
    """The stills for the QA and Boaz: solved cube shape, turning position, the Right corner (URF) 60 degrees into
    "Right down", in the view of clip.py's start; and the cube shape and the turning position white in front and
    red on top, as in Boaz's photos start-cube-white-red-green.jpg and start-turning-white.jpg."""
    os.makedirs(outdir, exist_ok=True)
    build(START)
    shots = [("sample-cube.png", dict(twist=0), dict()), ("sample-turning.png", dict(twist=60), dict()),
             ("sample-turn-60.png", dict(twist=60, turn=("URF", 60)), dict()),
             ("sample-cube-as-photo.png", dict(twist=0), dict(front="B", top="D")),
             ("sample-turning-as-photo.png", dict(twist=60), dict(front="B", top="D"))]
    for name, p, view in shots:
        pose(**p)
        s = render(os.path.join(outdir, name), px=px, samples=samples, gpu=gpu, **view)
        print(f"wrote {os.path.join(outdir, name)} in {s:.0f} s")


if __name__ == "__main__":
    check()
    args = sys.argv[1:]
    if args and not args[0].startswith("--"):
        outdir = args.pop(0)
        gpu = "--gpu" in args
        args = [a for a in args if a != "--gpu"]
        opts = dict(zip(args[::2], args[1::2]))
        sample(outdir, px=int(opts.get("--px", 900)), samples=int(opts.get("--samples", 32)), gpu=gpu)
