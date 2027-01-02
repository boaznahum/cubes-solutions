"""Step 1 without lists and without testing three positions: turn a side, always the same way round, and stop at the first position
where another side can turn (or where the cube is ready). Each side has its own way round. Which ways and which order of the sides end always, and how fast?

    python3 -B tools/bandaged-3x3-tiles/first_stop.py"""
import itertools

import one_list as O
from one_list import FREE, GOAL, M, index, states

NEXT = {(i, f, s): index[M.shape(M.move(st, f + s))] for i, st in enumerate(states) for f in FREE[i] for s in ("", "'")}


def play(sides, way):
    known = {}
    for i in range(len(states)):
        path, at = [], (i, None)
        while at not in known and at[0] != GOAL:
            if any(at == p for p, _ in path):
                return None
            s, just = at
            f = next((f for f in sides if f in FREE[s] and f != just), None)
            if f is None:
                return None
            q, n = s, 0
            while True:
                q, n = NEXT[q, f, way[f]], n + 1
                if q == GOAL or n == 4 or len(FREE[q]) > 1:
                    break
            path.append((at, n))
            at = (q, f)
        total = known.get(at, 0)
        for p, n in reversed(path):
            total += n
            known[p] = total
        known.setdefault((i, None), 0)
    ns = [known[i, None] for i in range(len(states))]
    return sum(ns) / len(ns), max(ns)


if __name__ == "__main__":
    good = []
    for sides in itertools.permutations("UFRB"):
        for w in itertools.product(["", "'"], repeat=4):
            way = dict(zip("UFRB", w))
            if r := play(sides, way):
                good.append((r, [M.COLOUR[f] for f in sides], {M.COLOUR[f]: "clockwise" if not v else "anticlockwise" for f, v in way.items()}))
    print(len(good), "of", 24 * 16, "always end (quarter turns counted)")
    for g in sorted(good, key=lambda g: g[0][0])[:6] + sorted(good, key=lambda g: g[0][1])[:4]:
        print(f"{g[0][0]:.1f} on average, {g[0][1]} at most", *g[1:])
