"""YouTube thumbnails (1280 x 720) of the Bicube's videos: the realistic cube before and after each step, with a few big words.

    python3 thumb.py CUBES_DIR thumbnails          # all nine: 0 full video, 1 story, 2 step 1, 3 the loop, 4 to 7 steps 2.1 to 2.4, 8 step 3
    python3 thumb.py CUBES_DIR thumbnails 2 3      # only these

The look is that of the 3x3's (tools/beginner-3x3/video/thumb.py): its colours and shapes are used here, not copied. The cubes are those
of the guide (../cube3d.py), drawn here and kept in CUBES_DIR: needs bpy, pillow, numpy (works in the cloud too, in a Python
environment of its own). The Hebrew ones after it: python3 tools/thumb_he.py bandaged-3x3-tiles.
"""
import hashlib
import importlib.util
import math
import os
import sys
import types

from PIL import Image, ImageDraw

import make as K                           # first, so that the 3x3's file takes this cube's make
import logo_on

SAMPLES, WIDE, HIGH = 48, 900, 1030


def key(what):
    """The cube as for make.py's "show", and after the @ which pieces are in colour: the tiles that one sees, with their colours."""
    state, _, colour = what.partition("@")
    lit = K.C.blocks(colour)
    return tuple((c if b in lit else "grey", n, ps) for c, n, ps, b in K.start(state) if sum(n) == 1)


def file_of(folder, k):
    return os.path.join(folder, hashlib.sha1(repr((k, SAMPLES)).encode()).hexdigest()[:16] + ".png")


def draw(path, k):
    sys.path.insert(0, os.path.join(K.HERE, ".."))
    import cube3d as C
    sc = C.B.scene(SAMPLES)
    C.cube(k)
    C.B.guide_view(sc, 2 * 3.12 / math.sqrt(1.5), WIDE, HIGH)
    C.B.rim(C.B.render(sc)).save(path)


sys.modules["realistic"] = types.SimpleNamespace(file_of=file_of)       # the 3x3's thumb.py asks it where a cube's picture is
spec = importlib.util.spec_from_file_location("thumb_3x3", os.path.join(K.SHARED, "thumb.py"))
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
T.key = key

LOOP = K.C.M.LAYER["loop"]
# file, label, words under it, before, after
LIST = {"0": ("full-video", "FULL VIDEO", "Every step, slowly", "solve@all", "solve_step3@all"),
        "1": ("story", "THE STORY", "All the steps in 3 minutes", "solve@all", "solve_step3@all"),
        "2": ("step1", "STEP 1", "The shape", "solve@step1", "solve_step1@step1"),
        "3": ("loop", "THE LOOP", "One sequence for most of the way", "solved c@all", f"solved c {LOOP}@all"),
        "4": ("step21", "STEP 2.1", "To the launch position, and home", "solve_hold@step2.1", f"solve_hold {LOOP}@step2.1"),
        "5": ("step22", "STEP 2.2", "The second corner", "solve_step2.1@step2.2", "solve_step2.2@step2.2"),
        "6": ("step23", "STEP 2.3", "The third corner", "solve_step2.2@step2.3", "solve_step2.3@step2.3"),
        "7": ("step24", "STEP 2.4", "The bottom layer is ready", "solve_step2.3@step2.4", "solve_step2.4@step2.4"),
        "8": ("step3", "STEP 3", "The last three corners", "solve_step2.4@all", "solve_step3@all")}


def thumbnail(folder, label, words, before, after):
    im = Image.new("RGB", (T.W, T.H))
    d = ImageDraw.Draw(im)
    for y in range(T.H):
        d.line([(0, y), (T.W, y)], fill=tuple(round(a + (b - a) * y / T.H) for a, b in zip(T.TOP, T.LOW)))
    f = T.font(42, True)
    wide = f.getlength(label) + 70
    x = logo_on.thumbnail(im)
    T.shape(im, "rounded_rectangle", T.ORANGE, (x, 34), (x + wide, 146), radius=168)
    d.text((x + wide / 2, 90), label, font=f, fill=T.WHITE, anchor="mm")
    d.text((x + wide + 36, 90), "Bicube", font=T.fitted("Bicube", 42, T.W - x - wide - 86), fill=T.WHITE, anchor="lm")
    d.text((52, 206), words, font=T.fitted(words, 48, T.W - 100), fill="#ffd54a", anchor="lm")
    T.put(im, folder, before, 330, 694, 410)
    T.put(im, folder, after, 950, 694, 410)
    T.shape(im, "polygon", T.ORANGE, (571, 472), (641, 472), (641, 434), (709, 492), (641, 550), (641, 512), (571, 512))
    return im


def main():
    folder, out, *only = sys.argv[1:]
    os.makedirs(folder, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    for n in only or LIST:
        name, *rest = LIST[n]
        for what in rest[2:]:
            path = file_of(folder, key(what))
            if not os.path.exists(path):
                draw(path, key(what))
        thumbnail(folder, *rest).save(os.path.join(out, f"{n}-{name}.png"))
        print("made", n, name, flush=True)


if __name__ == "__main__":
    main()
