"""Two photos of the real puzzle beside our drawing (real3d.py) of the same state from the same side.

The camera and, for the photo in the middle of a turn, the angle of the turn are fitted to points read on the photo
(star tips, corner points; pixels below). The error it prints says how well the model's shape fits the puzzle.

    pip install bpy pillow numpy scipy
    python3 photo_match.py OUT.jpg ["NEW drawing"]    # about a minute; needs real3d.py (branch of the guide)
"""
import os
import sys
import tempfile

import bpy
import numpy as np
from mathutils import Matrix
from PIL import Image, ImageDraw, ImageFont
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import real3d as P  # noqa: E402

TO = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)       # model to Blender
face = lambda n: np.array(P.AXIS[n], float)  # noqa: E731
corner = lambda n: np.array(P.corner(n), float)  # noqa: E731
# photo, the part of it to show, (right, up, towards the eye), degrees all corners are twisted, turning corner or None, points
REST = ("start-cube-red-blue.jpg", (0, 150, 600, 720), "RFD", 0, None, [
    ("DLB", 282, 547), ("DLF", 107, 180), ("DRB", 544, 480), ("DRF", 377, 232), ("ULB", 127, 690)])
TURN = ("midturn-2-yellow-star-front.jpg", (60, 260, 800, 1040), "DRF", 60, "ULF", [
    ("F-R", 375, 437), ("F-U", 147, 630), ("F-L", 310, 900), ("F-D", 572, 713), ("DRF", 496, 297), ("DLF", 555, 1008),
    ("ULF", 97, 860), ("URF", 165, 392), ("D-F", 514, 535), ("D-L", 645, 840), ("D-B", 724, 690), ("DLB", 748, 905)])


def turned(v, m, axis, deg):
    """The matrix m, with the turn on top if the point v (after m) is on the turning side."""
    return P.spin(axis, deg) @ m if axis is not None and v @ axis > 0 else m


def rotation(w):
    a = np.linalg.norm(w)
    return np.eye(3) if a < 1e-9 else P.spin(w / a, np.degrees(a))


def fit(view, axis, points, size):
    """[rotation 3, scale, x, y, perspective, turn] and the error of each point in pixels."""
    base = np.array([face(n) for n in view])
    where = [face(n[0]) + P.TIP[0] * face(n[2]) if "-" in n else corner(n) for n, _, _ in points]
    solid = [turned_point(n) for n, _, _ in points]
    seen = np.array([[x, y] for _, x, y in points], float)

    def error(x):
        out = []
        for v, s in zip(where, solid):
            y = rotation(x[:3]) @ base @ turned(s, np.eye(3), axis, x[7]) @ v
            k = x[3] / (1 - y[2] * x[6])
            out.append((x[4] + k * y[0], x[5] - k * y[1]))
        return (np.array(out) - seen).ravel()
    rng, best = np.random.default_rng(1), None
    for _ in range(50):
        start = np.r_[rng.normal(0, 0.55, 3), size / 3.5, seen.mean(axis=0), 0.1, rng.uniform(-70, 70)]
        r = least_squares(error, start, bounds=([-9] * 3 + [50, 0, 0, 0, -120], [9] * 3 + [900, 1300, 1300, 0.35, 120]))
        best = r if best is None or r.cost < best.cost else best
    return best.x, np.linalg.norm(best.fun.reshape(-1, 2), axis=1)


def turned_point(name):
    return face(name[0]) if "-" in name else corner(name)


def draw(x, view, twist, axis, size, path):
    for q, o in P.build.pieces.items():
        m = np.eye(3) if q[0] == "star" else P.spin(q[1], twist)
        o.matrix_world = Matrix((TO @ turned(m @ P.MIDDLE[q], m, axis, x[7]) @ TO.T).tolist()).to_4x4()
    P.render(path, front=view[2], top=view[1], px=16, samples=1)          # the lights; the camera comes from the fit
    sc, (w, h) = bpy.context.scene, size
    r, c = rotation(x[:3]) @ np.array([face(n) for n in view]) @ TO.T, np.eye(4)
    c[:3, 0], c[:3, 1], c[:3, 2], c[:3, 3] = r[0], r[1], r[2], r[2] / x[6]
    cam = sc.camera
    cam.matrix_world, cam.data.type, cam.data.clip_start = Matrix(c.tolist()), "PERSP", 0.01
    cam.data.sensor_fit, cam.data.sensor_width, cam.data.lens = "HORIZONTAL", 36, 36 * x[3] / x[6] / w
    cam.data.shift_x, cam.data.shift_y = (w / 2 - x[4]) / w, (x[5] - h / 2) / w
    sc.render.resolution_x, sc.render.resolution_y, sc.cycles.samples = w, h, 64
    bpy.ops.render.render(write_still=True)


def main():
    P.build()
    sheet, font = Image.new("RGB", (1640, 1690), "white"), ImageFont.load_default(40)
    pen = ImageDraw.Draw(sheet)
    pen.text((410, 35), "The real puzzle", font=font, fill="#222", anchor="mm")
    pen.text((1230, 35), sys.argv[2] if len(sys.argv) > 2 else "Our drawing", font=font, fill="#222", anchor="mm")
    for row, (name, box, view, twist, turning, points) in enumerate((REST, TURN)):
        photo = Image.open(os.path.join(HERE, "photos", name)).convert("RGB")
        axis = corner(turning) if turning else None
        x, e = fit(view, axis, points, box[2] - box[0])
        print(name, "error in pixels", e.round(1).tolist(), "turn", round(x[7], 1) if turning else "none")
        with tempfile.TemporaryDirectory() as d:
            draw(x, view, twist, axis, photo.size, os.path.join(d, "x.png"))
            ours = Image.open(os.path.join(d, "x.png")).copy()
        back = Image.new("RGB", photo.size, "#F4F3F0")
        back.paste(ours, (0, 0), ours)
        for col, im in enumerate((photo, back)):
            sheet.paste(im.crop(box).resize((810, 800), Image.LANCZOS), (col * 830, 70 + row * 820))
    sheet.save(sys.argv[1], quality=88)


if __name__ == "__main__":
    main()
