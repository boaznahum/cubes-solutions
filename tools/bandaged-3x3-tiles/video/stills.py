"""Every scene of a script on sheets, in seconds, without voice or video: look at them before making the video.

    python3 stills.py part1-story.txt OUTDIR       # OUTDIR/part1-story-1.png, -2.png ...: the picture held for each text

After tools/2x2/video/stills.py. It also checks the moves.
"""
import os
import sys

from PIL import Image

import make as K

COLS, ROWS, SIZE = 3, 4, (640, 360)


def sheets(script, out):
    held, before = [], [None]

    def look(pic, n):
        # held for a second or more: a scene (the voice counts as very long here); not the same scene twice
        if n >= K.FPS and pic.func is K.render:
            sc = pic.args[0]
            key = repr([sc[k] for k in ("text", "title", "card", "place", "faces", "state", "new", "go", "moves", "cases")] + [bool(sc["goal"])])
            if key != before[0]:
                held.append(pic)
            before[0] = key
    K.play(script, look, voiced=False)
    name = os.path.splitext(os.path.basename(script))[0]
    os.makedirs(out, exist_ok=True)
    for i in range(0, len(held), COLS * ROWS):
        some = held[i:i + COLS * ROWS]
        sheet = Image.new("RGB", (COLS * SIZE[0], -(-len(some) // COLS) * SIZE[1]), "white")
        for j, pic in enumerate(some):
            sheet.paste(Image.frombytes("RGB", (K.OW, K.OH), pic()).resize(SIZE), (j % COLS * SIZE[0], j // COLS * SIZE[1]))
        path = os.path.join(out, f"{name}-{i // (COLS * ROWS) + 1}.png")
        sheet.save(path)
        print("wrote", path)


if __name__ == "__main__":
    sheets(os.path.abspath(sys.argv[1]), sys.argv[2])
