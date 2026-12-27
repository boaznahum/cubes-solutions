"""How far are the pictures of two folders apart? For every picture that is in both.

    python3 compare.py OLD NEW

Prints the largest and the mean difference (of 255) for each picture, over red, green, blue and alpha.
The mean is over the puzzle only, so that the empty background doesn't make it look better."""
import os
import sys

import numpy as np
from PIL import Image

old, new = sys.argv[1:3]
names = sorted(n for n in set(os.listdir(old)) & set(os.listdir(new)) if n.endswith(".png"))
assert names, "no picture is in both folders"
worst, means = 0, []
for name in names:
    a, b = (np.asarray(Image.open(os.path.join(f, name)).convert("RGBA")).astype(int) for f in (old, new))
    assert a.shape == b.shape, f"{name}: {a.shape} and {b.shape}"
    d = abs(a - b)
    puzzle = (a[..., 3] > 0) | (b[..., 3] > 0)
    mean = d[puzzle].mean()
    print(f"{name}: largest {d.max()}, mean {mean:.3f}, pixels with more than 10: {(d.max(axis=2) > 10).sum()}")
    worst, means = max(worst, d.max()), means + [mean]
print(f"{len(names)} pictures: largest {worst}, mean {np.mean(means):.3f}, worst mean {max(means):.3f}")
