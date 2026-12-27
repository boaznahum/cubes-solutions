"""Where the numbers of look.json come from, and a check of them (#170).

    pip install bpy pillow numpy scipy scikit-image opencv-python-headless
    python3 -B tools/2x2/look_measure.py OUTDIR

Writes OUTDIR/rect.png: the middle of the side on three photos, pulled straight; 2 pixels are 1/500 of a piece's side, so
the round, the gap and the screw can be measured on it. Prints how far the drawn piece goes, how well the camera of
look_sample.py fits the photos, and how long each part takes.
"""
import os
import sys
import time

OUT = sys.argv.pop(1) if len(sys.argv) == 2 else sys.exit(__doc__)
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
import look_sample as S  # noqa: E402

PHOTOS = os.path.join(S.HERE, "photos")
SIDES = {"solved-red": [(509, 367), (1333, 370), (1331, 1196), (497, 1187)],         # its four corners, read off by eye
         "solved-white": [(203, 124), (1160, 180), (1114, 1122), (160, 1077)],
         "scrambled-face-1": [(377, 297), (1263, 300), (1270, 1194), (366, 1194)]}


def timed(name, fn, *a):
    t = time.time()
    r = fn(*a)
    print(f"{name}: {time.time() - t:.1f} s", flush=True)
    return r


def main():
    os.makedirs(OUT, exist_ok=True)
    row = []
    for name, side in SIDES.items():
        h = cv2.getPerspectiveTransform(np.float32(side), np.float32([[0, 0], [1000, 0], [1000, 1000], [0, 1000]]))
        flat = cv2.warpPerspective(cv2.imread(os.path.join(PHOTOS, name + ".jpg")), h, (1000, 1000))
        row.append(cv2.resize(flat[330:670, 330:670], (680, 680)))
    cv2.imwrite(os.path.join(OUT, "rect.png"), np.hstack(row))
    for name, points in S.POINTS.items():
        size = Image.open(os.path.join(PHOTOS, name + ".jpg")).size
        timed(name, S.solve, points, size, S.D if name.startswith("turning") else None)
    v = timed("the net of a piece", S.C.net)[0]
    lo, hi = v.min(), v.max()
    print(f"a piece goes from {lo:.4f} to {hi:.4f}; it should be {S.C.GAP / 2:.4f} to 1")
    assert abs(lo - S.C.GAP / 2) < 1e-3 and abs(hi - 1) < 1e-3
    S.C.scene(1)
    timed("a whole cube", S.C.cube, S.SOLVED)


if __name__ == "__main__":
    main()
