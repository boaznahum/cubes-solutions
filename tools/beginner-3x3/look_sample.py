"""The sample of the look (#185): the photo, and beside it the drawn cube from the same place; under it two pictures of the guide.

    pip install bpy pillow numpy scipy scikit-image
    export NODE_PATH=$(npm root -g)                       # Playwright takes the pictures of the guide, light and dark
    python3 -B tools/beginner-3x3/look_sample.py [--samples N] [--out FILE] [ROW ...]   # tools/beginner-3x3/review/look-sample.png
    ROW: names of photos (PHOTOS) and pictures (GUIDE); none: all; rows can run side by side, each with its own --out

The place of the camera is worked out from points of the photo (corners of the pieces, read off by eye).
"""
import argparse
import os
import subprocess
import sys
import tempfile
import time

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
OPT = argparse.ArgumentParser()
OPT.add_argument("--samples", type=int, default=64)
OPT.add_argument("--out", default=os.path.join(HERE, "review", "look-sample.png"))
OPT.add_argument("rows", nargs="*")
OPT = OPT.parse_args()
sys.path.insert(0, HERE)
sys.argv = sys.argv[:1]
import cube3d as C  # noqa: E402  (before mathutils, which comes with Blender)
from mathutils import Matrix, Vector  # noqa: E402
import real3d_guide as K  # noqa: E402
G = K.G
F, B, U, D, R, L = (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0)


def solved(**c):
    col = {{"F": F, "B": B, "U": U, "D": D, "R": R, "L": L}[k]: v for k, v in c.items()}
    return {p: {n: col[n] for n in col if sum(a * b for a, b in zip(p, n)) == 1} for p in C.PIECES}


def pattern(front, top, left, right, bottom):
    """The front in three rows; of the other sides only the row at the front counts."""
    out = solved(F="red", B="orange", U="green", D="blue", L="yellow", R="white")
    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            p = out[x, y, 1]
            p[F] = front[1 - y][x + 1]
            for on, n, c in ((y == 1, U, top[x + 1]), (y == -1, D, bottom[x + 1]), (x == -1, L, left[1 - y]), (x == 1, R, right[1 - y])):
                if on:
                    p[n] = c
    return out


# a point: (place on the solved cube, pixel); in the list of a turn: places on that layer, before it turned
PHOTOS = {
    "solved-green": (solved(F="green", U="orange", L="yellow", D="red", R="white", B="blue"), [
        ((-1.5, 1.5, 1.5), (468, 214)), ((1.5, 1.5, 1.5), (1264, 254)), ((1.5, -1.5, 1.5), (1228, 1050)), ((-1.5, -1.5, 1.5), (434, 1020)),
        ((-.5, 1.5, 1.5), (732, 228)), ((.5, 1.5, 1.5), (1003, 240)), ((-1.5, .5, 1.5), (461, 482)), ((-1.5, -.5, 1.5), (446, 756)),
        ((1.5, .5, 1.5), (1255, 515)), ((1.5, -.5, 1.5), (1242, 785)), ((-.5, -1.5, 1.5), (700, 1028)), ((.5, -1.5, 1.5), (970, 1040))], []),
    "pattern-yellow-white-red": (pattern(("yellow white yellow".split(), ["red"] * 3, "yellow white yellow".split()),
                                         ("blue", "green", "blue"), ("red", "white", "red"), ("orange", "yellow", "orange"), ("green", "blue", "green")), [
        ((-1.5, 1.5, 1.5), (446, 84)), ((1.5, 1.5, 1.5), (1514, 101)), ((1.5, -1.5, 1.5), (1492, 1157)), ((-1.5, -1.5, 1.5), (440, 1153)),
        ((-.5, 1.5, 1.5), (801, 92)), ((.5, 1.5, 1.5), (1163, 97)), ((-1.5, .5, 1.5), (444, 445)), ((-1.5, -.5, 1.5), (441, 804)),
        ((1.5, .5, 1.5), (1512, 453)), ((1.5, -.5, 1.5), (1504, 810)), ((-.5, -1.5, 1.5), (790, 1157)), ((.5, -1.5, 1.5), (1146, 1160))], []),
    "turning-1": (solved(F="red", U="green", L="yellow", R="white", B="orange", D="blue"), [
        ((-1.5, 1.5, 1.5), (708, 258)), ((-.5, 1.5, 1.5), (1007, 264)), ((.5, 1.5, 1.5), (1302, 280)), ((-1.5, .5, 1.5), (686, 573)),
        ((-1.5, -.5, 1.5), (657, 876)), ((-1.5, -1.5, 1.5), (632, 1157)), ((-.5, -1.5, 1.5), (912, 1141)), ((.5, -1.5, 1.5), (1180, 1125)),
        ((-1.5, 1.5, -1.5), (503, 131)), ((-1.5, 1.5, .5), (620, 203))],
        [(R, -60, [((.5, 1.5, -1.5), (1226, 108)), ((1.5, 1.5, -1.5), (1474, 128)), ((1.5, 1.5, -.5), (1489, 404)), ((1.5, 1.5, .5), (1508, 697)),
                   ((1.5, 1.5, 1.5), (1525, 992)), ((.5, 1.5, 1.5), (1270, 994)), ((.5, 1.5, .5), (1255, 700))])]),
}
GUIDE = ("middle-1.svg", "cross-back-1.svg")


def solve(points, turns, size):
    """The camera's rotation (3), place (3), focal length, then the angle of each turn."""
    w, h = size
    groups = [(None, points)] + [(n, q) for n, _, q in turns]
    pix = np.array([q for _, ps in groups for _, q in ps], float)

    def shot(x):
        rot, out = Rotation.from_rotvec(x[:3]).as_matrix(), []
        for i, (n, ps) in enumerate(groups):
            v = np.array([p for p, _ in ps], float)
            if n:
                v = v @ Rotation.from_rotvec(-np.radians(x[6 + i]) * np.array(n)).as_matrix().T
            out.append(v)
        c = np.vstack(out) @ rot.T + x[3:6]
        return np.stack([w / 2 + x[6] * 1000 * c[:, 0] / -c[:, 2], h / 2 - x[6] * 1000 * c[:, 1] / -c[:, 2]], 1)

    best = None
    for f in (1.0, 1.6):
        for rx, ry in ((0.02, 0.02), (0.4, 0.5), (0.4, -0.5), (-0.4, 0.5), (-0.4, -0.5)):
            x0 = [rx, ry, 0, 0, 0, -7, f] + [a for _, a, _ in turns]
            r = least_squares(lambda x: np.append((shot(x) - pix).ravel(), (x[6] - 1.3) * 3), x0, x_scale=[.1] * 3 + [1] * 4 + [30] * len(turns))
            if best is None or r.cost < best.cost:
                best = r
    off = np.abs(shot(best.x) - pix)
    print(f"  off by {off.mean():.1f} pixels, at most {off.max():.1f}; focal {best.x[6]:.2f}; angles {best.x[7:].round(1)}", flush=True)
    return best.x


def beside(name):
    pieces, points, turns = PHOTOS[name]
    photo = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    x = solve(points, turns, photo.size)
    sc = C.B.scene(OPT.samples)
    C.cube(pieces, [(n, a) for (n, _, _), a in zip(turns, x[7:])])
    rot = Matrix(Rotation.from_rotvec(x[:3]).as_matrix().tolist())
    m = (C.B.TURN @ rot.transposed()).to_4x4()
    m.translation = C.B.TURN @ rot.transposed() @ -Vector(x[3:6])
    cam = C.B.camera(sc, *photo.size)
    cam.matrix_world = m
    cam.data.sensor_fit, cam.data.sensor_width, cam.data.lens = "HORIZONTAL", 36, x[6] * 1000 * 36 / photo.width
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.75
    C.B.light(C.B.TURN @ rot.transposed() @ Vector((-4.5, 9, 13.5)), 1000, 7)
    sc.render.resolution_percentage = 63
    back = Image.new("RGBA", photo.size, "#d9d7d3")
    back.alpha_composite(C.B.render(sc).resize(photo.size, Image.LANCZOS))
    return photo, back.convert("RGB")


# ---- the pictures of the guide, as real3d_guide.py makes them, with the new cube -------------------------------------
def picture(key):
    fills, size, plates = key
    s, e = K.S0, (-1.55, 1.55)
    xy = [G.proj((a, b, c), 0, 0, s) for a in e for b in e for c in e]
    for n in plates:
        ax = C.B.axis_of(n)
        far = n[ax] * (1.65 + G.SHADOW_D)
        xy += [G.proj((a, b)[:ax] + (far,) + (a, b)[ax:], 0, 0, s) for a in e for b in e]
    rx, ry = max(abs(x) for x, _ in xy) + 2, max(abs(y) for _, y in xy) + 2
    frame = (2 * max(rx, ry) / (s * K.K3), round(2 * rx * K.SS), round(2 * ry * K.SS))
    sides = {}
    for p, n, c in fills:
        sides.setdefault(p, {})[n] = c

    def shoot(fill):
        sc = C.B.scene(OPT.samples)
        fill()
        C.B.guide_view(sc, *frame)
        return C.B.rim(C.B.render(sc))

    img = shoot(lambda: C.cube(sides))
    if plates:
        back = shoot(lambda: [C.plate(n, {p: c for p, m, c in fills if m == n}, 1.5 + G.SHADOW_D) for n in plates])
        back.alpha_composite(img)
        img = back
    return (img, *(v * size / s for v in (-rx, -ry, 2 * rx, 2 * ry)))


SHOT = """const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const dir = process.argv[2];
for (const look of ['light', 'dark']) { const p = await b.newPage({ colorScheme: look, deviceScaleFactor: 2, viewport: { width: 700, height: 600 } });
await p.goto('file://' + dir + '/' + look + '.html');
await p.locator('img').evaluate(i => i.decode()); await p.locator('body').screenshot({ path: `${dir}/${look}.png` }); }
await b.close(); })();"""


def in_guide(name):
    with tempfile.TemporaryDirectory() as d:
        G.OUT, K.NAMES[:], K.picture = d, [name], picture
        G.cube, G.Fig.save = K.cube, K.save
        (G.fig_middle if name.startswith("middle") else G.fig_cross)()
        with open(os.path.join(d, "shot.cjs"), "w") as f:
            f.write(SHOT)
        for look, colour in (("light", "#fff"), ("dark", "#16171a")):
            with open(os.path.join(d, look + ".html"), "w") as f:
                f.write(f'<!doctype html><body style="margin:16px;background:{colour}"><img src="{name}" style="width:100%;display:block">')
        subprocess.run(["node", os.path.join(d, "shot.cjs"), d], check=True)
        return [Image.open(os.path.join(d, k + ".png")).convert("RGB").copy() for k in ("light", "dark")]


def main():
    w, rows = 1000, []
    fit = lambda im: im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    for name in OPT.rows or [*PHOTOS, *GUIDE]:
        t = time.time()
        if name in PHOTOS:
            rows.append(("Photo", "Drawn, the same turn" if PHOTOS[name][2] else "Drawn, from the same place", [fit(i) for i in beside(name)]))
        else:
            rows.append(("As in the guide", "The same on a dark phone", [fit(i) for i in in_guide(name)]))
        print(f"{name}: {time.time() - t:.0f} s", flush=True)
    page = Image.new("RGB", (2 * w + 60, sum(max(i.height for i in r[2]) + 80 for r in rows) + 20), "white")
    d, y, font = ImageDraw.Draw(page), 0, ImageFont.load_default(34)
    for left, right, pair in rows:
        for t, im, x in ((left, pair[0], 20), (right, pair[1], w + 40)):
            d.text((x, y + 44), t, font=font, fill="#1f1f1c", anchor="lm")
            page.paste(im, (x, y + 80))
        y += max(i.height for i in pair) + 80
    os.makedirs(os.path.dirname(OPT.out) or ".", exist_ok=True)
    page.save(OPT.out, optimize=True)
    print("wrote", OPT.out, page.size)


if __name__ == "__main__":
    main()
