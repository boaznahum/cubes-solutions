"""Straighten Boaz's two solved-face photos to squares, side by side, to measure the face.

Output: <out>/face-measure.jpg (default: the scratch folder given as the first argument).
The corners of each face were read by eye on a grid. Used on 2026-12-26 to replace the
"pinwheel" face drawing: both photos, once square, show a mirror-symmetric face.
"""
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(HERE, "photos")

# Face corners in each photo: top-left, top-right, bottom-right, bottom-left.
FACES = {
    "face-solved-yellow.jpg": [(250, 102), (663, 357), (420, 795), (2, 525)],
    "face-solved-white-straight.jpg": [(85, 292), (790, 285), (800, 1000), (92, 1000)],
}


def square(img, quad, n=600):
    dst = [(0, 0), (n, 0), (n, n), (0, n)]
    a, b = [], []
    for (x, y), (u, v) in zip(quad, dst):
        a.append([u, v, 1, 0, 0, 0, -x * u, -x * v]); b.append(x)
        a.append([0, 0, 0, u, v, 1, -y * u, -y * v]); b.append(y)
    c = np.linalg.solve(np.array(a, float), np.array(b, float))
    return img.transform((n, n), Image.PERSPECTIVE, tuple(c), Image.BICUBIC)


def main(out):
    ims = [square(Image.open(os.path.join(PHOTOS, f)).convert("RGB"), q) for f, q in FACES.items()]
    sheet = Image.new("RGB", (1220, 600), "white")
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 620, 0))
    path = os.path.join(out, "face-measure.jpg")
    sheet.save(path, quality=88)
    print("wrote", path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
