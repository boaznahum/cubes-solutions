"""One picture for Boaz's yes (#111): left his photo, right the drawn puzzle from the same camera.

    python3 tools/shengshou-five-axis-5x5/real3d_sample.py OUT.jpg
The camera comes from shape.py, which found it together with the shape.
"""
import math
import os
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

import real3d as R
from mathutils import Matrix, Vector  # noqa: E402 (it comes with Blender, after real3d)

CAMERA = (-3.764, 0.007, 0.027, 0.07, -0.075, 3.449, 0.938)
SHOWN = {"U": "D", "D": "U", "L": "R", "R": "L", "B": "B"}     # the photo has white on top, red left, green right

R.setup(600, 800, 64)
R.build({p: SHOWN[p[0]] for p in R.M.PLACES})
r = Vector(CAMERA[:3])
turn = Matrix.Rotation(r.length, 3, r)                          # the puzzle -> camera (x right, y down, z away)
axes = [turn.transposed() @ Vector(v) for v in ((1, 0, 0), (0, -1, 0), (0, 0, -1))]
cam = R.camera((1, 0, 0), (0, 0, 1), (0, 0, 0), 1)
cam.matrix_world = Matrix.Translation(-(turn.transposed() @ Vector(CAMERA[3:6]))) @ Matrix(axes).transposed().to_4x4()
cam.data.type, cam.data.sensor_fit, cam.data.sensor_width = "PERSP", "HORIZONTAL", 36
cam.data.lens = 36 * math.exp(CAMERA[6]) * 1000 / 1200
with tempfile.TemporaryDirectory() as tmp:
    R.draw(tmp + "/a.png")
    drawn = Image.open(tmp + "/a.png").convert("RGBA")
photo = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos", "solved-white-top-red-green.jpg"))
sheet = Image.new("RGB", (1220, 690), "white")
sheet.paste(photo.resize((600, 800), Image.LANCZOS).crop((0, 80, 600, 720)), (0, 50))
back = Image.new("RGB", (600, 800), "#cfcdd2")
back.paste(drawn, (0, 0), drawn)
sheet.paste(back.crop((0, 80, 600, 720)), (620, 50))
d = ImageDraw.Draw(sheet)
for x, t in ((300, "Your photo"), (920, "Drawn")):
    d.text((x, 25), t, "#1f1f1c", ImageFont.load_default(32), anchor="mm")
sheet.save(sys.argv[1], quality=92)
