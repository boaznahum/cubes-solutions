"""Step 1 (the corners), two questions for the text of the page. Random scrambles of turns and twists, on the guide's model:

1. If the four white corners are in place, each turned any way where it sits, are the other four in place too?
2. Can a star's home still be read from the corners around it, when they are turned any way where they sit?

    python3 tools/polaris-cube/corners_check.py
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/polaris-cube"))
from model import CORNERS, START, cname, faces_of, run  # noqa: E402

FACES = sorted({f for c in CORNERS for f in faces_of(c)})
rng = random.Random(1)


def scramble(n=30):
    s = START
    for _ in range(n):
        name = cname(rng.choice(CORNERS))
        s = run((name if rng.random() < .7 else name.lower()) + rng.choice(("", "'")), s)
    return s


def colours(s, c):          # the three colours that the corner at place c shows, by place
    return {f: s[(c, f)].split(".")[1] for f in faces_of(c)}


home = {f: START[(c, f)].split(".")[1] for c in CORNERS for f in faces_of(c)}
piece = {frozenset(colours(START, c).values()): c for c in CORNERS}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
# the whole-puzzle holds: maps of the 8 places that keep all distances and are not mirrors
det = lambda a, b, c: (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))


def holds():
    a, b, c = [p for p in CORNERS if dot(p, CORNERS[0]) == 1][:3]
    from itertools import permutations
    for x, y, z in permutations(CORNERS, 3):
        if dot(x, y) == dot(a, b) and dot(y, z) == dot(b, c) and dot(x, z) == dot(a, c) and det(x, y, z) == det(a, b, c):
            m = {}
            for p in CORNERS:
                m[p] = next((q for q in CORNERS if (dot(q, x), dot(q, y), dot(q, z)) == (dot(p, a), dot(p, b), dot(p, c))), None)
            if None not in m.values():
                yield m


HOLDS = list(holds())
assert len(HOLDS) == 24, len(HOLDS)
white = [c for c in CORNERS if faces_of(c) and FACES[0] in faces_of(c)]
hit = bad = turned = unclear = 0
for _ in range(5000):
    s = scramble()
    at = {piece[frozenset(colours(s, c).values())]: c for c in CORNERS}      # home place -> where it is now
    for m in HOLDS:
        if all(at[c] == m[c] for c in white):
            hit += 1
            bad += any(at[c] != m[c] for c in CORNERS)
            if all(at[c] == m[c] for c in CORNERS):
                for f in FACES:
                    around = [colours(s, c) for c in CORNERS if f in faces_of(c)]
                    turned += len({x[f] for x in around}) > 1                          # the 4 corners don't show one colour here
                    unclear += len(set.intersection(*(set(x.values()) for x in around))) != 1
print(f"four corners of one face in place: {hit} times; another corner wrong: {bad}")
print(f"faces whose 4 corners show different colours: {turned} of {6 * (hit - bad)}; no single colour that all 4 have: {unclear}")
assert hit > 100 and not bad and not unclear
