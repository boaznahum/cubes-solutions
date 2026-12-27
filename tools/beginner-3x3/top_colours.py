"""The colours that the drawn cubes come out in on the top (#185): for G.HEX in real3d_guide.py, so that the flat views from
above have the same ones. Run it after a change of the colours or lights: python3 -B tools/beginner-3x3/top_colours.py (half a minute)."""
import numpy as np

import cube3d as C

for some in (("yellow", "white", "blue"), ("green", "red", "orange"), ("grey",) * 3):
    sc = C.B.scene(16)
    C.cube({p: {n: some[p[0] + 1] for n in [tuple(p[i] if i == k else 0 for i in range(3)) for k in range(3) if p[k]]} for p in C.PIECES})
    C.B.guide_view(sc, 5, 600, 600)
    img = np.array(C.B.render(sc).convert("RGB"))
    for x, name in zip((-1, 0, 1), some):
        z = 1                                   # the front row of the top; 5 wide is 600 pixels, seen along (1, 1, 1)
        px, py = (x - z) / 2 ** 0.5, (1.5 * 2 - x - z) / 6 ** 0.5
        i, j = round(300 + px * 120), round(300 - py * 120)
        print(name, "#%02x%02x%02x" % tuple(int(v) for v in np.median(img[j - 6:j + 7, i - 6:i + 7].reshape(-1, 3), 0)), flush=True)
