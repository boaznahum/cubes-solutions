"""YouTube thumbnails (1280 x 720) of the 2x2x3 videos: the cube before and after each step, with a few big words.

    python3 thumb.py thumbnails          # all five: 0 full video, 1 story, 2 to 4 the steps; then python3 tools/thumb_he.py 2x2x3

The look is that of the 2x2's and the 3x3's. Drafts: the cubes are drawn; the realistic ones come with the films (line 21 of the plan).
"""
import os
import sys

from PIL import Image, ImageDraw

import make as K
import logo_on

# file, label, words under it, before, after (a cube as for make.py's "show" @ which pieces are in colour)
LIST = {"0": ("full-video", "FULL VIDEO", "Every step, slowly", "solve@all", "solve_step3@all"),
        "1": ("story", "THE STORY", "All the steps in 2.5 minutes", "solve@all", "solve_step3@all"),
        "2": ("step1", "STEP 1", "White on top", "solve@step1", "solve_step1@step1"),
        "3": ("step2", "STEP 2", "The corners in order", "solve_step1 z2@step2b", "solve_step2b@step2b"),
        "4": ("step3", "STEP 3", "The middle layer", "solve_step2b@step3", "solve_step3@step3")}
W, H, BIG, WHITE, ORANGE, YELLOW, TOP, LOW = 1280, 720, 2, "#ffffff", "#ff8a00", "#ffd54a", (20, 118, 134), (6, 44, 62)


def fitted(text, size, width):
    """K.font is K.SS times as big as it is asked for, and so is this picture until it is shrunk."""
    while K.font(size, True).getlength(text) > width * K.SS:
        size -= 2
    return K.font(size, True)


def thumbnail(label, words, before, after):
    s = K.SS
    im = Image.new("RGB", (W * s, H * s))
    d = ImageDraw.Draw(im)
    for y in range(H * s):
        d.line([(0, y), (W * s, y)], fill=tuple(round(a + (b - a) * y / H / s) for a, b in zip(TOP, LOW)))
    up = lambda *points: [(x * s, y * s) for x, y in points]  # noqa: E731
    f, x = K.font(84, True), logo_on.LABEL
    wide = f.getlength(label) / s + 70
    d.rounded_rectangle(up((x, 34), (x + wide, 146)), radius=56 * s, fill=ORANGE)
    d.text(((x + wide / 2) * s, 90 * s), label, font=f, fill=WHITE, anchor="mm")
    d.text(((x + wide + 36) * s, 90 * s), "2x2x3 cube", font=fitted("2x2x3 cube", 84, W - x - wide - 86), fill=WHITE, anchor="lm")
    d.text((52 * s, 206 * s), words, font=fitted(words, 96, W - 100), fill=YELLOW, anchor="lm")
    for what, cx in ((before, 330), (after, 950)):
        state, _, mode = what.partition("@")
        K.draw_cube(im, d, K.start(state), mode, place=(cx, 484, 82), front=False)
    d.polygon(up((571, 472), (641, 472), (641, 434), (709, 492), (641, 550), (641, 512), (571, 512)), fill=ORANGE)
    im = im.resize((W, H), Image.LANCZOS)
    logo_on.thumbnail(im)
    return im


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    os.makedirs(sys.argv[1], exist_ok=True)
    for n, (name, *rest) in LIST.items():
        thumbnail(*rest).save(os.path.join(sys.argv[1], f"{n}-{name}.png"), optimize=True)
        print("made", n, name)
