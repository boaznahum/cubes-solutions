"""Checks the 2x2x3 videos.

    python3 check.py              # every turn ends as the cube after it, with and without shadow faces; every cube is legal (seconds)
    python3 check.py --words      # all scripts: every sentence has its Hebrew, and no frame holds two texts
    python3 check.py --film X.mp4 sheet.png [seconds]     # length, the biggest jumps, and a frame every 5 (or so) seconds

After tools/2x2/video/check.py.
"""
import glob
import os
import subprocess
import sys

from PIL import Image, ImageChops, ImageDraw

import make as K

M = K.M


def flat(st, mv=None, part=0.0, faces=()):
    im = Image.new("RGB", (900, 900), "#969ca6")
    K.draw_cube(im, ImageDraw.Draw(im), st, "all", mv, part, place=(225, 225, 45), faces=faces)
    return im.resize((150, 150))


def turns():
    st = K.start("solve")
    old = K.M.run
    names = [m for m in M.MOVES]
    for mv in names:
        for faces in ((), ("bottom",), ("left", "back"), ("left", "back", "bottom")):
            diff = ImageChops.difference(flat(st, mv, 1 - 1e-9, faces), flat(old(mv, st), faces=faces))
            if max(hi for _, hi in diff.getextrema()) > 40:
                sys.exit(f"{mv} {faces}: the end of the turn is not the cube after it")
    print(f"ok  {len(names)} turns end as the cube after them, without and with shadow faces")


def words():
    """A change softens the cube, never the words."""
    bad = 0
    for script in sorted(glob.glob(os.path.join(K.HERE, "part*.txt"))):
        frames, at = [], 0
        for _, kind, w in K.play(script, lambda pic, n: frames.append((pic, n)))[1]:
            if kind == "text" and (w not in K.hebrew() or w.count("|") != K.hebrew()[w].count("|")):
                bad += 1
                print(f"hebrew.txt: no Hebrew, or not as many lines: {w}")
        for pic, n in frames:
            if pic.func is K.mix and 0 < pic.args[2] < 1:
                a, b = K.last_of(pic.args[0]).args[0], K.last_of(pic.args[1]).args[0]
                two = [k for k in K.WORDS if a[k] != b[k]]
                if a["goal"] and b["goal"] and a["goal"].get("label") != b["goal"].get("label"):
                    two.append("label")
                if two:
                    bad += 1
                    print(f"{os.path.basename(script)} {at / K.FPS:.2f} s: two texts at once: {two}")
            at += n
    if bad:
        sys.exit(f"{bad} wrong")
    print("ok  every sentence has its Hebrew, and no frame holds two texts")


def film(path, sheet, every=5):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", "crop=iw:ih*0.7:0:ih*0.09,scale=256:100", "-f",
                          "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 100, 256).astype(np.int16)
    d = np.array([np.abs(a[i + 1] - a[i]).mean() for i in range(len(a) - 1)])
    print(f"{len(a) / K.FPS:.1f} s; frame changes: usual {np.median(d[d > .3]):.1f}; the biggest:",
          ", ".join(f"{d[i]:.1f} at {(i + 1) / K.FPS:.2f} s" for i in sorted(d.argsort()[-8:])))
    rows = -(-len(a) // round(5 * K.FPS * float(every)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-vf", f"fps=1/{every},scale=480:-1,tile=5x{rows}",
                    "-frames:v", "1", sheet], check=True)
    print("wrote", sheet)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--film"]:
        film(*sys.argv[2:])
    elif sys.argv[1:2] == ["--words"]:
        words()
    else:
        turns()
