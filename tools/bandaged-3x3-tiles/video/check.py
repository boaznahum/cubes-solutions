"""Checks the videos' cube and every command of a script, without the guide: made-up turns and made-up words, no film, no voice.

    python3 check.py             # seconds
    python3 check.py OUTDIR      # also a sheet of the made-up script's scenes, to look at

1. The same tiles, free faces and turns as in the guide's model.py, on random walks, in both holds. 2. Each turn, also of the whole
cube, ends as the cube after it, with and without shadow faces: so it turns the right way. 3. A script with every command runs, and its
frames last as long as it says; no frame holds two texts. 4. Each kind of wrong script stops.
"""
import os
import random
import sys
import tempfile

from PIL import Image, ImageChops, ImageDraw

import make as K
import stills

C, M = K.C, K.C.M
LOOP = M.LAYER["loop"]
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
during shadows left back bottom
goal 1 3 step1
text A quick step.
play 1 2
text The whole cube.
hold orange
text The last step, in two.
goal 2 3 all
play 2.1 1
play 2.2 1
text One turn is blocked.
outline blocks B
cases last 3
text The guide's cubes.
wait 1
cases off
lies yellow-green-red: bottom back left
outline place top front left
text One tile.
outline tile right single corner
text This corner goes on.
follow white-green-red: {LOOP}
speed 0.5
do {LOOP}
text The numbers on the loop.
times 2.4 = 2
wait 1
text All of them go on.
follow white-green-red, white-green-orange, yellow-blue-red, yellow-blue-orange, yellow-green-orange: {LOOP}
wait 1
do {LOOP}
text The whole cube by letters, and back in.
do x y
shadows off
"""
BAD = {"a tile is in the way": "do D", "shadows back before it": "move R\ndo B", "shadows left before it": "do L", "nobody sees": "follow yellow-green-red: U",
       "not bring the blocks": f"shadows left back bottom\nhold orange\nfollow white-green-red: {LOOP}\ndo U", "no block": "outline white yellow",
       "nothing is in the way": "outline blocks U", "hold orange": "do c", "no tile": "outline tile top yellow-green-red", "can't be seen": "play 2 1",
       "is not top front left": "lies yellow-green-red: top front left", "is at number": "hold orange\ntimes 2.3 = 1", "there are: times": "times 5 = 1", "no place": "outline place top left", "there are: cases": "cases green"}


def same(a, st, hold):
    """The film's cube a and the model's st: the same tiles at the same places?"""
    want = {(c, held(n), frozenset(held(p) for p in ps)) for c, n, ps in M.tiles(st) for held in [hold]}
    return {(c, n, frozenset(ps)) for c, n, ps, _ in a} == want


def walk(rng, length):
    """Free turns on both, in the hold of step 1."""
    a, st = C.START, dict(M.SOLVED)
    for _ in range(length):
        yield a, st
        mv = rng.choice(M.free(st)) + rng.choice(("", "'", "2"))
        a, st = C.run(mv, a), M.move(st, mv)


def blocked():
    rng, n = random.Random(3), 0
    orange = lambda q: (q[2], q[0], q[1])  # noqa: E731      as figures.py holds it
    for a, st in (x for _ in range(40) for x in walk(rng, 60)):
        n += 1
        if not same(a, st, tuple) or not same(C.run("c", a), st, orange) or C.run("y' x'", a) != C.run("c", a):
            sys.exit("the cube lies otherwise than in the guide's model")
        if {f for f in C.FACES if not C.in_the_way(a, f)} != set(M.free(st)):
            sys.exit("other faces are free than in the guide's model")
        held = C.run("c", a)
        for letter, face in M.HAND.items():
            if (face in M.free(st)) != (not C.in_the_way(held, letter)) or face in M.free(st) and not same(C.run(letter, held), M.move(st, face), orange):
                sys.exit(f"{letter} with orange on top is not {face} of the guide's model")
    print(f"ok  {n} cubes: the same tiles, free faces and turns as in the guide's model, in both holds")


def flat(state, faces, move=None, part=0.0):
    im = Image.new("RGB", (900, 900), "#969ca6")
    C.draw(ImageDraw.Draw(im), state, C.BLOCKS, move, part, frozenset(), (), 450, 450, 70, faces, C.FAR if faces else 0.0)
    return im.resize((150, 150))


def turns():
    done = set()
    for a, _ in walk(random.Random(5), 500):
        for a in (a, C.run("c", a)):
            for f in "UFRBLxyc":
                if f in C.FACES and C.in_the_way(a, f):
                    continue
                for mv in (f, f + "'", *([f + "2"] if f != "c" else [])):
                    for faces in ((), ("back",), ("left", "back", "bottom")):
                        if (mv, faces) in done:
                            continue
                        done.add((mv, faces))
                        diff = ImageChops.difference(flat(a, faces, mv, 1.0), flat(C.run(mv, a), faces))
                        if max(hi for _, hi in diff.getextrema()) > 60:
                            sys.exit(f"{mv} {faces}: the end of the turn is not the cube after it")
    if len(done) != 69:
        sys.exit(f"only {len(done)} of 69 turns were seen")
    print("ok  69 turns, also of the whole cube, end as the cube after them, without and with shadow faces")


def scripts(out):
    with tempfile.TemporaryDirectory() as folder:
        def write(name, text):
            path = os.path.join(folder, name)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        solve = write("solve.txt", f"start R U'\n1.1 U\n1.2 R'\nhold c\n2.1 {LOOP}\n2.2 U F2 R F' U' R' F'\n")
        good, frames = write("made-up.txt", GOOD.replace("SOLVE", solve)), []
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
                K.play(write("bad.txt", text))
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
