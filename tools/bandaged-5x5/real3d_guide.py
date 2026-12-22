"""Steps 3 to 6 of the bandaged 5x5 guide with realistic cubes (Boaz, 2026-12-22: "yes do steps 3-6", after the
step 2 sample made by real3d_sample.py).

The guide's own figures.py draws every picture; this only swaps how a cube is drawn. Where figures.cube() or
figures.bottom() would draw the cube's body and tiles as flat polygons, a Blender picture of the same cube goes in
(the video session's realistic cube, tools/bandaged-5x5/video/real3d.py on branch claude/affectionate-shannon-ic7x4a):
raised tiles on a shiny black body, the same colours, grey where the guide has grey. The camera is orthographic and
looks along the same (1, 1, 1) direction as the guide's drawing, at the same scale, so everything figures.py draws
on top (arrows, thick and orange outlines, red and cyan marks, "front", the moves) stays where it was. Hidden faces
floating out from the cube are drawn the same way, on their own (under the cube). The bottom face ("top tipped
away") is a picture straight up at the bottom. Flat drawings (the unfolded nets) are left as they are.

    pip install bpy pillow
    git worktree add /tmp/vid origin/claude/affectionate-shannon-ic7x4a
    python3 tools/bandaged-5x5/real3d_guide.py /tmp/vid/tools/bandaged-5x5/video OUTDIR [samples] [name.svg ...]

Writes OUTDIR/img/<name>.svg for each picture of steps 3 to 6 on the guide's page (or the names given), each cube
inside as a WebP picture. Then `python3 tools/bandaged-5x5/real3d_sample.py VIDEO OUTDIR 36 page` writes the sample
page with step 2 and these.
"""
import base64
import io
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GUIDE = os.path.join(ROOT, "guides", "bandaged-5x5")
VIDEO, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
SAMPLES = sys.argv[3] if len(sys.argv) > 3 else "32"
NAMES = sys.argv[4:]
IMG = os.path.join(OUT, "img")
os.makedirs(IMG, exist_ok=True)

sys.path.insert(0, GUIDE)
sys.argv = sys.argv[:1]
import model as M  # noqa: E402
import figures as G  # noqa: E402
sys.path.insert(0, VIDEO)
os.chdir(VIDEO)
sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", "900", SAMPLES]
import real3d as R  # noqa: E402
import bpy  # noqa: E402
from PIL import Image  # noqa: E402
os.chdir(ROOT)

GREY = "#8d8b86"
FACE_BY_HEX = {v: k for k, v in G.HEX.items() if k != "grey"}
K3 = math.sqrt(1.5)       # the guide's drawing: 1 model unit across the view = s * K3 drawing units
SS = 3                    # picture pixels per drawing unit (sharp when zoomed or on a phone)


def wanted():
    """The pictures in steps 3 to 6 of the guide's page."""
    html = open(os.path.join(GUIDE, "index.html")).read()
    part = html[html.index('<h2 id="step3"'):html.index('<h2 id="sources"')]
    return set(re.findall(r'src="img/([^"?]+\.svg)', part))


WANTED = set(NAMES) or wanted()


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
    for cells, n, _ in R.K.tiles(st):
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
    for cells, n, _ in R.K.tiles(st):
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
    path = os.path.join(OUT, "_tmp.png")
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    img = Image.open(path).convert("RGBA")
    img.load()
    os.remove(path)
    return img


CACHE = {}


def picture(key):
    """key -> (RGBA picture, x, y, w, h in drawing units, relative to where figures.py put the cube)."""
    if key in CACHE:
        return CACHE[key]
    view, st, fills, plates, s = key
    if view == "iso":
        pts = [(a, b, c) for a in (-2.6, 2.6) for b in (-2.6, 2.6) for c in (-2.6, 2.6)]
        for n, d in plates:
            ax = [i for i in range(3) if n[i]][0]
            for a in (-2.6, 2.6):
                for b in (-2.6, 2.6):
                    q = [a, b]
                    q.insert(ax, n[ax] * (2.5 + d + 0.15))
                    pts.append(tuple(q))
        xy = [G.proj(p, 0, 0, s) for p in pts]
        rx, ry = max(abs(x) for x, _ in xy) + 2, max(abs(y) for _, y in xy) + 2
        w, h = round(2 * rx * SS), round(2 * ry * SS)
        scale = 2 * max(rx, ry) / (s * K3)
        out = None
        if plates:
            setup("iso", scale, w, h)
            build_plates(st, fills, plates)
            out = draw()
        setup("iso", scale, w, h)
        build_cube(st, fills)
        img = draw()
        img = Image.alpha_composite(out, img) if out else img
        res = (img, -rx, -ry, 2 * rx, 2 * ry)
    else:                                               # the bottom face; s = the guide's cell size
        span = 5.1                                      # the face alone: the side tiles stand out round it
        w = h = round(span * s * SS)
        setup("bottom", span, w, h)
        build_cube(st, fills)
        img = draw()
        res = (img, -0.05 * s, -0.05 * s, span * s, span * s)
    print(f"  drawn: {view} {len(plates)} hidden faces, {res[0].size}", flush=True)
    CACHE[key] = res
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
         shadows=False, target=(), only=None):
    k = len(f.p)
    ORIG_CUBE(f, st, ox, oy, s, hot=hot, track=track, show=show, bar_line=bar_line, show_pos=show_pos, front=front,
              blk=blk, shadows=shadows, target=target, only=only)
    plates = tuple((n, G.SHADOW_D) for n, name in G.HIDDEN if shadows and (only is None or name in only))
    mark(f, k, ("iso", tuple(st), fills_of(st, show, show_pos), plates, s), ox, oy)


def bottom(f, st, x, y, c=15, hot=(), track=(), show=None, label=True):
    k = len(f.p)
    ORIG_BOTTOM(f, st, x, y, c, hot=hot, track=track, show=show, label=label)
    mark(f, k, ("bottom", tuple(st), fills_of(st, show), (), c), x, y)


def save(self, name):
    if name not in WANTED:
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
        img, dx, dy, w, h = picture(key)
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=88, method=6)
        data = base64.b64encode(buf.getvalue()).decode()
        parts.append(f'<image x="{x + dx:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="{h:.1f}" '
                     f'href="data:image/webp;base64,{data}"/>')
    with open(os.path.join(IMG, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" role="img" '
                 f'aria-label="{self.label}">{G.STYLE}' + "\n".join(parts) + "</svg>\n")
    print(f"wrote img/{name}", flush=True)
    WANTED.discard(name)


G.cube, G.bottom, G.Fig.save = cube, bottom, save
G.OUT = IMG
G.main()
if WANTED:
    print("not drawn by figures.main():", sorted(WANTED))
