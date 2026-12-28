"""Step 1 (the corners) without any twist and without "white down": an idea of the QA (2026-12-26).

The three colours of a corner always come in the same order round it, however it is twisted. So the reader looks straight
at the corner done last (now at the bottom front left): the colour that follows white, going round one way, is the one the
next corner must have too, beside white. This finds which way round, then solves random scrambles with only that rule.

    python3 tools/polaris-cube/step1_no_twist.py [scrambles, default 2000]
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/polaris-cube"))
from model import AXIS, CORNERS, START, cname, corner, faces_of, rot, run  # noqa: E402

DRF, DLF, ULF, URB, DLB = (corner(n) for n in ("DRF", "DLF", "ULF", "URB", "DLB"))


def whole(s, f):
    """The whole puzzle turned: what was at p is at f(p)."""
    return {(k[0], f(k[1]), f(k[2])) if k[0] == "leaf" else (f(k[0]), f(k[1])): v for k, v in s.items()}


def left(v):                    # the right face comes to the front, the top stays on top
    return -v[2], v[1], v[0]


def tip(v):
    return v[0], -v[2], v[1]


def half(v):
    return -v[0], v[1], -v[2]


def holds():
    out, todo = {}, [lambda v: v]
    while todo:
        f = todo.pop()
        key = tuple(f(c) for c in CORNERS)
        if key not in out:
            out[key] = f
            todo += [lambda v, f=f, g=g: g(f(v)) for g in (left, tip)]
    return list(out.values())


HOLDS = holds()
assert len(HOLDS) == 24


def colours(s, p):
    return {s[(p, f)].split(".")[1] for f in faces_of(p)}


def after_white(s, p, clockwise):
    """The colour next to white on the corner at p, going round it, as you look straight at it."""
    f = next(f for f in faces_of(p) if s[(p, f)].endswith("." + WHITE))
    f = rot(p, f) if clockwise else rot(p, rot(p, f))
    return s[(p, f)].split(".")[1]


def placed(s):
    """Are all 8 corners in their places, as seen from some hold? How each is twisted doesn't matter."""
    return any(all(colours(s, f(c)) == colours(START, c) for c in CORNERS) for f in HOLDS)


def step1(s, clockwise):
    """Returns the state and the number of turns, or None if the rule leads nowhere."""
    s = whole(s, next(f for f in HOLDS if WHITE in colours(whole(s, f), DRF)))       # any white corner, no twist
    turns = 0
    for k in range(3):
        s = whole(s, left)
        want = {WHITE, after_white(s, DLF, clockwise)}
        find = lambda: [p for p in CORNERS if p != DLF and want <= colours(s, p)]
        p, = find()
        if p == DLB:                                  # the second corner only
            if k:
                return None
            s, turns = whole(run("URF", whole(s, half)), half), turns + 1
            p, = find()
        if p != DRF:
            if p not in (ULF, URB):
                return None
            s, turns = run("URF'" if p == ULF else "URF", s), turns + 1
    return s, turns


if __name__ == "__main__":
    n, rng = int((sys.argv[1:] or [2000])[0]), random.Random(4)
    WHITE = "B"                                       # Boaz's white
    for clockwise in (True, False):
        good, most = 0, 0
        for _ in range(n):
            s = START
            for _ in range(30):
                name = cname(rng.choice(CORNERS))
                s = run((name if rng.random() < .7 else name.lower()) + rng.choice(("", "'")), s)
            r = step1(whole(s, rng.choice(HOLDS)), clockwise)
            if r and placed(r[0]):
                good, most = good + 1, max(most, r[1])
        print(f"the colour next to white, going {'clockwise' if clockwise else 'anticlockwise'}: "
              f"all 8 corners in place on {good} of {n} scrambles, at most {most} turns")
