"""The realistic Redi Barrel in Blender, after the six photos of Boaz's own one (#324): stickerless, each piece coloured plastic down
to the inside, soft edges, and a small dark hole where the points meet.

    pip install bpy numpy scipy scikit-image pillow
    python3 -B tools/redi-barrel/real3d.py OUT.png [1 60]          # the solved barrel in the guide's hold; corner 1 turned by 60 degrees
    python3 -B tools/redi-barrel/real3d.py OUT.png --photo 5016    # from the side of a photo
    python3 -B tools/redi-barrel/real3d.py OUT.png --beside PHOTOS # the photos above, this barrel below (half a minute). The photos are
                                                                   # private: both stay outside the repository (heic_to_jpg.py makes them)

The lines between the pieces are those of guides/redi-barrel/barrel.py (piece_at). A piece is the part of the cylinder behind its own
field, down to the middle, with round edges. There are only three shapes; the other 17 pieces are the same ones, turned. They are made
once (20 seconds) and kept in the temp folder. Axes: the guide's are right, up, front; Blender's right, back, up.
"""
import hashlib, math, os, sys, tempfile

import bpy
import numpy as np
from mathutils import Matrix, Vector

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "guides", "redi-barrel"))
import barrel as B  # noqa: E402
import model as M  # noqa: E402

PLASTIC = {"red": "#b5142c", "blue": "#3f93c6", "yellow": "#f4ec0c", "green": "#66bd28", "grey": "#a9a7a1"}
INSIDE = "#100d0d"
SEAM, LIP, RIM = 0.006, 0.030, 0.045                     # half a seam; the round edge along a seam, and at the rim of the barrel
STEP = 0.009                                             # the grid of the shapes
HOLE = 0.055                                             # the points are cut off this far from the middle of a hole
CORE = 0.50                                              # the dark ball in the middle
SIDES = {"5013": (0, 89.99, 110), "5014": (0, -89.99, -100), "5015": (0, 0, -90), "5016": (-90, 0, -90), "5017": (90, 0, -90)}
HOME = {"corner": (1, 1, 1), "end edge": (0, 1, 1), "long edge": (1, 0, 1)}


def turned(v): return Vector((v[0], -v[2], v[1]))


def surface(n=900):
    """Points of the barrel's surface with the number of the piece there, as grids: the top end, the bottom end and the side."""
    g = np.linspace(-1, 1, n); x, z = np.meshgrid(g, g)
    a, y = np.meshgrid(np.linspace(-math.pi, math.pi, 3 * n), np.linspace(-1, 1, n))
    for px, py, pz in ((x, np.ones_like(x), z), (x, -np.ones_like(x), z), (np.sin(a), y, np.cos(a))):
        yield px, py, pz, B.piece_at(px, py, pz)


def round_and(a, b, r):
    """The inside distance of two cuts together, with a round edge of radius r."""
    return np.where((a < r) & (b < r), r - np.hypot(np.maximum(r - a, 0), np.maximum(r - b, 0)), np.minimum(a, b))


def shape(kind):
    """(points, triangles) of one piece, in its home."""
    from scipy.spatial import cKDTree
    from skimage.measure import marching_cubes
    key = hashlib.sha1((open(B.__file__).read() + repr((kind, SEAM, LIP, RIM, STEP, HOLE)) + "3").encode()).hexdigest()[:16]
    path = os.path.join(tempfile.gettempdir(), "redi-barrel-real", key + ".npz")
    if os.path.exists(path):
        d = np.load(path); return d["v"], d["f"]
    me, edge = B.ID[HOME[kind]], []
    for x, y, z, w in surface():                         # the directions in which the piece ends
        own = w == me; near = np.zeros_like(own)
        near[1:] |= own[1:] != own[:-1]; near[:, 1:] |= own[:, 1:] != own[:, :-1]
        keep = near & (np.hypot(x, z) < 1.0001)
        edge.append(np.column_stack([x[keep], y[keep], z[keep]]))
    edge = np.vstack(edge); edge /= np.linalg.norm(edge, axis=1)[:, None]; tree = cKDTree(edge)
    lo, hi = {"corner": ((-.1, -.1, -.1), (1.05, 1.05, 1.05)), "end edge": ((-.6, -.1, -.1), (.6, 1.05, 1.05)), "long edge": ((-.1, -.45, -.1), (1.05, .45, 1.05))}[kind]
    ax = [np.arange(a, b, STEP) for a, b in zip(lo, hi)]; X, Y, Z = np.meshgrid(*ax, indexing="ij")
    p = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()]); far = np.maximum(np.linalg.norm(p, axis=1), 1e-6)
    side = far * tree.query(p / far[:, None], workers=-1)[0]
    side = np.where(B.piece_at(*p.T) == me, side, -side) - SEAM
    out = round_and(1 - np.abs(p[:, 1]), 1 - np.hypot(p[:, 0], p[:, 2]), RIM)
    two = np.sort(np.abs(p), axis=1)                     # the six holes lie on the axes: how far is the nearest axis?
    hole = np.hypot(two[:, 0], two[:, 1]) - HOLE
    solid = np.minimum(round_and(np.minimum(side, hole), out, LIP), far - .3).reshape(X.shape)
    from scipy.ndimage import gaussian_filter
    v, f, _, _ = marching_cubes(gaussian_filter(solid, .8), 0, spacing=(STEP,) * 3)
    v += np.array(lo)
    os.makedirs(os.path.dirname(path), exist_ok=True); np.savez(path + f".{os.getpid()}.npz", v=v, f=f); os.replace(path + f".{os.getpid()}.npz", path)
    return v, f


def home_turn(p):
    """(the kind of piece p, the turn of the whole barrel that brings the one in HOME to p)."""
    k = M.kind(p)
    for over in (M.ID, M.FLIP):
        m = over
        for _ in range(4):
            if M.app(m, HOME[k]) == p: return k, m
            m = M.mul(M.Y, m)
    raise AssertionError(p)


def linear(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def material(name, colour, rough=0.45, coat=0.04, light=None):
    """light: another colour for the flat side of the piece (the part that lies in an end of the solved barrel)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
    b = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = linear(colour)
    if light:
        a, mix = t.nodes.new("ShaderNodeAttribute"), t.nodes.new("ShaderNodeValToRGB"); a.attribute_name = "flat"
        mix.color_ramp.elements[0].color, mix.color_ramp.elements[1].color = linear(colour), linear(light)
        t.links.new(a.outputs["Fac"], mix.inputs["Fac"]); t.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.3
    return m


def build(state, colour=None, light={}):
    """state: {piece: matrix} as in model.py, also with a part of a turn. colour(piece) -> a name of PLASTIC, None = its own.
    light: {name: the colour of the flat side}. The result is {piece: (object, its turn at home)}, for place()."""
    mats = {c: material(c, h, light=light.get(c)) for c, h in PLASTIC.items()}; meshes, made = {}, {}
    for p, r in state.items():
        kind, m = home_turn(p)
        if kind not in meshes:
            v, f = shape(kind); me = bpy.data.meshes.new(kind)
            # marching_cubes looks to the inside of our solid (positive inside), so the triangles are turned over
            me.from_pydata([turned(q) for q in v], [], f[:, ::-1].tolist()); me.shade_smooth(); meshes[kind] = me
            me.attributes.new("flat", "FLOAT", "POINT").data.foreach_set("value", np.clip((v[:, 1] - .965) / .02, 0, 1).astype(np.float32))
        if not meshes[kind].materials: meshes[kind].materials.append(None)
        o = bpy.data.objects.new(M.name(p), meshes[kind]); bpy.context.collection.objects.link(o)
        o.material_slots[0].link = "OBJECT"; made[p] = (o, m)
    place(made, state, colour)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=CORE, segments=48, ring_count=24); bpy.context.object.data.materials.append(material("inside", INSIDE, .8, 0))
    return made


def place(made, state, colour=None):
    """Turn and colour the pieces that build() has made."""
    for p, (o, m) in made.items():
        o.material_slots[0].material = bpy.data.materials[(colour and colour(p)) or M.COLOUR[p]]
        t = np.array(state[p], float) @ np.array(m, float); c = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]])      # our axes to Blender's
        o.matrix_world = Matrix((c @ t @ c.T).tolist()).to_4x4()


def light(at, power, size):
    bpy.ops.object.light_add(type="AREA", location=turned(at)); o = bpy.context.object
    o.data.energy, o.data.size = power, size; o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()


def setup(view, px, half=1.75, samples=48, roll=0, lights=((-2, 9, 2), (-4, 3, 9), (6, 3, 7))):
    """An empty scene: soft light, a clear background, the camera of barrel.View; the picture is a square of 2 * half radii."""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    for at, power in zip(lights, (430, 330, 260)): light(at, power, 6)
    sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True
    back = sc.world.node_tree.nodes["Background"]; back.inputs[0].default_value, back.inputs[1].default_value = (.97, .98, 1, 1), .5
    sc.render.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", samples, True
    sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format, sc.render.film_transparent = "PNG", True
    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera")); bpy.context.collection.objects.link(cam); sc.camera = cam
    aim(view, px, half, roll)


def aim(view, px, half, roll=0):
    sc = bpy.context.scene; cam = sc.camera
    sc.render.resolution_x = sc.render.resolution_y = px; sc.render.resolution_percentage = 100
    x, y, z = (turned(a) for a in (view.right, view.up, view.eye)); a = math.radians(roll)
    x, y = x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a)
    cam.matrix_world = Matrix.Translation(z * 30) @ Matrix((x, y, z)).transposed().to_4x4()
    cam.data.type, cam.data.ortho_scale, cam.data.clip_end = "ORTHO", 2 * half, 100


def draw(path):
    bpy.context.scene.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True)


def beside(photos, out):
    """One sheet: each photo, and under it the same side of this barrel, each drawn by its own process."""
    import subprocess
    from PIL import Image
    photos, out, repo = (os.path.realpath(a) for a in (photos, out, ROOT))
    assert not (photos + os.sep).startswith(repo + os.sep) and not out.startswith(repo + os.sep), "the photos never go in the repository"
    sheet, tmp = Image.new("RGB", (400 * len(SIDES), 1000), "white"), tempfile.mkdtemp()
    for kind in HOME: shape(kind)
    jobs = [subprocess.Popen([sys.executable, "-B", os.path.abspath(__file__), f"{tmp}/{n}.png", "--photo", n], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for n in SIDES]
    for k, (n, job) in enumerate(zip(SIDES, jobs)):
        assert job.wait() == 0, n
        p = Image.open(f"{photos}/IMG_{n}.jpg").convert("RGB"); p.thumbnail((400, 530)); sheet.paste(p, (400 * k, 0))
        r = Image.open(f"{tmp}/{n}.png").resize((440, 440)); sheet.paste(r, (400 * k - 20, 545), r)
    sheet.save(out)


if __name__ == "__main__":
    import figures as F
    out, rest = sys.argv[1], sys.argv[2:]
    if rest[:1] == ["--beside"]: beside(rest[1], out); sys.exit()
    st, view, roll = M.start(), F.VIEW, 0
    lights = {}
    if rest[:1] == ["--photo"]:
        yaw, pitch, roll = SIDES[rest[1]]; view = B.View(yaw, pitch)
        lights = dict(lights=tuple(tuple(view.eye * 9 + view.right * a + view.up * b) for a, b in ((-4, 5), (5, 3), (0, -6))))
    elif rest: st = F.part_turn(st, M.NUMBER[rest[0]], float(rest[1]))
    setup(view, 700, half=1.45, roll=roll, **lights); build(st); draw(out)
