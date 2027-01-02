#!/usr/bin/env python3
"""One sequence to remember for all pairs (#243)? A = one or two turns, X = a short sequence: A X A' X' and X A X' A', played from the solved shape. For
each X: what can all its A do together?

    python3 tools/bandaged-3x3-tiles/one_sequence.py [LONGEST X] [LONGEST A]
"""
import sys

import maze as Z
import pair_plan as Q

E, M = Z.EDGES, Z.M
BACK = {m: M.inverse(m) for m in M.MOVES}
inv = lambda w: tuple(BACK[m] for m in reversed(w))
then = lambda a, b: tuple(b[i] for i in a)
HERE = tuple(range(7))


def play(i, m, w):
    for mv in w:
        if (i, mv) not in E:
            return None
        i, s = E[i, mv]
        m = then(m, s)
    return i, m


def grow(i, m, longest, w=()):
    if w:
        yield w, i, m
    if len(w) < longest:
        for mv in M.MOVES:
            if (i, mv) in E and (not w or w[-1][0] != mv[0]):
                j, s = E[i, mv]
                yield from grow(j, then(m, s), longest, w + (mv,))


def main():
    lx, la = int(sys.argv[1]) if len(sys.argv) > 1 else 6, int(sys.argv[2]) if len(sys.argv) > 2 else 1
    fam = {}
    for first, second in ((la, lx), (lx, la)):
        for a, i, m in grow(0, HERE, first):
            for x, j, n in grow(i, m, second):
                if a[-1][0] == x[0][0] or x[-1][0] == a[-1][0]:
                    continue
                end = play(j, n, inv(a) + inv(x))
                if end and end[0] == 0 and end[1] != HERE:
                    short, long = (a, x) if first == la else (x, a)
                    key = min(long, inv(long))
                    fam.setdefault(key, {})[a + x + inv(a) + inv(x)] = end[1]
    print(len(fam), "sequences X with a use")
    rows = []
    for x, uses in fam.items():
        gens = [(" ".join(w), m, len(w)) for w, m in uses.items()]
        best = Q.plan(gens)[0][0][0]
        rows.append((best, len({frozenset((m, Q.back(m))) for m in uses.values()}), " ".join(x), uses))
    rows.sort(key=lambda r: r[0])
    for b, n, x, uses in rows[:12]:
        print(f"{b:.0f} turns on average" if b < 1e6 else "not all", "|", x, "|", n, "exchanges")
    for w, m in sorted(rows[0][3].items(), key=lambda v: len(v[0])):
        print("   ", " ".join(w), m)


if __name__ == "__main__":
    main()
