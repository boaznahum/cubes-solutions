"""Every scene of a script on sheets, to look at before a film is made.

    python3 stills.py part1-story.txt OUTDIR             # each picture that stays for half a second or longer
    python3 stills.py part1-story.txt OUTDIR --turns     # and the middle of every turn
"""
import multiprocessing, os, pathlib, sys

from PIL import Image

import make as K

COLS, ROWS, SIZE = 3, 4, (640, 360)
HELD = []


def number(i): return Image.frombytes("RGB", (K.OW, K.OH), HELD[i]()).resize(SIZE, Image.LANCZOS)


def main():
    script, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); seen = [None]

    def look(pic, n):
        if pic.func is K.mix: return
        sc, move, part = pic.args
        if move:
            key = (repr(sc["state"]), move)
            if "--turns" in sys.argv and part >= .5 and key != seen[0]: seen[0] = key; HELD.append(pic)
        elif n >= K.FPS // 2: HELD.append(pic)
    K.play(script, look); K.D.borders(); K.background()
    with multiprocessing.get_context("fork").Pool(os.cpu_count()) as pool: ims = pool.map(number, range(len(HELD)), chunksize=1)
    for i in range(0, len(ims), COLS * ROWS):
        some = ims[i:i + COLS * ROWS]; sheet = Image.new("RGB", (COLS * SIZE[0], -(-len(some) // COLS) * SIZE[1]), "white")
        for j, im in enumerate(some): sheet.paste(im, (j % COLS * SIZE[0], j // COLS * SIZE[1]))
        path = out / f"{pathlib.Path(script).stem}-{i // (COLS * ROWS) + 1}.png"; sheet.save(path); print("wrote", path)


if __name__ == "__main__":
    main()
