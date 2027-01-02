"""How many pictures of the realistic cube the films would need (V2, #253): each different cube on them once, also half-turned ones.

    python3 count_cubes.py [part1-story.txt ...]      # all films, or only these; with --half, turns with 15 pictures a second

Nothing is drawn. sound/ must be there. A count for the order to the computer that draws them.
"""
import glob
import json
import os
import sys

import make as K

HALF = "--half" in sys.argv


def cubes(pic, seen, done):
    if id(pic) in done:
        return
    done[id(pic)] = pic                                       # kept, or another picture could get its id
    if pic.func is K.mix:
        for x in pic.args[:2]:
            cubes(x, seen, done)
        return
    sc, move, part = pic.args
    turning = move if 0 < part < 1 else None
    if turning or not sc["cases"]:
        faces = (sc["faces"], round(sc["far"], 3) if sc["faces"] else 0)
        seen.add((sc["state"], sc["colour"], turning, round(part, 4) if turning else 0, faces))
    if sc["goal"]:
        seen.add((sc["goal"]["state"], sc["goal"]["colour"], None, 0, (sc["goal"].get("faces", ()), 0)))


def main():
    names, everything = [x for x in sys.argv[1:] if x[0] != "-"] or sorted(glob.glob(os.path.join(K.HERE, "part?-*.txt"))), set()
    for name in names:
        seen, done, count = set(), {}, [0]

        def emit(pic, n):
            count[0] += 1
            if not (HALF and count[0] % 2 and pic.func is K.render and 0 < pic.args[2] < 1):
                cubes(pic, seen, done)
        part = os.path.splitext(os.path.basename(name))[0]
        K.play(name, emit, lengths=json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8")))
        print(f"{part}: {len(seen)} cubes, {len(seen - everything)} of them new", flush=True)
        everything |= seen
    print(f"all: {len(everything)} cubes, {sum(1 for k in everything if k[2])} of them turning")


if __name__ == "__main__":
    main()
