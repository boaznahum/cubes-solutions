"""The realistic cube for the 2x2 videos: the cube of the guide's pictures (../cube3d.py, guides/2x2/look.json), its halves turning.

    python3 realistic.py part1-story.txt CUBES_DIR --count     # how many pictures it needs, and how many are missing
    python3 realistic.py part1-story.txt CUBES_DIR 0/3         # draws a third of the missing ones; run 0/3 to 2/3 together
    ... --half, here and for make.py                           # turns with 15 pictures a second: half the work

CUBE_GPU=1 draws with an NVIDIA card. Then make.py part1-story.txt --real CUBES_DIR. A stopped run goes on where it was. Each
picture is one cube on a clear background, named after what it shows, so the same cube is drawn once for all places and all
videos. Needs bpy, pillow, numpy (not scikit-image: the shapes are in nets.npz).
How pictures are named, kept and pasted is as in tools/beginner-3x3/video/realistic.py (from commit 4b1ddf8).
"""
import functools
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SIZE, SAMPLES = 700, 12                   # pixels and quality of one cube picture
VIEW = 3.6                                # how many pieces wide that picture is (room for a turning corner)
VIEW_FACES, SIZE_FACES = 7.2, 1400       # the same with shadow faces round the cube
LOOK = 1                                  # raise it when the cube's look changes: all pictures are drawn again


def view(key):
    """How many pieces wide the picture of this cube is, and its pixels."""
    return (VIEW_FACES, SIZE_FACES) if len(key) > 4 else (VIEW, SIZE)


def file_of(folder, key):
    return os.path.join(folder, hashlib.sha1(repr((key, view(key)[1], SAMPLES, LOOK)).encode()).hexdigest()[:16] + ".png")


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


def on_table(faces=(), far=0.0):
    """How dark the shadow under the cube is, 0 to 1: it fades away while the bottom face comes out, for that face floats where the
    table would be."""
    return round(max(0.0, 1 - far / 1.6), 3) if "bottom" in faces else 1.0


def shadow(im, ox, oy, s, dark=1.0):
    if not dark:
        return
    px = round(VIEW * math.sqrt(1.5) * s)
    m = shade(px)
    if dark < 1:
        m = m.point(lambda a: round(a * dark))
    im.paste((70, 68, 64), (round(ox - px / 2), round(oy + 0.42 * px - m.height / 2)), m)


def paste(folder, im, ox, oy, s, key):
    shadow(im, ox, oy, s, on_table(*key[4]) if len(key) > 4 else 1.0)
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
    if sc["goal"]:
        yield K.cube_key(sc["goal"]["state"], sc["goal"]["colour"], new=sc["goal"].get("new", ()),
                         faces=sc["goal"].get("faces", ()), far=K.FAR)


class Stage:
    """The cube in Blender, made once: show(key) paints its pieces, turns its half and puts the floating sides and the
    outlines in their places."""

    def __init__(self, K):
        import bpy
        sys.path.insert(0, os.path.join(HERE, ".."))
        import cube3d as C
        import nets
        nets.load(C)
        self.K, self.C, self.bpy = K, C, bpy
        self.sc = C.scene(SAMPLES)
        C.guide_view(self.sc, VIEW, SIZE, SIZE)
        bpy.context.preferences.edit.use_global_undo = False
        r, c = self.sc.render, self.sc.cycles
        r.threads_mode, r.threads, r.use_persistent_data = "FIXED", int(os.environ.get("CUBE_THREADS", "1")), True
        c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 4, 3, 2
        c.denoising_quality, c.denoising_prefilter = "FAST", "FAST"
        if os.environ.get("CUBE_GPU") == "1":
            c.device = graphics_card()
            c.denoising_use_gpu = True
        self.ring, self.ink = self.plain("ring", K.PINK, 0.5), self.plain("ink", K.INK, 0)
        self.turn4 = C.TURN.to_4x4()
        self.pieces, self.plates, self.rings = {}, {}, {}
        for p in K.PIECES:
            o = C.piece(p, {n: "grey" for n in K.G.faces_of(p)})
            self.pieces[p] = o, o.matrix_world.copy()
            for n in K.G.faces_of(p):
                self.plates[p, n] = self.made(lambda: self.quarter(p, n))
                for out in (False, True):
                    self.rings[p, n, out] = self.made(lambda: self.outline(p, n, out))
        self.core = self.made(C.middle)

    def plain(self, name, colour, glow):
        m = self.bpy.data.materials.new(name)
        m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = self.C.linear(colour), 0.6
        b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = self.C.linear(colour), glow
        return m

    def made(self, make):
        """The objects that this makes, each with its place."""
        before = set(self.bpy.data.objects)
        make()
        self.bpy.context.view_layer.update()
        return [(o, o.matrix_world.copy()) for o in self.bpy.data.objects if o not in before]

    def quarter(self, p, n):
        """One of the four parts of a floating side, close to the cube (cube3d.plate, with its dark back cut to a quarter)."""
        from mathutils import Matrix
        self.C.plate(n, {p: "grey"}, 1)
        dark, i = self.bpy.context.object, self.C.axis_of(n)
        at, size = [0.47 * k for k in p], [0.94] * 3
        at[i], size[i] = n[i] * 1.13, 0.02
        dark.matrix_world = self.turn4 @ Matrix.Translation(at) @ Matrix.Diagonal((*size, 1))

    def outline(self, p, n, out):
        """A pink frame on one side of a piece, standing out a little, with a thin dark line inside; it reaches just round the edge,
        so that the frames of two sides meet there; out: on the floating side, towards the cube."""
        i, up = self.C.axis_of(n), -1 if out else 1
        for a, b, high, mat in ((0.05, 0.112, 0.006, self.ink), (-0.0095, 0.1, 0.011, self.ring)):
            loops = [[list(q) for q in self.K.G.tile(p, n, 0, inset)] for inset in (a, a, b, b)]
            for loop, h in zip(loops, (-0.01, high, high, -0.01)):
                for q in loop:
                    q[i] = n[i] * (1 + up * h)
            k = len(loops[0])
            faces = [(r * k + j, r * k + (j + 1) % k, (r + 1) * k + (j + 1) % k, (r + 1) * k + j) for r in range(3) for j in range(k)]
            me = self.bpy.data.meshes.new("outline")
            me.from_pydata([self.C.turned(q) for loop in loops for q in loop], [], faces)
            me.materials.append(mat)
            self.bpy.context.collection.objects.link(self.bpy.data.objects.new("outline", me))

    def show(self, key):
        from mathutils import Matrix
        K, C = self.K, self.C
        stickers, move, part, core = key[:4]
        self.faces = key[4] if len(key) > 4 else ((), 0)
        ax, layers, quarters = K.turn_of(move) if move else (0, (), 0)
        angle = quarters * math.pi / 2 * part
        still = Matrix.Identity(4)
        on_way = self.turn4 @ Matrix.Rotation(angle, 4, [int(k == ax) for k in range(3)]) @ self.turn4.inverted()
        self.front, self.behind = {o for o, _ in self.core}, set()
        for o, at in self.core:
            o.matrix_world = (on_way if core else still) @ at
        for p, (o, at) in self.pieces.items():
            o.matrix_world = (on_way if p[ax] in layers else still) @ at
            self.front.add(o)
        for p, n, colour, outlined in stickers:
            turn = on_way if p[ax] in layers else still
            paint = C.material(colour or "grey")
            self.pieces[p][0].data.materials[C.axis_of(n)] = paint
            m = K.spin(n, ax, angle if p[ax] in layers else 0)
            far = K.float_out(m, *self.faces)
            away = Matrix.Translation(C.turned([far * k for k in m]))
            next(o for o, _ in self.plates[p, n] if o.name.startswith("plate")).data.materials[0] = paint
            for things, to, shown in ((self.plates[p, n], self.behind, far > 0), (self.rings[p, n, True], self.behind, far > 0 and outlined),
                                      (self.rings[p, n, False], self.front, outlined)):
                for o, at in things if shown else ():
                    o.matrix_world = (away if to is self.behind else still) @ turn @ at
                    to.add(o)
        wide, px = view(key)
        self.sc.camera.data.ortho_scale, self.sc.render.resolution_x, self.sc.render.resolution_y = wide, px, px

    def picture(self, shown, path):
        for o in self.bpy.data.objects:
            if o.type == "MESH":
                o.hide_render = o not in shown
        self.sc.render.filepath = path
        self.bpy.ops.render.render(write_still=True)
        with Image.open(path) as im:
            return im.convert("RGBA")

    def draw(self, key, path):
        """The floating sides are drawn without the cube, and the cube over them, as in the guide: else they lie in its shadow."""
        self.show(key)
        part = path[:-4] + f".{os.getpid()}.part.png"
        im = self.picture(self.front, part)
        if self.behind:
            back = self.picture(self.behind, part)
            back.alpha_composite(im)
            im = back
        im.save(part)
        os.replace(part, path)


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


def draw_all(folder, keys, K):
    stage = Stage(K)
    for done, key in enumerate(sorted(keys, key=repr), 1):
        stage.draw(key, file_of(folder, key))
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
