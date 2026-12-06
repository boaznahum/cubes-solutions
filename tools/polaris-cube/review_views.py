"""Redraws the labelled pictures of the review with Boaz (December 2026), with
the same label names he saw (label_key.json). Output: out/review-*.png

Run:  python3 review_views.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "polaris-cube"))
from model import START                                      # noqa: E402
from render import draw                                      # noqa: E402


def tup(x):
    return tuple(tup(y) for y in x) if isinstance(x, list) else x


KEY = {name: tup(v) for name, v in json.load(open(os.path.join(HERE, "label_key.json"))).items()}
OUT = os.path.join(HERE, "out")
FRONT = dict(front="F", top="U", yaw=0, pitch=0, dist=6, zoom=0.27)          # yellow star facing, orange on top
ALONG = dict(front="F", top="U", yaw=-26.57, pitch=-24.1, dist=6, zoom=0.27)  # looking along the Right corner's cut
RIGHT = [("URF", "cw", "")]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    draw(START, os.path.join(OUT, "review-front.png"), size=1100, labels=True, key=KEY, axes=RIGHT, **FRONT)
    draw(START, os.path.join(OUT, "review-front-star-lifted.png"), size=1100, labels=True, key=KEY,
         lift="F", axes=RIGHT, **FRONT)
    draw(START, os.path.join(OUT, "review-along.png"), size=1300, labels=True, key=KEY, **ALONG)
    draw(START, os.path.join(OUT, "review-what-turns.png"), size=1100, labels=True, key=KEY,
         fade="URF", axes=RIGHT, **ALONG)
    print("wrote 4 pictures to", OUT)
