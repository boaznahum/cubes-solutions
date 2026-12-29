"""YouTube thumbnails (1280 x 720): the realistic cube before and after each step, with a few big words.

    python3 thumb.py CUBES_DIR OUTDIR            # all eight: 0 full video, 1 story, 2 to 7 the steps
    python3 thumb.py CUBES_DIR OUTDIR 2 3        # only these

The same look as the bandaged 5x5 ones (tools/bandaged-5x5/video/thumb.py), on another background. The orange label is the
step, not the video's number. Pieces that don't matter yet are grey. The cubes are drawn by realistic.py, kept in CUBES_DIR.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

import make as K                           # first: it finds tools/ for logo_on
import logo_on
import realistic as Q

# file, label, words under it, before, after (a cube as for make.py's "show" @ which pieces are in colour)
LIST = {"0": ("full-video", "FULL VIDEO", "Every step, slowly", "solve@all", "solve_step6@all"),
        "1": ("story", "THE STORY", "All the steps in 2.5 minutes", "solve@all", "solve_step6@all"),
        "2": ("step1", "STEP 1", "The white cross", "solve@step1", "solve_step1@step1"),
        "3": ("step2", "STEP 2", "The white corners", "solve_step1@step2", "solve_step2@step2"),
        "4": ("step3", "STEP 3", "The second layer", "solve_step2 x2@step3", "solve_step3@step3"),
        "5": ("step4", "STEP 4", "The yellow cross", "solve_step3@step4", "solve_step4@step4"),
        "6": ("step5", "STEP 5", "Yellow corners in place", "solve_step4 y@step5", "solve_step5@step5"),
        "7": ("step6", "STEP 6", "Turn the yellow corners", "solve_step5@step6", "solve_step6@step6")}
W, H, WHITE, ORANGE, TOP, LOW = 1280, 720, "#ffffff", "#ff8a00", (20, 118, 134), (6, 44, 62)
font = K.font


def key(what):
    state, _, colour = what.partition("@")
    return K.cube_key(K.start(state), colour)


def fitted(text, size, width):
    while font(size, True).getlength(text) > width:
        size -= 2
    return font(size, True)


def shape(im, kind, colour, *points, **more):
    """A shape with smooth edges."""
    m = Image.new("L", (W * 3, H * 3), 0)
    getattr(ImageDraw.Draw(m), kind)([(a * 3, b * 3) for a, b in points], fill=255, **more)
    im.paste(colour, (0, 0), m.resize((W, H), Image.LANCZOS))


def put(im, folder, what, cx, bottom, height):
    c = Image.open(Q.file_of(folder, key(what))).convert("RGBA")
    c = c.crop(c.getchannel("A").point(lambda a: 255 * (a > 20)).getbbox())
    alpha = c.getchannel("A")
    c = ImageEnhance.Brightness(c.convert("RGB")).enhance(1.08)
    c.putalpha(alpha)
    c = c.resize((round(c.width * height / c.height), height), Image.LANCZOS)
    shade = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shade).ellipse((cx - c.width * 0.5, bottom - height * 0.2, cx + c.width * 0.5, bottom + 14), fill=170)
    im.paste((2, 18, 28), (0, 0), shade.filter(ImageFilter.GaussianBlur(18)))
    im.paste(c, (round(cx - c.width / 2), bottom - height), c)


def thumbnail(folder, label, words, before, after):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * y / H) for a, b in zip(TOP, LOW)))
    f = font(42, True)                     # font() doubles the size
    wide = f.getlength(label) + 70
    x = logo_on.thumbnail(im)
    shape(im, "rounded_rectangle", ORANGE, (x, 34), (x + wide, 146), radius=168)
    d.text((x + wide / 2, 90), label, font=f, fill=WHITE, anchor="mm")
    d.text((x + wide + 36, 90), "3x3 cube", font=fitted("3x3 cube", 42, W - x - wide - 86), fill=WHITE, anchor="lm")
    d.text((52, 206), words, font=fitted(words, 48, W - 100), fill="#ffd54a", anchor="lm")
    put(im, folder, before, 330, 694, 410)
    put(im, folder, after, 950, 694, 410)
    shape(im, "polygon", ORANGE, (571, 472), (641, 472), (641, 434), (709, 492), (641, 550), (641, 512), (571, 512))
    return im


def main():
    folder, out, *only = sys.argv[1:]
    os.makedirs(folder, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    numbers = only or list(LIST)
    need = dict.fromkeys(key(what) for n in numbers for what in LIST[n][3:])
    missing = [k for k in need if not os.path.exists(Q.file_of(folder, k))]
    if missing:
        Q.draw_all(folder, missing, K)
    for n in numbers:
        name, *rest = LIST[n]
        thumbnail(folder, *rest).save(os.path.join(out, f"{n}-{name}.png"))
        print("made", n, name, flush=True)


if __name__ == "__main__":
    main()
