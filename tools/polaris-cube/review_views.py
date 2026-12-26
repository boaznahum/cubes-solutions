"""Redraws the labelled pictures of the review with Boaz (December 2026), with
the same label names he saw (label_key.json). Output: out/review-*.png, and
out/10- to 15-*.jpg: the pictures sent to Boaz on 2026-12-17 (one leaf, one
corner, the star, a turn in stages, the proposed turn picture, Right down).

Run:  python3 review_views.py
      python3 review_views.py 2026-12-26     # only out/16-white-down.jpg (Step 1: right, and one click off)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "polaris-cube"))
from model import START, run                                 # noqa: E402
from render import draw                                      # noqa: E402


def tup(x):
    return tuple(tup(y) for y in x) if isinstance(x, list) else x


KEY = {name: tup(v) for name, v in json.load(open(os.path.join(HERE, "label_key.json"))).items()}
OUT = os.path.join(HERE, "out")
FRONT = dict(front="F", top="U", yaw=0, pitch=0, dist=6, zoom=0.27)          # yellow star facing, orange on top
ALONG = dict(front="F", top="U", yaw=-26.57, pitch=-24.1, dist=6, zoom=0.27)  # looking along the Right corner's cut
RIGHT = [("URF", "cw", "")]

def strip(frames, out, width, titles=None, gap=20, top=0):
    """Paste PIL frames side by side (or 2x2 when `width` is 2), with titles."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    w, h = frames[0].size
    cols = width
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols - 1) * gap, rows * (h + top)), (251, 250, 247))
    for i, im in enumerate(frames):
        x, y = (i % cols) * (w + gap), (i // cols) * (h + top)
        sheet.paste(im.convert("RGB"), (x, y + top))
        if titles:
            ImageDraw.Draw(sheet).text((x + 20, y + 12), titles[i], fill=(30, 30, 30), font=font)
    sheet.save(out, quality=88)


def review_2026_12_17():
    j = lambda name: os.path.join(OUT, name)                # noqa: E731
    draw(START, j("10-one-leaf.jpg"), size=1100, labels=["15", "20", "Z", "AC", "b", "d", "18", "22", "27"],
         key=KEY, marks=[(("leaf", "DLF", "F"), "")], **ALONG)
    draw(START, j("11-one-corner.jpg"), size=1100,
         labels=["18", "22", "14", "24", "AF", "AC", "b", "V", "AB", "AG", "AH", "27"],
         key=KEY, marks=[(("corner", "DLF"), "")], **ALONG)
    draw(START, j("12-the-star.jpg"), size=1100, labels=["27", "e", "m", "s", "f", "b", "Z", "n", "k", "g"],
         key=KEY, marks=[(("star", "F"), "")], **ALONG)
    strip([draw(START, None, size=700, turning=("URF", a), axes=RIGHT, **ALONG) for a in (0, 30, 60, 90)],
          j("13-right-corner-turn-stages.jpg"), 2, [f"{a}°" for a in (0, 30, 60, 90)], gap=0)
    strip([draw(START, None, size=700, fade="URF", axes=RIGHT, **ALONG),
           draw(START, None, size=700, turning=("URF", 45), axes=RIGHT, **ALONG)],
          j("14-proposed-turn-picture.jpg"), 2)
    v = dict(ALONG, zoom=0.22, axes=[("URF", "ccw", "")])
    strip([draw(START, None, size=600, **v), draw(START, None, size=600, turning=("URF", -45), **v),
           draw(run("URF'"), None, size=600, **v)],
          j("15-right-down.jpg"), 3, ["Before", "Part way", "After Right down"], top=60)


def review_2026_12_26():
    """Step 1: what "white down" looks like in the turning position. The corner at the bottom front right, seen
    from below: right (its white part lies against the bottom star), and the same corner one click off."""
    from model import whole
    j = lambda name: os.path.join(OUT, name)                # noqa: E731
    white_down = whole(START, lambda v: (v[0], v[2], -v[1]))  # white (B) to the bottom, yellow on top
    below = dict(front="D", top="F", yaw=-20, pitch=18, zoom=0.24)        # the bottom turned to you, front on top
    strip([draw(white_down, None, size=650, marks=[(("corner", "DRF"), "")], **below),
           draw(run("drf", white_down), None, size=650, marks=[(("corner", "DRF"), "")], **below)],
          j("16-white-down.jpg"), 2, ["Right: white on the bottom star", "One click off"], top=60)


if __name__ == "__main__":
    if sys.argv[1:] == ["2026-12-26"]:
        os.makedirs(OUT, exist_ok=True)
        review_2026_12_26()
        sys.exit()
    os.makedirs(OUT, exist_ok=True)
    draw(START, os.path.join(OUT, "review-front.png"), size=1100, labels=True, key=KEY, axes=RIGHT, **FRONT)
    draw(START, os.path.join(OUT, "review-front-star-lifted.png"), size=1100, labels=True, key=KEY,
         lift="F", axes=RIGHT, **FRONT)
    draw(START, os.path.join(OUT, "review-along.png"), size=1300, labels=True, key=KEY, **ALONG)
    draw(START, os.path.join(OUT, "review-what-turns.png"), size=1100, labels=True, key=KEY,
         fade="URF", axes=RIGHT, **ALONG)
    review_2026_12_17()
    print("wrote 10 pictures to", OUT)
