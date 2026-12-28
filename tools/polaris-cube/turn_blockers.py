"""Which corners block a turn around the Right corner (URF), when all are in the cube shape, and which way a corner can
be half twisted to clear the cut. For anything that shows a turn from the solved cube (a clip, a picture, the app).

For each corner: how far its piece reaches over the cut (0 = clear), in the cube shape, after a half twist, and with the
star's inner corner as in render.py (0.25) and as measured on the straight photos (0.28).

    python3 tools/polaris-cube/turn_blockers.py            (needs numpy and Pillow, for render.py)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/polaris-cube"))
from model import CORNERS, cname, corner, faces_of  # noqa: E402
import render as R  # noqa: E402

RIGHT = corner("URF")


def over(p, deg, v_in):
    """How far corner p (without its leaves), twisted by deg, reaches over the cut of the Right corner."""
    side, M, worst = (1 if np.dot(p, RIGHT) > 0 else -1), R._spin(p, deg), 0
    for n in faces_of(p):
        a, b = [R._v(*f) for f in faces_of(p) if f != n]
        n = R._v(*n)
        for q in (R._v(*p), n + a + (1 - R.CUT) * b, n + b + (1 - R.CUT) * a, n + v_in * (a + b)):
            worst = max(worst, -side * np.dot(M @ q, RIGHT) / np.sqrt(3))
    return worst


if __name__ == "__main__":
    print("corner   cube shape   half twist +60   half twist -60   +60 with 0.28   (reach over the cut; half edge = 1)")
    blocking = []
    for p in CORNERS:
        row = [over(p, 0, .25), over(p, 60, .25), over(p, -60, .25), over(p, 60, .28)]
        if row[0] > 1e-9:
            blocking.append(cname(p))
        print(f"{cname(p):7}" + "".join(f"{x:14.3f}" for x in row))
    print("block the turn in the cube shape:", ", ".join(blocking))
