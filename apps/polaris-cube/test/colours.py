"""The colour in the middle of each star, Blender's picture against the app's, to fit the light in src/render.js: python3 colours.py STILLS_DIR LOOK.png
STILLS_DIR: from stills.py, all five; LOOK.png: from look.cjs with the same folder. Needs numpy, Pillow.
D, s: how much of the piece's own colour comes back, and how much white gloss lies on it, in linear light."""
import json
import os
import re
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../guides/polaris-cube"))
from model import AXIS  # noqa: E402
from render import camera  # noqa: E402

COLOURS = json.loads(re.search(r'"colours": (\{"U": \[.*?\]\})', open(os.path.join(HERE, "../src/guide.js")).read()).group(1))
BOX = 400                                  # look.cjs: one picture is so wide, ours are in the second row
SHOTS = {"solved": (0, -28, 24), "left": (3, 28, 24), "below": (4, -28, -24)}      # column in LOOK.png, yaw, pitch


def linear(c):
    c = np.asarray(c, float) / 255
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)


def middle(im, size, left, top, v):
    x, y = int(left + size / 2 + v[0] * size / 4.2), int(top + size / 2 - v[1] * size / 4.2)
    return im[y - 2:y + 3, x - 2:x + 3].mean((0, 1))


if __name__ == "__main__":
    stills, look = sys.argv[1], np.array(Image.open(sys.argv[2]).convert("RGB")).astype(float)
    for name, (column, yaw, pitch) in SHOTS.items():
        ref, cam = np.array(Image.open(os.path.join(stills, name + ".png")).convert("RGB")).astype(float), camera("F", "U", yaw, pitch)
        for face, axis in AXIS.items():
            v = cam @ np.array(axis, float)
            if v[2] < .05:
                continue
            both = middle(ref, len(ref), 0, 0, v), middle(look, BOX, BOX * column, BOX, v)
            fit = [np.linalg.lstsq(np.c_[linear(COLOURS[face]), np.ones(3)], linear(c), rcond=None)[0].round(3) for c in both]
            print(f"{name} {face}: Blender {both[0].round()} D, s {fit[0]}; the app {both[1].round()} D, s {fit[1]}")
