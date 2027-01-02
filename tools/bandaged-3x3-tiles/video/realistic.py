"""The realistic cube for the Bicube's videos: the cube of the guide's pictures (../cube3d.py, look.json), its faces turning.

    python3 realistic.py part1-story.txt CUBES_DIR --count     # how many pictures it needs, and how many are missing; draws nothing
    python3 realistic.py part1-story.txt CUBES_DIR 0/3         # draws a third of the missing ones; run 0/3 to 2/3 together
    ... --half, here and for make.py                           # turns with 15 pictures a second: about half the work

Then make.py part1-story.txt --old-sound --real CUBES_DIR. CUBE_GPU=1 draws with an NVIDIA card. A stopped run goes on where it
was. Each picture is one cube on a clear background, named after what it shows, so the same cube is drawn once for all films. The
pink outlines are in it; arrows, numbers and light blue outlines are drawn over it by make.py. Needs bpy, pillow, numpy, and sound/.
How pictures are named, kept and pasted is as in tools/2x2/video/realistic.py.
"""
import functools
import hashlib
import importlib.util
import json
import math
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLES = 12
VIEW, SIZE = 5.7, 740                     # how many pieces wide a cube's picture is (room for a turning layer), and its pixels
VIEW_FACES, SIZE_FACES = 11.6, 1160       # the same with shadow faces round the cube
LOOK = 1                                  # raise it when the cube's look changes: all pictures are drawn again


def view(key):
    return (VIEW_FACES, SIZE_FACES) if key[4][0] else (VIEW, SIZE)


def file_of(folder, key):
    return os.path.join(folder, hashlib.sha1(repr((key, view(key), SAMPLES, LOOK)).encode()).hexdigest()[:16] + ".png")


@functools.lru_cache(24)
def loaded(path, px):
    return Image.open(path).convert("RGBA").resize((px, px), Image.LANCZOS)


def paste(folder, im, ox, oy, s, key):
    px = round(view(key)[0] * math.sqrt(1.5) * s)
    c = loaded(file_of(folder, key), px)
    im.paste(c, (round(ox - px / 2), round(oy - px / 2)), c)


def cubes(pic, K):
    """Every cube a picture of the film shows (it is a make.render, or a make.mix of two)."""
    if pic.func is K.mix:
        for p in pic.args[:2]:
            yield from cubes(p, K)
        return
    sc, move, part = pic.args
    if sc["cases"]:
        yield from K.case_keys(sc["cases"][0])
    else:
        yield K.cube_key(sc["state"], sc["colour"], move, part, sc["new"], sc["faces"], K.far_of(sc["faces"], sc["far"], move, part))
    if sc["goal"]:
        g = sc["goal"]
        yield K.cube_key(g["state"], g["colour"], pink=g.get("new", ()), faces=g.get("faces", ()), far=K.C.FAR)


class Stage:
    """The cube in Blender. The black body is made once; the tiles again for each state, and a turn only moves them."""

    def __init__(self, K):
        import bpy
        spec = importlib.util.spec_from_file_location("bicube3d", os.path.join(HERE, "..", "cube3d.py"))
        self.C = C = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(C)
        self.K, self.bpy, self.now = K, bpy, None
        self.sc = C.B.scene(SAMPLES)
        C.B.guide_view(self.sc, VIEW, SIZE, SIZE)
        bpy.context.preferences.edit.use_global_undo = False
        r, c = self.sc.render, self.sc.cycles
        r.use_persistent_data = True
        if os.environ.get("CUBE_THREADS"):
            r.threads_mode, r.threads = "FIXED", int(os.environ["CUBE_THREADS"])
        c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 4, 3, 2
        if os.environ.get("CUBE_GPU"):
            c.device = graphics_card()
            c.denoising_use_gpu = True     # or the noise removal stays on the processor: 7 seconds a cube, not 0.7
        self.turn4 = C.B.TURN.to_4x4()
        self.ring, self.ink = self.plain("ring", K.C.PINK, 0.35), self.plain("ink", K.C.INK, 0)
        self.body = []
        for p in C.PLACES:
            self.body += self.made(lambda: C.box(p, [C.BODY["width"]] * 3, C.BODY["edge"]), p)
        self.body += self.made(lambda: C.B.solid("uv_sphere", "inside", self.mat(), radius=C.LOOK["core"], segments=96, ring_count=48), (0, 0, 0))
        self.tiles, self.floats = [], []

    def mat(self):
        from mathutils import Matrix
        return Matrix.Identity(4)

    def plain(self, name, colour, glow):
        m = self.bpy.data.materials.new(name)
        m.use_nodes, m.use_fake_user = True, True          # kept also when no cube has an outline
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = self.C.B.linear(colour), 0.6
        b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = self.C.B.linear(colour), glow
        return m

    def made(self, make, place, side=None):
        """The objects that this makes: (object, where it is before any turn, its place on the cube, the side it floats out of)."""
        before = set(self.bpy.data.objects)
        make()
        self.bpy.context.view_layer.update()
        return [(o, o.matrix_world.copy(), place, side) for o in self.bpy.data.objects if o not in before]

    def frame(self, t, high, up):
        """The pink frame of a tile, with a thin dark line on both sides; high: where the top of the tile lies; up: 1, or -1 when it looks
        to the cube."""
        n = t[1]
        i = self.C.B.axis_of(n)
        for a, b, rise, mat in ((0.0, 0.155, 0.008, self.ink), (0.025, 0.13, 0.016, self.ring)):
            loops = []
            for inset, h in ((a, -0.05), (a, rise), (b, rise), (b, -0.05)):
                loop = [list(q) for q in self.K.C.shape(t, inset)]
                for q in loop:
                    q[i] = n[i] * (high + up * h)
                loops.append(loop)
            k = len(loops[0])
            faces = [(r * k + j, r * k + (j + 1) % k, (r + 1) * k + (j + 1) % k, (r + 1) * k + j) for r in range(3) for j in range(k)]
            me = self.bpy.data.meshes.new("frame")
            me.from_pydata([self.C.B.turned(q) for loop in loops for q in loop], [], faces)
            me.materials.append(mat)
            self.bpy.context.collection.objects.link(self.bpy.data.objects.new("frame", me))

    def set_up(self, tiles, floating):
        C = self.C
        for o, *_ in self.tiles + self.floats:
            self.bpy.data.objects.remove(o)
        self.bpy.data.orphans_purge()
        self.tiles, self.floats = [], []
        top, tall = 1.5 - (1 - C.BODY["width"]) / 2 + C.TILE["height"], C.TILE["height"]
        for a, b in {tuple(sorted(t[2])) for t in tiles if len(t[2]) == 2}:          # what holds two joined pieces together
            self.tiles += self.made(lambda: C.box([(x + y) / 2 for x, y in zip(a, b)], [C.BODY["joint"]] * 3, C.BODY["edge"]), a)
        for colour, n, ps, pink in tiles:
            t = (colour, n, ps, None)
            self.tiles += self.made(lambda: C.tile(colour, n, ps), ps[0])
            if pink:
                self.tiles += self.made(lambda: self.frame(t, top, 1), ps[0])
            if floating:
                self.floats += self.made(lambda: C.tile(colour, n, ps, out=1.5 + tall, back=True), ps[0], n)
                for p in ps:
                    size, at = [1.0] * 3, [1.0 * x for x in p]
                    i = C.B.axis_of(n)
                    size[i], at[i] = 0.1, n[i] * (1.5 + tall + 0.05)
                    self.floats += self.made(lambda: C.box(at, size, 0.02), ps[0], n)
                if pink:
                    self.floats += self.made(lambda: self.frame(t, 1.5, -1), ps[0], n)

    def show(self, key):
        from mathutils import Matrix
        tiles, move, part, _, (faces, far) = key
        if self.now != (tiles, bool(faces)):
            self.set_up(tiles, bool(faces))
            self.now = tiles, bool(faces)
        S = self.K.C
        ax, angle, side = S.turn_of(move) if move else (0, 0, 0)
        angle *= part
        turn = Matrix([S.spin(e, ax, angle) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]).transposed().to_4x4()
        on_way, still = self.turn4 @ turn @ self.turn4.inverted(), Matrix.Identity(4)
        goes = lambda p: bool(move) and (side is None or p[ax] == side)  # noqa: E731
        self.front, self.behind = set(), set()
        for o, at, p, _ in self.body + self.tiles:
            o.matrix_world = (on_way if goes(p) else still) @ at
            self.front.add(o)
        for o, at, p, n in self.floats:
            m = S.spin(n, ax, angle) if goes(p) else n
            g = S.float_out(m, faces, far)
            if g > 0:
                o.matrix_world = Matrix.Translation(self.C.B.turned([g * k for k in m])) @ (on_way if goes(p) else still) @ at
                self.behind.add(o)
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
        for d in prefs.devices:
            d.use = d.type == kind
        if any(d.type == kind for d in prefs.devices):
            return "GPU"
    sys.exit("no NVIDIA card that Blender can use")


def needed(script, K):
    """The cubes of a film, each once, in the order in which they come."""
    part, need = os.path.splitext(os.path.basename(script))[0], {}

    def look(pic, n):
        for key in cubes(pic, K):
            need[key] = None
    K.play(script, look, lengths=json.load(open(os.path.join(HERE, "sound", part + ".json"), encoding="utf-8")))
    return need


def main():
    import make as K
    words = [a for a in sys.argv[1:] if a[:2] != "--"]
    script, folder = os.path.abspath(words[0]), os.path.abspath(words[1])
    os.makedirs(folder, exist_ok=True)
    need = needed(script, K)
    missing = [k for k in need if not os.path.exists(file_of(folder, k))]
    print(f"{len(need)} cube pictures, {len(missing)} missing", flush=True)
    if "--count" in sys.argv:
        return
    if len(words) > 2:                     # this run's share, whole turns together
        i, n = map(int, words[2].split("/"))
        groups = {}
        for k in missing:
            groups.setdefault((k[0], k[1]), []).append(k)
        missing = [k for g in groups.values() for k in g]
        missing = missing[i * len(missing) // n:(i + 1) * len(missing) // n]      # all runs are equally long
    stage = Stage(K) if missing else None
    for done, key in enumerate(missing, 1):
        stage.draw(key, file_of(folder, key))
        print(f"cube {done} of {len(missing)}", flush=True)


if __name__ == "__main__":
    main()
