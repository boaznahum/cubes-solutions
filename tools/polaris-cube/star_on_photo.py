"""Two shapes of the star laid over the straight photo of the solved white face, to choose between them (2026-12-26):
red = straight sides from (0.90, 0) to (0.27, 0.27), as in video/standin.py; blue = a round cone of 33.2 degrees.

    python3 tools/polaris-cube/star_on_photo.py OUT.png [colour]       (the photos: photos/face-solved-COLOUR-straight.jpg)

The face's corners are read by eye, for white in face_measure.py: another colour needs its own line in FACES there.
"""
import math
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_measure import FACES, PHOTOS, square  # noqa: E402

out, colour = sys.argv[1], (sys.argv[2:] or ["white"])[0]
name = f"face-solved-{colour}-straight.jpg"
N = 1200
img = square(Image.open(os.path.join(PHOTOS, name)).convert("RGB"), FACES[name], N)
d = ImageDraw.Draw(img)
at = lambda x, y: (N / 2 * (1 + x), N / 2 * (1 - y))
c = math.cos(math.radians(33.2)) ** 2 * 3
cone = []
for i in range(201):                           # (x + y + 1)^2 = c (x^2 + y^2 + 1), solved for y
    x = i / 200
    a, b, e = 1 - c, 2 * (x + 1), (x + 1) ** 2 - c * (x * x + 1)
    q = b * b - 4 * a * e
    if q >= 0:
        cone += [(x, y) for y in ((-b + math.sqrt(q)) / (2 * a),) if 0 <= y <= 1]
for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    d.line([at(sx * x, sy * y) for x, y in ((.9, 0), (.27, .27), (0, .9))], fill=(230, 0, 0), width=3)
    d.line([at(sx * x, sy * y) for x, y in cone], fill=(0, 60, 255), width=3)
img.save(out)
