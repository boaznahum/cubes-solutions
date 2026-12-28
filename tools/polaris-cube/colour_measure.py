"""The colours of the lit faces: the photo beside our drawing, by hue, for matching real3d.py's colours and light.

    python3 colour_measure.py SHEET.jpg       # a sheet of still_match.py: photo on the left, drawing on the right
    python3 colour_measure.py PHOTO.jpg ...   # photos alone
Prints, for red, orange, yellow, green and blue, the median colour of the brightest third of the pixels of that hue.
"""
import colorsys
import sys

import numpy as np
from PIL import Image

HUES = {"red": 355, "orange": 18, "yellow": 50, "green": 110, "blue": 212}


def measure(im):
    a = np.asarray(im.convert("RGB"), float).reshape(-1, 3) / 255
    hsv = np.array([colorsys.rgb_to_hsv(*p) for p in a[::7]])
    rgb = a[::7]
    out = {}
    for name, h in HUES.items():
        d = np.abs(((hsv[:, 0] * 360 - h) + 180) % 360 - 180)
        keep = (d < 14) & (hsv[:, 1] > 0.45) & (hsv[:, 2] > 0.3)
        if keep.sum() < 200:
            continue
        v = hsv[keep, 2]
        top = rgb[keep][v >= np.quantile(v, 2 / 3)]
        out[name] = tuple(int(x) for x in np.median(top, axis=0) * 255)
    return out


if __name__ == "__main__":
    for path in sys.argv[1:]:
        im = Image.open(path)
        if im.width == 1640:                                   # a sheet: two columns
            for col, label in ((0, "photo"), (830, "ours")):
                print(path, label, measure(im.crop((col, 70, col + 810, 1690))))
        else:
            print(path, measure(im))
