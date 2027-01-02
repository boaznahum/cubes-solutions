"""Where the numbers of guides/bandaged-3x3-tiles/look.json come from, and a check of them (#242).

    pip install numpy opencv-python-headless
    python3 -B tools/bandaged-3x3-tiles/look_measure.py          some seconds

A long tile is exactly one piece longer than a square one is wide, so each photo of a side from straight above has its own
measure: piece = length - width of a long tile. All numbers are in pieces.
"""
import json
import os

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles", "look.json")
SIDES = {"green": 3, "blue": 4, "red": 2, "yellow": 3, "orange-near": 4}        # photo: its long tiles; white is too near the paper


def corners(pts):
    """The four corners of a tile if it had sharp ones: a line along the middle of each side, and where they meet."""
    box = cv2.boxPoints(cv2.minAreaRect(pts.astype(np.float32))).astype(float)
    lines = []
    for i in range(4):
        a, d = box[i], box[(i + 1) % 4] - box[i]
        long = np.hypot(*d)
        d /= long
        t, off = (pts - a) @ d, np.abs((pts - a) @ (-d[1], d[0]))
        on = pts[(t > 0.2 * long) & (t < 0.8 * long) & (off < 0.12 * 300)]
        vx, vy, x, y = cv2.fitLine(on.astype(np.float32), cv2.DIST_L1, 0, 0.01, 0.01).ravel()
        lines.append(np.cross((x, y, 1), (x + vx, y + vy, 1)))
    meet = [np.cross(lines[i - 1], lines[i]) for i in range(4)]
    return np.array([m[:2] / m[2] for m in meet])


def tiles(name):
    im = cv2.imread(os.path.join(HERE, "photos", f"solved-{name}.jpg"))
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
    mid = {"green": 60, "blue": 107, "red": 178, "yellow": 31, "orange-near": 9}[name]
    off = np.abs((hsv[..., 0] - mid + 90) % 180 - 90)
    m = ((off < 9) & (hsv[..., 1] > 120) & (hsv[..., 2] > 70)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9)))
    out = []
    for c in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) < 20000:
            continue
        q = corners(c[:, 0].astype(float))
        a, b = (np.hypot(*((q[i] + q[i + 1] - q[(i + 2) % 4] - q[(i + 3) % 4]) / 2)) for i in (0, 1))
        cut = 1 - cv2.contourArea(c) / cv2.contourArea(q.astype(np.float32))    # a corner rounded by r takes (1 - pi/4) r^2 away
        inside = np.zeros(m.shape, np.uint8)
        cv2.drawContours(inside, [c], -1, 255, -1)
        colour = np.median(im[cv2.erode(inside, np.ones((25, 25))) > 0], 0)[::-1]
        out.append((min(a, b), max(a, b), np.sqrt(max(0, cut * a * b / (4 - np.pi))), colour))
    return im, out


def main():
    look = json.load(open(FILE)) if os.path.exists(FILE) else None
    widths, rounds = [], []
    for name, longs in SIDES.items():
        im, ts = tiles(name)
        lo = [t for t in ts if t[1] > 1.6 * t[0]]
        assert len(ts) == 9 - longs and len(lo) == longs, (name, len(ts), len(lo))
        piece = np.median([b - a for a, b, *_ in lo])
        w, r = np.median([t[0] for t in ts]) / piece, np.median([t[2] for t in ts]) / piece
        widths.append(w)
        rounds.append(r)
        print(f"{name}: a piece is {piece:.0f} pixels; a tile {w:.3f} wide, corners rounded by {r:.3f}; colour {'#%02x%02x%02x' % tuple(int(c) for c in np.median([t[3] for t in ts], 0))}")
    w, r = np.median(widths), np.median(rounds)
    print(f"all: width {w:.3f}, corners {r:.3f}")
    if look:
        assert abs(look["tile"]["width"] - w) < 0.012 and abs(look["tile"]["corner"] - r) < 0.02, "look.json says something else"
        print("look.json agrees")


main()
