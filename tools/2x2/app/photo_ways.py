"""How many 2x2 cubes fit the same six photos, taken in any order and any way round? For the app's plan (#166).

A 2x2 has no centres: a photo doesn't say which face it shows, so every order and every way round is tried. The first photo stays in front, as it was taken; a cube counts once, however it is held.
"question": how many looks of top, front and right those cubes have when the first photo is in front.

Run:  python3 tools/2x2/app/photo_ways.py [N]        (N random cubes, and N with only Step 3 left; 200 take about a minute)
"""
import importlib.util
import pathlib
import random
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("model_2x2", ROOT / "guides" / "2x2" / "model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
N = m.NORMAL


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def ring(face):
    """The four places of a face, clockwise seen from outside."""
    n = N[face]
    p = [next(q for q in m.SOLVED if dot(q, n) == 1)]
    while len(p) < 4:
        side = cross(p[-1], n)
        p.append(tuple(s + a * dot(p[-1], n) for s, a in zip(side, n)))
    assert len(set(p)) == 4 and all(q in m.SOLVED for q in p)
    return p


ORDER = "FURLDB"
RING = {f: ring(f) for f in ORDER}
SPOTS = [(f, i) for f in ORDER for i in range(4)]
INDEX = {(RING[f][i], f): k for k, (f, i) in enumerate(SPOTS)}


def clockwise(p):
    """The three stickers of a place, always the same way round."""
    a, b, c = [f for f in ORDER if dot(p, N[f]) == 1]
    return [INDEX[p, f] for f in ((a, b, c) if dot(cross(N[a], N[b]), N[c]) > 0 else (a, c, b))]


CORNERS = [clockwise(p) for p in m.SOLVED]
READY = {n: [c for c in CORNERS if max(k // 4 for k in c) == n] for n in range(6)}      # the corners that are complete with face number n


def letters(st):
    return [m.col(st, RING[f][i], N[f]) for f, i in SPOTS]


HOME = [[letters(m.SOLVED)[k] for k in c] for c in CORNERS]
KINDS = {tuple(h[(i + t) % 3] for i in range(3)): (n, t) for n, h in enumerate(HOME) for t in range(3)}
HOLDS = []
for a in ("", "x", "x2", "x'", "z", "z'"):
    for b in ("", "y", "y2", "y'"):
        st = m.run(f"{a} {b}")
        HOLDS.append([next(j for j, (g, i) in enumerate(SPOTS) if st[RING[f][k]][0] == RING[g][i] and m.col(st, RING[f][k], N[f]) == m.col(m.SOLVED, RING[g][i], N[g])) for f, k in SPOTS])
assert len({tuple(h) for h in HOLDS}) == 24


def turned_up(c):
    """How the twists are counted: from the U or D sticker."""
    return next(i for i, k in enumerate(c) if ORDER[k // 4] in "UD")


UP = [turned_up(c) for c in CORNERS]


def solvable(s):
    """Every corner once, and no corner turned by hand."""
    seen, twist = set(), 0
    for n, c in enumerate(CORNERS):
        k = KINDS.get(tuple(s[i] for i in c))
        if k is None:
            return False
        seen.add(k[0])
        twist += next(i for i in range(3) if s[c[i]] in ("white", "yellow")) - UP[n]
    return len(seen) == 8 and twist % 3 == 0


def fits(photos):
    """All cubes that have these six faces: {name of the cube: how it looks with the first photo in front}."""
    out, s = {}, [None] * 24

    def go(n, left):
        if n == 6:
            if solvable(s):
                out.setdefault(min("".join(s[k][0] for k in h) for h in HOLDS), set()).add(tuple(s))
            return
        tried = set()
        for p in left:
            for w in range(4 if n else 1):
                face = tuple(photos[p][(i + w) % 4] for i in range(4))
                if (face, tuple(sorted(photos[p]))) in tried:
                    continue
                tried.add((face, tuple(sorted(photos[p]))))
                s[n * 4:n * 4 + 4] = face
                if all(tuple(s[k] for k in c) in KINDS for c in READY[n]):
                    go(n + 1, [q for q in left if q != p])

    s[0:4] = photos[0]
    go(1, [1, 2, 3, 4, 5])
    return out


def count(name, cubes):
    many, question = Counter(), Counter()
    for st in cubes:
        s = letters(st)
        assert solvable(s)
        photos = [s[i * 4:i * 4 + 4] for i in range(6)]
        random.shuffle(photos)
        photos = [(p + p)[w:w + 4] for p in photos for w in [random.randrange(4)]]
        got = fits(photos)
        assert min("".join(s[k][0] for k in h) for h in HOLDS) in got          # the reader's own cube is among them
        many[len(got)] += 1
        question[len({v[:12] for looks in got.values() for v in looks})] += 1
    n = len(cubes)
    print(f"{name}, {n} cubes. One cube fits: {many[1] / n:.0%}. Up to four: {sum(v for k, v in many.items() if k < 5) / n:.0%}. Middle {sorted(many.elements())[n // 2]}, most {max(many)}.")
    print(f"    looks of top, front and right to choose from: middle {sorted(question.elements())[n // 2]}, most {max(question)}")


if __name__ == "__main__":
    size = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    random.seed(2)
    mixed = [m.run(" ".join(random.choice("RLUDFB") + random.choice(("", "'", "2")) for _ in range(20))) for _ in range(size)]
    count("Scrambled", mixed)
    late = []
    for st in mixed:
        s = m.Solver(st)
        s.white_layer(next(m.colours(s.st, p) for p in s.st if "white" in m.colours(s.st, p)))
        s.play("x2")
        s.corner_places()
        late.append(s.st)
    count("Only Step 3 left", late)
