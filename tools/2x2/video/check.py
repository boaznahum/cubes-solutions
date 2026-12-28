"""Checks the 2x2 videos' cube, both ways of drawing it, and makes a sheet to look at.

    python3 check.py                        # every turn: its last frame looks like the cube after it (seconds)
    python3 check.py --real sheet.png       # some realistic cubes beside the drawn ones: same colour at every sticker
    python3 check.py --words                # all scripts, every frame: never two texts on each other
    python3 check.py --video X.mp4 sheet.png [seconds]      # length, biggest jumps, and a frame every 5 (or so) seconds

After tools/beginner-3x3/video/check.py (from commit 4b1ddf8).
"""
import os
import subprocess
import sys
import tempfile
import time

from PIL import Image, ImageChops, ImageDraw

import make as K
import realistic

M = K.M


def flat(key, px=realistic.SIZE):
    s = px / realistic.view(key)[0] / 1.5 ** 0.5
    im = Image.new("RGB", (px, px), "#969ca6")
    K.draw_flat(ImageDraw.Draw(im), key, px / 2, px / 2, s)
    return im


def turns():
    st = K.start("solve")
    names = [f + x for f in "UDRLFBxyz" for x in ("", "'", "2")]
    for mv in names:
        ax, layers, q = K.turn_of(mv)
        stickers = K.cube_key(st, "all")[0]
        for faces in ((), ("back",), ("bottom",), ("left", "back"), ("left", "back", "bottom")):
            done = (stickers, mv, 1.0, False) + (((faces, K.FAR),) if faces else ())         # drawn as a turn that has just ended
            after = K.cube_key(M.run(mv, st), "all", faces=faces, far=K.FAR)
            diff = ImageChops.difference(flat(done).resize((100, 100)), flat(after).resize((100, 100)))
            if max(hi for _, hi in diff.getextrema()) > 40:
                sys.exit(f"{mv} {faces}: the end of the turn is not the cube after it")
    print(f"ok  {len(names)} turns end as the cube after them, without and with shadow faces")


def real(sheet):
    st1, st2, ours = K.start("solve_step1"), K.start("solve_step2"), K.outlined("yellow blue orange")
    keys = [K.cube_key(K.start("solve"), "all", "F", 0.35), K.cube_key(st1, "step1", "R'", 0.5),
            K.cube_key(st2, "all", new=ours, faces=("bottom",), far=K.FAR), K.cube_key(st1, "step1", "U2", 0.3),
            K.cube_key(st2, "all", "R'", 0.4, ours, ("bottom",), K.FAR),
            K.cube_key(st1, "all", "y", 0.4, K.outlined("yellow blue orange: blue, white red green"), ("left", "back", "bottom"), K.FAR)]
    stage = realistic.Stage(K)
    out, bad = Image.new("RGB", (700 * len(keys), 1400)), 0
    for i, key in enumerate(keys):
        t = time.time()
        path = os.path.join(tempfile.gettempdir(), "check-real.png")
        stage.draw(key, path)
        im, view = Image.open(path).convert("RGBA").resize((700, 700), Image.LANCZOS), realistic.view(key)[0]
        os.remove(path)
        pic = Image.new("RGB", im.size, "#969ca6")
        pic.paste(im, (0, 0), im)
        want = flat(key)
        out.paste(pic, (700 * i, 0))
        out.paste(want, (700 * i, 700))
        ax, layers, q = K.turn_of(key[1]) if key[1] else (0, (), 0)
        n_ok = 0
        for p, n, colour, _ in key[0]:       # the colour in the middle of every sticker the drawing shows there
            a = q * 3.14159265 / 2 * key[2] if p[ax] in layers else 0
            m = K.spin(n, ax, a)
            far = K.float_out(m, *key[4]) if len(key) > 4 else 0
            if abs(sum(m)) < 0.5 or sum(m) < 0 and far < 0.5:       # seen nearly edge-on: too dull to tell the colour
                continue
            at = [c + far * k for c, k in zip(K.spin([0.5 * (c + k) for c, k in zip(p, n)], ax, a), m)]
            x, y = K.on_screen(at, 350, 350, 700 / view / 1.5 ** 0.5)
            mine, got = want.getpixel((round(x), round(y))), pic.getpixel((round(x), round(y)))
            names = {**{c: tuple(int(h[j:j + 2], 16) for j in (1, 3, 5)) for c, h in K.HEX.items()}, None: (169, 167, 160)}
            near = lambda rgb: min(names, key=lambda c: sum((u - v) ** 2 for u, v in zip(names[c], rgb)))  # noqa: E731
            if near(mine) != colour:         # hidden behind another layer
                continue
            n_ok += near(got) == colour
            if near(got) != colour:
                bad += 1
                print("WRONG", key[1], p, n, colour, got)
        print(f"cube {i + 1}: {n_ok} stickers right, {time.time() - t:.1f} s", flush=True)
    out.save(sheet)
    sys.exit(bool(bad))


def video(path, sheet, every=5):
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


def words():
    """No frame of any script may hold two texts, one fading into the other: a change softens the cube, never the words."""
    import glob
    import json
    bad = 0
    for script in sorted(glob.glob(os.path.join(K.HERE, "*-*.txt"))):
        table, frames, at = K.saved_sound(script)[1], [], 0
        if not os.path.exists(table):
            sys.exit(f"no voice for {os.path.basename(script)}: make.py SCRIPT --sound")
        K.play(script, lambda pic, n: frames.append((pic, n)), half=True, lengths=json.load(open(table, encoding="utf-8")))
        soft = 0
        for pic, n in frames:
            if pic.func is K.mix and 0 < pic.args[2] < 1:
                soft += n
                a, b = K.last_of(pic.args[0]).args[0], K.last_of(pic.args[1]).args[0]
                two = [k for k in K.WORDS if a[k] != b[k]]
                if a["goal"] and b["goal"] and a["goal"].get("label") != b["goal"].get("label"):
                    two.append("label")
                if two or pic.args[0].func is K.mix:
                    bad += 1
                    print(f"{os.path.basename(script)} {at / K.FPS:.2f} s: two texts at once: {two}")
            at += n
        print(f"{os.path.basename(script)}: {soft} frames of soft changes")
    if bad:
        sys.exit(f"{bad} frames with two texts")
    print("ok  no frame holds two texts")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--real"]:
        real(sys.argv[2])
    elif sys.argv[1:2] == ["--video"]:
        video(*sys.argv[2:])
    elif sys.argv[1:2] == ["--words"]:
        words()
    else:
        turns()
