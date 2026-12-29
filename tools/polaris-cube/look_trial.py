"""A trial of a look nearer to Boaz's real Polaris (2026-12-29, #217; Boaz: "It's not similar to my real Polaris cube"):
clear grooves between thick rounded pieces, a thicker and a little smaller star, no black inside. Boaz approved it,
and since 2026-12-29 real3d.py has this look itself: "old" and "new" now draw the same, and this tool is kept for
its sheets (the model beside the photos, a turn and a twist, the points of view).

    python3 -B tools/polaris-cube/look_trial.py OUT_DIR old|new [name=value ...]     # two stills: face.png, corner.png
    python3 -B tools/polaris-cube/look_trial.py OUT_DIR sheet                        # photo | old | new, from the stills
    python3 -B tools/polaris-cube/look_trial.py OUT_DIR old-moves|new-moves          # a turn and a twist, on the way
    python3 -B tools/polaris-cube/look_trial.py OUT_DIR moves                        # old | new, from those
    python3 -B tools/polaris-cube/look_trial.py OUT_DIR views                        # the new look from two points of view

The numbers of NEW are the trial; a name=value on the command line changes one for that run."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

NEW = dict(GAP=0.008,              # half the groove between a corner and its leaf (real3d: 0.003, a hairline)
           TIP=0.985,              # the star's tips, from the middle of the face (0.98)
           TIP_ROUND=0.05,         # how far from a tip its rounding starts (0.14): pointed, as on the corner photos
           BEND_ROUND=0.06,        # and from an inner bend (0.13): a tight bend
           BEND=0.25,              # its inner bends (0.25)
           LEAF_BLUNT=0.222,       # the leaf's side along the star: farther from the star at its blunt end (0.195), so the
           #                         groove is wide at the star's bend and narrow at its tip, as on the photos
           LEAF_FOOT=0.012,        # and its foot (0.01): no nearer, or one sees through the puzzle beside the star's tip
           STAR_DEPTH=0.09,        # the star is a thicker plate (0.06)
           SKIRT_TOP=0.84,         # and the floor of the grooves lies deeper (0.86)
           WIDTH=0.085,            # the rounding of the edges (0.05)
           TOP=0.55,               # of that, round the top of a piece (0.4)
           LIP=0.02,               # the rounding of the lips of a groove, cut after the rest (none)
           FINS=1,                 # the plates in a groove, in the colours of its two pieces: its floor. 0 = not drawn, and
           #                         the groove is a black line; their dark bands at the cube's edges are never drawn
           FLOOR=0.34,             # the floor of the groove round a star: the corners' skirts reach out to a star with this bend
           STEM=0.30,              # under its middle a star has a stem, so wide for each 1 of depth: no view through the puzzle
           ROUGH=0.32, COAT=0.25,  # the plastic: a soft shine, so that the rounded edges catch the light (0.5, 0)
           DARK=(72, 68, 64))      # the inside (20, 20, 22): a shadow, not a black hole


def setup(v):
    import real3d as R
    if hasattr(R, "STEM"):                 # since 2026-12-29 real3d.py has this look itself: nothing to change
        R.check()
        return R
    R.GAP, R.TIP, R.INNER_CORNER = v["GAP"], (v["TIP"], 0.0), (v["BEND"], v["BEND"])
    R.LEAF_BLUNT, R.LEAF_FOOT, R.STAR_DEPTH, R.DARK = v["LEAF_BLUNT"], v["LEAF_FOOT"], v["STAR_DEPTH"], tuple(v["DARK"])
    R.SKIRT_TOP, R.ROUGH, R.COAT = v["SKIRT_TOP"], v["ROUGH"], v["COAT"]
    R.ROUND["star"] = lambda p: v["TIP_ROUND"] if R.np.sum(R.np.abs(p) > 0.8) > 1 else v["BEND_ROUND"]
    R.OUTLINES, R.TOUCH = R.outlines(R.GAP), R.outlines(0)
    R.MIDDLE = {q: R.np.mean([p for _, pts in faces for p in pts], axis=0) for q, faces in R.OUTLINES.items()}
    old = R.solid

    def solid(name, faces, deep, middle, star=False, weights=(1.0, 0.4)):
        o = old(name, faces, deep, middle, star, weights=(1.0, v["TOP"]))
        o.modifiers["round"].width = v["WIDTH"]
        return o
    R.solid = solid
    skirts = R.skirts

    def floor():
        """The skirts under a wider star, tips at the edge: they are the floor of the groove between star and leaves."""
        keep = {q: f for q, f in R.OUTLINES.items() if q[0] == "star"}
        tip, bend = R.TIP, R.INNER_CORNER
        R.TIP, R.INNER_CORNER = (1.0, 0.0), (v["FLOOR"], v["FLOOR"])
        R.OUTLINES.update({q: f for q, f in R.outlines(R.GAP).items() if q[0] == "star"})
        try:
            return skirts()                                    # it keeps its `whole` on R.skirts, which is this function
        finally:
            R.TIP, R.INNER_CORNER = tip, bend
            R.OUTLINES.update(keep)
    R.skirts = floor
    R.check()
    return R


def lips(R, v):
    """Round the lips of the grooves, and take the plates out of them."""
    import math
    if hasattr(R, "STEM"):
        return
    for q, o in R.build.pieces.items():
        for ch in o.children:
            if ch.name.startswith("fin") and (ch.get("dark") or not v["FINS"]):
                ch.hide_render = True
        if q[0] != "star" and v["LIP"]:
            b = o.modifiers.new("lip", "BEVEL")
            b.width, b.segments, b.limit_method, b.angle_limit = v["LIP"], 3, "ANGLE", math.radians(35)
            b.harden_normals = True


def stems(R, v):
    """Under its middle each star gets a stem down to the dark inside, in its own colour. Without it one sees right
    through the puzzle beside a star's tip: between the plate of the star on the next face and the inside. The stem
    keeps within 17 degrees of the face's axis; the corners with their leaves fill round cones that end 20 degrees from it."""
    import bpy
    import bmesh
    import math
    if hasattr(R, "STEM"):
        return
    for q, star in list(R.build.pieces.items()):
        if q[0] != "star":
            continue
        n = R.vec(*q[1])
        a = next(R.vec(*f) for f in R.AXIS.values() if R.np.dot(f, q[1]) == 0)
        b = R.np.cross(n, a)
        bm = bmesh.new()
        for h in (R.SKIRT_TOP - 0.06, 1 - R.STAR_DEPTH + 0.01):
            for t in R.np.linspace(0, 2 * math.pi, 24, endpoint=False):
                bm.verts.new(R.to_blender(h * (n + v["STEM"] * (math.cos(t) * a + math.sin(t) * b))))
        bmesh.ops.convex_hull(bm, input=bm.verts)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh = bpy.data.meshes.new(f"stem-{star.name}")
        bm.to_mesh(mesh)
        bm.free()
        mesh.materials.append(star.data.materials[0])
        o = bpy.data.objects.new(mesh.name, mesh)
        o["slot"] = 0                                              # for paint()
        bpy.context.collection.objects.link(o)
        o.parent = star


def stills(out, which, more):
    import real3d as R
    v = dict(NEW, **more)
    if which == "new":
        R = setup(v)
    R.build(R.START)
    if which == "new":
        lips(R, v)
        if v["STEM"]:
            stems(R, v)
        R.pose = (lambda pose: lambda *a, **k: (pose(*a, **k), lips(R, dict(v, LIP=0))))(R.pose)   # pose() shows the dark plates again
    R.pose(0)
    R.render(os.path.join(out, f"{which}-face.png"), front="B", top="U", yaw=0, pitch=0, px=760, samples=24, scale=2.25)
    R.render(os.path.join(out, f"{which}-corner.png"), front="L", top="D", yaw=42, pitch=36, px=1520, samples=24, scale=3.7)   # as corner-solved-red-blue-white-5.jpg
    R.pose(60)
    R.render(os.path.join(out, f"{which}-turning.png"), front="F", top="U", yaw=28, pitch=24, px=760, samples=24, scale=4.6)
    if "TURN" in more:                                         # half way into a turn: do the pieces pass each other?
        R.pose(60, ("URF", 60))
        R.render(os.path.join(out, f"{which}-midturn.png"), front="F", top="U", yaw=28, pitch=24, px=760, samples=24, scale=4.6)


MOVES = [("turning", "The turning position", dict(twist=60)),
         ("turn-40", "A turn of the Right corner, a third of the way", dict(twist=60, turn=("URF", -40))),
         ("turn-80", "The same turn, two thirds of the way", dict(twist=60, turn=("URF", -80))),
         ("twist-40", "A twist of the Right corner, a third of the way", dict(twist=dict(ALL60 := {}, URF=20))),
         ("twist-80", "The same twist, two thirds of the way", dict(twist=dict(ALL60, URF=-20)))]


def moves(out, which, more):
    """The stills of a turn and of a twist on their way, clockwise, in the point of view of the guide."""
    import real3d as R
    v = dict(NEW, **more)
    if which == "new":
        R = setup(v)
    R.build(R.START)
    if which == "new":
        lips(R, v)
        if v["STEM"]:
            stems(R, v)
        R.pose = (lambda pose: lambda *a, **k: (pose(*a, **k), lips(R, dict(v, LIP=0))))(R.pose)
    for name, _, p in MOVES:
        if os.path.exists(os.path.join(out, f"{which}-{name}.png")) and "AGAIN" not in more:
            continue
        if isinstance(p["twist"], dict):
            p = dict(p, twist=dict({R.cname(c): 60 for c in R.CORNERS}, **p["twist"]))
        R.pose(**p)
        R.render(os.path.join(out, f"{which}-{name}.png"), front="F", top="U", yaw=28, pitch=24, px=900, samples=24, scale=4.5)


VIEWS = [("A", "A: as the 3x3 guide", dict(yaw=45, pitch=35.26)), ("B", "B: as chosen today", dict(yaw=28, pitch=24))]


def views(out, more):
    """The new look from the two points of view: cube shape, turning position, and a turn on its way."""
    from PIL import Image, ImageDraw, ImageFont
    v = dict(NEW, **more)
    R = setup(v)
    R.build(R.START)
    lips(R, v)
    stems(R, v)
    R.pose = (lambda pose: lambda *a, **k: (pose(*a, **k), lips(R, dict(v, LIP=0))))(R.pose)
    poses = [("cube", dict(twist=0), 3.9), ("turning", dict(twist=60), 4.5), ("turn", dict(twist=60, turn=("URF", -60)), 4.6)]
    side = 800
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
    im = Image.new("RGB", (2 * side + 20, len(poses) * side + 80), (251, 250, 247))
    d = ImageDraw.Draw(im)
    for j, (name, p, scale) in enumerate(poses):
        R.pose(**p)
        for i, (key, title, view) in enumerate(VIEWS):
            f = os.path.join(out, f"view-{key}-{name}.png")
            R.render(f, front="F", top="U", px=side, samples=24, scale=scale, **view)
            x = Image.open(f)
            im.paste(x, (i * (side + 20), 80 + j * side), x)
            d.text((i * (side + 20) + side / 2, 40), title, fill=(60, 60, 60), font=font, anchor="mm")
    im.save(os.path.join(out, "look-views.png"))
    print("wrote", os.path.join(out, "look-views.png"))


TURN_VIEWS = [("B", "B: as chosen today", dict(yaw=28, pitch=24)),
              ("A", "A: as the 3x3 guide", dict(yaw=45, pitch=35.26)),
              ("C", "C: straight at the front", dict(yaw=8, pitch=18)),
              ("D", "D: a little from the left", dict(yaw=-25, pitch=22))]
TURN_STEPS = [("Before", 0), ("A third", -40), ("Two thirds", -80), ("After", -120)]


def turn_views(out, more):
    """The turn of the Right corner, from its start to its end, in several points of view: which one shows it?"""
    from PIL import Image, ImageDraw, ImageFont
    v = dict(NEW, **more)
    R = setup(v)
    R.build(R.START)
    lips(R, v)
    stems(R, v)
    R.pose = (lambda pose: lambda *a, **k: (pose(*a, **k), lips(R, dict(v, LIP=0))))(R.pose)
    side, head = 560, 70
    font = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)   # noqa: E731
    im = Image.new("RGB", (len(TURN_STEPS) * side, len(TURN_VIEWS) * (side + head) + 60), (251, 250, 247))
    d = ImageDraw.Draw(im)
    for i, (step, _) in enumerate(TURN_STEPS):
        d.text((i * side + side / 2, 30), step, fill=(110, 108, 104), font=font(32), anchor="mm")
    for i, (step, angle) in enumerate(TURN_STEPS):
        R.pose(twist=60, turn=("URF", angle))
        for j, (key, title, view) in enumerate(TURN_VIEWS):
            y = 60 + j * (side + head)
            f = os.path.join(out, f"tv-{key}-{i}.png")
            if not os.path.exists(f) or "AGAIN" in more:
                R.render(f, front="F", top="U", px=side, samples=16, scale=4.7, **view)
            x = Image.open(f)
            im.paste(x, (i * side, y + head - 10), x)
            d.text((20, y + 34), title, fill=(60, 60, 60), font=font(36), anchor="lm")
        im.save(os.path.join(out, "look-turn-views.png"))
    print("wrote", os.path.join(out, "look-turn-views.png"))


def moves_sheet(out):
    from PIL import Image, ImageDraw, ImageFont
    font = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)   # noqa: E731
    side = 900
    im = Image.new("RGB", (2 * side + 20, len(MOVES) * (side + 70) + 70), (251, 250, 247))
    d = ImageDraw.Draw(im)
    for i, t in enumerate(("Now", "New look")):
        d.text((i * (side + 20) + side / 2, 36), t, fill=(60, 60, 60), font=font(40), anchor="mm")
    for j, (name, title, _) in enumerate(MOVES):
        y = 70 + j * (side + 70)
        d.text((side + 10, y + 30), title, fill=(110, 108, 104), font=font(34), anchor="mm")
        for i, which in enumerate(("old", "new")):
            p = os.path.join(out, f"{which}-{name}.png")
            if os.path.exists(p):
                x = Image.open(p)
                im.paste(x, (i * (side + 20), y + 60), x)
    im.save(os.path.join(out, "look-moves.png"))
    print("wrote", os.path.join(out, "look-moves.png"))


def sheet(out):
    from PIL import Image, ImageDraw, ImageFont, ImageOps
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    photo = lambda n, box: ImageOps.exif_transpose(Image.open(os.path.join(HERE, "photos", n))).crop(box)   # noqa: E731
    five = "corner-solved-red-blue-white-5.jpg"                 # 1600 x 1200
    rows = [("corner", photo(five, (225, 0, 1375, 1150)), None),
            ("corner", photo(five, (520, 250, 1100, 830)), CLOSE),
            ("face", photo("face-solved-white-straight.jpg", (20, 230, 860, 1070)), None),
            ("turning", photo("start-turning-yellow.jpg", (0, 100, 600, 700)), None)]
    side = 760
    im = Image.new("RGB", (3 * side + 40, len(rows) * (side + 20) + 70), (251, 250, 247))
    d = ImageDraw.Draw(im)
    for i, t in enumerate(("Your photo", "Now", "Trial")):
        d.text((i * (side + 20) + side / 2, 34), t, fill=(60, 60, 60), font=font, anchor="mm")
    for j, (name, ph, box) in enumerate(rows):
        im.paste(ph.resize((side, side), Image.LANCZOS), (0, 70 + j * (side + 20)))
        for i, which in enumerate(("old", "new")):
            p = os.path.join(out, f"{which}-{name}.png")
            if os.path.exists(p):
                x = Image.open(p)
                x = (x.crop(box) if box else x).resize((side, side), Image.LANCZOS)
                im.paste(x, ((i + 1) * (side + 20), 70 + j * (side + 20)), x)
    im.save(os.path.join(out, "look-trial.png"))
    print("wrote", os.path.join(out, "look-trial.png"))


CLOSE = (420, 330, 1100, 1010)       # of the corner still: round the corner nearest to the eye


if __name__ == "__main__":
    out, which = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    more = {a.split("=")[0]: eval(a.split("=")[1]) for a in sys.argv[3:]}
    if which == "sheet":
        sheet(out)
    elif which == "views":
        views(out, more)
    elif which == "turn-views":
        turn_views(out, more)
    elif which == "moves":
        moves_sheet(out)
    elif which.endswith("-moves"):
        moves(out, which.split("-")[0], more)
    else:
        stills(out, which, more)
