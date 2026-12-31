"""Checks the videos' cube and every command of a script, without the guide: made-up turns and made-up words, no film, no voice.

    python3 check.py             # seconds
    python3 check.py OUTDIR      # also a sheet of the made-up script's scenes, to look at

1. The same turns are blocked as in the QA's ../explore.py, on random walks. 2. Each turn ends as the cube after it, with and
without shadow faces: so it turns the right way. 3. A script with every command runs, and its frames last as long as it says; no
frame holds two texts. 4. A blocked turn, a B without the back face, a hidden block, a broken promise: each one stops the script.
"""
import os
import random
import sys
import tempfile

from PIL import Image, ImageChops, ImageDraw

import make as K
import stills

C, E = K.C, K.C.E
SCRAMBLE, FIRST = "F R F' U2 B U B' R' U", 5       # allowed turns; its way back, cut in two, is the made-up solve
CYCLE = SCRAMBLE                          # on a solved cube it moves three pairs
GOOD = f"""
solve SOLVE
voice Nobody
title Made-up title
card Made-up|card
text A test, with a card.
wait 1
card off
show solve
colour none
text A test sentence.|Its second line.
goal 1 3 yellow green red, white blue orange
text A quick step.
play 1 2
text The last step.
goal 2 3 all
play 2 2
same solved
text One turn is blocked.
outline blocks D
text Shadow faces come out.
during shadows left back bottom
text These three pairs change places.
follow WHO: {CYCLE}
speed 0.5
do {CYCLE}
text And back in.
shadows off
"""
BAD = {"a tile is in the way": "do D", "shadows back before it": "do B", "nobody sees": "follow HIDDEN: U",
       "not bring the blocks": "shadows left back bottom\nfollow WHO: " + CYCLE + "\ndo U", "no block": "outline white yellow",
       "nothing is in the way": "outline blocks U", "never turned as a whole": "do y"}


def walk(rng, length):
    a, b = C.START, E.start()
    for _ in range(length):
        yield a, b
        f = rng.choice([f for f in E.FACES if E.turn(b, f)])
        a, b = C.run(f, a), E.turn(b, f)


def blocked():
    rng, n = random.Random(3), 0
    for a, b in (x for _ in range(40) for x in walk(rng, 60)):
        for f in E.FACES:
            n += 1
            if bool(C.in_the_way(a, f)) == bool(E.turn(b, f)):
                sys.exit(f"{f} is blocked in one model and free in the other")
        for i, places in enumerate(b):
            cells = {tuple(c - 1 for c in p) for p in ([places[0]] if i == E.SINGLE else places)}
            if not all(set(t[2]) <= cells for t in a if t[3] == i):
                sys.exit("a block lies elsewhere than in explore.py")
    print(f"ok  {n} turns: blocked and free as in explore.py")


def flat(state, faces, move=None, part=0.0):
    im = Image.new("RGB", (900, 900), "#969ca6")
    C.draw(ImageDraw.Draw(im), state, C.BLOCKS, move, part, frozenset(), (), 450, 450, 70, faces, C.FAR if faces else 0.0)
    return im.resize((150, 150))


def turns():
    done = set()
    for a, _ in walk(random.Random(5), 400):
        for f in E.FACES:
            if C.in_the_way(a, f) or f in ("D", "L"):
                continue
            for mv in (f, f + "'", f + "2"):
                for faces in ((), ("back",), ("left", "back", "bottom")):
                    if (mv, faces) in done:
                        continue
                    done.add((mv, faces))
                    diff = ImageChops.difference(flat(a, faces, mv, 1.0), flat(C.run(mv, a), faces))
                    if max(hi for _, hi in diff.getextrema()) > 60:
                        sys.exit(f"{mv} {faces}: the end of the turn is not the cube after it")
    if len(done) != 36:
        sys.exit(f"only {len(done)} of 36 turns were seen")
    print("ok  36 turns end as the cube after them, without and with shadow faces")


def scripts(out):
    back = " ".join(m[0] + {"": "'", "'": "", "2": "2"}[m[1:]] for m in reversed(SCRAMBLE.split()))
    C.run(back, C.run(SCRAMBLE))
    after = C.run(CYCLE)
    moved = [b for b in sorted(C.BLOCKS) if [t for t in after if t[3] == b] != [t for t in C.START if t[3] == b]]
    names = {b: " ".join(sorted(C.NAME[b])) for b in C.BLOCKS}
    hidden = next(names[b] for b in C.BLOCKS if not any(sum(t[1]) > 0 for t in C.START if t[3] == b))
    words = lambda s: s.replace("WHO", ", ".join(names[b] for b in moved)).replace("HIDDEN", hidden)  # noqa: E731
    with tempfile.TemporaryDirectory() as folder:
        def write(name, text):
            path = os.path.join(folder, name)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        cut = back.split()
        solve = write("solve.txt", f"start {SCRAMBLE}\n1 {' '.join(cut[:FIRST])}\n2 {' '.join(cut[FIRST:])}\n")
        good, frames = write("made-up.txt", words(GOOD).replace("SOLVE", solve)), []
        secs = K.play(good, lambda pic, n: frames.append((pic, n)), voiced="guess")[0]
        if abs(sum(n for _, n in frames) / K.FPS - secs) > 0.1:
            sys.exit("the pictures do not last as long as the script")
        for pic, _ in frames:
            if pic.func is K.mix and any(K.last_of(pic.args[0]).args[0][k] != K.last_of(pic.args[1]).args[0][k] for k in K.WORDS):
                sys.exit("a frame holds two texts")
        for pic, _ in frames[::40]:
            if len(pic()) != K.OW * K.OH * 3:
                sys.exit("a picture has the wrong size")
        print(f"ok  every command, {sum(n for _, n in frames)} frames, no frame with two texts; one in 40 drawn")
        for want, text in BAD.items():
            try:
                K.play(write("bad.txt", words(text)))
            except SystemExit as why:
                if want not in str(why):
                    sys.exit(f"{text!r} stops with {why}, not with {want!r}")
            else:
                sys.exit(f"{text!r} did not stop the script")
        print(f"ok  {len(BAD)} wrong scripts stop")
        if out:
            stills.sheets(good, out)


if __name__ == "__main__":
    blocked()
    turns()
    scripts(sys.argv[1] if len(sys.argv) > 1 else None)
