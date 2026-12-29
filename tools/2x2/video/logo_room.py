"""Does the logo hide anything in a finished film? Looks at every frame (Boaz, 2026-12-29: "test it doesn't hide the video", #216).

    python3 logo_room.py FILM.mp4 [SIZE]          # SIZE of 1280 px; without it that of tools/logo_on.py

It looks at the corner at the top left, 640 x 540 of 1920 x 1080. The empty ground there has one colour in each row; every pixel that differs
from the colour of its row at the left edge is a thing of the film. It says how many frames have a thing under the circle, and how near
the nearest thing comes, in pixels of 1920, with its time.
"""
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import logo_on  # noqa: E402

W, H, FPS, DIFFERENT = 640, 540, 30, 14
film = sys.argv[1]
left, top, size = logo_on.ON_VIDEO
size = float(sys.argv[2]) if len(sys.argv) > 2 else size
r = size * 0.75                                            # of 1920
cx, cy = left * 1.5 + r, top * 1.5 + r
yy, xx = np.mgrid[0:H, 0:W]
away = np.hypot(xx + 0.5 - cx, yy + 0.5 - cy) - r          # below 0: under the logo

p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-i", film, "-vf", f"crop={W}:{H}:0:0,format=rgb24", "-f", "rawvideo", "-"],
                     stdout=subprocess.PIPE)
n = under = things = 0
nearest, when, last, last_result = 1e9, None, None, None
while True:
    raw = p.stdout.read(W * H * 3)
    if len(raw) < W * H * 3:
        break
    if raw != last:                                        # a still picture is measured once
        im = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.int16)
        ground = np.median(im[:, :12], axis=1)[:, None, :]
        thing = np.abs(im - ground).max(axis=2) > DIFFERENT
        last, last_result = raw, away[thing].min() if thing.any() else 1e9
    things += last_result < 1e9
    under += last_result < 0
    if last_result < nearest:
        nearest, when = last_result, n / FPS
    n += 1
print(f"{os.path.basename(film)}: {n} frames, {things} with a thing in the corner; under the logo ({size:g} of 1280 px): {under} frames; "
      f"nearest {nearest:.0f} px away, at {when if when is None else round(when, 1)} s")
sys.exit(int(under > 0))
