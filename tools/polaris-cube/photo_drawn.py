"""Draws the puzzle of a photo from the model, in the look of the other pictures: the same position, seen from the same
side, with the same rings (#120: they take the place of Boaz's photos on the page of the guide).

1. The camera is fitted to points read on the photo (corner points, star tips, middles of edges; pixels below).
2. The colour of every surface that the photo shows is read off the photo by program and compared with the model's
   state. A surface that differs is printed; nothing here is read by eye alone. Where the leaves of the photo are mixed,
   the program finds the leaves from the colours of all photos of that example together (mixed()).
3. Drawn by real3d.py from that camera, with a free border all round; all 78 surfaces must be in the scene.

    pip install bpy shapely pillow numpy scipy
    python3 -B tools/polaris-cube/photo_drawn.py --fit [name ...]                  # only 1 and 2: seconds each
    python3 -B tools/polaris-cube/photo_drawn.py --out DIR [--samples 64] [name ...]   # also draws DIR/name.webp and
                                                       # DIR/name-beside.jpg (photo and drawing side by side, to look at)
"""
import colorsys
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_erosion
from scipy.optimize import least_squares, linear_sum_assignment

ARGS = sys.argv[1:]


def option(name, default=None):
    if name not in ARGS:
        return default
    i = ARGS.index(name)
    ARGS.pop(i)
    return ARGS.pop(i)


OUT, SAMPLES = option("--out"), int(option("--samples", 64))
FIT = "--fit" in ARGS
NAMES = [a for a in ARGS if a != "--fit"]
sys.argv = sys.argv[:1]                                     # real3d_guide reads the arguments too
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import real3d as R  # noqa: E402
import real3d_guide as RG  # noqa: E402
import figures as G  # noqa: E402
from photos_cut import hand  # noqa: E402
from model import (AXIS, FACE, LEAF_PLACES, ROTATIONS, ROUND, START, STAR_ALG, cname, corner, even, leaf_sets, rot,  # noqa: E402
                   run)

TO = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)    # model to Blender
SIDES = RG.SIDES
NAME = {rgb: n for rgb, n in zip((R.COLOUR[f] for f in "UDFBRL"), ("orange", "red", "yellow", "white", "green", "blue"))}

# In the photos of run 2 the corners on the green side were twisted the other way (leaves_check.py).
RUN2 = {cname(c): -60 if cname(c) in ("URF", "URB", "DRF") else 60 for c in R.CORNERS}
AFTER = run(STAR_ALG)                                       # the solved cube after one run of the star algorithm



def round_on(at, by):
    """ROUND for the corner `at` with the rotation corner `by`."""
    f = next(f for f in ROTATIONS if f(corner("ULB")) == corner(at) and f(corner("URF")) == corner(by))
    to = {"URF": cname(f(corner("URF"))), "ulb": cname(f(corner("ULB"))).lower()}
    return " ".join(to[m.rstrip("'")] + m[len(m.rstrip("'")):] for m in ROUND.split())


# A state that is a string: the leaves (and maybe stars) are mixed; "example: the moves done since its first photo". The corners are in
# their places.
# name: photo, (right, up, towards the eye), state, degrees the corners are twisted, points: a corner; "B-U" the tip of
# the star B on the side of U; "B/U" the middle of the edge between B and U
PHOTOS = {
    "corners": ("run2-turning-position-right-and-left-corners.jpg", "LUB", AFTER, RUN2, [
        ("URB", 30, 333), ("ULB", 442, 362), ("DRB", 38, 693), ("DLB", 398, 711), ("B-U", 241, 370), ("B-R", 52, 528),
        ("B-L", 400, 550), ("B-D", 207, 663)]),
    "demo-before": ("start-cube-white-red-green.jpg", "RDB", START, 0, [
        ("DRB", 316, 299), ("DRF", 319, 175), ("URB", 495, 574), ("B-R", 398, 470), ("B-D", 147, 415), ("B-U", 335, 634),
        ("D/F", 196, 244), ("R/F", 386, 295), ("D/B", 135, 395)]),
    "demo-after-1": ("result-2-orange-star-on-yellow-face.jpg", "LFU", AFTER, 0, [
        ("ULF", 267, 588), ("URF", 24, 471), ("DRF", 231, 320), ("DLF", 462, 364), ("ULB", 333, 800), ("DLB", 475, 578),
        ("F-U", 134, 504), ("F-L", 364, 450), ("F-D", 324, 343), ("F-R", 144, 384)]),
    "demo-after-2": ("run2-before-2-hold-white-face-in-front.jpg", "LUB", AFTER, 0, [
        ("URF", 41, 130), ("ULF", 377, 157), ("ULB", 498, 357), ("U-F", 220, 147), ("U-R", 35, 205), ("U-L", 407, 233),
        ("U-B", 257, 340), ("B-U", 257, 380), ("B-R", 39, 526), ("B-L", 411, 511), ("B-D", 218, 621), ("DRB", 39, 638)]),
    "leaves-setup": ("leaves-8-second-example-orange-star.jpg", "BLU", "setup:", 60, [
        ("ULB", 369, 419), ("DLB", 491, 386), ("ULF", 53, 183), ("URB", 163, 737), ("U-L", 189, 312), ("U-B", 236, 589),
        ("U-R", 49, 589), ("U-F", 4, 357)]),
    "elevator-0": ("leaves-9b-example2-before-turn-blue-star-at-source.jpg", "BLU", "elevator:", 60, [
        ("ULB", 350, 623), ("ULF", 180, 405), ("DLB", 477, 511), ("DLF", 337, 358), ("URF", 111, 537), ("URB", 232, 718),
        ("U-F", 149, 493), ("U-R", 171, 623), ("U-B", 275, 666), ("L-F", 281, 387), ("L-D", 399, 433), ("L-B", 414, 549),
        ("L-U", 271, 504)]),
    "elevator-1": ("leaves-9c-example2-after-turn-white-star-at-source.jpg", "BLU", "elevator:DLB", 60, [
        ("ULB", 336, 576), ("ULF", 224, 420), ("DLB", 420, 504), ("DLF", 325, 382), ("URF", 145, 511), ("URB", 236, 645),
        ("U-F", 186, 477), ("U-R", 192, 574), ("U-B", 274, 605), ("L-F", 288, 405), ("L-D", 369, 443), ("L-B", 376, 529),
        ("L-U", 283, 491)]),
    "elevator-2": ("leaves-9d-example2-source-twisted.jpg", "BLU", "elevator:DLB ulf'", 60, [
        ("ULB", 351, 581), ("ULF", 255, 450), ("DLB", 420, 524), ("DLF", 337, 419), ("URF", 183, 530), ("URB", 261, 647),
        ("U-F", 220, 499), ("U-R", 224, 585), ("U-B", 296, 609), ("L-F", 307, 439), ("L-D", 376, 471), ("L-B", 383, 543),
        ("L-U", 306, 512)]),
    "elevator-3": ("leaves-9e-example2-turned-back-leaf-at-target.jpg", "DLB", "elevator:DLB ulf' DLB'", 60, [
        ("URB", 248, 568), ("ULB", 325, 418), ("DLB", 415, 500), ("DRB", 356, 639), ("URF", 163, 541), ("ULF", 233, 417),
        ("B-D", 384, 563), ("B-R", 314, 598), ("U-L", 271, 424), ("U-F", 202, 479), ("U-R", 206, 545), ("U-B", 284, 487)]),
    "leaves-wrong-place": ("leaves-12-own-leaf-in-wrong-place.jpg", "UFR", "wrong:", 60, [
        ("URB", 338, 368), ("URF", 463, 21), ("DRB", 90, 331), ("R-F", 299, 62), ("R-U", 383, 181), ("R-B", 201, 325),
        ("R-D", 154, 196), ("U-R", 416, 196), ("U-L", 515, 337), ("U-B", 435, 415)]),
    "round-before": ("leaves-11-0-before-correct-corner.jpg", "BUR", "round:", 60, [
        ("DRF", 141, 403), ("URF", 362, 171), ("DRB", 431, 666), ("URB", 567, 395), ("DLF", 71, 457), ("R-F", 288, 288),
        ("R-U", 465, 300), ("R-B", 499, 508), ("R-D", 312, 528)]),
    "round-after": ("leaves-11-7-after-down-result.jpg", "BUR", "round:" + round_on("DRF", "URB"), 60, [
        ("DRF", 257, 418), ("URF", 403, 187), ("DRB", 578, 672), ("DLF", 111, 528), ("R-F", 364, 289), ("R-U", 515, 303),
        ("R-B", 591, 496), ("R-D", 442, 528)]),
}


# Narrow sides of leaves, where the drawing's place is a few pixels off the photo's: one pixel of the photo to read the
# colour at (found with photo_unsettled.py). photo: [(place of the leaf, or the star, side, x, y)]
SPOTS = {
    "leaves-wrong-place": [("F", "F", 322, 64)],
    "leaves-setup": [("DLB.B", "B", 409, 499)],
    "elevator-1": [("ULB.B", "B", 352, 560)],
    "elevator-2": [("ULB.B", "U", 357, 600), ("DRB.B", "B", 349, 605)],
    "elevator-3": [("DRF.R", "D", 258, 606), ("DRF.R", "R", 242, 610), ("URB.R", "R", 245, 602), ("URB.R", "U", 239, 599)],
    "round-before": [("DLF.D", "L", 149, 543), ("DRB.B", "B", 447, 576), ("URB.U", "U", 479, 342),
                     ("URB.B", "R", 510, 480)],
}


def spun(w):
    a = np.linalg.norm(w)
    return np.eye(3) if a < 1e-9 else R.spin(w / a, np.degrees(a))


def spot(name):
    if "-" in name:
        return np.array(AXIS[name[0]], float) + 0.93 * np.array(AXIS[name[2]], float)     # the tip is round
    if "/" in name:
        return np.array(AXIS[name[0]], float) + np.array(AXIS[name[2]], float)
    return np.array(corner(name), float)


def project(x, base, pts):
    """Points of the puzzle -> pixels of the photo. x: rotation (3), scale, middle (2), perspective."""
    y = np.asarray(pts, float) @ (spun(x[:3]) @ base).T
    k = x[3] / (1 - y[:, 2] * x[6])
    return np.stack([x[4] + k * y[:, 0], x[5] - k * y[:, 1]], axis=1)


def fit(view, points):
    base = np.array([AXIS[n] for n in view], float)
    where, seen = np.array([spot(n) for n, _, _ in points]), np.array([[x, y] for _, x, y in points], float)
    span = np.ptp(seen, axis=0).max()
    rng, best = np.random.default_rng(1), None
    for _ in range(60):
        start = np.r_[rng.normal(0, 0.6, 3), span / 2.6, seen.mean(axis=0), 0.12]
        r = least_squares(lambda x: (project(x, base, where) - seen).ravel(), start, loss="soft_l1", f_scale=6,
                          bounds=([-9] * 3 + [40, -200, -200, 0.02], [9] * 3 + [900, 1300, 1300, 0.33]))
        best = r if best is None or r.cost < best.cost else best
    off = np.linalg.norm(project(best.x, base, where) - seen, axis=1)
    return best.x, base, off


def camera(x, base, box, k):
    """Puts Blender's camera where the photo's was; the picture is the part `box` of the photo, k times as large."""
    import bpy
    from mathutils import Matrix
    r, m = spun(x[:3]) @ base @ TO.T, np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = r[0], r[1], r[2], r[2] / x[6]
    sc = bpy.context.scene
    cam, (x0, y0, x1, y1) = sc.camera, box
    w, h = x1 - x0, y1 - y0
    cam.matrix_world, cam.data.type, cam.data.clip_start = Matrix(m.tolist()), "PERSP", 0.01
    cam.data.sensor_fit, cam.data.sensor_width, cam.data.lens = "HORIZONTAL", 36, 36 * x[3] / x[6] / w
    cam.data.shift_x, cam.data.shift_y = (x0 + w / 2 - x[4]) / w, (x[5] - y0 - h / 2) / w
    sc.render.resolution_x, sc.render.resolution_y = round(w * k), round(h * k)
    bpy.ops.render.render(write_still=True)


def shoot(path, x, base, box, k, raw=False):
    """One picture. real3d.render makes the lights and settings (its own picture is only 16 pixels); the light comes
    from the three faces on the side of the eye, and the top is the face that is the most up in the photo."""
    import bpy
    r = spun(x[:3]) @ base
    eye = max(AXIS, key=lambda f: r[2] @ AXIS[f])
    up = max((f for f in AXIS if abs(np.dot(AXIS[f], AXIS[eye])) < 0.5), key=lambda f: r[1] @ AXIS[f])
    side = np.cross(AXIS[up], AXIS[eye]) @ r[2]
    high = r[2] @ AXIS[up]
    real(path, front=eye, top=up, yaw=28 if side > 0 else -28, pitch=24 if high > 0 else -24, px=16, samples=1, raw=raw)
    if not raw:
        bpy.context.scene.cycles.samples = SAMPLES
    camera(x, base, box, k)


real = R.render


def numbers(path, x, base, box, k):
    """The number of the side (SIDES) at each pixel, as real3d_guide.numbers, from the photo's camera."""
    R.render = lambda p, raw=True, **_: shoot(p, x, base, box, k, raw=True)
    try:
        return RG.numbers(path).astype(int)
    finally:
        R.render = real


def colour(rgb, pale=0.45):
    """The name of a plastic's colour in a photo in warm light. pale: less colour than this is white."""
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
    h *= 360
    if s < pale:
        return "white"
    if h < 9 or h > 330:
        return "red"
    return "orange" if h < 36 else "yellow" if h < 68 else "green" if h < 165 else "blue"


def read(photo, ident):
    """{side: (colour seen, pixels, how many of them are of that colour)} for every surface with room in the photo."""
    a, out = np.asarray(photo.convert("RGB")), {}
    for n in range(len(SIDES)):
        mask = binary_erosion(ident == n + 1, iterations=4)
        if mask.sum() >= 60:
            seen = [colour(p) for p in a[mask][:: max(1, mask.sum() // 400)]]
            best = max(set(seen), key=seen.count)
            out[n] = (best, int(mask.sum()), seen.count(best) / len(seen))
    return out


def side_name(n):
    q, i = SIDES[n]
    place = q[1] if q[0] == "star" else cname(q[1])
    if not isinstance(place, str):
        place = next(f for f in AXIS if AXIS[f] == tuple(place))
    if q[0] == "leaf":
        place += "." + next(f for f in AXIS if AXIS[f] == tuple(q[2])) if not isinstance(q[2], str) else "." + q[2]
    return f"{q[0]} {place} side {R.OUTLINES[q][i][0]}"


def twists(t):
    return t if isinstance(t, dict) else {cname(c): t for c in R.CORNERS}


SEEN, IDENT, UNSETTLED = {}, {}, {}


def look(name):
    """The photo, its camera, and the colours that it shows; each photo once."""
    if name not in SEEN:
        photo, view, _, twist, points = PHOTOS[name]
        im = Image.open(os.path.join(HERE, "photos", photo)).convert("RGB")
        x, base, off = fit(view, points)
        print(f"{name}: points off by {off.round(1).tolist()} px, eye at {1 / x[6]:.1f}", flush=True)
        R.pose(twists(twist))
        os.makedirs(RG.STORE, exist_ok=True)
        ident = numbers(os.path.join(RG.STORE, f"drawn-{name}.id.png"), x, base, (0, 0) + im.size, 1)
        IDENT[name] = ident
        inside = Image.new("L", im.size, 0)                 # only inside the traced outline: no hand, no background
        ImageDraw.Draw(inside).polygon(G.OUTLINES[photo], fill=255)
        there = (np.asarray(inside) > 0) & (np.asarray(hand(photo, im.size)) == 0)       # nor where a finger was cut away
        SEEN[name] = im, x, base, read(im, np.where(there, ident, 0))
    return SEEN[name]


MIXED = {}


def mixed(example):
    """The state at the first photo of an example: each corner in its place but twisted by any number of
    clicks, and the stars and leaves that agree best with the colours in all its photos, each once, the leaves only in places that turns
    and twists can bring it to."""
    if example in MIXED:
        return MIXED[example]
    home = {p: i for i, p in enumerate(LEAF_PLACES)}
    back = {START[p]: p for p in LEAF_PLACES}
    cost, read_at = np.zeros((24, 24)), np.zeros(24)
    clicks = {c: np.zeros(3) for c in R.CORNERS}
    stars, faces = np.ones((6, 6)) - np.eye(6), list(AXIS)     # a star that no photo shows: at home where that is possible
    corner_at = {START[p]: p for p in START if p[0] != "leaf" and p[0] != p[1]}
    for group in leaf_sets()[0]:
        for p in LEAF_PLACES:
            for q in LEAF_PLACES:
                cost[home[p], home[q]] += 1e6 * ((p in group) != (q in group)) / 2
    for name, (_, _, state, _, _) in PHOTOS.items():
        if not isinstance(state, str) or state.split(":")[0] != example:
            continue
        after = run(state.split(":")[1])
        im, _, _, found = look(name)
        read_here = dict(found)
        for place, side, px, py in SPOTS.get(name, []):
            q = ("leaf", corner(place[:3]), AXIS[place[4]]) if "." in place else ("star", AXIS[place])
            n = next(n for n, (piece, i) in enumerate(SIDES) if piece == q and R.OUTLINES[q][i][0] == side)
            read_here[n] = (colour(np.median(np.asarray(im)[py - 1:py + 2, px - 1:px + 2], axis=(0, 1)), 0.25), 400, 1)
            print(f"   {name}, {place} side {side}: {read_here[n][0]} at {px},{py}")
        for n, (seen, count, share) in read_here.items():
            q, i = SIDES[n]
            if q[0] == "corner":
                c, f = corner_at[after[(q[1], AXIS[R.OUTLINES[q][i][0]])]]
                for k in range(3):
                    clicks[c][k] += count * share * (NAME[R.COLOUR[FACE[f]]] != seen)
                    f = rot(c, f)
            if q[0] == "star":
                at = faces.index(after[(q[1], q[1])].split()[1])
                stars[at] += [min(count, 400) * share * (NAME[R.COLOUR[f]] != seen) for f in faces]
            if q[0] != "leaf":
                continue
            p = back[after[q]]                              # where this leaf was in the first photo
            read_at[home[p]] += 1
            for leaf in LEAF_PLACES:
                f = leaf[2] if i == 0 else rot(leaf[1], leaf[2])
                cost[home[p], home[leaf]] += min(count, 400) * share * (NAME[R.COLOUR[FACE[f]]] != seen)
    cost += 0.01 * (1 - np.eye(24))                         # a leaf that no photo shows: at home where that is possible
    at, leaf = linear_sum_assignment(cost)
    s = dict(START)
    for i, j in zip(at, leaf):
        s[LEAF_PLACES[i]] = START[LEAF_PLACES[j]]
    for i, j in zip(*linear_sum_assignment(stars)):
        v = AXIS[faces[i]]
        s[(v, v)] = START[(AXIS[faces[j]], AXIS[faces[j]])]
        if i != j:
            print(f"{example}: the {NAME[R.COLOUR[faces[j]]]} star is on the {NAME[R.COLOUR[faces[i]]]} face")
    for group in leaf_sets()[0]:
        if not even(s, group):                              # a real puzzle: swap the two leaves that no photo tells apart
            a, b = min(((p, q) for p in group for q in group if p < q), key=lambda pq: sum(
                cost[home[x], home[back[s[y]]]] - cost[home[x], home[back[s[x]]]] for x, y in (pq, pq[::-1])))
            s[a], s[b] = s[b], s[a]
        assert even(s, group)
    for c, wrong in clicks.items():
        for f in (f for f in AXIS.values() if np.dot(f, c) > 0):
            g = f
            for _ in range(int(np.argmin(wrong))):
                g = rot(c, g)
            s[(c, f)] = START[(c, g)]
    hidden = [START[p][5:] for p in LEAF_PLACES if not read_at[home[p]]]
    for p in LEAF_PLACES:                                   # one side seen, or none that settles it: SPOTS can help
        might = [START[q][5:] for q in LEAF_PLACES if cost[home[p], home[q]] < cost[home[p], home[back[s[p]]]] + 20]
        if len(might) > 1:
            UNSETTLED[START[p][5:]] = might
            print(f"   not settled at {START[p][5:]}: {s[p][5:]} taken of {' '.join(might)}")
    print(f"{example}: leaves found; {len(hidden)} places that no photo shows: {' '.join(hidden)}")
    MIXED[example] = s
    return s


def one(name):
    photo, view, state, twist, points = PHOTOS[name]
    if isinstance(state, str):
        state = run(state.split(":")[1], mixed(state.split(":")[0]))
    im, x, base, found = look(name)
    R.paint(state)
    R.pose(twists(twist))
    tmp, right = os.path.join(RG.STORE, "drawn-" + name), 0
    for n, (seen, count, share) in sorted(found.items()):
        q, i = SIDES[n]
        want = NAME[tuple(R.piece_colours(state, q)[i])]
        right += seen == want
        if seen != want:
            print(f"   {side_name(n)}: the photo {seen} ({share:.0%} of {count} px), the model {want}")
    print(f"   {right} of {len(found)} surfaces have the model's colour")
    if FIT:
        return
    assert len(SIDES) == 78 and all(not o.hide_render for o in R.build.pieces.values())
    ms = R.matrices(twists(twist))
    pts = np.concatenate([project(x, base, [ms[q] @ v for v in pts]) for q in R.OUTLINES for _, pts in R.OUTLINES[q]])
    marks = next((m for o, p, m in G.PAGE_PHOTOS if p == photo), [])
    rings = [(m[0] + s * (m[2] + 6), m[1] + s * (m[2] + 6)) for m in marks for s in (-1, 1)]
    pts = np.concatenate([pts, rings]) if rings else pts
    pad = 0.03 * np.ptp(pts, axis=0).max()
    low, high = pts.min(axis=0) - pad, pts.max(axis=0) + pad
    if name.split("-")[0] in ("demo", "elevator", "round"):  # side by side on the page: all square, so equally large
        side = (high - low).max()
        low, high = (low + high - side) / 2, (low + high + side) / 2
    low, size = low.round().astype(int), (high - low).round().astype(int)
    box = tuple(np.r_[low, low + size].tolist())
    width = 1200 if marks else 900                          # 3 points for each one of its width on a phone
    k = width / (box[2] - box[0])
    shoot(tmp + ".png", x, base, box, k)
    ours = Image.open(tmp + ".png").convert("RGBA")
    a = np.asarray(ours.getchannel("A"))
    assert not (a[0].any() or a[-1].any() or a[:, 0].any() or a[:, -1].any()), "cut by the edge of the picture"
    scaled = []
    for mx, my, r, text, *at in marks:
        scaled.append(((mx - box[0]) * k, (my - box[1]) * k, r * k, text, *((v - o) * k for v, o in zip(at, box))))
    rings_on(ours, scaled)
    ours.save(os.path.join(OUT, name + ".webp"), quality=88, method=6)
    beside(im, ours, box, k, os.path.join(OUT, name + "-beside.jpg"))
    print("   wrote", name + ".webp", ours.size, flush=True)


def rings_on(im, marks, size=88):
    """White and pink rings, each with its name if it has one."""
    big = Image.new("RGBA", (im.width * 2, im.height * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    for x, y, r, name, *at in marks:
        small = size if len(name) < 3 else 68               # "Right" stays inside its ring
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", small * 2)
        for grow, ink, w in ((6, RG.WHITE, 48), (0, RG.PINK, 24)):
            d.ellipse([2 * (x - r) - grow * 2, 2 * (y - r) - grow * 2, 2 * (x + r) + grow * 2, 2 * (y + r) + grow * 2],
                      outline=ink + (255,), width=w)
        if name:
            d.text(tuple(2 * v for v in at) or (2 * x, 2 * y), name, font=font, fill=RG.WHITE + (255,), anchor="mm",
                   stroke_width=16, stroke_fill=(0, 0, 0, 255))
    im.alpha_composite(big.resize(im.size, Image.LANCZOS))


def beside(photo, ours, box, k, path):
    h = 900
    w = round(ours.width * h / ours.height)
    whole = Image.new("RGB", (box[2] - box[0], box[3] - box[1]), (120, 120, 120))       # grey: outside of the photo
    whole.paste(photo, (-box[0], -box[1]))
    sheet = Image.new("RGB", (2 * w + 20, h), (252, 250, 246))
    sheet.paste(whole.resize((w, h), Image.LANCZOS), (0, 0))
    small = ours.resize((w, h), Image.LANCZOS)
    sheet.paste(small, (w + 20, 0), small)
    sheet.save(path, quality=90)


def main():
    R.build()
    if OUT:
        os.makedirs(OUT, exist_ok=True)
    for name in NAMES or PHOTOS:
        one(name)


if __name__ == "__main__":
    if not FIT and not OUT:
        sys.exit(__doc__)
    main()
