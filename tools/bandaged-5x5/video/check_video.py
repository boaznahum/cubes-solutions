"""Checks the drawing and a finished video, and makes one picture of the whole video to look at.

    python3 check_video.py                               # the drawing only (about 20 s)
    python3 check_video.py part3-step2.mp4 sheet.png     # also this video; sheet.png gets a frame every 5 s
    python3 check_video.py --cubes sheet.png             # every real cube of step2_cubes.txt beside its picture

The drawing: the last frame of a turn must look like the cube after the turn, with and without the
shadow faces (else the cube seems to jump). The video: the biggest changes between two neighbouring
frames, with their times, to look at. Needs numpy as well as what make.py needs.
"""
import multiprocessing
import os
import subprocess
import sys

VIDEO = sys.argv[1:]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.argv = ["make.py", os.path.join(HERE, "part1-story.txt"), "--check"]
import make as K  # noqa: E402
from make import M  # noqa: E402
from PIL import Image, ImageChops, ImageDraw  # noqa: E402

MOVES = "U U' U2 Dw Dw' Dw2 d d' Fw Fw2 Fw' f f' Lw l l' r M M' E S S' Rw2 Bw b' y y' y2 z2 x x2".split()


def differs(job):
    """How much the end of the turn differs from the cube after it (0 to 255), or None if it is blocked."""
    mv, shadow = job
    st = K.start("solve")
    if not M.allowed(st, mv, M.BARS):
        return None
    ims = []
    for state, move, part in ((st, mv, 1.0), (M.apply(st, mv), None, 0.0)):
        im = Image.new("RGB", (K.W * K.SS, K.H * K.SS), K.BG)
        K.draw_cube(ImageDraw.Draw(im), state, "all", move, part, place=K.SHADOWED if shadow else K.ONE, shadow=shadow)
        ims.append(im.resize((320, 180)))
    return max(hi for _, hi in ImageChops.difference(*ims).getextrema())


def video(path, sheet=None):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", "crop=1280:500:0:65,scale=256:100",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 100, 256).astype(np.int16)
    d = np.array([np.abs(a[i + 1] - a[i]).mean() for i in range(len(a) - 1)])
    top = sorted(int(i) for i in d.argsort()[-8:])
    print(f"{len(a) / K.FPS:.1f} s; frame changes: usual {np.median(d[d > .3]):.1f}; the biggest:",
          ", ".join(f"{d[i]:.1f} at {(i + 1) / K.FPS:.2f} s" for i in top))
    if sheet:
        rows = -(-len(a) // (5 * K.FPS * 5))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-vf",
                        f"fps=1/5,scale=560:-1,tile=5x{rows}", "-frames:v", "1", sheet], check=True)
        print("wrote", sheet)


def cubes(sheet):
    """Before and after of every step 2 cube, beside the guide's picture, on one sheet."""
    names = [ln.split()[0] for ln in open(os.path.join(HERE, "step2_cubes.txt"), encoding="utf-8")]
    names = [(n, "1-R" if n == "blocked" else n) for n in names]
    out = Image.new("RGB", (640 * 4, 360 * -(-len(names) // 4)), "white")
    for k, (name, pic) in enumerate(names):
        sc = {"title": name, "text": "", "colour": "all", "state": K.real_cube(name), "moves": [], "at": -1, "goal": None,
              "place": K.SHADOWED2, "lines": False, "shadow": K.SHADOW_D, "extra": (), "note": "", "new": (), "marks": ()}
        K.match(sc, pic)
        im = Image.frombytes("RGB", (K.W, K.H), K.render(sc, None, 0.0))
        out.paste(im.resize((640, 360)), (640 * (k % 4), 360 * (k // 4)))
    out.save(sheet)
    print("wrote", sheet)


if __name__ == "__main__":
    if VIDEO[:1] == ["--cubes"]:
        cubes(VIDEO[1])
        sys.exit()
    jobs = [(mv, sh) for mv in MOVES for sh in (0.0, K.SHADOW_D)]
    with multiprocessing.Pool() as pool:
        res = pool.map(differs, jobs)
    bad = [(mv, "with shadow faces" if sh else "alone", r) for (mv, sh), r in zip(jobs, res) if r is not None and r > 40]
    print(sum(r is not None for r in res), "turns drawn;", "all end as the cube after them" if not bad else f"WRONG: {bad}")
    if VIDEO:
        video(*VIDEO)
    sys.exit(bool(bad))
