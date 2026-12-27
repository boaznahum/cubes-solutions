"""The realistic cube for the 3x3 videos: the Blender cube of the guide's pictures (../real3d_guide.py), layers turning.

    python3 realistic.py part1-story.txt CUBES_DIR --count     # how many pictures it needs, and how many are missing
    python3 realistic.py part1-story.txt CUBES_DIR 0/4         # draws a quarter of the missing ones; run 0/4 to 3/4 together
    ... --half, here and for make.py                           # turns with 15 pictures a second: half the work

CUBE_GPU=1 draws with an NVIDIA card. Then make.py part1-story.txt --real CUBES_DIR. A stopped run goes on where it was. Each picture is one cube on a clear
background, named after what it shows, so the same cube is drawn once for all places and all videos. Same look, light and
camera as the guide's pictures (pip install bpy pillow).
"""
import functools
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

SIZE, SAMPLES = 700, 12                   # pixels and quality of one cube picture
VIEW = 5.4                                # how many cubies wide that picture is (room for a turning corner)
VIEW_FACES, SIZE_FACES = 10.6, 1374       # the same with shadow faces round the cube
LOOK = 1                                  # raise it when the cube's look changes: all pictures are drawn again


def view(key):
    """How many cubies wide the picture of this cube is, and its pixels."""
    return (VIEW_FACES, SIZE_FACES) if len(key) > 3 else (VIEW, SIZE)


def file_of(folder, key):
    look = (LOOK, "pink") if any(s[3] for s in key[0]) else LOOK         # the outlined cubes were orange before
    return os.path.join(folder, hashlib.sha1(repr((key, view(key)[1], SAMPLES, look)).encode()).hexdigest()[:16] + ".png")


@functools.lru_cache(48)
def loaded(path, px):
    return Image.open(path).convert("RGBA").resize((px, px), Image.LANCZOS)


@functools.lru_cache(4)
def background(w, h):
    """A plain blue-grey, lighter towards the reader, dark enough for the white stickers to show."""
    im = Image.new("RGB", (1, h))
    for y in range(h):
        im.putpixel((0, y), tuple(round(a + (b - a) * y / h) for a, b in zip((150, 156, 166), (200, 204, 210))))
    return im.resize((w, h))


@functools.lru_cache(16)
def shade(px):
    m = Image.new("L", (px, px // 3), 0)
    ImageDraw.Draw(m).ellipse((px * 0.14, px * 0.07, px * 0.86, px * 0.26), fill=95)
    return m.filter(ImageFilter.GaussianBlur(px * 0.03))


def shadow(im, ox, oy, s):
    px = round(VIEW * math.sqrt(1.5) * s)
    m = shade(px)
    im.paste((70, 68, 64), (round(ox - px / 2), round(oy + 0.42 * px - m.height / 2)), m)


def paste(folder, im, ox, oy, s, key):
    if len(key) < 4 or "bottom" not in key[3][0]:      # no table under it when the bottom face floats there
        shadow(im, ox, oy, s)
    px = round(view(key)[0] * math.sqrt(1.5) * s)
    c = loaded(file_of(folder, key), px)
    im.paste(c, (round(ox - px / 2), round(oy - px / 2)), c)


def cubes(pic, K):
    """Every cube a frame shows (a frame is a make.render, or a make.mix of two)."""
    if pic.func is K.mix:
        for p in pic.args[:2]:
            yield from cubes(p, K)
        return
    sc, move, part = pic.args
    yield K.cube_key(sc["state"], sc["colour"], move, part, sc["new"], sc["faces"], sc["far"])
    if sc["goal"] and "shows" not in sc["goal"]:
        yield K.cube_key(sc["goal"]["state"], sc["goal"]["colour"], new=sc["goal"].get("new", ()),
                         faces=sc["goal"].get("faces", ()), far=K.FAR)


def scene(R, K, stickers, move, faces=False):
    """The cube in Blender; returns set_part(how far the turn is). With shadow faces: they are there too, hidden, and
    set_part(part, (names, how far out)) puts them in their places; draw() then draws them without the cube, and the cube
    over them, as real3d_guide.py does: beside the cube they would lie in its shadow."""
    import bpy
    bpy.context.preferences.edit.use_global_undo = False
    R.setup(*((VIEW_FACES, SIZE_FACES, SIZE_FACES) if faces else (VIEW, SIZE, SIZE)))
    r = bpy.context.scene.render
    r.threads_mode, r.threads, r.use_persistent_data = "FIXED", 1, True
    c = bpy.context.scene.cycles           # half the time of Blender's own settings, and no difference to see
    c.samples, c.max_bounces, c.diffuse_bounces, c.glossy_bounces = SAMPLES, 2, 2, 2
    c.denoising_quality, c.denoising_prefilter = "FAST", "FAST"
    ax, layers, quarters = K.turn_of(move) if move else (0, (), 0)
    if os.environ.get("CUBE_GPU") == "1":
        c.device = graphics_card()
        c.denoising_use_gpu = True         # the noise removal on the card too: much faster, the look stays (Polaris, 2026-12-26)
    turning = bpy.data.objects.new("turning", None)
    bpy.context.collection.objects.link(turning)
    body = R.material("body", R.BODY, 0.3, 0.15)
    paint = {c: R.material(c, h, 0.35 if c != "grey" else 0.5, 0.2) for c, h in R.PLASTIC.items()}
    ring = R.material("ring", K.PINK, 0.5)
    b = next(n for n in ring.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = R.linear(K.PINK), 0.5
    for c in (-1, 0, 1):                   # a core for each layer, touching: no light shows through between them
        lo, hi = [-1.4] * 3, [1.4] * 3
        lo[ax], hi[ax] = max(c - 0.5, -1.4), min(c + 0.5, 1.4)
        o = R.rounded(lo, hi, body, 0.001)
        if c in layers:
            o.parent = turning
    for p in R.M.PIECES:
        o = R.rounded([c - R.CUBIE for c in p], [c + R.CUBIE for c in p], body, 0.08)
        if p[ax] in layers:
            o.parent = turning

    def paste_on(p, n, colour, outlined, parent):
        made = [R.sticker(p, n, paint[colour or "grey"])]
        if outlined:                       # a pink frame round the sticker, standing out a little
            i = next(k for k in range(3) if n[k])
            for half, top, mat in ((0.475, 0.500, ring), (0.402, 0.5005, body)):
                lo, hi = [c - half for c in p], [c + half for c in p]
                lo[i], hi[i] = sorted((p[i] + 0.44 * n[i], p[i] + top * n[i]))
                if mat is ring:
                    made.append(R.rounded(lo, hi, mat, 0.02))
            made[0].location = R.turned([0.012 * k for k in n])
        for o in made if parent else ():
            o.parent = parent
    for p, n, colour, outlined in stickers:
        paste_on(p, n, colour, outlined, turning if p[ax] in layers else None)
    cube, ghosts = [o for o in bpy.data.objects if o.type == "MESH"], {}
    bpy.context.scene["faces"] = bool(faces)
    for p, n, colour, outlined in stickers if faces else ():      # a black plate, its stickers on the side towards the cube
        g = ghosts.get((n, p[ax]))
        if not g:
            g = ghosts[n, p[ax]] = bpy.data.objects.new("ghost", None)
            bpy.context.collection.objects.link(g)
            i = next(k for k in range(3) if n[k])
            lo, hi = [-1.485] * 3, [1.485] * 3
            if i != ax:
                lo[ax], hi[ax] = p[ax] - 0.5, p[ax] + 0.5
            lo[i], hi[i] = sorted((1.5 * n[i], 1.62 * n[i]))
            R.rounded(lo, hi, body, 0.001).parent = g
        paste_on(tuple(c + 0.98 * k for c, k in zip(p, n)), tuple(-k for k in n), colour, outlined, g)
    for o in cube:
        o["cube"] = True
    axis = [0, 2, 1][ax]                   # Blender's name for the model's axis; its third one points the other way

    def set_part(part, out=((), 0)):
        a = quarters * math.pi / 2 * part
        turning.rotation_euler[axis] = a * (-1 if ax == 2 else 1)
        for (n, layer), g in ghosts.items():
            m = K.spin(n, ax, a if layer in layers else 0)
            far = K.float_out(m, *out)
            g.rotation_euler[axis] = turning.rotation_euler[axis] if layer in layers else 0
            g.location = R.turned([far * k for k in m])
            for o in g.children:
                o["out"] = far > 0
    return set_part


def graphics_card():
    """Switches Blender to the NVIDIA card (OptiX, else CUDA); stops when there is none."""
    import bpy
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


def draw(path):
    import bpy
    r = bpy.context.scene.render
    r.filepath = path[:-4] + f".{os.getpid()}.part.png"

    def picture(shown):
        for o in bpy.data.objects:
            if o.type == "MESH":
                o.hide_render = not shown(o)
        bpy.ops.render.render(write_still=True)
        with Image.open(r.filepath) as im:
            return im.convert("RGBA")
    if bpy.context.scene.get("faces"):
        behind = picture(lambda o: o.get("out", False))
        Image.alpha_composite(behind, picture(lambda o: o.get("cube", False))).save(r.filepath)
    else:
        bpy.ops.render.render(write_still=True)
    os.replace(r.filepath, path)


def blender():
    """The guide's Blender cube (it reads the command line when imported)."""
    keep, sys.argv = sys.argv, ["real3d_guide.py"]
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import real3d_guide as R
    sys.argv = keep
    return R


def draw_all(folder, keys, K):
    R, groups, done = blender(), {}, 0
    for key in keys:
        groups.setdefault(key[:2] + (len(key) > 3,), []).append(key)
    for (stickers, move, faces), some in groups.items():
        set_part = scene(R, K, stickers, move, faces)
        for key in some:
            set_part(*key[2:])
            draw(file_of(folder, key))
            done += 1
            print(f"cube {done} of {len(keys)}", flush=True)


def main():
    import make as K
    words = [a for a in sys.argv[1:] if a[:2] != "--"]
    script, folder = os.path.abspath(words[0]), os.path.abspath(words[1])
    os.makedirs(folder, exist_ok=True)
    need = {}

    def look(pic, n):
        for key in cubes(pic, K):
            need[key] = None
    K.play(script, look, voiced=False, half="--half" in sys.argv)
    missing = [k for k in need if not os.path.exists(file_of(folder, k))]
    print(f"{len(need)} cube pictures, {len(missing)} missing", flush=True)
    if "--count" in sys.argv:
        return
    if len(words) > 2:                     # this run's share, whole turns together
        i, n = map(int, words[2].split("/"))
        mine = set(list(dict.fromkeys(k[:2] for k in need))[i::n])
        missing = [k for k in missing if k[:2] in mine]
    draw_all(folder, missing, K)


if __name__ == "__main__":
    main()
