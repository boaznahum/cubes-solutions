"""Does a clip show the real puzzle? Reads each piece's 3 x 3 matrix at the rests of a clip and compares with model.py.

It doesn't use the drawing's own bookkeeping: from the matrix alone it works out which place every piece is in and
which way each of its coloured faces looks, and asks model.run() of the moves so far for the same thing.

    from clip_state_check import compare
    compare("URF' ULF", matrices, twist=60)        # AssertionError with the first wrong pieces

matrices: {piece: matrix} with real3d.py's piece names, model axes (right, up, front). twist: degrees that every
corner is twisted at this rest (0 = cube shape). whole: a matrix, how the whole puzzle is turned against the first hold.

    python3 clip_state_check.py                    # tests itself: turns the pieces by plain geometry, and slips
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
from model import AXIS, CORNERS, LEAF_CHECKS, START, STAR_ALG, corner, faces_of, rot, run  # noqa: E402

PIECES = [("star", f) for f in AXIS.values()] + [("corner", c) for c in CORNERS] + [
    ("leaf", c, f) for c in CORNERS for f in faces_of(c)]


def spin(axis, deg):
    """Matrix, anticlockwise seen from outside."""
    k = np.array(axis, float) / np.linalg.norm(axis)
    t = math.radians(deg)
    cross = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return math.cos(t) * np.eye(3) + math.sin(t) * cross + (1 - math.cos(t)) * np.outer(k, k)


def whole_numbers(v, what):
    r = np.round(v)
    assert np.abs(v - r).max() < 1e-3, f"{what} isn't at a rest: {np.round(v, 3)}"
    return tuple(int(x) for x in r)


def surfaces(piece):
    """[(the place it is at home, the way it looks)] of a piece's coloured faces."""
    if piece[0] == "star":
        return [((piece[1], piece[1]), piece[1])]
    if piece[0] == "corner":
        return [((piece[1], f), f) for f in faces_of(piece[1])]
    return [(piece, piece[2]), (piece, rot(piece[1], piece[2]))]


def compare(moves, matrices, twist=60, whole=None):
    want, seen, wrong = run(moves), set(), []
    back = np.eye(3) if whole is None else np.array(whole, float).T
    assert set(matrices) == set(PIECES), "not the 38 pieces"
    for piece, m in matrices.items():
        m = back @ np.array(m, float)
        if piece[0] == "star":
            at = whole_numbers(m @ np.array(piece[1], float), piece)
            place = {(piece[1], piece[1]): (at, at)}
            faces = [(at, at)]
        else:
            c = whole_numbers(m @ np.array(piece[1], float), piece)
            m = spin(c, -twist) @ m
            looks = [whole_numbers(m @ np.array(f, float), piece) for _, f in surfaces(piece)]
            assert all(f in faces_of(c) for f in looks), f"{piece} looks out of the puzzle"
            if piece[0] == "corner":
                place = {home: (c, f) for (home, _), f in zip(surfaces(piece), looks)}
            else:
                assert looks[1] == rot(c, looks[0]), f"{piece}: its second face is on the wrong side"
                place = {piece: ("leaf", c, looks[0])}
            faces = [(c, f, piece[0], i if piece[0] == "leaf" else 0) for i, f in enumerate(looks)]   # a leaf has 2 sides
        seen.update(faces)
        for home, now in place.items():
            if want[now] != START[home]:
                wrong.append((START[home], "stands where model.py has", want[now]))
    assert not wrong, f"after {moves or 'nothing'}: {len(wrong)} wrong, first {wrong[:3]}"
    assert len(seen) == 78, f"{len(seen)} coloured surfaces, not 78"


def by_geometry(moves):
    """The matrices after `moves`, all corners twisted by 60: a turn takes every piece whose middle is on that side."""
    mats = {p: np.eye(3) if p[0] == "star" else spin(p[1], 60) for p in PIECES}
    middle = {p: np.array(p[1], float) if p[0] != "leaf" else
              np.array(p[2], float) + np.array(rot(p[1], p[2]), float) + 0.25 * np.array(p[1], float) for p in PIECES}
    for move in moves.split():
        name, deg = move.rstrip("'"), 120 if move.endswith("'") else -120
        a = np.array(corner(name), float)
        for p in PIECES:
            v = mats[p] @ middle[p]
            if name.islower():
                go = p[0] != "star" and np.allclose(mats[p] @ np.array(p[1], float), a)
            else:
                go = v @ a > 0
            if go:
                mats[p] = spin(a, deg) @ mats[p]
    return mats


def main():
    for seq in [STAR_ALG, *LEAF_CHECKS]:
        words = seq.split()
        for n in range(len(words) + 1):
            compare(" ".join(words[:n]), by_geometry(" ".join(words[:n])))
    print("ok  plain geometry and model.py agree after every move of the star algorithm and of all the elevators")
    half = spin((0, 1, 0), 180)
    mats = by_geometry(STAR_ALG)
    compare(STAR_ALG, {p: half @ m for p, m in mats.items()}, whole=half)
    slips = {"one move the other way": by_geometry(STAR_ALG.replace("ULF URF", "ULF' URF", 1)),
             "one move left out": by_geometry(" ".join(STAR_ALG.split()[:-1])),
             "one leaf too far": {**mats, PIECES[-1]: spin(PIECES[-1][1], 120) @ mats[PIECES[-1]]}}
    for name, bad in slips.items():
        try:
            compare(STAR_ALG, bad)
        except AssertionError:
            continue
        sys.exit(f"the slip '{name}' wasn't found")
    print("ok  each of these slips is found:", ", ".join(slips))


if __name__ == "__main__":
    main()
