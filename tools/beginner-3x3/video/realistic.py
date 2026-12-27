"""The realistic cube for the 3x3 videos: Boaz's GAN as in the guide's pictures (../cube3d.py, guides/beginner-3x3/look.json), layers
turning. (Until 2026-12-27 the black cube, ../black_cube.py.)

    python3 realistic.py part1-story.txt CUBES_DIR --count     # how many pictures it needs, and how many are missing
    python3 realistic.py part1-story.txt CUBES_DIR 0/4         # draws a quarter of the missing ones; run 0/4 to 3/4 together
    ... --half, here and for make.py                           # turns with 15 pictures a second: half the work

CUBE_GPU=1 draws with an NVIDIA card. Then make.py part1-story.txt --real CUBES_DIR. A stopped run goes on where it was. Each picture is one cube on a clear
background, named after what it shows, so the same cube is drawn once for all places and all videos. Same look, light and
camera as the guide's pictures. Needs bpy, pillow, numpy (not scikit-image: the shapes are in nets.npz).
"""
import functools
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SIZE, SAMPLES = 700, 12                   # pixels and quality of one cube picture
VIEW = 5.4                                # how many cubies wide that picture is (room for a turning corner)
VIEW_FACES, SIZE_FACES = 10.6, 1374       # the same with shadow faces round the cube
LOOK = 2                                  # raise it when the cube's look changes: all pictures are drawn again


def view(key):
    """How many cubies wide the picture of this cube is, and its pixels."""
    return (VIEW_FACES, SIZE_FACES) if len(key) > 3 else (VIEW, SIZE)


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
    table would be. (Until 2026-12-27 it went at once, and flashed for one frame between two sets of floating faces.)"""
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
    shadow(im, ox, oy, s, on_table(*key[3]) if len(key) > 3 else 1.0)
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


def strength(far, whole):
    """How much of a floating piece shows, 0 to 1: it fades in on its way out. Right beside the cube it looked like a coloured bar
    stuck to it (the 3x3 QA, 2026-12-27)."""
    t = min(1.0, max(0.0, (far / whole - 0.15) / 0.35))
    return round(t * t * (3 - 2 * t), 3)


class Stage:
    """The cube in Blender, made once: show(key) paints its pieces, turns its layer and puts the floating sides and the outlines
    in their places. After tools/2x2/video/realistic.py."""

    def __init__(self, K):
        import bpy
        sys.path.insert(0, os.path.join(HERE, ".."))
        import cube3d as C
        import nets
        nets.load(C)
        self.K, self.C, self.B, self.bpy = K, C, C.B, bpy
        self.sc = C.B.scene(SAMPLES)
        C.B.guide_view(self.sc, VIEW, SIZE, SIZE)
        bpy.context.preferences.edit.use_global_undo = False
        r, c = self.sc.render, self.sc.cycles
        r.threads_mode, r.threads, r.use_persistent_data = "FIXED", int(os.environ.get("CUBE_THREADS", "1")), True
        c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 4, 3, 2
        c.denoising_quality, c.denoising_prefilter = "FAST", "FAST"
        if os.environ.get("CUBE_GPU") == "1":
            c.device = graphics_card()
            c.denoising_use_gpu = True     # the noise removal on the card too: much faster, the look stays (Polaris, 2026-12-26)
        self.ring, self.ink = self.plain("outline", K.PINK, 0.5), self.plain("ink", K.INK, 0)
        self.turn4 = C.B.TURN.to_4x4()
        self.pieces, self.plates, self.rings = {}, {}, {}
        for p in C.PIECES:
            self.pieces[p] = self.made(lambda: C.piece(p, {n: "grey" for n in K.M.normals(p)}))        # with its clear rings
            for n in K.M.normals(p):
                self.plates[p, n] = self.made(lambda: self.plate(p, n))
                for out in (False, True):
                    self.rings[p, n, out] = self.made(lambda: self.outline(p, n, out))
        from mathutils import Matrix
        self.core = self.made(lambda: C.B.solid("uv_sphere", "inside", Matrix.Identity(4), radius=C.LOOK["core"], segments=96, ring_count=48))

    def plain(self, name, colour, glow):
        m = self.bpy.data.materials.new(name)
        m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = self.B.linear(colour), 0.6
        b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = self.B.linear(colour), glow
        return m

    def made(self, make):
        """The objects that this makes, each with its place."""
        before = set(self.bpy.data.objects)
        make()
        self.bpy.context.view_layer.update()
        return [(o, o.matrix_world.copy()) for o in self.bpy.data.objects if o not in before]

    def plate(self, p, n):
        """One of the nine parts of a floating side, close to the cube (cube3d.plate, with its dark back cut to this part)."""
        from mathutils import Matrix
        self.C.plate(n, {p: "grey"}, 1.5)
        dark, i = self.bpy.context.object, self.B.axis_of(n)
        lo, hi = [max(-1.45, k - 0.5) for k in p], [min(1.45, k + 0.5) for k in p]
        at, size = [(a + b) / 2 for a, b in zip(lo, hi)], [b - a for a, b in zip(lo, hi)]
        at[i], size[i] = n[i] * 1.63, 0.02
        dark.matrix_world = self.turn4 @ Matrix.Translation(at) @ Matrix.Diagonal((*size, 1))

    def outline(self, p, n, out):
        """A pink frame along the edge of one side of a piece, standing out a little, with a thin dark line inside; the frames of
        two sides meet at the edge. out: on the floating side, towards the cube."""
        i, up = self.B.axis_of(n), -1 if out else 1
        for a, b, high, mat in ((0.06, 0.115, 0.008, self.ink), (0.002, 0.1, 0.014, self.ring)):
            loops = [[list(q) for q in self.K.G.tile(p, n, 0, inset)] for inset in (a, a, b, b)]
            for loop, h in zip(loops, (-0.03, high, high, -0.03)):
                for q in loop:
                    q[i] = n[i] * (1.494 + up * h)
            k = len(loops[0])
            faces = [(r * k + j, r * k + (j + 1) % k, (r + 1) * k + (j + 1) % k, (r + 1) * k + j) for r in range(3) for j in range(k)]
            me = self.bpy.data.meshes.new("outline")
            me.from_pydata([self.B.turned(q) for loop in loops for q in loop], [], faces)
            me.materials.append(mat)
            self.bpy.context.collection.objects.link(self.bpy.data.objects.new("outline", me))

    def show(self, key):
        from mathutils import Matrix
        K, B = self.K, self.B
        stickers, move, part = key[:3]
        faces = key[3] if len(key) > 3 else ((), 0)
        ax, layers, quarters = K.turn_of(move) if move else (0, (), 0)
        angle = quarters * math.pi / 2 * part
        still = Matrix.Identity(4)
        on_way = self.turn4 @ Matrix.Rotation(angle, 4, [int(k == ax) for k in range(3)]) @ self.turn4.inverted()
        self.front, self.behind = {o for o, _ in self.core}, {}         # behind: the floating pieces by (how far out, how strong)
        for p, things in self.pieces.items():
            for o, at in things:
                o.matrix_world = (on_way if p[ax] in layers else still) @ at
                self.front.add(o)
        for p, n, colour, outlined in stickers:
            turn = on_way if p[ax] in layers else still
            paint = self.C.material(colour or "grey")
            body = next(o for o, _ in self.pieces[p] if o.name.startswith("piece"))
            body.data.materials[self.slot(p, n)] = paint
            m = K.spin(n, ax, angle if p[ax] in layers else 0)
            far = K.float_out(m, *faces)
            away = Matrix.Translation(B.turned([far * k for k in m]))
            next(o for o, _ in self.plates[p, n] if o.name.startswith("plate")).data.materials[0] = paint
            for o, at in self.rings[p, n, False] if outlined else ():
                o.matrix_world = turn @ at
                self.front.add(o)
            strong = strength(far, K.FAR)
            for o, at in self.plates[p, n] + (self.rings[p, n, True] if outlined else []) if strong else ():
                o.matrix_world = away @ turn @ at
                self.behind.setdefault((round(far, 3) if strong < 1 else K.FAR, strong), set()).add(o)
        wide, px = view(key)
        self.sc.camera.data.ortho_scale, self.sc.render.resolution_x, self.sc.render.resolution_y = wide, px, px

    @functools.lru_cache(None)
    def slot(self, p, n):
        """Which of the piece's colours is on its side n (the order of cube3d.piece)."""
        base, _ = self.C.KINDS[sum(map(abs, p))]
        m = self.C.spin(base, p)
        return next(k for k, i in enumerate(i for i in range(3) if base[i]) if tuple(int(x) for x in m[:, i]) == tuple(n))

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
        im, back = self.picture(self.front, part), None
        for (_, strong), some in sorted(self.behind.items(), key=lambda x: x[0], reverse=True):       # the farthest first
            one = self.picture(some, part)
            if strong < 1:
                one.putalpha(one.getchannel("A").point(lambda a: round(a * strong)))
            back = Image.alpha_composite(back, one) if back else one
        im = Image.alpha_composite(back, im) if back else im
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
