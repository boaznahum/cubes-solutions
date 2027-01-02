"""Realistic made-up photos of scrambled 2x2x3 cubes, to test the photo reader: six for each cube, in any order, turned any way, tilted a little, on a table, in different light;
also with a lamp that shines on the stickers, and with light from one side and a shadow over the face. They are not kept in git.
    pip install bpy pillow
    python3 test/make_photos.py OUTDIR [FIRST LAST]     # cubes FIRST to LAST, 0 to 6 if left out: one in each light. OUTDIR/N/1.jpg ... 6.jpg and truth.json"""
import json, math, os, random, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
OUT, SPAN = os.path.abspath(sys.argv[1]), [int(a) for a in sys.argv[2:4]] or [0, 6]
sys.path.insert(0, HERE)
from cube_model import M, MOVES, SPOT, squares  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from PIL import Image  # noqa: E402

# name, colour of the light, its strength, and what is special
LIGHTS = [("plain", (1, 1, 1), 1, ""), ("warm lamp", (1, .72, .42), .9, ""), ("cold window", (.72, .86, 1), 1, ""), ("dim", (1, .85, .68), .4, ""), ("bright", (1, .97, .92), 1.5, ""), ("shine", (1, .95, .88), .8, "shine"), ("one side", (1, .93, .85), .8, "side")]
PLASTIC = {"Y": "#ffd500", "W": "#f4f4f2", "B": "#0f4fc4", "G": "#0d9b48", "R": "#c4122e", "O": "#ff6a13"}


def paint(name, rgb, rough):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = (*rgb, 1), rough
    return m


def linear(h):
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x < .04045 else ((x + .055) / 1.055) ** 2.4 for x in v)


def box(size, at, round_, material, z=None):
    """A box with round edges; z: the way that its thin side looks."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.data.transform(Matrix.Diagonal((*size, 1)))
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments = round_, 4
    if z is not None:
        b.affect, b.limit_method = "EDGES", "ANGLE"
        o.matrix_world = Matrix.Translation(at) @ Vector((0, 0, 1)).rotation_difference(z).to_matrix().to_4x4()
    else:
        o.location = at
    o.data.materials.append(material)
    return o


def sticker(at, n, material):
    """A flat square with round corners, a little above the black."""
    r, h, pts = .09, .43, []
    for k in range(4):
        cx, cy = [(1, 1), (-1, 1), (-1, -1), (1, -1)][k]
        pts += [(cx * (h - r) + r * math.cos(a), cy * (h - r) + r * math.sin(a), 0) for a in [(k + j / 6) * math.pi / 2 for j in range(7)]]
    mesh = bpy.data.meshes.new("s")
    mesh.from_pydata(pts, [], [list(range(len(pts)))])
    o = bpy.data.objects.new("s", mesh)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(material)
    solid = o.modifiers.new("t", "SOLIDIFY")
    solid.thickness, solid.offset = .02, 1
    o.matrix_world = Matrix.Translation(Vector(at) + .5 * n) @ Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4()
    return o


def table(rng):
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
    o, m = bpy.context.object, paint("table", (.5, .5, .5), .6)
    t = m.node_tree
    n, r = t.nodes.new("ShaderNodeTexNoise"), t.nodes.new("ShaderNodeValToRGB")
    n.inputs["Scale"].default_value = rng.choice([1.5, 4, 12])
    a = rng.choice([(.45, .27, .14), (.75, .73, .7), (.16, .17, .2), (.3, .36, .3), (.6, .5, .38)])
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*[c * .7 for c in a], 1), (*[min(1, c * 1.25) for c in a], 1)
    t.links.new(n.outputs[0], r.inputs[0])
    t.links.new(r.outputs[0], next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"])
    o.data.materials.append(m)


def photo(colours, face, rng, look, path):
    _, tint, power, special = look
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    black, paints = paint("black", (.008, .008, .009), .35), {k: paint(k, linear(v), .22 if special == "shine" else .38) for k, v in PLASTIC.items()}
    for x in (-.5, .5):
        for y in (-1, 0, 1):
            for z in (-.5, .5):
                box((.985, .985, .985), (x, y, z), .05, black)
    for k, (p, n) in SPOT.items():
        sticker((p[0] / 2, p[1], p[2] / 2), Vector(n), paints[colours[k]])
    small = face in "UD"
    lift = Vector(M.NORMAL[face]).rotation_difference(Vector((0, 0, 1))).to_matrix().to_4x4()                 # this face up, the cube on the table
    high = 1.5 if small else 1
    bpy.context.view_layer.update()
    for o in list(sc.objects):
        o.matrix_world = Matrix.Translation((0, 0, high)) @ lift @ o.matrix_world
    table(rng)
    lamps = [(5, (rng.uniform(-8, 8), rng.uniform(-8, 8), 11), 1300), (3, (rng.uniform(-9, 9), 9, 7), 350)]
    tilt, way, far = math.radians(rng.uniform(0, 14)), rng.uniform(0, 2 * math.pi), rng.uniform(6, 9.5)
    aim = Vector((rng.uniform(-.4, .4), rng.uniform(-.4, .4), 2 * high))
    eye = aim + far * Vector((math.sin(tilt) * math.cos(way), math.sin(tilt) * math.sin(way), math.cos(tilt)))
    if special == "shine":      # a small lamp where a mirror on the face would show it
        spot = Vector((rng.uniform(-.7, .7), rng.uniform(-.7, .7), 2 * high))
        d = (eye - spot).normalized()
        lamps.append((rng.uniform(.5, 1.1), tuple(spot + 7 * Vector((-d.x, -d.y, d.z))), 260))
    if special == "side":
        a = rng.uniform(0, 2 * math.pi)
        lamps = [(1.2, (7 * math.cos(a), 7 * math.sin(a), 2 * high + 2.2), 900)]
        box((.5, 7, .5), (2.9 * math.cos(a), 2.9 * math.sin(a), 2 * high + .95), .1, black).rotation_euler[2] = a      # something that throws a shadow
    for size, at, e in lamps:
        bpy.ops.object.light_add(type="AREA", location=at)
        o = bpy.context.object
        o.data.energy, o.data.size, o.data.color = e * power, size, tint
        o.rotation_euler = (Vector((0, 0, high)) - o.location).to_track_quat("-Z", "Y").to_euler()
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    g = next(n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND")
    g.inputs[0].default_value, g.inputs[1].default_value = (*tint, 1), .35 * power
    bpy.ops.object.camera_add(location=eye)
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
    cube, faces, look = squares(M.run(" ".join(rng.choice(MOVES) for _ in range(40)))), list("UDFBRL"), LIGHTS[i % len(LIGHTS)]
    rng.shuffle(faces)
    for k, f in enumerate(faces, 1):
        photo(cube, f, rng, look, os.path.join(there, f"{k}.jpg"))
    json.dump({"light": look[0], "faces": faces, "squares": cube}, open(os.path.join(there, "truth.json"), "w"))
    print(f"cube {i}: {look[0]}, six photos", flush=True)
