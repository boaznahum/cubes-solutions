"""How many different cubes do six photos of a 2x2 fit, when nothing says which face a photo shows or which way round it is?
The QA's own count, written without looking at the app's (#166): every photo in every place and every turn, pruned corner by corner.
A fit is a cube with the 8 right corners (not mirrored), whose twists add up. Cubes that differ only in how they are held count once.

Run from the repository root:  python3 tools/2x2/qa/photo_fits.py [CUBES] [SEED]      (300 cubes: a few seconds)
"""
import collections
import importlib.util
import itertools
import pathlib
import random
import sys

spec = importlib.util.spec_from_file_location("m2", pathlib.Path(__file__).resolve().parents[3] / "guides/2x2/model.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

# each face: its four corners, clockwise as one looks straight at it
RING = {"U": ("UBL", "UBR", "UFR", "UFL"), "D": ("DFL", "DFR", "DBR", "DBL"), "F": ("UFL", "UFR", "DFR", "DFL"),
        "B": ("UBR", "UBL", "DBL", "DBR"), "R": ("UFR", "UBR", "DBR", "DFR"), "L": ("UBL", "UFL", "DFL", "DBL")}
# each corner: its three faces, clockwise as one looks at the corner, U or D first
TURN = {"UFR": "URF", "UFL": "UFL", "UBL": "ULB", "UBR": "UBR", "DFR": "DFR", "DFL": "DLF", "DBL": "DBL", "DBR": "DRB"}
FACES = "UFRLBD"
solved = {c: tuple(M.col(M.SOLVED, M.pos(c), M.NORMAL[f]) for f in t) for c, t in TURN.items()}
PIECE = {}                                      # three colours, clockwise -> which corner, and how it is turned
for c, k in solved.items():
    for i in range(3):
        PIECE[k[i:] + k[:i]] = (c, i)
assert len(PIECE) == 24


def photos(st):
    return [tuple(M.col(st, M.pos(c), M.NORMAL[f]) for c in RING[f]) for f in FACES]


def fits(ph):
    """The different cubes. The first photo stays on U as it is: that takes away the 24 ways to hold the cube."""
    found = set()

    def go(k, sticker, left):
        if k == 6:
            got = [PIECE.get(tuple(sticker[f, c] for f in t)) for c, t in TURN.items()]
            if None not in got and len({g[0] for g in got}) == 8 and sum(g[1] for g in got) % 3 == 0:
                found.add(tuple(sorted(sticker.items())))
            return
        f = FACES[k]
        for i in left:
            for r in range(4):
                s = {**sticker, **{(f, c): ph[i][(j + r) % 4] for j, c in enumerate(RING[f])}}
                seen = set()
                for c in RING[f]:               # a corner with all three stickers must be a real one, and only once
                    if all((g, c) in s for g in TURN[c]) and tuple(s[g, c] for g in TURN[c]) not in PIECE:
                        break
                else:
                    go(k + 1, s, left - {i})

    go(1, {("U", c): ph[0][j] for j, c in enumerate(RING["U"])}, frozenset(range(1, 6)))
    return held_once(found)


ROTATIONS = [f"{a} {b}".split() for a, b in itertools.product(("", "x", "x'", "x2", "z", "z'"), ("", "y", "y'", "y2"))]


def held_once(found):
    """Equal photos can give one cube in two holds: count it once."""
    whole = set()
    for one in found:
        s = dict(one)
        names = []
        for turn in ROTATIONS:
            n = {}
            for (f, c) in s:
                g, p = f, c
                for mv in turn:
                    g, p = MOVED[mv][g, p]
                n[g, p] = s[f, c]
            names.append(tuple(sorted(n.items())))
        whole.add(min(names))
    return whole


def moved(mv):
    """Where each sticker goes when the whole cube turns."""
    st, out = M.run(mv), {}
    home = {(M.pos(c), M.NORMAL[f]): (f, c) for c, t in TURN.items() for f in t}
    for c, t in TURN.items():
        for f in t:
            p = M.pos(c)
            out[home[st[p][0], M.m3.sticker(st, p, M.NORMAL[f])]] = (f, c)
    return out


MOVED = {mv: moved(mv) for mv in ("x", "x'", "x2", "y", "y'", "y2", "z", "z'")}

if __name__ == "__main__":
    n, seed = (int(a) for a in (sys.argv[1:] + ["300", "7"][len(sys.argv) - 1:])[:2])
    rnd, count = random.Random(seed), collections.Counter()
    for _ in range(n):
        st = M.run(" ".join(rnd.choice("RUF") + rnd.choice(("", "'", "2")) for _ in range(40)))
        ph = [(lambda r: p[r:] + p[:r])(rnd.randrange(4)) for p in photos(st)]
        rnd.shuffle(ph)
        k = len(fits(ph))
        assert k >= 1
        count[k] += 1
    print(f"{n} random cubes; how many cubes the six photos fit:", dict(sorted(count.items())), f"-> only one: {100 * count[1] / n:.1f} of 100")
