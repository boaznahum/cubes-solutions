"""YouTube thumbnails (1280 x 720): the realistic cube before and after each step, with a few big words.

    python3 thumb.py CUBES_DIR OUTDIR            # all: 0 full video, 1 story, 2 to 9 the steps, 10 step 2 advanced 1
    python3 thumb.py CUBES_DIR OUTDIR 2 3        # only these

The cubes are drawn once by real3d.py, on a clear background, and kept in CUBES_DIR. The orange label is the step, not
the video's number (video 2 is step 1: two numbers would confuse). Pieces that don't matter in a step are grey.
"""
import os
import re
import sys

DIR, OUTDIR, *ONLY = sys.argv[1:]
sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", "800", "48"]
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import logo_on  # noqa: E402
import real3d as R  # noqa: E402
import realistic as Q  # noqa: E402
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter  # noqa: E402

# file, label, words under it, before, after (state of solve.txt @ which pieces are in colour)
LIST = {"0": ("full-video", "FULL VIDEO", "Every step, slowly", "solve", "solved"),
        "1": ("story", "THE STORY", "The whole plan in 3 minutes", "solve", "solved"),
        "2": ("step1", "STEP 1", "The yellow layer", "solve@step1", "solve_step1@step1"),
        "3": ("step2", "STEP 2", "The long tiles up", "solve_step1@step2", "solve_step2@step2"),
        "4": ("step3", "STEP 3", "The long tiles home", "solve_step2@step3", "solve_step3@step3"),
        "5": ("step4", "STEP 4", "The yellow centres", "solve_step3@step4", "solve_step4@step4"),
        "6": ("step5", "STEP 5", "Finish the 3x3", "solve_stepover@step5", "solve_step5@step5"),
        "7": ("step6a", "STEP 6a", "The side edges", "solve_step5@step6a", "solve_step6a@step6a"),
        "8": ("step6b", "STEP 6b", "The white edges", "solve_step6a@step6b", "solve_step6b@step6b"),
        "9": ("step6c", "STEP 6c", "The last centres", "solve_step6b@step6c", "solve_step6c@step6c"),
        "10": ("step2-advanced-1", "STEP 2 CASES", "Advanced 1: six real cubes", "step2 adv1-3@step2", "end adv1-3@step2")}
W, H, WHITE, ORANGE = 1280, 720, "#ffffff", "#ff8a00"
font = R.K.font


def ready(state):
    """make.py's cubes; "end adv1-3": that cube after all its moves in step2-advanced-1.txt."""
    if not state.startswith("end "):
        return (R.K if state[:6] == "step2 " else R).start(state)
    text = open(os.path.join(R.K.HERE, "step2-advanced-1.txt"), encoding="utf-8").read()
    part = text.split(f"show step2 {state[4:]}\n")[1].split("\ntitle ")[0]
    return R.K.start(f"step2 {state[4:]} " + " ".join(ln[3:] for ln in part.split("\n") if ln[:3] == "do "))


def cutout(what):
    path = os.path.join(DIR, re.sub(r"\W+", "_", what.replace("'", "i")) + ".png")
    if not os.path.exists(path):
        os.makedirs(DIR, exist_ok=True)
        state, _, colour = what.partition("@")
        R.scene(Q.cube_key(R.K, ready(state), colour or "all")[0], "-", 0, False)
        R.close_up(Q.VIEW, 800)
        R.draw(path)
    im = Image.open(path).convert("RGBA")
    return im.crop(im.getchannel("A").point(lambda a: 255 * (a > 20)).getbbox())


def fitted(text, size, width):
    while font(size, True).getlength(text) > width:
        size -= 2
    return font(size, True)


def shape(im, kind, colour, *points, **more):
    """A shape with smooth edges."""
    m = Image.new("L", (W * 3, H * 3), 0)
    getattr(ImageDraw.Draw(m), kind)([(a * 3, b * 3) for a, b in points], fill=255, **more)
    im.paste(colour, (0, 0), m.resize((W, H), Image.LANCZOS))


def put(im, what, cx, bottom, height):
    c = cutout(what)
    alpha = c.getchannel("A")
    c = ImageEnhance.Brightness(c.convert("RGB")).enhance(1.15)
    c.putalpha(alpha)
    c = c.resize((round(c.width * height / c.height), height), Image.LANCZOS)
    shade = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shade).ellipse((cx - c.width * 0.5, bottom - height * 0.2, cx + c.width * 0.5, bottom + 14), fill=170)
    im.paste((14, 6, 36), (0, 0), shade.filter(ImageFilter.GaussianBlur(18)))
    im.paste(c, (round(cx - c.width / 2), bottom - height), c)


def thumbnail(label, words, before, after):
    top, low = (108, 74, 182), (38, 22, 84)
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * y / H) for a, b in zip(top, low)))
    f = font(42, True)                     # font() doubles the size
    wide = f.getlength(label) + 70
    x = logo_on.thumbnail(im)
    shape(im, "rounded_rectangle", ORANGE, (x, 34), (x + wide, 146), radius=84)
    d.text((x + wide / 2, 90), label, font=f, fill=WHITE, anchor="mm")
    d.text((x + wide + 36, 90), "Bandaged 5x5", font=fitted("Bandaged 5x5", 42, W - x - wide - 86), fill=WHITE, anchor="lm")
    d.text((52, 206), words, font=fitted(words, 48, W - 100), fill="#ffd54a", anchor="lm")
    put(im, before, 330, 694, 410)
    put(im, after, 950, 694, 410)
    shape(im, "polygon", ORANGE, (571, 472), (641, 472), (641, 434), (709, 492), (641, 550), (641, 512), (571, 512))
    return im


os.makedirs(OUTDIR, exist_ok=True)
for number in ONLY or LIST:
    name, *rest = LIST[number]
    thumbnail(*rest).save(os.path.join(OUTDIR, f"{number}-{name}.png"))
    print("made", number, name, flush=True)
