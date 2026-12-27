"""Every scene of a script on sheets, in seconds, without voice or video: look at them before making the video.

    python3 stills.py part2-step1.txt OUTDIR       # OUTDIR/part2-step1-1.png, -2.png ...: the picture held for each text

Needs Pillow. It also checks the moves and that the cube matches each picture of the guide (make.py stops if not).
"""
import os
import sys

from PIL import Image

import make as K

COLS, ROWS, SIZE = 3, 4, (640, 360)


def main():
    script, out = os.path.abspath(sys.argv[1]), sys.argv[2]
    held, before = [], [None]

    def look(pic, n):
        # held for a second or more: a scene (the voice counts as very long here); not the same scene twice
        if n >= K.FPS and pic.func is K.render:
            sc = pic.args[0]
            key = repr((sc["text"], sc["title"], sc["place"], sc["goal"] and sc["goal"]["label"], sc["faces"], sorted(sc["state"].items())))
            if key != before[0]:
                held.append(pic)
            before[0] = key
    K.play(script, look, voiced=False)
    name = os.path.splitext(os.path.basename(script))[0]
    os.makedirs(out, exist_ok=True)
    for i in range(0, len(held), COLS * ROWS):
        sheet = Image.new("RGB", (COLS * SIZE[0], ROWS * SIZE[1]), "white")
        for j, pic in enumerate(held[i:i + COLS * ROWS]):
            im = Image.frombytes("RGB", (K.OW, K.OH), pic()).resize(SIZE)
            sheet.paste(im, (j % COLS * SIZE[0], j // COLS * SIZE[1]))
        path = os.path.join(out, f"{name}-{i // (COLS * ROWS) + 1}.png")
        sheet.save(path)
        print("wrote", path)


if __name__ == "__main__":
    main()
