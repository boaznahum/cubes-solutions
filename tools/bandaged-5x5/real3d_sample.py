"""Sample of the bandaged 5x5 guide's step 2 with realistic pictures (Boaz, 2026-12-22: "The video session
create a version of image realistic cube, can you create a sample of the guide with it").

Each step 2 list picture (model.STEP2_LIST) is drawn again with the video session's Blender cube
(tools/bandaged-5x5/video/real3d.py, on branch claude/affectionate-shannon-ic7x4a): the cube before, big, the
moves and an arrow, the cube after, small. As in the guide's own pictures, pieces that don't matter yet are grey
and the tiles the moves take somewhere have an orange rim. Not drawn (a realistic view can't show them): the
hidden faces and the red "would block" outlines. The cubes come from this guide's model.py (on main).

    pip install bpy                    # Blender as a Python package (Python 3.13)
    git worktree add /tmp/vid origin/claude/affectionate-shannon-ic7x4a
    python3 tools/bandaged-5x5/real3d_sample.py /tmp/vid/tools/bandaged-5x5/video OUTDIR [samples] [only]

Writes OUTDIR/s2l-<num>-<id>.jpg (about 15 s each on 4 processors at 40 samples) and OUTDIR/index.html: the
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
SHOW, OWN = set(), set()


def glow(name, colour):
    m = R.material(name, colour, 0.4)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value = R.linear(colour)
    b.inputs["Emission Strength"].default_value = 3.0
    return m


def cube(state, move, part):
    """real3d.cube, with the guide's colouring: grey where the step doesn't care yet, an orange rim round the
    tiles the moves take somewhere."""
    body = R.material("body", R.BODY, 0.22, 0.5)
    for p in M.POSITIONS:
        R.rounded([c - 0.492 for c in p], [c + 0.492 for c in p], body, 0.07, None)
    R.rounded([-1.4] * 3, [1.4] * 3, body, 0.1, None)
    mats = {f: R.material(f, c, 0.42, 0.15) for f, c in R.PLASTIC.items()}
    grey, rim = R.material("grey", GREY, 0.5, 0.1), glow("rim", RIM)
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
        own = hp in OWN
        mat = mats[M.FACE_OF[M.STICKERS[home][1]]] if hp in SHOW or own else grey
        R.rounded(lo, hi, mat, 0.035, None)
        if own:
            R.rounded(rlo, rhi, rim, 0.02, None)
    return None


if ONLY != "page":
    R.cube = cube


def render(state, path, w, h):
    R.scene(state, "-", 0, False)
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


def font(size, mono=False):
    return ImageFont.truetype("DejaVuSansMono-Bold.ttf" if mono else "DejaVuSans.ttf", size)


def picture(num, cid, moves, make):
    before = M.step2_list_cube(moves, make)
    after = M.run(moves, before)
    moved = [t for t in M.EDGE_TILES if M.where(before)[t[0]] != M.where(after)[t[0]]]
    OWN.clear()
    OWN.update(x for t in moved for x in t)
    SHOW.clear()
    SHOW.update(G.YELLOW_LAYER)
    tmp = os.path.join(OUT, "tmp.png")
    a = render(before, tmp, 1000, 760).crop((110, 20, 890, 740))       # 780 x 720, the cube big
    b = render(after, tmp, 500, 380).crop((55, 10, 445, 370))           # drawn small: half the time
    os.remove(tmp)
    lines = G.split_moves(moves)
    W = 780 + 280 + 390
    img = Image.new("RGB", (W, 720), PAGE)
    img.paste(a, (0, 0))
    img.paste(b, (W - 390, 180))
    d = ImageDraw.Draw(img)
    f = font(34, True)
    for i, ln in enumerate(lines):
        d.text((920, 300 + 44 * i), ln, font=f, fill="#1f1f1c", anchor="mm")
    y = 300 + 44 * len(lines) + 10
    d.line((800, y, 1035, y), fill="#1f1f1c", width=5)
    d.polygon([(1050, y), (1025, y - 14), (1025, y + 14)], fill="#1f1f1c")
    d.text((W - 195, 560), "after", font=font(26), fill="#6b6a64", anchor="mm")
    d.text((390, 700), "front", font=font(26), fill="#6b6a64", anchor="mm")
    d.text((24, 20), f"Picture {num}", font=font(40, True), fill="#1f1f1c")
    name = f"s2l-{num}-{cid}.jpg"
    img.save(os.path.join(OUT, name), quality=86)
    return name


def page(names):
    """The guide's page with only its opening and step 2, step 2's pictures swapped for the realistic ones; with
    style.css and the few pictures it still uses, ready to publish from OUT as a private preview."""
    import shutil
    html = open(os.path.join(GUIDE, "index.html")).read()
    head, body = html.split("<main", 1)
    start = body.index('<h2 id="step2"')
    end = body.index("<h2", start + 10)
    intro = body[:body.index("<nav")]
    note = ('<p class="credit"><b>Sample, not the live guide:</b> step 2 (below the opening) with realistic pictures '
            "(grey: doesn't matter yet; orange rim: the tiles that move). The hidden faces and red outlines of the "
            "guide's own pictures aren't drawn here.</p>\n")
    h1 = intro.index("</h1>") + 5
    main = "<main" + intro[:h1] + "\n" + note + intro[h1:] + body[start:end] + "</main>\n"
    for svg, jpg in names.items():
        main = re.sub(r'img/' + re.escape(svg) + r'\?v=\w+', jpg, main)
    # The guide's alt text describes what only its own pictures draw (floating faces, red and cyan outlines).
    main = re.sub(r"(<img src=\"s2l-[^\"]+\" alt=\"[^\"]*?); the left, back and bottom faces float next to it\.",
                  r"\1.", main)
    main = re.sub(r" red outlines show where another tile would block; cyan outlines show the empty places\.", "",
                  main)
    main = main.replace("have an orange outline;", "have an orange rim.")
    main = main.replace('<a class="print-btn" href="cheat-sheet.html">Cheat sheet</a>', "")
    main = main.replace('<a href="../">', '<a href="https://boaznahum.github.io/cubes-solutions/guides/">', 1)
    head = re.sub(r'<link rel="canonical"[^>]*>\n?', "", head.replace("../assets/", ""))
    head = re.sub(r'style\.css\?v=\w+', "style.css", head)
    head = re.sub(r"<title>.*?</title>", '<title>Bandaged 5x5 step 2: realistic pictures (sample)</title>\n'
                  '<meta name="claude:search" content="A sample of the bandaged 5x5 cube guide\'s step 2 drawn with '
                  "realistic 3D renders of the cube: each picture shows the cube before, the moves, and the cube after, "
                  'with grey for pieces that do not matter yet and an orange rim on the tiles that move.">', head,
                  count=1, flags=re.S)
    out = re.sub(r'<script[^>]*src="[^"]*"[^>]*></script>', "", head + main + "</body></html>\n")
    open(os.path.join(OUT, "index.html"), "w").write(out)
    shutil.copy(os.path.join(ROOT, "guides", "assets", "style.css"), OUT)
    for pic in set(re.findall(r'src="(img/[^"?]+)', out)) | {"img/icon.svg"}:
        os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
        shutil.copy(os.path.join(GUIDE, pic), os.path.join(OUT, pic))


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
