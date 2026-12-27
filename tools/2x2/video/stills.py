"""Every scene of a script on sheets, in seconds, without voice or video: look at them before making the video.

    python3 stills.py part2-step1.txt OUTDIR --real CUBES_DIR      # with the realistic cube; draws the few cubes that are missing
    python3 stills.py part2-step1.txt OUTDIR       # OUTDIR/part2-step1-1.png, -2.png ...: the picture held for each text

Needs Pillow. It also checks the moves and that the cube matches each picture of the guide (make.py stops if not).
After tools/beginner-3x3/video/stills.py (from commit 4b1ddf8).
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
    if "--real" in sys.argv:
        import realistic
        K.Real.folder = os.path.abspath(sys.argv[sys.argv.index("--real") + 1])
        os.makedirs(K.Real.folder, exist_ok=True)
        need = dict.fromkeys(key for pic in held for key in realistic.cubes(pic, K))
        realistic.draw_all(K.Real.folder, [k for k in need if not os.path.exists(realistic.file_of(K.Real.folder, k))], K)
    name = os.path.splitext(os.path.basename(script))[0]
    os.makedirs(out, exist_ok=True)
    for i in range(0, len(held), COLS * ROWS):
        sheet = Image.new("RGB", (COLS * SIZE[0], -(-len(held[i:i + COLS * ROWS]) // COLS) * SIZE[1]), "white")
        for j, pic in enumerate(held[i:i + COLS * ROWS]):
            im = Image.frombytes("RGB", (K.OW, K.OH), pic()).resize(SIZE)
            sheet.paste(im, (j % COLS * SIZE[0], j // COLS * SIZE[1]))
        path = os.path.join(out, f"{name}-{i // (COLS * ROWS) + 1}.png")
        sheet.save(path)
        print("wrote", path)


if __name__ == "__main__":
    main()
