"""The whole face, measured on the straight photo of the solved white face: star, corner and leaf with their round tips.

All sides run to one point, TIP = (0.25, 0.25): both sides of a corner, and both sides of a leaf. The real tips are
rounded before it, and a small pocket stays there. The star of the puzzle in the photo stands turned by about a degree.

    python3 tools/polaris-cube/star_leaf_measure.py OUT.jpg
"""
import math
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_measure import FACES, PHOTOS, square  # noqa: E402

N, NAME = 1300, "face-solved-white-straight.jpg"
# outlines on the face, middle (0, 0), half edge 1: (x, y, how far the rounding starts from the point)
TIP = 0.25
STAR = [(0.98, 0, 0.14), (0.25, 0.25, 0.13)]      # a tip and an inner bend, to the outer edge of the soft rim; straight sides
CORNER = [(1, 1, 0), (1, 0.4, 0), (TIP, TIP, 0.15), (0.4, 1, 0)]
LEAF = [(1, 0.39, 0), (0.43, 0.28, 0.045), (0.43, 0.195, 0.045), (1, 0.02, 0)]


def rounded(pts):
    out = []
    for i, (x, y, r) in enumerate(pts):
        if not r:
            out.append((x, y))
            continue
        ends = []
        for u, w, _ in (pts[i - 1], pts[(i + 1) % len(pts)]):
            k = r / math.hypot(u - x, w - y)
            ends.append((x + k * (u - x), y + k * (w - y)))
        (a, b), (c, d) = ends
        out += [((1 - t) ** 2 * a + 2 * t * (1 - t) * x + t * t * c, (1 - t) ** 2 * b + 2 * t * (1 - t) * y + t * t * d)
                for t in (j / 12 for j in range(13))]
    return out


def main(path):
    face = square(Image.open(os.path.join(PHOTOS, NAME)).convert("RGB"), FACES[NAME], N)
    im = face.copy()
    d = ImageDraw.Draw(im)

    def line(pts, colour):
        pts = [(N / 2 * (1 + x), N / 2 * (1 - y)) for x, y in pts]
        d.line(pts + pts[:1], fill=colour, width=3)
    (a, _, r), (b, _, s) = STAR
    star = [q for u, v in ((1, 0), (0, 1), (-1, 0), (0, -1))
            for q in ((a * u, a * v, r), (b * (u - v), b * (v + u), s))]
    c, e = math.cos(math.radians(1.1)), math.sin(math.radians(1.1))
    line([(c * x - e * y, e * x + c * y) for x, y in rounded(star)], (225, 0, 0))
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        line([(sx * x, sy * y) for x, y in rounded(CORNER)], (0, 70, 230))
        line([(sx * x, sy * y) for x, y in rounded(LEAF)], (0, 140, 0))
        line([(sx * y, sy * x) for x, y in rounded(LEAF)], (0, 140, 0))
    sheet = Image.new("RGB", (2 * N + 20, N), "white")
    sheet.paste(face, (0, 0))
    sheet.paste(im, (N + 20, 0))
    sheet.save(path, quality=88)


if __name__ == "__main__":
    main(sys.argv[1])
