"""In which colours does the drawn cube come out? For FLAT in real3d_guide.py, the colours of the flat hidden sides.

    python3 -B tools/bandaged-3x3-tiles/flat_colours.py        after a change of the colours in look.json or of the light
"""
import collections
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cube3d as C  # noqa: E402

for three in (("white", "blue", "orange"), ("yellow", "red", "green"), ("grey",) * 3):
    sc = C.B.scene(12)
    tiles = []
    for i in range(3):                                  # each side that shows has all three colours
        n = tuple(int(k == i) for k in range(3))
        j = (i + 1) % 3
        tiles += [(c, n, (tuple(1 if k == i else at if k == j else 0 for k in range(3)),)) for c, at in zip(three, (-1, 0, 1))]
    C.cube(tiles)
    C.B.guide_view(sc, 2 * 3.12 / math.sqrt(1.5), 310, 356)
    a = np.array(C.B.render(sc).convert("RGB")) // 8 * 8 + 4
    light = a[a.max(2) > 120]                           # without the black pieces
    print(three, " ".join("#%02x%02x%02x x%d" % (*map(int, k), v) for k, v in collections.Counter(map(tuple, light)).most_common(9)), flush=True)
