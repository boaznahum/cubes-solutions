"""Checks a finished clip of moves.py against its script and the stills that were looked at before.

    python3 check_clip.py corner CLIP.mp4 STILLS_FOLDER SHEET.jpg

STILLS_FOLDER: the pictures of "moves.py CLIP FOLDER ... --stills". Prints the sha256, the size and the number of frames;
that every still is in the video at its place (mean difference, of 255); the nearest that the puzzle comes to the border;
that the picture stands still where it should and moves without a jump; that the text is there when it should be.
SHEET.jpg: 20 frames over the whole clip, to look at. Needs numpy, Pillow, ffmpeg; no Blender.
"""
import hashlib
import os
import subprocess
import sys

import numpy as np
from PIL import Image

import moves as M

W, H = 960, 540
clip, path, stills, sheet = sys.argv[1:5]
line, poses = M.frames(clip)
print("sha256", hashlib.sha256(open(path, "rb").read()).hexdigest(), os.path.getsize(path), "bytes")
info = subprocess.run(["ffmpeg", "-hide_banner", "-i", path], capture_output=True, text=True).stderr
print(next(x.strip() for x in info.splitlines() if "Video:" in x))
raw = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
back = np.array([0xF4, 0xF3, 0xF0])
text_box = (slice(int(H * 0.9), int(H * 0.97)), slice(int(H * 0.05), int(H * 0.75)))    # where moves.py writes
frames, moved, near, compared, picked, wrong = 0, [], (W, 0), {}, [], []
last = None
want = set(np.linspace(0, len(line) - 1, 20).astype(int))
while True:
    data = raw.stdout.read(W * H * 3)
    if len(data) < W * H * 3:
        break
    a = np.frombuffer(data, np.uint8).reshape(H, W, 3).astype(np.int16)
    if frames < len(line):
        number, text = line[frames]
        still = os.path.join(stills, f"{number:04d}.png")
        if number not in compared and os.path.exists(still):
            b = np.asarray(M.picture(stills, number, text).resize((W, H)), np.int16)
            compared[number] = float(np.abs(a - b).mean())
        dark = int((a[text_box].max(axis=2) < 110).sum())
        if (dark > 20) != bool(text):
            wrong.append((frames, text, dark))
        a = a.copy()
        a[int(H * 0.915):, :W // 2] = back                     # from here on without the text; the puzzle ends above it
        ink = np.abs(a - back).max(axis=2) > 24
        ys, xs = np.nonzero(ink)
        near = min(near, (int(min(xs.min(), ys.min(), W - 1 - xs.max(), H - 1 - ys.max())), frames))
        if last is not None:
            moved.append((float(np.abs(a - last).mean()), line[frames][0] != line[frames - 1][0]))
    if frames in want:
        picked.append(Image.frombytes("RGB", (W, H), data).resize((480, 270)))
    last, frames = a, frames + 1
print(f"{frames} frames, the script has {len(line)}:", "ok" if frames == len(line) else "WRONG")
print(f"{len(compared)} stills compared, mean difference at most {max(compared.values()):.2f} of 255, at picture", max(compared, key=compared.get))
print(f"nearest to the border: {near[0]} of {H} pixels, frame {near[1]}")
rest = max((d for d, m in moved if not m), default=0)
steps = [d for d, _ in moved]
jump = max(range(1, len(steps) - 1), key=lambda i: steps[i] - max(steps[i - 1], steps[i + 1]))
print(f"at rest at most {rest:.2f}; the largest step {max(steps):.2f}; the sharpest single step {steps[jump]:.2f} at frame {jump + 1}, beside {steps[jump - 1]:.2f} and {steps[jump + 1]:.2f}")
print("texts:", f"WRONG in {len(wrong)} frames, first {wrong[0]}" if wrong else "there when they should be, and only then")
whole = Image.new("RGB", (5 * 480, 4 * 270))
for i, p in enumerate(picked):
    whole.paste(p, (i % 5 * 480, i // 5 * 270))
whole.save(sheet, quality=88)
