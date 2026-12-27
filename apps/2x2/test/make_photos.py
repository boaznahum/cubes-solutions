"""Realistic made-up photos of scrambled 2x2 cubes, to test the photo reader: six for each cube, in any order, turned any way, tilted a little,
on a table, in different light. Blender draws the cube of the guide's pictures (tools/2x2/real3d_guide.py). They are not kept in git.
    pip install bpy pillow
    python3 test/make_photos.py OUTDIR [FIRST LAST [white]]     # cubes FIRST to LAST, 0 to 3 if left out. OUTDIR/N/1.jpg ... 6.jpg and truth.json
    white: a white table, the hardest for a cube without black edges: its white squares are nearly the same (#174)"""
import importlib.util, json, math, os, random, sys, tempfile  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
OUT, SPAN = os.path.abspath(sys.argv[1]), [int(a) for a in sys.argv[2:4]] or [0, 3]
WHITE = sys.argv[4:5] == ["white"]
sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], "--out", tempfile.mkdtemp()]
_spec = importlib.util.spec_from_file_location("drawing_2x2", os.path.join(HERE, "..", "..", "..", "tools", "2x2", "real3d_guide.py"))      # under a name of its own: it imports the 3x3's file of the same name
K = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(K)
from cube_model import M, squares  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from PIL import Image  # noqa: E402

LIGHTS = [("plain", (1, 1, 1), 1), ("warm lamp", (1, .72, .42), .9), ("cold window", (.72, .86, 1), 1), ("dim", (1, .85, .68), .4), ("bright", (1, .97, .92), 1.5)]


def table(rng):
    """A table with a pattern under the cube."""
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
    o, m = bpy.context.object, bpy.data.materials.new("table")
    m.use_nodes = True
    t = m.node_tree
    b = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Roughness"].default_value = .6
    n, r = t.nodes.new("ShaderNodeTexNoise"), t.nodes.new("ShaderNodeValToRGB")
    n.inputs["Scale"].default_value = rng.choice([1.5, 4, 12])
    a = rng.choice([(.45, .27, .14), (.75, .73, .7), (.16, .17, .2), (.3, .36, .3), (.6, .5, .38)])
    if WHITE:
        a = rng.choice([(.8, .8, .8), (.85, .83, .78), (.72, .73, .75)])
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*[c * .7 for c in a], 1), (*[min(1, c * 1.25) for c in a], 1)
    t.links.new(n.outputs[0], r.inputs[0])
    t.links.new(r.outputs[0], b.inputs["Base Color"])
    o.data.materials.append(m)
    return o


def photo(cube, face, rng, look, path):
    _, tint, power = look
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    K.build(tuple((p, n, M.col(cube, p, n)) for p in K.G.CORNERS for n in M.NORMAL.values() if sum(a * b for a, b in zip(p, n)) > 0))
    normal = Vector(K.R.turned(M.NORMAL[face]))
    lift = normal.rotation_difference(Vector((0, 0, 1))).to_matrix().to_4x4()                 # this face up, the cube on the table
    for o in list(sc.objects):
        o.matrix_world = Matrix.Translation((0, 0, 1)) @ lift @ o.matrix_world
    table(rng)
    for size, at, e in ((5, (rng.uniform(-8, 8), rng.uniform(-8, 8), 11), 1300), (3, (rng.uniform(-9, 9), 9, 7), 350)):
        bpy.ops.object.light_add(type="AREA", location=at)
        o = bpy.context.object
        o.data.energy, o.data.size, o.data.color = e * power, size, tint
        o.rotation_euler = (Vector((0, 0, 1)) - o.location).to_track_quat("-Z", "Y").to_euler()
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    g = next(n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND")
    g.inputs[0].default_value, g.inputs[1].default_value = (*tint, 1), .35 * power
    tilt, way, far = math.radians(rng.uniform(0, 14)), rng.uniform(0, 2 * math.pi), rng.uniform(6.5, 9)
    aim = Vector((rng.uniform(-.4, .4), rng.uniform(-.4, .4), 2))
    bpy.ops.object.camera_add(location=aim + far * Vector((math.sin(tilt) * math.cos(way), math.sin(tilt) * math.sin(way), math.cos(tilt))))
    cam = bpy.context.object
    q = (aim - cam.location).to_track_quat("-Z", "Y").to_matrix()
    cam.rotation_euler = (q @ Matrix.Rotation(math.radians(rng.choice([0, 90, 180, 270]) + rng.uniform(-14, 14)), 3, "Z")).to_euler()
    cam.data.lens = 40
    sc.camera, r = cam, sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", 8, True
    r.resolution_x, r.resolution_y = 660, 880
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.filepath = "PNG", path + ".png"
    bpy.ops.render.render(write_still=True)
    Image.open(path + ".png").convert("RGB").save(path, quality=88)
    os.remove(path + ".png")


for i in range(SPAN[0], SPAN[1] + 1):
    rng, there = random.Random(100 + i), os.path.join(OUT, str(i))
    os.makedirs(there, exist_ok=True)
    cube, faces, look = M.run(" ".join(rng.choice("UDLRFB") + rng.choice(["", "'", "2"]) for _ in range(30))), list("UDFBRL"), LIGHTS[i % len(LIGHTS)]
    rng.shuffle(faces)
    for k, f in enumerate(faces, 1):
        photo(cube, f, rng, look, os.path.join(there, f"{k}.jpg"))
    json.dump({"light": look[0], "faces": faces, "squares": squares(cube)}, open(os.path.join(there, "truth.json"), "w"))
    print(f"cube {i}: {look[0]}, six photos", flush=True)
