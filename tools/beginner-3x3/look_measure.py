"""Where the numbers of look.json come from, and a check of them (#185).

    pip install numpy scipy opencv-python-headless
    python3 -B tools/beginner-3x3/look_measure.py [OUTDIR]

Pulls the solved sides straight (400 pixels a piece; OUTDIR/NAME.png, to look at), reads the end of the four edge pieces
and the cut corners of the centre, and fits the bow, the round and the circle. A few seconds.
"""
import json
import os
import sys

import cv2
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
LOOK = json.load(open(os.path.join(HERE, "..", "..", "guides", "beginner-3x3", "look.json")))
U = np.linspace(-0.46, 0.46, 47)


def straight(name):
    im = cv2.imread(os.path.join(HERE, "photos", name + ".jpg"))
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 1] > 110) & (hsv[..., 2] > 60)).astype(np.uint8) * 255
    for op in (cv2.MORPH_CLOSE, cv2.MORPH_OPEN):
        m = cv2.morphologyEx(m, op, np.ones((61, 61)))
    c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
    q = cv2.approxPolyDP(cv2.convexHull(c), 40, True).reshape(-1, 2).astype(float)
    assert len(q) == 4, name
    q = q[np.argsort(np.arctan2(*(q - q.mean(0)).T[::-1]))]
    h = cv2.getPerspectiveTransform(np.float32(q), np.float32([[0, 0], [1200, 0], [1200, 1200], [0, 1200]]))
    return cv2.warpPerspective(im, h, (1200, 1200))


def read(face):
    """The end of an edge piece (how far it lies back from its furthest point), and how far the centre goes at 30 to 45 degrees."""
    f, ends, cut = face.max(2).astype(float), [], []
    for k in range(4):
        g = np.rot90(f, k)
        dark = (np.median(g[150:350, 450:750]) + np.median(g[405:425, 400:415])) / 2
        a, b = 360 + np.argmin(g[100:250, 360:430].mean(0)), 770 + np.argmin(g[100:250, 770:840].mean(0))
        ends.append([(200 + np.argmax(g[200:440, round((a + b) / 2 + u * (b - a))] < dark)) / (b - a) for u in U])
        for deg in (30, 35, 40, 45):
            for s in (1, -1):
                t = np.arange(0.4, 0.75, 0.002)
                line = g[np.round(600 - 400 * t * np.cos(np.radians(deg))).astype(int), np.round(600 + 400 * s * t * np.sin(np.radians(deg))).astype(int)]
                cut.append(t[np.argmax(line < dark)])
    e = np.median(ends, 0)
    e = (e + e[::-1]) / 2
    return e.max() - e, np.median(cut)


def end(x):
    bow, r = x
    xc, u = 0.5 - r, abs(U)
    low = bow - np.sqrt((bow - r) ** 2 - xc ** 2)
    return np.where(u < xc * bow / (bow - r), bow - np.sqrt(bow ** 2 - u ** 2), low - np.sqrt(np.maximum(r ** 2 - (u - xc) ** 2, 0)))


ends, cuts = [], []
for name in ("green", "yellow", "blue", "orange", "red"):          # the white one: too near the colour of the table
    face = straight("solved-" + name)
    if len(sys.argv) > 1:
        os.makedirs(sys.argv[1], exist_ok=True)
        cv2.imwrite(os.path.join(sys.argv[1], name + ".png"), face)
    e, c = read(face)
    fit = least_squares(lambda x: end(x) - e, (1, 0.2))
    ends.append(fit.x)
    cuts.append(c)
    print(f"{name}: bow {fit.x[0]:.3f}, round {fit.x[1]:.3f}, off by at most {abs(fit.fun).max():.3f}; circle of the centre {c:.3f}")
(bow, r), circle = np.mean(ends, 0), np.mean(cuts)
print(f"all: bow {bow:.3f}, round {r:.3f}, circle {circle:.3f}")
want = LOOK["edge_piece"]["bow"], LOOK["edge_piece"]["round"], LOOK["centre"]["circle"]
assert abs(end((bow, r)) - end(want[:2])).max() < 0.005 and abs(circle - want[2]) < 0.005, "look.json says something else"
print("look.json agrees")
