"""Sample of the bandaged 5x5 guide's step 2 with realistic pictures (Boaz, 2026-12-22: "The video session
create a version of image realistic cube, can you create a sample of the guide with it").

Each step 2 list picture (model.STEP2_LIST) is drawn again with the video session's Blender cube
(tools/bandaged-5x5/video/real3d.py, on branch claude/affectionate-shannon-ic7x4a): the cube before, big, the
moves and an arrow, the cube after, small. As in the guide's own pictures, pieces that don't matter yet are grey
and the tiles the moves take somewhere have an orange rim. As there too (Boaz, 2026-12-22: "a lot of stuff is
missing ... the red blockers, the cyan targets and the shadow"): the left, back and bottom faces float out from the
cube, seen through it (drawn in a second pass, under the cube); red outlines where another tile would block the
moves and cyan outlines on the empty places, put on the picture through Blender's camera. The cubes come from
this guide's model.py (on main).

    pip install bpy                    # Blender as a Python package (Python 3.13)
    git worktree add /tmp/vid origin/claude/affectionate-shannon-ic7x4a
    python3 tools/bandaged-5x5/real3d_sample.py /tmp/vid/tools/bandaged-5x5/video OUTDIR [samples] [only]

Writes OUTDIR/s2l-<num>-<id>.jpg (about 40 s each on 4 processors at 36 samples) and OUTDIR/index.html: the
guide's page with step 2's pictures swapped for these (the rest of the page left out). only: one id, to try;
or `page` to write the page again from the pictures already drawn.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GUIDE = os.path.join(ROOT, "guides", "bandaged-5x5")
VIDEO, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
SAMPLES = sys.argv[3] if len(sys.argv) > 3 else "40"
ONLY = sys.argv[4] if len(sys.argv) > 4 else None
os.makedirs(OUT, exist_ok=True)

sys.path.insert(0, GUIDE)
sys.argv = sys.argv[:1]
import model as M  # noqa: E402  (main's model and figures, loaded before the video tools can load theirs)
import figures as G  # noqa: E402
if ONLY != "page":                         # the page alone needs no Blender
    sys.path.insert(0, VIDEO)
    os.chdir(VIDEO)
    sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", "900", SAMPLES]
    import real3d as R  # noqa: E402
    import bpy  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

GREY, RIM, PAGE = "#8d8b86", "#ff8a1c", "#fbfaf7"
RED, CYAN, HALO = "#e3001b", "#00b8e6", "#ffffff"
SHOW, OWN = set(), set()
SHADOW_D = 5.4          # how far out the hidden faces float (the guide's flat pictures: 4.6; more here, where
                        # perspective draws them nearer the cube)
PASS = ["cube"]         # what cube() builds: "cube", or "shadows" (the left, back and bottom faces, floating)


def glow(name, colour):
    m = R.material(name, colour, 0.4)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value = R.linear(colour)
    b.inputs["Emission Strength"].default_value = 3.0
    return m


def tile_mat(home, mats, grey):
    hp = M.STICKERS[home][0]
    return mats[M.FACE_OF[M.STICKERS[home][1]]] if hp in SHOW or hp in OWN else grey


def shadows(state, mats, grey, rim):
    """The left, back and bottom faces floating out from the cube, as in the guide's pictures: each a black plate
    with its tiles on the side that faces the cube, so the reader sees them through the cube."""
    body = R.material("plate", R.BODY, 0.3, 0.3)
    for n, _ in G.HIDDEN:
        ax = [i for i in range(3) if n[i]][0]
        out = n[ax] * (2.5 + SHADOW_D)                    # the plate's inner surface
        lo, hi = [-2.5] * 3, [2.5] * 3
        lo[ax], hi[ax] = sorted((out, out + n[ax] * 0.12))
        R.rounded(lo, hi, body, 0.05, None)
    hidden = {n for n, _ in G.HIDDEN}
    for cells, n, home in R.K.tiles(state):
        if tuple(n) not in hidden:
            continue
        ax = [i for i in range(3) if n[i]][0]
        out = n[ax] * (2.5 + SHADOW_D)
        lo, hi, rlo, rhi = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        for i in range(3):
            if i == ax:
                lo[i], hi[i] = sorted((out + n[ax] * 0.02, out - n[ax] * R.RAISED))
                rlo[i], rhi[i] = sorted((out, out - n[ax] * 0.03))
            else:
                cs = [c[i] for c in cells]
                half = 0.40 if max(map(abs, cs)) == 2 and len(set(cs)) == 1 else 0.36
                lo[i], hi[i] = min(cs) - half, max(cs) + half
                rlo[i], rhi[i] = min(cs) - 0.49, max(cs) + 0.49
        R.rounded(lo, hi, tile_mat(home, mats, grey), 0.035, None)
        if M.STICKERS[home][0] in OWN:
            R.rounded(rlo, rhi, rim, 0.02, None)


def cube(state, move, part):
    """real3d.cube, with the guide's colouring: grey where the step doesn't care yet, an orange rim round the
    tiles the moves take somewhere. In the "shadows" pass, only the floating hidden faces."""
    mats = {f: R.material(f, c, 0.42, 0.15) for f, c in R.PLASTIC.items()}
    grey, rim = R.material("grey", GREY, 0.5, 0.1), glow("rim", RIM)
    if PASS[0] == "shadows":
        shadows(state, mats, grey, rim)
        return None
    body = R.material("body", R.BODY, 0.22, 0.5)
    for p in M.POSITIONS:
        R.rounded([c - 0.492 for c in p], [c + 0.492 for c in p], body, 0.07, None)
    R.rounded([-1.4] * 3, [1.4] * 3, body, 0.1, None)
    for cells, n, home in R.K.tiles(state):
        hp = M.STICKERS[home][0]
        lo, hi, rlo, rhi = [0] * 3, [0] * 3, [0] * 3, [0] * 3
        for i in range(3):
            if n[i]:
                lo[i], hi[i] = sorted((cells[0][i] + 0.45 * n[i], cells[0][i] + (0.492 + R.RAISED) * n[i]))
                rlo[i], rhi[i] = sorted((cells[0][i] + 0.45 * n[i], cells[0][i] + 0.51 * n[i]))
            else:
                cs = [c[i] for c in cells]
                half = 0.40 if max(map(abs, cs)) == 2 and len(set(cs)) == 1 else 0.36
                lo[i], hi[i] = min(cs) - half, max(cs) + half
                rlo[i], rhi[i] = min(cs) - 0.49, max(cs) + 0.49
        R.rounded(lo, hi, tile_mat(home, mats, grey), 0.035, None)
        if hp in OWN:
            R.rounded(rlo, rhi, rim, 0.02, None)
    return None


if ONLY != "page":
    R.cube = cube


def render(state, path, w, h, lens=None):
    R.scene(state, "-", 0, False)
    if lens:
        bpy.context.scene.camera.data.lens = lens
    r = bpy.context.scene.render
    r.resolution_x, r.resolution_y = w, h
    r.film_transparent = True                       # the page's own background
    for o in bpy.data.objects:                      # no table: its shadow showed as a grey box (Boaz, 2026-12-22)
        if o.type == "MESH" and o.name.startswith("Plane"):
            o.hide_render = True
    R.draw(path)
    img = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", img.size, PAGE)
    return Image.alpha_composite(bg, img).convert("RGB")


def to_px(p):
    """A point in the model's axes -> pixel (x, y) in the picture just drawn."""
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    sc = bpy.context.scene
    v = world_to_camera_view(sc, sc.camera, Vector(R.turned(p)))
    return v.x * sc.render.resolution_x, (1 - v.y) * sc.render.resolution_y


def mark_quads(pairs, long, short, hidden):
    """The guide's _pair_marks: a two-cell outline (or the one cell of it on a face) on every face it is on, the
    visible faces at the tiles' tops, the hidden ones on their floating plates. -> lists of 4 pixel points."""
    out = []
    faces = [(n, 0.5 + SHADOW_D - R.RAISED) for n, _ in G.HIDDEN] if hidden else [(n, 0.5 + R.RAISED) for n in G.VIEW]
    for w, x in pairs:
        for n, h in faces:
            ax = [i for i in range(3) if n[i]][0]
            on = [p for p in (w, x) if p[ax] == 2 * n[ax]]
            if not on:
                continue
            u, v = G.axes(n)
            if len(on) == 2:
                c = tuple((w[i] + x[i]) / 2 + h * n[i] for i in range(3))
                d = [i for i in range(3) if w[i] != x[i]][0]
                q = G.quad(c, u, v, long if u[d] else short, long if v[d] else short)
            else:
                q = G.quad(tuple(on[0][i] + h * n[i] for i in range(3)), u, v, short, short)
            out.append([to_px(p) for p in q])
    return out


def outline(d, quads, colour, width, halo):
    for q in quads:
        ring = list(q) + [q[0], q[1]]
        d.line(ring, fill=HALO, width=halo, joint="curve")
        d.line(ring, fill=colour, width=width, joint="curve")


def font(size, mono=False):
    return ImageFont.truetype("DejaVuSansMono-Bold.ttf" if mono else "DejaVuSans.ttf", size)


def big(before, blk, empty, tmp):
    """The cube before, big, with the hidden faces floating out from it and the red and cyan outlines."""
    W, H = 1500, 1400
    lens = 38
    PASS[0] = "shadows"
    render(before, tmp, W, H, lens)
    sh = Image.open(tmp).convert("RGBA")
    d = ImageDraw.Draw(sh)                            # the hidden faces' outlines, under the cube where it covers them
    outline(d, mark_quads(empty, 0.95, 0.46, True), CYAN, 9, 15)
    outline(d, mark_quads(blk, 0.9, 0.4, True), RED, 6, 11)
    PASS[0] = "cube"
    render(before, tmp, W, H, lens)
    cu = Image.open(tmp).convert("RGBA")
    img = Image.alpha_composite(Image.new("RGBA", (W, H), PAGE), sh)
    img = Image.alpha_composite(img, cu).convert("RGB")
    d = ImageDraw.Draw(img)
    outline(d, mark_quads(empty, 0.95, 0.46, False), CYAN, 9, 15)
    outline(d, mark_quads(blk, 0.9, 0.4, False), RED, 6, 11)
    for n, name in G.HIDDEN:                          # name each floating face
        c = tuple((2.5 + SHADOW_D) * k for k in n)
        x, y = to_px(c)
        top = min(to_px(tuple(c[i] + (2.6 if i == 1 else 0) for i in range(3)))[1], y - 150)
        y = y + 230 if name == "bottom" else top - 30
        d.text((x, y), name, font=font(30), fill="#6b6a64", anchor="mm")
    fx, fy = to_px((-1.25, -2.6, 2.5))
    d.text((fx - 40, fy + 60), "front", font=font(30), fill="#6b6a64", anchor="mm")
    box = Image.alpha_composite(sh, cu).getbbox()
    box = (box[0], box[1] - 60, box[2], box[3])       # room for the face names above
    pad = 70
    return img.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(W, box[2] + pad), min(H, box[3] + pad)))


def picture(num, cid, moves, make):
    before = M.step2_list_cube(moves, make)
    after = M.run(moves, before)
    moved = [t for t in M.EDGE_TILES if M.where(before)[t[0]] != M.where(after)[t[0]]]
    own = [x for t in moved for x in t]
    OWN.clear()
    OWN.update(own)
    SHOW.clear()
    SHOW.update(G.YELLOW_LAYER)
    blk = M.step2_blockers(before, moves, own_tile=own)
    places = M.tile_places(before)
    empty = [(p, q) for p, q in M.EDGE_TILES if M.tile_place(p) not in places.values()]
    tmp = os.path.join(OUT, "tmp.png")
    a = big(before, blk, empty, tmp)
    PASS[0] = "cube"
    b = render(after, tmp, 500, 380).crop((55, 10, 445, 370))           # drawn small: half the time
    os.remove(tmp)
    lines = G.split_moves(moves)
    aw, ah = a.size
    W, Hh = aw + 280 + 390, max(ah, 560) + 70        # 70: the title's row
    img = Image.new("RGB", (W, Hh), PAGE)
    img.paste(a, (0, 70 + (Hh - 70 - ah) // 2))
    my = Hh // 2 - 60
    img.paste(b, (W - 390, my - 120))
    d = ImageDraw.Draw(img)
    f = font(34, True)
    cx = aw + 140
    for i, ln in enumerate(lines):
        d.text((cx, my - 60 + 44 * i), ln, font=f, fill="#1f1f1c", anchor="mm")
    y = my - 60 + 44 * len(lines) + 10
    d.line((aw + 20, y, aw + 255, y), fill="#1f1f1c", width=5)
    d.polygon([(aw + 270, y), (aw + 245, y - 14), (aw + 245, y + 14)], fill="#1f1f1c")
    d.text((W - 195, my + 260), "after", font=font(26), fill="#6b6a64", anchor="mm")
    d.text((24, 20), f"Picture {num}", font=font(40, True), fill="#1f1f1c")
    name = f"s2l-{num}-{cid}.jpg"
    img.save(os.path.join(OUT, name), quality=86)
    return name


def page(names):
    """The guide's page with its opening and steps 2 to 6: step 2's list pictures swapped for the realistic ones drawn
    here, steps 3 to 6 with the realistic pictures real3d_guide.py drew into OUT/img (where it hasn't, the guide's
    own); with style.css and zoom.js, ready to publish from OUT as a private preview."""
    import shutil
    html = open(os.path.join(GUIDE, "index.html")).read()
    head, body = html.split("<main", 1)
    start = body.index('<h2 id="step2"')
    end = body.index('<h2 id="sources"')
    intro = body[:body.index("<nav")]
    note = ('<p class="credit"><b>Sample, not the live guide:</b> steps 2 to 6 (below the opening) with realistic '
            "pictures. Tap a picture to see it bigger.</p>\n")
    h1 = intro.index("</h1>") + 5
    main = "<main" + intro[:h1] + "\n" + note + intro[h1:] + body[start:end] + "</main>\n"
    for svg, jpg in names.items():
        main = re.sub(r'img/' + re.escape(svg) + r'\?v=\w+', jpg, main)
    main = main.replace("have an orange outline;", "have an orange rim;")
    main = main.replace('<a class="print-btn" href="cheat-sheet.html">Cheat sheet</a>', "")
    main = main.replace('<a href="../">', '<a href="https://boaznahum.github.io/cubes-solutions/guides/">', 1)
    main = main.replace('href="../', 'href="https://boaznahum.github.io/cubes-solutions/guides/')
    main = re.sub(r'(src="img/[^"?]+)\?v=\w+', r"\1", main)
    head = re.sub(r'<link rel="canonical"[^>]*>\n?', "", head.replace("../assets/", ""))
    head = re.sub(r'style\.css\?v=\w+', "style.css", head)
    head = re.sub(r"<title>.*?</title>", '<title>Bandaged 5x5: realistic pictures (sample)</title>\n'
                  '<meta name="claude:search" content="A sample of the bandaged 5x5 cube guide\'s steps 2 to 6 drawn with '
                  "realistic 3D renders of the cube: each picture shows the cube before, the moves, and the cube after, "
                  'with grey for pieces that do not matter yet and an orange rim on the tiles that move.">', head,
                  count=1, flags=re.S)
    out = re.sub(r'<script[^>]*src="[^"]*"[^>]*></script>', "", head + main)
    out += '<script src="zoom.js" defer></script>\n</body></html>\n'   # tap a picture: full screen
    open(os.path.join(OUT, "index.html"), "w").write(out)
    for js in ("style.css", "zoom.js"):
        shutil.copy(os.path.join(ROOT, "guides", "assets", js), OUT)
    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    for pic in set(re.findall(r'src="(img/[^"?]+)', out)) | {"img/icon.svg"}:
        to = os.path.join(OUT, pic)
        if not (os.path.exists(to) and "data:image/webp" in open(to).read()):    # keep real3d_guide.py's
            shutil.copy(os.path.join(GUIDE, pic), to)


names = {}
for num, kind, title, algs in M.STEP2_LIST:
    for cid, moves, make in algs:
        if ONLY and ONLY != "page" and cid != ONLY or num in M.STEP2_LIST_ONE_DRAWING and cid != M.STEP2_LIST_ONE_DRAWING[num]:
            continue
        jpg = f"s2l-{num}-{cid}.jpg"
        names[f"s2l-{num}-{cid}.svg"] = jpg if ONLY == "page" else picture(num, cid, moves, make)
if not ONLY or ONLY == "page":
    page(names)
print(f"{len(names)} pictures in {OUT}")
