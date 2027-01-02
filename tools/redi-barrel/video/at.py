"""One picture of a film at a given second, to look at a single moment without making the film.

    python3 at.py SCRIPT OUTDIR SECOND [SECOND ...]      # part1-story.txt /tmp/x 12 30.5: OUTDIR/part1-story-12.png ...
"""
import os
import sys

from PIL import Image

import make

script, out, seconds = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out, exist_ok=True)
scenes = []
make.play(script, lambda picture, frames: scenes.append((picture, frames)))
for second in seconds:
    frame, start = round(float(second) * 30), 0
    for picture, frames in scenes:
        if start <= frame < start + frames:
            name = os.path.splitext(os.path.basename(script))[0]
            Image.frombytes("RGB", (make.OW, make.OH), picture()).save(f"{out}/{name}-{second}.png")
            break
        start += frames
    else:
        sys.exit(f"{second}: the film is only {start / 30:.1f} s long")
