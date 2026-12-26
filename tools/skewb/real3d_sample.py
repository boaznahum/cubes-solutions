"""One picture for Boaz's yes (#130): left his photos, right the drawn Skewb from the same side; above solved, below
half turned. Only the photos' cameras are here; the Skewb itself is real3d.py.

    python3 tools/skewb/real3d_sample.py OUT.jpg [--samples N]

The cameras were found from six corners marked in each photo (least squares, off by at most 13 of 1512 pixels); P is
the turn of the photo's Skewb (x right, y up, z front) as a rotation vector, its place, and the focal length.
"""
import math
import os
import sys
import tempfile

import bpy
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import real3d as R

M = R.M
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1512, 2016                                       # the photos
SHOTS = [  # photo, camera, what the photo's right, up and front are in the guide's hold, turned corner (photo's axes), angle
    ("solved-orange-front-green-top", (-2.6707, 0.0887, -0.1501, -0.1636, -0.2887, 11.4183, 1.7362), (M.U, M.B, M.L_), None, 0),
    ("half-turned-white-front", (-2.4019, 0.0855, 0.1094, 0.0959, 0.3539, 7.7799, 1.2086), (M.L_, M.B, M.D), (1, 1, -1), 1.3174)]


def shot(path, cam_p, hold, corner, angle, samples):
    # The photo's own hold: every place of the solved Skewb gets the colour of the face that the photo shows there.
    look = {}
    for piece, n in M.PLACES:
        ax = next(i for i in range(3) if n[i])
        look[piece, n] = tuple(n[ax] * c for c in hold[ax])
    R.setup(W // 2, H // 2, samples)
    R.build(look, corner=corner, angle=angle)
    r = Vector(cam_p[:3])
    turn = Matrix.Rotation(r.length, 3, r)              # photo's Skewb -> camera (x right, y down, z away)
    at = -(turn.transposed() @ Vector(cam_p[3:6]))
    cam = R.camera()
    axes = [turn.transposed() @ Vector(v) for v in ((1, 0, 0), (0, -1, 0), (0, 0, -1))]
    cam.matrix_world = Matrix.Translation(R.turned(at)) @ Matrix([R.turned(a) for a in axes]).transposed().to_4x4()
    cam.data.sensor_fit, cam.data.sensor_width = "HORIZONTAL", 36
    cam.data.lens = 36 * math.exp(cam_p[6]) * 1000 / W
    R.draw(path)


def main():
    out = sys.argv[1]
    samples = int(sys.argv[sys.argv.index("--samples") + 1]) if "--samples" in sys.argv else 64
    w, h, top = 756, 900, 60
    sheet = Image.new("RGB", (2 * w + 20, top + 2 * h + 20), "white")
    d = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(34)
    d.text((w / 2, 30), "Photo", "#1f1f1c", font, anchor="mm")
    d.text((w + 20 + w / 2, 30), "Drawn", "#1f1f1c", font, anchor="mm")
    for k, (name, cam_p, hold, corner, angle) in enumerate(SHOTS):
        photo = Image.open(os.path.join(HERE, "photos", name + ".jpg")).convert("RGB").resize((w, H // 2), Image.LANCZOS)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "a.png")
            shot(path, cam_p, hold, corner, angle, samples)
            cube = Image.open(path).convert("RGBA")
        y0 = 0 if k == 0 else H // 2 - h               # the part of the photo with the Skewb
        back = Image.new("RGB", (w, H // 2), "#d9d7d2")
        soft = Image.new("L", back.size, 0)
        a = cube.getchannel("A")
        soft.paste(130, (0, 14), a)
        back.paste("#8d8a84", (0, 0), soft.filter(ImageFilter.GaussianBlur(16)))
        back.paste(cube, (0, 0), cube)
        y = top + k * (h + 20)
        sheet.paste(photo.crop((0, y0, w, y0 + h)), (0, y))
        sheet.paste(back.crop((0, y0, w, y0 + h)), (w + 20, y))
    sheet.save(out, quality=92)


if __name__ == "__main__":
    main()
