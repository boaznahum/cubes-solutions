"""YouTube thumbnails (1280 x 720): the realistic cube from real3d.py before and after, with a few big words.

    python3 thumb.py CUBES_DIR OUT.png NUMBER "BIG WORDS" "smaller line" BEFORE [AFTER]

BEFORE and AFTER are states as for real3d.py: solve (the story's scramble), solved, or moves from solved.
The cubes are drawn once, on a clear background, and kept in CUBES_DIR. NUMBER "-" leaves out the number.
"""
import os
import re
import sys

DIR, OUT, NUMBER, BIG, SMALL, *STATES = sys.argv[1:]
sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", "1600", "48"]
import real3d as R  # noqa: E402
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter  # noqa: E402

W, H, WHITE, ORANGE = 1280, 720, "#ffffff", "#ff8a00"
font = R.K.font


def cutout(what):
    path = os.path.join(DIR, re.sub(r"\W+", "_", what.replace("'", "i")) + ".png")
    if not os.path.exists(path):
        os.makedirs(DIR, exist_ok=True)
        R.scene(R.start(what), "-", 0, False)
        R.bpy.data.objects["Plane"].visible_camera = False      # it still throws light back on the cube
        R.bpy.context.scene.render.film_transparent = True
        R.draw(path)
    im = Image.open(path).convert("RGBA")
    return im.crop(im.getchannel("A").point(lambda a: 255 * (a > 20)).getbbox())


def fitted(text, size, width):
    while font(size, True).getlength(text) > width:
        size -= 2
    return font(size, True)


top, low = (108, 74, 182), (38, 22, 84)
im = Image.new("RGB", (W, H))
d = ImageDraw.Draw(im)
for y in range(H):
    d.line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * y / H) for a, b in zip(top, low)))


def put(what, cx, bottom, height):
    global im, d
    c = cutout(what)
    alpha = c.getchannel("A")
    c = ImageEnhance.Brightness(c.convert("RGB")).enhance(1.15)
    c.putalpha(alpha)
    c = c.resize((round(c.width * height / c.height), height), Image.LANCZOS)
    shade = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shade).ellipse((cx - c.width * 0.5, bottom - height * 0.2, cx + c.width * 0.5, bottom + 14), fill=170)
    im.paste((14, 6, 36), (0, 0), shade.filter(ImageFilter.GaussianBlur(18)))
    im.paste(c, (round(cx - c.width / 2), bottom - height), c)
    d = ImageDraw.Draw(im)


def orange(shape, *points):
    """A shape with smooth edges."""
    m = Image.new("L", (W * 3, H * 3), 0)
    getattr(ImageDraw.Draw(m), shape)([(a * 3, b * 3) for a, b in points], fill=255)
    im.paste(ORANGE, (0, 0), m.resize((W, H), Image.LANCZOS))


x = 50
if NUMBER != "-":
    orange("ellipse", (50, 44), (170, 164))
    d.text((110, 103), NUMBER, font=font(44, True), fill=WHITE, anchor="mm")
    x = 200
d.text((x, 104), BIG, font=fitted(BIG, 120, W - x - 50), fill=WHITE, anchor="lm")
d.text((x, 200), SMALL, font=fitted(SMALL, 62, W - x - 50), fill="#ffd54a", anchor="lm")
if len(STATES) == 2:
    put(STATES[0], 330, 690, 420)
    put(STATES[1], 950, 690, 420)
    orange("polygon", (571, 462), (641, 462), (641, 424), (709, 482), (641, 540), (641, 502), (571, 502))
else:
    put(STATES[0], 640, 696, 440)
im.save(OUT)
