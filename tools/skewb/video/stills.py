"""Every scene of a script on sheets, in seconds, without a video: look at them before making the film.

    python3 stills.py part2-step1.txt OUTDIR       # OUTDIR/part2-step1-1.png, -2.png ...: the picture held for each text
    python3 stills.py part2-step1.txt OUTDIR --turns      # also the middle of every turn

It also checks the moves and that the Skewb matches each picture of the guide (make.py stops if not). After tools/2x2x3/video/stills.py.
"""
import multiprocessing
import os
import sys

from PIL import Image

import make as K

COLS, ROWS, SIZE = 3, 4, (640, 360)


def drawn(pic):
    return Image.frombytes("RGB", (K.OW, K.OH), pic()).resize(SIZE)


def main():
    script, out = os.path.abspath(sys.argv[1]), sys.argv[2]
    held, before, turn = [], [None], [None]

    def look(pic, n):
        if pic.func is not K.render:
            return
        sc, move, part = pic.args
        if move:                           # one picture of each turn, in its middle
            key = repr((sc["state"], move))
            if "--turns" in sys.argv and part >= 0.5 and key != turn[0]:
                turn[0] = key
                held.append(pic)
        elif n >= 0.5 * K.FPS:             # held for half a second or more: a scene; not the same one twice
            key = repr({k: v for k, v in sc.items() if k != "goal"}) + repr(sc["goal"] and sc["goal"]["label"])
            if key != before[0]:
                held.append(pic)
            before[0] = key
    K.play(script, look)
    name = os.path.splitext(os.path.basename(script))[0]
    os.makedirs(out, exist_ok=True)
    HELD[:] = held                         # before the processes begin: they see it as it is then
    with multiprocessing.get_context("fork").Pool(os.cpu_count()) as pool:
        ims = pool.map(number, range(len(held)))
    for i in range(0, len(ims), COLS * ROWS):
        some = ims[i:i + COLS * ROWS]
        sheet = Image.new("RGB", (COLS * SIZE[0], -(-len(some) // COLS) * SIZE[1]), "white")
        for j, im in enumerate(some):
            sheet.paste(im, (j % COLS * SIZE[0], j // COLS * SIZE[1]))
        path = os.path.join(out, f"{name}-{i // (COLS * ROWS) + 1}.png")
        sheet.save(path)
        print("wrote", path)


HELD = []


def number(i):
    return drawn(HELD[i])


if __name__ == "__main__":
    main()
