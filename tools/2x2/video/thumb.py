"""YouTube thumbnails (1280 x 720) of the 2x2 videos: the realistic cube before and after each step, with a few big words.

    python3 thumb.py CUBES_DIR thumbnails          # all five: 0 full video, 1 story, 2 to 4 the steps
    python3 thumb.py CUBES_DIR thumbnails 2 3      # only these

The look is that of the 3x3's (tools/beginner-3x3/video/thumb.py): its colours and shapes are used here, not copied. The orange label is
the step, not the video's number. The cubes are drawn by realistic.py, kept in CUBES_DIR; needs bpy for those that aren't there.
"""
import importlib.util
import os
import sys

from PIL import Image, ImageDraw

import make as K                           # first, so that the 3x3's file takes the 2x2's make and realistic
import logo_on
import realistic as Q

spec = importlib.util.spec_from_file_location("thumb_3x3", os.path.join(K.SHARED, "thumb.py"))
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)

# file, label, words under it, before, after (a cube as for make.py's "show" @ which pieces are in colour)
LIST = {"0": ("full-video", "FULL VIDEO", "Every step, slowly", "solve@all", "solve_step3@all"),
        "1": ("story", "THE STORY", "All the steps in 2 minutes", "solve@all", "solve_step3@all"),
        "2": ("step1", "STEP 1", "The first layer", "solve@step1", "solve_step1@step1"),
        "3": ("step2", "STEP 2", "Yellow corners in place", "solve_step1 x2@step2", "solve_step2@step2"),
        "4": ("step3", "STEP 3", "Orient the yellow corners", "solve_step2@step3", "solve_step3@step3")}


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
    d.text((x + wide + 36, 90), "2x2 cube", font=T.fitted("2x2 cube", 42, T.W - x - wide - 86), fill=T.WHITE, anchor="lm")
    d.text((52, 206), words, font=T.fitted(words, 48, T.W - 100), fill="#ffd54a", anchor="lm")
    T.put(im, folder, before, 330, 694, 410)
    T.put(im, folder, after, 950, 694, 410)
    T.shape(im, "polygon", T.ORANGE, (571, 472), (641, 472), (641, 434), (709, 492), (641, 550), (641, 512), (571, 512))
    return im


def main():
    folder, out, *only = sys.argv[1:]
    os.makedirs(folder, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    numbers = only or list(LIST)
    need = dict.fromkeys(T.key(what) for n in numbers for what in LIST[n][3:])
    missing = [k for k in need if not os.path.exists(Q.file_of(folder, k))]
    if missing:
        Q.draw_all(folder, missing, K)
    for n in numbers:
        name, *rest = LIST[n]
        thumbnail(folder, *rest).save(os.path.join(out, f"{n}-{name}.png"))
        print("made", n, name, flush=True)


if __name__ == "__main__":
    main()
