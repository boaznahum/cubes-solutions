"""The sample of the look (#242): the photo, and beside it the drawn cube from the same place.

    pip install bpy pillow numpy scipy
    python3 -B tools/bandaged-3x3-tiles/look_sample.py [--samples N] [--out FILE] [PHOTO ...]     # review/look-sample.webp

The place of the camera is worked out from points of the photo (corners of the black pieces, read off by eye).
"""
import argparse
import importlib.util
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cube3d as C  # noqa: E402  (before mathutils, which comes with Blender)
from mathutils import Matrix, Vector  # noqa: E402
_spec = importlib.util.spec_from_file_location("model", os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles", "model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

# photo: (points that stand still, turned layers); a point: (place on the solved cube, pixel); a layer: (side, about how far
# clockwise, its points as they lay before the turn)
PHOTOS = {
    "solved-corner-white-blue-orange": ([
        ((1.5, 1.5, 1.5), (882, 962)), ((-1.5, 1.5, 1.5), (243, 408)), ((1.5, 1.5, -1.5), (1517, 405)), ((1.5, -1.5, 1.5), (850, 1395)),
        ((.5, 1.5, 1.5), (634, 738)), ((1.5, 1.5, .5), (1132, 732)), ((-.5, 1.5, 1.5), (424, 562)), ((1.5, 1.5, -.5), (1342, 556)),
        ((1.5, .5, 1.5), (868, 1142)), ((1.5, -.5, 1.5), (860, 1285))], []),
    "half-turned-blue": ([
        ((1.5, 1.5, .5), (922, 978)), ((1.5, 1.5, -1.5), (1397, 765)), ((-1.5, 1.5, -1.5), (937, 118)), ((-1.5, 1.5, .5), (458, 250)),
        ((.5, 1.5, -1.5), (1228, 535)), ((1.5, 1.5, -.5), (1165, 870))],
        [((0, 0, 1), -30, [((1.5, 1.5, 1.5), (452, 595)), ((-1.5, 1.5, 1.5), (76, 462)), ((1.5, 1.5, .5), (716, 505)), ((1.5, -1.5, 1.5), (625, 1468)),
                           ((1.5, -1.5, .5), (866, 1350)), ((1.5, .5, 1.5), (498, 893)), ((1.5, .5, .5), (756, 812)), ((.5, 1.5, 1.5), (297, 540))])]),
}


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
        for rx, ry in ((0.6, -0.7), (0.9, -0.7), (0.4, -0.4), (0.4, 0.5)):
            for rz in (0, 0.4, -0.4):
                x0 = [rx, ry, rz, 0, 0, -7, f] + [a for _, a, _ in turns]
                r = least_squares(lambda x: np.append((shot(x) - pix).ravel(), (x[6] - 1.3) * 3), x0, x_scale=[.1] * 3 + [1] * 4 + [30] * len(turns))
                if r.x[5] < 0 and (best is None or r.cost < best.cost):
                    best = r
    off = np.abs(shot(best.x) - pix)
    print(f"  off by {off.mean():.1f} pixels, at most {off.max():.1f}; focal {best.x[6]:.2f}; angles {best.x[7:].round(1)}", flush=True)
    return best.x


def beside(name, samples):
    points, turns = PHOTOS[name]
    photo = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB")
    x = solve(points, turns, photo.size)
    sc = C.B.scene(samples)
    C.cube(M.tiles(M.SOLVED), [(n, a) for (n, _, _), a in zip(turns, x[7:])])
    rot = Matrix(Rotation.from_rotvec(x[:3]).as_matrix().tolist())
    m = (C.B.TURN @ rot.transposed()).to_4x4()
    m.translation = C.B.TURN @ rot.transposed() @ -Vector(x[3:6])
    cam = C.B.camera(sc, *photo.size)
    cam.matrix_world = m
    cam.data.sensor_fit, cam.data.sensor_width, cam.data.lens = "HORIZONTAL", 36, x[6] * 1000 * 36 / photo.width
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    C.B.light(C.B.TURN @ rot.transposed() @ Vector((-4.5, 9, 13.5)), 1000, 7)
    sc.render.resolution_percentage = 63
    back = Image.new("RGBA", photo.size, "#d9d7d3")
    back.alpha_composite(C.B.render(sc).resize(photo.size, Image.LANCZOS))
    return photo, back.convert("RGB")


def main():
    opt = argparse.ArgumentParser()
    opt.add_argument("--samples", type=int, default=48)
    opt.add_argument("--out", default=os.path.join(HERE, "review", "look-sample.webp"))
    opt.add_argument("photos", nargs="*")
    opt = opt.parse_args()
    w, rows = 1000, []
    for name in opt.photos or PHOTOS:
        rows.append([i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in beside(name, opt.samples)])
    page = Image.new("RGB", (2 * w + 60, sum(r[0].height + 80 for r in rows) + 20), "white")
    d, y, font = ImageDraw.Draw(page), 0, ImageFont.load_default(34)
    for pair in rows:
        for t, im, x in (("Photo", pair[0], 20), ("Drawn, from the same place", pair[1], w + 40)):
            d.text((x, y + 44), t, font=font, fill="#1f1f1c", anchor="lm")
            page.paste(im, (x, y + 80))
        y += pair[0].height + 80
    os.makedirs(os.path.dirname(opt.out) or ".", exist_ok=True)
    page.save(opt.out, quality=88)
    print("wrote", opt.out, page.size)


if __name__ == "__main__":
    main()
