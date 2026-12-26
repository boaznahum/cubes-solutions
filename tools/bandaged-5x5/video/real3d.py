"""Pictures of the cube that look like Boaz's real one: raised printed tiles on a shiny black body, drawn by Blender.

    pip install bpy                                  # Blender as a Python package (about 430 MB, Python 3.13)
    python3 real3d.py OUT.png solve                  # the scramble of the story video, seen as in the videos
    python3 real3d.py OUT.png solved Rw 0.4          # the solved cube with the turn Rw 40 % done
    python3 real3d.py OUT.png "R' U Fw2" - 0 1920 128      # after these moves; picture width, samples (quality)

Shapes and colours are measured by eye on Boaz's photos (22 December 2026): each tile about 0.72 of a cell, a little
wider on the outer rows, standing out of a rounded black cubie. Pieces and turns come from the guide's model.
"""
import math
import os
import sys
import time

OUT, WHAT, TURN, PART, WIDTH, SAMPLES = (sys.argv[1:] + ["solve", "-", "0", "1280", "64"][len(sys.argv) - 2:])[:6]
sys.argv = ["make.py", os.devnull, "--check"]
import make as K  # noqa: E402

import bpy  # noqa: E402

M = K.M
PLASTIC = {"U": "#ece22e", "D": "#f1f1ee", "F": "#4d9fe0", "B": "#22a045", "R": "#c01f35", "L": "#f97a14"}
BODY, BACK = "#0a0a0b", "#d9d7d2"
GPU = os.environ.get("CUBE_GPU") == "1"   # draw with the NVIDIA card: CUBE_GPU=1 python3 realistic.py ...
AXES = "XZY"                              # Blender's name of the model's axes right, up, front
RAISED = 0.085                            # how far a tile stands out of the body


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


def rounded(lo, hi, mat, bevel, parent):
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
    o.parent = parent


def backwards(move):
    """A half turn whose quarter turn goes the negative way round its axis."""
    return move.endswith("2") and M.move_spec(move[:-1])[2] == 3


def cube(state, move, part):
    """state: a state of the model, or a list of tiles (cells, side, colour letter or None = grey, outlined)."""
    if len(state) == M.NS:
        state = [(c, n, M.FACE_OF[M.STICKERS[home][1]], False) for c, n, home in K.tiles(state)]
    strong = all(t[2] for t in state)
    ax, layers, k = M.move_spec(move) if move != "-" else (0, frozenset(), 0)
    turning = bpy.data.objects.new("turning", None)
    bpy.context.collection.objects.link(turning)
    quarter = k - 4 if k == 3 else k
    if backwards(move):                    # F2 turns the way F does, as in make.py
        quarter = -2
    axis = [0, 2, 1][ax]
    full = quarter * math.pi / 2 * (-1 if ax == 2 else 1)
    turning.rotation_euler[axis] = full * part
    body = material("body", BODY, 0.22, 0.5)
    for p in M.POSITIONS:
        rounded([c - 0.492 for c in p], [c + 0.492 for c in p], body, 0.07, turning if p[ax] in layers else None)
    rounded([-1.4] * 3, [1.4] * 3, body, 0.1, None)
    ring = bpy.data.materials.new("ring")          # an outlined tile: an orange frame round its foot
    ring.use_nodes = True
    b = next(n for n in ring.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = linear("#ff8a00")
    b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = linear("#ff8a00"), 0.6
    mats = {f: material(f, c, 0.42, 0.15) for f, c in PLASTIC.items()}
    mats[None] = material("grey", "#aaa8a2", 0.5)
    for cells, n, colour, outlined in state:
        lo, hi = [0] * 3, [0] * 3
        for i in range(3):
            if n[i]:
                ends = sorted((cells[0][i] + 0.45 * n[i], cells[0][i] + (0.63 if outlined and strong else 0.492 + RAISED) * n[i]))
                lo[i], hi[i] = ends
            else:
                cs = [c[i] for c in cells]
                half = 0.40 if max(map(abs, cs)) == 2 and len(set(cs)) == 1 else 0.36
                lo[i], hi[i] = min(cs) - half, max(cs) + half
        parent = turning if cells[0][ax] in layers else None
        rounded(lo, hi, mats[colour], 0.035, parent)
        if outlined:                       # among grey pieces a thin frame; among all the colours a thick, raised one
            for out, top, mat in ((0.19, 0.592, ring), (0.08, 0.6, body)) if strong else \
                    ((0.1, 0.53, ring), (0.045, 0.54, body))[:2 if colour == "L" else 1]:
                a, b = list(lo), list(hi)
                for i, k in enumerate(n):
                    if k:
                        a[i], b[i] = sorted((cells[0][i] + 0.47 * k, cells[0][i] + top * k))
                    else:
                        a[i], b[i] = a[i] - out, b[i] + out
                rounded(a, b, mat, 0.02, parent)
    return turning, axis, full


def light(kind, at, power, size):
    bpy.ops.object.light_add(type=kind, location=at)
    o = bpy.context.object
    o.data.energy, o.data.size = power, size
    aim(o, (0, 0, 0))


def aim(o, at):
    from mathutils import Vector
    o.rotation_euler = (Vector(at) - o.location).to_track_quat("-Z", "Y").to_euler()


def scene(state, move, part, low):
    """Everything in the picture. low: the table lower, so that a layer's corners can swing below the cube."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    turn = cube(state, move, part)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -3.8 if low else -2.6))
    bpy.context.object.data.materials.append(material("table", BACK, 0.8))
    light("AREA", (-7, -6, 11), 900, 5)
    light("AREA", (10, -7, 6), 350, 7)
    light("AREA", (0, 9, 9), 250, 8)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.93, 1, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.45
    bpy.ops.object.camera_add(location=(19, -19, 16.5))
    cam = bpy.context.object
    aim(cam, (0, 0, -0.35))
    cam.data.lens = 72
    sc.camera = cam
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", int(SAMPLES), True
    if GPU:
        sc.cycles.device = graphics_card()
        sc.cycles.denoising_use_gpu = True   # the noise removal on the card too: more than twice as fast, the look stays
    r.resolution_x, r.resolution_y = int(WIDTH), int(WIDTH) * 9 // 16
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.use_persistent_data = "PNG", True
    return turn


def graphics_card():
    """Switches Blender to the NVIDIA card (OptiX, else CUDA); stops when there is none."""
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = kind
        except TypeError:                  # not in this build
            continue
        prefs.refresh_devices()
        found = [d for d in prefs.devices if d.type == kind]
        for d in prefs.devices:
            d.use = d.type == kind
        if found:
            return "GPU"
    sys.exit("no NVIDIA card that Blender can use")


def hidden_faces(tiles, move):
    """The left, back and bottom faces, floating round the cube as if seen through it (make.py's "shadows on"): a thin
    plate each, its tiles on the side towards the reader. Returns place(angle, distance), for each picture."""
    from mathutils import Matrix, Vector
    ax, layers, _ = M.move_spec(move) if move != "-" else (0, frozenset(), 0)
    mats = {m.name: m for m in bpy.data.materials}
    named = {}
    for f, c in {**PLASTIC, None: "#aaa8a2"}.items():      # with some light of their own: the cube's shadow falls on them
        named[f] = (mats[f] if f else mats["grey"]).copy()
        b = next(n for n in named[f].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value = [x * 0.35 for x in linear(c)[:3]] + [1]
        b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = linear(c), 0.62
    groups, strong = {}, all(t[2] for t in tiles)
    for cells, n, colour, outlined in tiles:
        g = groups.setdefault((n, cells[0][ax] in layers), bpy.data.objects.new("ghost", None))
        if not g.users_collection:
            bpy.context.collection.objects.link(g)
        i = next(k for k in range(3) if n[k])

        def slab(half, a, b, mat, bevel):
            lo, hi = [min(c[k] for c in cells) - half for k in range(3)], [max(c[k] for c in cells) + half for k in range(3)]
            lo[i], hi[i] = sorted((n[i] * a, n[i] * b))
            rounded(lo, hi, mat, bevel, g)
        slab(0.495, 2.5, 2.56, mats["body"], 0.02)
        slab(0.40 if max(abs(c[k]) for c in cells for k in range(3) if k != i) == 2 else 0.37, 2.37 if outlined and strong else 2.5 - RAISED, 2.52, named[colour], 0.03)
        if outlined:
            for half, top, mat in ((0.59, 2.4, "ring"), (0.46, 2.39, "body")) if strong else \
                    ((0.49, 2.46, "ring"), (0.43, 2.45, "body"))[:2 if colour == "L" else 1]:
                slab(half, top, 2.52, mats[mat], 0.01)

    def place(angle, distance):
        for (n, turning), g in groups.items():
            a = angle if turning else 0.0          # real3d's full angle: about the level axis, Blender's way round
            spin = Matrix.Rotation(a, 4, AXES[ax])
            m = spin @ Vector(turned(n))
            out = min(1.0, -(m[0] - m[1] + m[2]))  # as in make.py: a face that comes round slides back into the cube
            g.matrix_world = Matrix.Translation(m * distance * max(out, 0)) @ spin
            for o in g.children:
                o.hide_render = out <= 1e-6
    return place


def close_up(view, size):
    """A square picture of the cube alone on a clear background, view cubies wide, the cube's middle in its middle."""
    sc, cam = bpy.context.scene, bpy.context.scene.camera
    bpy.data.objects["Plane"].visible_camera = False        # it still throws light back on the cube
    aim(cam, (0, 0, 0))
    cam.data.lens = 36 * cam.location.length / view
    sc.render.film_transparent, sc.render.resolution_x, sc.render.resolution_y = True, size, size


def draw(path):
    t = time.time()
    bpy.context.scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)
    print(f"{path}: drawn in {time.time() - t:.1f} s", flush=True)


def start(what):
    return M.SOLVED if what == "solved" else K.start(what) if what.startswith("solve") else M.run(what, check=True)


if __name__ == "__main__":
    scene(start(WHAT), TURN, float(PART), TURN != "-" and M.move_spec(TURN)[0] != 1)
    draw(OUT)
