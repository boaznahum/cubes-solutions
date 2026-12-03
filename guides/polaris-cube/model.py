"""Computer model of the Polaris Cube, used to check every sequence on the page.

Status: first draft. It models only the Skewb part of the puzzle. The corner
spin (60 deg, see README.md "Assumptions") is not modelled yet, because we
don't yet know which pieces move with a corner.

Model (Skewb part):
  - The cube is centred at the origin with faces at x, y, z = +-1.
  - 8 corners at (+-1, +-1, +-1), each with 3 stickers.
    6 centres (the stars) at the face middles, 1 sticker each.
  - A sticker is (position, outward normal). Its colour is the face it
    started on: U, D, R, L, F, B.
  - A turn is named by a corner, e.g. "URF". It turns the half of the puzzle
    on that corner's side (the corner, its 3 neighbours and 3 centres)
    120 deg clockwise, seen from outside that corner. "'" turns it back.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
from itertools import product

AXIS = {"U": (0, 1, 0), "D": (0, -1, 0), "R": (1, 0, 0),
        "L": (-1, 0, 0), "F": (0, 0, 1), "B": (0, 0, -1)}
FACE = {v: k for k, v in AXIS.items()}


def add(*vs):
    return tuple(map(sum, zip(*vs)))


def corner(name):
    """'URF' -> (1, 1, 1)."""
    return add(*(AXIS[c] for c in name))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def rot(a, v):
    """Turn v 120 deg clockwise about corner axis a, seen from outside the corner."""
    w = cross(a, v)
    d = dot(a, v)
    out = tuple(-x - y + d * z for x, y, z in zip(v, w, a))
    assert all(x % 2 == 0 for x in out)
    return tuple(x // 2 for x in out)


def solved():
    s = {}
    for p in product((-1, 1), repeat=3):          # corners
        for i in range(3):
            n = tuple(p[j] if j == i else 0 for j in range(3))
            s[(p, n)] = FACE[n]
    for n in AXIS.values():                        # centres
        s[(n, n)] = FACE[n]
    return s


START = solved()


def turn(s, name, k=1):
    a = corner(name)
    for _ in range(k % 3):
        t = dict(s)
        for (p, n), c in s.items():
            if dot(p, a) > 0:
                t[(rot(a, p), rot(a, n))] = c
        s = t
    return s


def run(seq, s=START):
    """Apply a move string such as "URF ULB' URF'"."""
    for m in seq.split():
        k = 2 if m.endswith("'") else 1
        s = turn(s, m.rstrip("'"), k)
    return s


def moved(s):
    return {k for k in s if s[k] != START[k]}


# The sequences on the page and what each must do. None yet: the page has no
# sequences. Each one added to the page goes here first.
CHECKS = {}


def main():
    assert len(START) == 8 * 3 + 6
    for name in ("URF", "ULB", "DRB", "DLF"):
        a = corner(name)
        half = {p for p, n in START if dot(p, a) > 0}
        assert len([p for p in half if 0 in p]) == 3                    # 3 centres
        assert len([p for p in half if 0 not in p]) == 4                # 4 corners
        assert run(f"{name} {name} {name}") == START                    # 3 turns = solved
        assert run(f"{name} {name}'") == START
        print(f"ok  {name}: turns 4 corners + 3 centres, 3 turns = solved")
    # clockwise seen from outside URF: the U sticker of URF goes to the R face
    s = turn(START, "URF")
    assert s[((1, 1, 1), AXIS["R"])] == "U"
    print("ok  URF turns clockwise (U sticker of URF goes to R)")
    for seq, want in CHECKS.items():
        got = moved(run(seq))
        assert got == want, f"{seq}: got {got}, want {want}"
        print(f"ok  {seq}")


if __name__ == "__main__":
    main()
