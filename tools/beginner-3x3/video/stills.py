"""Every scene of a script on sheets, in seconds, without voice or video: look at them before making the video.

    python3 stills.py part2-step1.txt OUTDIR       # OUTDIR/part2-step1-1.png, -2.png ...: the picture held for each text
    python3 stills.py part2-step1.txt OUTDIR --real CUBES_DIR 5 12+20      # the 5th of these pictures, and the one 20 frames
                                                # after the 12th (a turn), with the realistic cube: OUTDIR/part2-step1-real-5.png ...

Needs Pillow; --real what realistic.py needs. It also checks the moves and that the cube matches each picture of the guide (make.py stops if not).
"""
import os
import sys

from PIL import Image

import make as K

COLS, ROWS, SIZE = 3, 4, (640, 360)


def main():
    script, out = os.path.abspath(sys.argv[1]), sys.argv[2]
    held, before, every, at = [], [None], [], []

    def look(pic, n):
        every.append(pic)
        # held for a second or more: a scene (the voice counts as very long here); not the same scene twice
        if n >= K.FPS and pic.func is K.render:
            sc = pic.args[0]
            key = repr((sc["text"], sc["title"], sc["place"], sc["goal"] and sc["goal"]["label"], sc["faces"], sorted(sc["state"].items())))
            if key != before[0]:
                held.append(pic)
                at.append(len(every) - 1)
            before[0] = key
    K.play(script, look, voiced=False)
    name = os.path.splitext(os.path.basename(script))[0]
    os.makedirs(out, exist_ok=True)
    if "--real" in sys.argv:
        import realistic
        folder, *which = sys.argv[sys.argv.index("--real") + 1:]
        os.makedirs(folder, exist_ok=True)
        pics = {w: every[at[int(w.partition("+")[0]) - 1] + int(w.partition("+")[2] or 0)] for w in which}
        need = dict.fromkeys(key for pic in pics.values() for key in realistic.cubes(pic, K))
        realistic.draw_all(folder, [k for k in need if not os.path.exists(realistic.file_of(folder, k))], K)
        K.Real.folder = folder
        for w, pic in pics.items():
            Image.frombytes("RGB", (K.OW, K.OH), pic()).save(os.path.join(out, f"{name}-real-{w}.png"))
        return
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
