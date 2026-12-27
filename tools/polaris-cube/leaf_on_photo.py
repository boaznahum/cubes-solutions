"""The leaf laid over the straight photo of the solved white face: left the leaf of real3d.py until 2026-12-26 (red),
right the leaf measured on the photo (green). The leaf is wider and blunt, and lies along the star.

    python3 tools/polaris-cube/leaf_on_photo.py OUT.jpg
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_measure import FACES, PHOTOS, square  # noqa: E402

N, NAME = 900, "face-solved-white-straight.jpg"
# on the face with its middle at (0, 0) and half edge 1: x towards the edge the leaf lies on, y along that edge
OLD = [(1, 0.386), (0.45, 0.28), (1, 0.05)]
NEW = [(1, 0.39), (0.43, 0.283), (0.43, 0.19), (1, 0.02)]

face = square(Image.open(os.path.join(PHOTOS, NAME)).convert("RGB"), FACES[NAME], N)
sheet = Image.new("RGB", (2 * N + 20, N), "white")
for i, (leaf, colour) in enumerate(((OLD, (225, 0, 0)), (NEW, (0, 140, 0)))):
    im = face.copy()
    d = ImageDraw.Draw(im)
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        for swap in (False, True):
            pts = [(y, x) if swap else (x, y) for x, y in leaf]
            pts = [(N / 2 * (1 + sx * x), N / 2 * (1 - sy * y)) for x, y in pts]
            d.line(pts + pts[:1], fill=colour, width=4)
    sheet.paste(im, (i * (N + 20), 0))
sheet.save(sys.argv[1], quality=88)
