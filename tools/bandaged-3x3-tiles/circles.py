#!/usr/bin/env python3
"""The pairs by circles of three only (#243): which circles are needed, and what a solve costs. Prints for each choice of the
five shortest circles the turns on average and its table of cases.

    python3 tools/bandaged-3x3-tiles/circles.py [--tables]
"""
import itertools
import sys

import pair_plan as Q
import maze as Z

M = Z.M
PLACES = M.order(M.SOLVED)
CIRCLES = {
    "A": "F R F' U2 B U B' R' U",
    "C": "F R F' U' R B U B' R2",
    "D": "F R2 B' R' B U R' F' U'",
    "G": "R B U R' F' U' F R2 B' R2",
    "H": "R B U2 F' U' F R U' B' R2",
}


def exchange(seq):
    st = M.run(seq)
    assert M.shape(st) == M.shape(M.SOLVED), seq
    now = M.order(st)
    return tuple(now.index(b) for b in PLACES)          # the pair at place i goes to place m[i]


GENS = {n: (n, exchange(s), len(s.split())) for n, s in CIRCLES.items()}

if __name__ == "__main__":
    for n, (_, m, c) in GENS.items():
        i = next(i for i in range(7) if m[i] != i)
        print(n, c, CIRCLES[n], "|", " -> ".join(PLACES[k] for k in (i, m[i], m[m[i]], i)))
    for k in (3, 4, 5):
        for names in itertools.combinations(GENS, k):
            avg, rows = Q.table([GENS[n] for n in names], 5)
            if avg > 1e6:
                continue
            print(f"{''.join(names)}: {avg:.0f} turns on average, {len(rows)} cases, longest row {max(len(r[2]) for r in rows)} sequences")
            if "--tables" in sys.argv:
                for t, group in itertools.groupby(rows, key=lambda r: r[0]):
                    print("   home", PLACES[t] + ":", "; ".join(f"at {PLACES[x]}: {' '.join(r)}" for _, x, r, _ in group))
