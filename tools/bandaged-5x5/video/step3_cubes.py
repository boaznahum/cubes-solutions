"""Finds a real scrambled cube for each swap of the guide's step 3, for part4-step3.txt.

    python3 step3_cubes.py 600        # tries the scrambles full:1:0 ... full:1:599; writes step3_cubes.txt

Each cube is a test scramble after steps 1 and 2 (and, if needed, some swaps), held as in the guide's picture
(no turn before the swap), where the swap brings all the tiles it moves home. Chosen: the fewest wrong tiles.
A line of step3_cubes.txt: the swap (L-back = left of centre, front and back), wrong tiles before, the
scramble, all the moves up to that moment.
"""
import multiprocessing
import os
import sys

COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 600
sys.argv = sys.argv[:1]
import solve as V  # noqa: E402
from solve import HERE, T, YS, m  # noqa: E402

SWAPS = {"L-back": m.STEP4["left: front and back"], "L-left": m.STEP4["left: front and left face"],
         "R-back": m.STEP4["right: front and back"], "R-right": m.STEP4["right: front and right face"],
         "double": next(iter(m.STEP4_DOUBLE.values()))}
PLACES = dict(zip(SWAPS, [[p] for p in m.STEP4_SWAP.values()] + list(m.STEP4_DOUBLE_SWAP.values())))
CENTRE = {"F": (0, 0, 2), "B": (0, 0, -2), "R": (2, 0, 0), "L": (-2, 0, 0), "U": (0, 2, 0), "D": (0, -2, 0)}


def wrong_places(st):
    """The places (face, side) with a tile that is not of the face's colour, whatever the hold."""
    loc = m.where(st)
    now = {f: next(g for g, c in CENTRE.items() if c == loc[CENTRE[f]]) for f in "FBRL"}
    return [at for home, at in m.tile_places(st).items() if at and at[0] != now[home[0]]]


def wrong(st):
    return len(wrong_places(st)) + len(T.down(st))


def one(i):
    r = V.Rec(T.make("full", 1, i))
    T.hold_by_centres(r)
    V.beginner(r, ["cross", "corners"], T.yellow_ok)
    T.step2(r)
    met = []
    while wrong(r.st):
        n, best = wrong(r.st), None
        for y in YS:
            s1 = m.run(y, r.st)
            for name, seq in SWAPS.items():
                s2 = m.run(seq, s1, m.BARS, check=True)
                left = wrong(s2)
                if n - left == (4 if name == "double" else 2):
                    met.append((name, n, i, V.tidy(T.join(r.log, y))))
                if best is None or left < best[0]:
                    best = (left, T.join(y, seq))
        assert best[0] < n, "no swap brings a tile home"
        r.st = m.run(best[1], r.st, m.BARS, check=True)
        r.log = T.join(r.log, best[1])
    assert any(T.yellow_ok(m.run(y, r.st)) for y in YS) and not T.down(r.st)
    return met


if __name__ == "__main__":
    best = {}
    with multiprocessing.Pool() as pool:
        for met in pool.imap_unordered(one, range(COUNT), chunksize=5):
            for x in met:
                if x[0] not in best or (x[1], len(x[3]), x) < (best[x[0]][1], len(best[x[0]][3]), best[x[0]]):
                    best[x[0]] = x
    with open(os.path.join(HERE, "step3_cubes.txt"), "w") as f:
        for name in SWAPS:
            _, n, i, seq = best[name]
            print(name, f"{n} wrong, scramble {i}")
            f.write(f"{name} {n} full:1:{i} {seq}\n")
