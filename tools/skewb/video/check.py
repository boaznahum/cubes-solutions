"""Checks the Skewb videos.

    python3 check.py              # every turn ends as the Skewb after it (seconds)
    python3 check.py --words      # all scripts: every sentence has its Hebrew, no frame holds two texts, no hidden face lies over the words
    python3 check.py --film X.mp4 sheet.png [seconds]     # length, the biggest jumps, and a frame every 5 (or so) seconds

After tools/2x2x3/video/check.py.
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
    K.draw_cube(im, ImageDraw.Draw(im), st, "all", mv, part, place=(225, 225, 60), faces=faces, far=0.0 if mv else 1.0)
    return im.resize((150, 150))


def turns():
    """The shadow faces are away while it turns, so they are left out here."""
    st = K.start("solve")
    for mv in (*M.WORDS, *K.WHOLE):
        diff = ImageChops.difference(flat(st, mv, 1 - 1e-9), flat(M.run(mv, st)))
        if max(hi for _, hi in diff.getextrema()) > 40:
            sys.exit(f"{mv}: the end of the turn is not the Skewb after it")
    print(f"ok  {len(M.WORDS) + len(K.WHOLE)} turns end as the Skewb after them")


def words():
    """A change softens the Skewb, never the words."""
    bad = 0
    for script in sorted(glob.glob(os.path.join(K.HERE, "part*.txt"))):
        frames, at = [], 0
        for _, kind, w in K.play(script, lambda pic, n: frames.append((pic, n)))[1]:
            if kind == "text" and (w not in K.hebrew() or w.count("|") != K.hebrew()[w].count("|")):
                bad += 1
                print(f"hebrew.txt: no Hebrew, or not as many lines: {w}")
        for pic, n in frames:
            sc = K.last_of(pic).args[0]
            (_, y, s), (_, _, up, down) = sc["place"], K.room(sc["faces"])
            if sc["faces"] and sc["far"] > 0 and (y - up * s < K.ROOM[0] - 2 or y + down * s > K.ROOM[1] + 2):
                bad += 1
                print(f"{os.path.basename(script)} {at / K.FPS:.2f} s: a hidden face lies over the words")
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
    print("ok  every sentence has its Hebrew, no frame holds two texts, and no hidden face lies over the words")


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
