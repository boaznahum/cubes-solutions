"""How many realistic cubes the new scripts need that the finished videos don't have: what must still be drawn.

    python3 drawn_already.py          # each part*.txt that a new full video takes (-v2 where there is one), against all old scripts

It only counts, from the scripts; whether the old pictures are really there says "realistic.py SCRIPT CUBES_DIR --count --half".
"""
import os
import sys

import make as K
import realistic
from full import PARTS as NEW

PARTS = [(part.removesuffix("-v2"), name) for part, name in NEW]      # the videos of 2026-12-22


def needed(name):
    keys = {}

    def look(pic, n):
        for key in realistic.cubes(pic, K):
            keys[key] = None
    out, sys.stdout = sys.stdout, open(os.devnull, "w")
    K.play(os.path.join(K.HERE, name + ".txt"), look, voiced=False, half=True)
    sys.stdout = out
    return keys


if __name__ == "__main__":
    have, total = set(), [0, 0, 0]
    for part, _ in PARTS:
        have |= needed(part).keys()
    print(f"the finished videos: {len(have)} cubes")
    for part, _ in PARTS:
        name = part + "-v2" if os.path.exists(os.path.join(K.HERE, part + "-v2.txt")) else part
        need = needed(name)
        new = [k for k in need if k not in have]
        have |= set(new)
        faces = sum(len(k) > 3 for k in new)
        print(f"{name}: {len(need)} cubes, {len(new)} to draw, {faces} of them with shadow faces")
        total = [a + b for a, b in zip(total, (len(need), len(new), faces))]
    print("all: {} cubes, {} to draw, {} of them with shadow faces".format(*total))
