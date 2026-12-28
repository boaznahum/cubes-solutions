"""Three frames of every turn of a script on one sheet, drawn, without voice: do ticks, outlines and floating sides go with the turn?

    python3 turn_stills.py part3-step2.txt OUT.png [FROM TO]       # only the turns with these numbers, from 0; at most 16 fit well
"""
import sys

from PIL import Image

import make as K

SIZE = (640, 360)


def main(script, out, first=0, last=16):
    turns, before = [], [None]

    def look(pic, n):
        move = pic.args[1] if pic.func is K.render else None
        if move:
            now = (id(pic.args[0]["state"]), pic.args[0]["at"], pic.args[0]["text"])
            if now != before[0]:
                turns.append([])
            before[0] = now
            turns[-1].append(pic)
        else:
            before[0] = None
    K.play(script, look, voiced="guess", half=True)
    turns = turns[int(first):int(last)]
    sheet = Image.new("RGB", (3 * SIZE[0], len(turns) * SIZE[1]))
    for y, pics in enumerate(turns):
        for x, part in enumerate((0.1, 0.5, 1)):
            im = Image.frombytes("RGB", (K.OW, K.OH), pics[int(part * (len(pics) - 1))]()).resize(SIZE)
            sheet.paste(im, (x * SIZE[0], y * SIZE[1]))
    sheet.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main(*sys.argv[1:])
