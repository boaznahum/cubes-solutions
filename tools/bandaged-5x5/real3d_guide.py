"""The bandaged 5x5 guide's pictures with realistic cubes (Boaz, 2026-12-22: step 2 as a sample, then "yes do steps
3-6", then "Finish and push all to main").

The guide's own figures.py draws every picture; this only swaps how a cube is drawn. Where figures.cube() or
figures.bottom() would draw the cube's body and tiles as flat polygons, a Blender picture of the same cube goes in:
raised tiles on a shiny black body, as Boaz's real cube (the look of the video session's real3d.py,
whose few Blender helpers are copied below), the same colours, grey where the
guide has grey. The camera is orthographic and looks along the same (1, 1, 1) direction as the guide's drawing, at the
same scale, so everything figures.py draws on top (arrows, thick and orange outlines, red and cyan marks, "front",
the moves) stays where it was. Hidden faces floating out from the cube are drawn the same way, on their own (under
the cube). (figures.bottom(), the square with the top
tipped away, is not used by any picture since 2026-12-23: the bottom floats too.) Flat drawings (face_panel,
topfold) are left as figures.py draws them.

    pip install bpy pillow             # Blender as a Python package (Python 3.13, about 430 MB)
    python3 tools/bandaged-5x5/real3d_guide.py [--out DIR] [--samples N] [--cache DIR] [name.svg ...]

Run it after every change to figures.py, in place of figures.py: it writes each picture that index.html or
cheat-sheet.html shows into guides/bandaged-5x5/img/ (or DIR/img/), each cube inside as a WebP picture, and the
pictures no page shows flat, as figures.py does (about 30 minutes on 4 processors). With names, only those pictures
are drawn and nothing else in img/ changes. --cache keeps each drawn cube in DIR (outside the repository): a change
to what lies on top (outlines, arrows, words) then takes seconds, and several runs can share the work (about 20 s a
picture; three runs with 7 names each are done in about 5 minutes on 4 processors).
--reuse needs no Blender and takes seconds: each cube is taken out of the picture that is in guides/.../img/ now. Only
for a change to what lies on top, or to where a cube stands; it stops if a cube has another size, but it can't see changed colours.
"""
import base64
import hashlib
import io
import math
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GUIDE = os.path.join(ROOT, "guides", "bandaged-5x5")
ARGS = sys.argv[1:]
OUT, SAMPLES, NAMES, KEEP, REUSE = None, "32", [], None, False
while ARGS:
    a = ARGS.pop(0)
    if a == "--out":
        OUT = os.path.abspath(ARGS.pop(0))
    elif a == "--samples":
        SAMPLES = ARGS.pop(0)
    elif a == "--cache":
        KEEP = os.path.abspath(ARGS.pop(0))
        os.makedirs(KEEP, exist_ok=True)
    elif a == "--reuse":
        REUSE = True
    else:
        NAMES.append(a)
IMG = os.path.join(OUT, "img") if OUT else os.path.join(GUIDE, "img")
os.makedirs(IMG, exist_ok=True)

sys.path.insert(0, GUIDE)
sys.argv = sys.argv[:1]
import model as M  # noqa: E402
import figures as G  # noqa: E402
if not REUSE:
    import bpy  # noqa: E402
    from PIL import Image  # noqa: E402


class R:
    """The realistic cube's look, from the video session's real3d.py (shapes and colours measured on Boaz's photos)."""
    PLASTIC = {"U": "#ece22e", "D": "#f1f1ee", "F": "#4d9fe0", "B": "#22a045", "R": "#c01f35", "L": "#f97a14"}
    BODY = "#0a0a0b"
    RAISED = 0.085                            # how far a tile stands out of the body

    @staticmethod
    def linear(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]

    @staticmethod
    def material(name, colour, rough, coat=0.0):
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value = R.linear(colour)
        b.inputs["Roughness"].default_value = rough
        b.inputs["Coat Weight"].default_value = coat
        return m

    @staticmethod
    def turned(v):
        """Model (right, up, front) to Blender (right, back, up)."""
        return v[0], -v[2], v[1]

    @staticmethod
    def rounded(lo, hi, mat, bevel, parent):
        """A box with rounded edges, given by two corners in the model's axes."""
        a, b = R.turned(lo), R.turned(hi)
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

    @staticmethod
    def aim(o, at):
        from mathutils import Vector
        o.rotation_euler = (Vector(at) - o.location).to_track_quat("-Z", "Y").to_euler()

    @staticmethod
    def light(kind, at, power, size):
        bpy.ops.object.light_add(type=kind, location=at)
        o = bpy.context.object
        o.data.energy, o.data.size = power, size
        R.aim(o, (0, 0, 0))

    @staticmethod
    def tiles(state):
        """The stickers as (cells, normal, home sticker); a long tile is one tile of two cells."""
        loc, used, out = M.where(state), set(), []
        for a, b in M.BARS:
            for i in M.PIECE_ST[loc[a]]:
                n = M.STICKERS[i][1]
                j = M.SIDX.get((loc[b], n))
                if j is not None:
                    used |= {i, j}
                    out.append(((loc[a], loc[b]), n, state[i]))
        return out + [((p,), n, state[i]) for i, (p, n) in enumerate(M.STICKERS) if i not in used]


GREY = "#8d8b86"
FACE_BY_HEX = {v: k for k, v in G.HEX.items() if k != "grey"}
K3 = math.sqrt(1.5)       # the guide's drawing: 1 model unit across the view = s * K3 drawing units
SS = 3                    # picture pixels per drawing unit (sharp when zoomed or on a phone)
SHOWN_LARGER = 3.4        # the same for a goal picture: the page shows it a little larger than it is drawn (#289)


def wanted():
    """The pictures the guide and its cheat sheet show."""
    out = set()
    for page in ("index.html", "cheat-sheet.html"):
        out |= set(re.findall(r'src="img/([^"?]+\.svg)', open(os.path.join(GUIDE, page)).read()))
    return out


WANTED = set(NAMES) or wanted()
if REUSE and not NAMES:                # a picture on no page keeps its realistic cube too, if it has one
    WANTED |= {n for n in os.listdir(os.path.join(GUIDE, "img")) if n.endswith(".svg")
               and "<image " in open(os.path.join(GUIDE, "img", n)).read()}
DONE = set()


# ---- Blender ------------------------------------------------------------------------------------
def setup(view, scale, w, h):
    """An empty scene with real3d's lights, an orthographic camera and a clear background.
    view "iso": along (1, 1, 1) as the guide draws; "bottom": straight up at the bottom, front edge at the top."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    R.light("AREA", (-7, -6, 11), 900, 5)
    R.light("AREA", (10, -7, 6), 350, 7)
    R.light("AREA", (0, 9, 9), 250, 8)
    if view == "bottom":
        R.light("AREA", (4, -6, -11), 700, 7)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.9, 0.93, 1, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.45
    bpy.ops.object.camera_add(location=R.turned((30, 30, 30)) if view == "iso" else (0, 0, -30))
    cam = bpy.context.object
    if view == "iso":
        R.aim(cam, (0, 0, 0))
    else:
        cam.rotation_euler = (math.pi, 0, 0)       # looking up; its up = the model's front, its right = right
    cam.data.type, cam.data.ortho_scale = "ORTHO", scale
    cam.data.clip_end = 100
    sc.camera = cam
    r = sc.render
    r.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", int(SAMPLES), True
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    sc.view_settings.view_transform = "Standard"
    r.image_settings.file_format, r.film_transparent = "PNG", True


def mats():
    m = {f: R.material(f, c, 0.42, 0.15) for f, c in R.PLASTIC.items()}
    m[None] = R.material("grey", GREY, 0.5, 0.1)
    return m


def colour(fills, cells, n):
    return FACE_BY_HEX.get(fills[M.SIDX[(cells[0], tuple(n))]])


def build_cube(st, fills):
    body, mm = R.material("body", R.BODY, 0.22, 0.5), mats()
    for p in M.POSITIONS:
        R.rounded([c - 0.492 for c in p], [c + 0.492 for c in p], body, 0.07, None)
    R.rounded([-1.4] * 3, [1.4] * 3, body, 0.1, None)
    for cells, n, _ in R.tiles(st):
        lo, hi = [0] * 3, [0] * 3
        for i in range(3):
            if n[i]:
                lo[i], hi[i] = sorted((cells[0][i] + 0.45 * n[i], cells[0][i] + (0.492 + R.RAISED) * n[i]))
            else:
                cs = [c[i] for c in cells]
                half = 0.40 if max(map(abs, cs)) == 2 and len(set(cs)) == 1 else 0.36
                lo[i], hi[i] = min(cs) - half, max(cs) + half
        R.rounded(lo, hi, mm[colour(fills, cells, n)], 0.035, None)


def build_plates(st, fills, plates):
    """Hidden faces floating out from the cube (figures.cube's shadows): a black plate each, its tiles on the side
    that faces the cube, so they read as seen through it."""
    body, mm = R.material("plate", R.BODY, 0.3, 0.3), mats()
    for n, d in plates:
        ax = [i for i in range(3) if n[i]][0]
        out = n[ax] * (2.5 + d)
        lo, hi = [-2.5] * 3, [2.5] * 3
        lo[ax], hi[ax] = sorted((out, out + n[ax] * 0.12))
        R.rounded(lo, hi, body, 0.05, None)
    for cells, n, _ in R.tiles(st):
        hit = [d for m, d in plates if tuple(m) == tuple(n)]
        if not hit:
            continue
        ax = [i for i in range(3) if n[i]][0]
        out = n[ax] * (2.5 + hit[0])
        lo, hi = [0] * 3, [0] * 3
        for i in range(3):
            if i == ax:
                lo[i], hi[i] = sorted((out + n[ax] * 0.02, out - n[ax] * R.RAISED))
            else:
                cs = [c[i] for c in cells]
                half = 0.40 if max(map(abs, cs)) == 2 and len(set(cs)) == 1 else 0.36
                lo[i], hi[i] = min(cs) - half, max(cs) + half
        R.rounded(lo, hi, mm[colour(fills, cells, n)], 0.035, None)


def draw():
    path = os.path.join(G.OUT, "_tmp.png")
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    img = Image.open(path).convert("RGBA")
    img.load()
    os.remove(path)
    return img


CACHE = {}


def half(key):
    """Half the width and height of a cube's picture, in drawing units (with its floating faces)."""
    view, st, fills, plates, s = key
    if view != "iso":
        return None, None
    pts = [(a, b, c) for a in (-2.6, 2.6) for b in (-2.6, 2.6) for c in (-2.6, 2.6)]
    for n, d in plates:
        ax = [i for i in range(3) if n[i]][0]
        for a in (-2.6, 2.6):
            for b in (-2.6, 2.6):
                q = [a, b]
                q.insert(ax, n[ax] * (2.5 + d + 0.15))
                pts.append(tuple(q))
    xy = [G.proj(p, 0, 0, s) for p in pts]
    return max(abs(x) for x, _ in xy) + 2, max(abs(y) for _, y in xy) + 2


def reused(name, n, key, x, y):
    """The n-th cube of the picture name as it is in img/ now, put where figures.py puts it; its size must be the same."""
    tag = re.findall(r"<image [^>]*/>", open(os.path.join(GUIDE, "img", name)).read())[n]
    rx, ry = half(key)
    size = f' width="{2 * rx:.1f}" height="{2 * ry:.1f}" '
    assert size in tag, f"{name}: cube {n + 1} has another size, draw it again without --reuse"
    return f'<image x="{x - rx:.1f}" y="{y - ry:.1f}"{size}' + tag.split(size, 1)[1]


def picture(key):
    """key -> (RGBA picture, x, y, w, h in drawing units, relative to where figures.py put the cube)."""
    if (key, SS) in CACHE:
        return CACHE[key, SS]
    view, st, fills, plates, s = key
    kept = KEEP and os.path.join(KEEP, hashlib.sha1((repr((SAMPLES, view, fills, plates, s, sorted(
        (c, n) for c, n, _ in R.tiles(st)))) + (str(SS) if SS != 3 else "")).encode()).hexdigest()[:16] + ".png")
    drawn = kept and os.path.exists(kept)
    rx, ry = half(key)
    if view == "iso":
        w, h = round(2 * rx * SS), round(2 * ry * SS)
        scale = 2 * max(rx, ry) / (s * K3)
        out = None
        if plates and not drawn:
            setup("iso", scale, w, h)
            build_plates(st, fills, plates)
            out = draw()
        if drawn:
            img = Image.open(kept).convert("RGBA")
        else:
            setup("iso", scale, w, h)
            build_cube(st, fills)
            img = draw()
            img = Image.alpha_composite(out, img) if out else img
        res = (img, -rx, -ry, 2 * rx, 2 * ry)
    else:                                               # the bottom face; s = the guide's cell size
        span = 4.98                                     # the face alone: the side tiles stand out round it
        w = h = round(span * s * SS)
        if drawn:
            img = Image.open(kept).convert("RGBA")
        else:
            setup("bottom", span, w, h)
            build_cube(st, fills)
            img = draw()
        res = (img, 0.01 * s, 0.01 * s, span * s, span * s)
    if kept and not drawn:
        res[0].save(kept + f".{os.getpid()}.png")
        os.replace(kept + f".{os.getpid()}.png", kept)      # whole or not there: other runs may read it
    print(f"  {'kept' if drawn else 'drawn'}: {view} {len(plates)} hidden faces, {res[0].size}", flush=True)
    CACHE[key, SS] = res
    return res


# ---- figures.py, with the realistic cube ------------------------------------------------------
FLAT = re.compile(r'class="body"|fill="#[0-9a-f]{6}" class="ln" stroke-width="1"')


def fills_of(st, show, show_pos=None):
    return tuple(G.sticker_fill(st, i, show, show_pos) for i in range(len(M.STICKERS)))


def mark(f, k, key, x, y):
    """Flag the flat body and tiles drawn since index k (left out when saved; kept now so that figures.py can still
    measure the drawing), and put the realistic picture under what is drawn on top."""
    for i in range(k, len(f.p)):
        if FLAT.search(f.p[i]):
            f.p[i] = re.sub(r"^<(polygon|rect)", r'<\1 data-flat="1"', f.p[i])
    if not hasattr(f, "real"):
        f.real = []
    f.real.append((key, x, y))
    f.p.insert(k, f"<!--REAL{len(f.real) - 1}-->")


ORIG_CUBE, ORIG_BOTTOM, ORIG_SAVE = G.cube, G.bottom, G.Fig.save


def cube(f, st, ox, oy, s=13, hot=(), track=(), show=None, bar_line=False, show_pos=None, front=True, blk=(),
         shadows=False, target=(), only=None, away=()):
    k = len(f.p)
    ORIG_CUBE(f, st, ox, oy, s, hot=hot, track=track, show=show, bar_line=bar_line, show_pos=show_pos, front=front,
              blk=blk, shadows=shadows, target=target, only=only, away=away)
    plates = tuple((n, G.SHADOW_D) for n, name in G.HIDDEN if shadows and (only is None or name in only))
    mark(f, k, ("iso", tuple(st), fills_of(st, show, show_pos), plates, s), ox, oy)


def bottom(f, st, x, y, c=15, hot=(), track=(), show=None, label=True):
    k = len(f.p)
    ORIG_BOTTOM(f, st, x, y, c, hot=hot, track=track, show=show, label=label)
    mark(f, k, ("bottom", tuple(st), fills_of(st, show), (), c), x, y)


def save(self, name):
    global SS
    self.check()                      # words too small for a phone: figures.readable draws it again
    if name not in WANTED:
        if NAMES:                     # only the pictures asked for
            return
        # a picture no page shows: as figures.py draws it
        self.p = [re.sub(r' data-flat="1"', "", e) for e in self.p if not re.fullmatch(r"<!--REAL\d+-->", e)]
        ORIG_SAVE(self, name)
        return
    parts = []
    for e in self.p:
        if 'data-flat="1"' in e:
            continue
        m = re.fullmatch(r"<!--REAL(\d+)-->", e)
        if not m:
            parts.append(e)
            continue
        key, x, y = self.real[int(m.group(1))]
        if REUSE:
            parts.append(reused(name, int(m.group(1)), key, x, y))
            continue
        SS = SHOWN_LARGER if re.match(r"goal[1-5]", name) else 3
        img, dx, dy, w, h = picture(key)
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=88, method=6)
        data = base64.b64encode(buf.getvalue()).decode()
        parts.append(f'<image x="{x + dx:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="{h:.1f}" '
                     f'href="data:image/webp;base64,{data}"/>')
    with open(os.path.join(G.OUT, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" role="img" '
                 f'aria-label="{self.label}">{G.STYLE}' + "\n".join(parts) + "</svg>\n")
    print(f"wrote img/{name}", flush=True)
    DONE.add(name)


G.cube, G.bottom, G.Fig.save = cube, bottom, save
G.OUT = tempfile.mkdtemp()          # figures.main empties its folder first: draw elsewhere, then copy
G.main()
made = os.listdir(G.OUT)
if not NAMES:                         # a full run: like figures.py, drop the pictures it no longer makes
    for old in set(os.listdir(IMG)) - set(made) - {"bw"}:      # bw: tools/bandaged-5x5/bw_sheet.py
        os.remove(os.path.join(IMG, old))
for name in made:
    shutil.copy(os.path.join(G.OUT, name), os.path.join(IMG, name))
shutil.rmtree(G.OUT)
left = WANTED - DONE - {"icon.svg"}  # icon.svg: drawn by figures.icon_fig, not a Fig
if left:
    print("not drawn by figures.main():", sorted(left))
