#!/usr/bin/env python3
"""First looks for the method (#243): what can be reached with fewer sides, how far a walk by a plain rule gets, and which
short words, played again and again from the solved shape, exchange pairs.

    python3 tools/bandaged-3x3-tiles/method_try.py stages | walk | words
"""
import itertools
import sys
from collections import Counter

import maze as Z

M, E, N, FREE = Z.M, Z.EDGES, Z.N, Z.FREE
HERE = tuple(range(7))
then = lambda a, b: tuple(b[i] for i in a)
HOME = [i for i in range(N) if Z.arms(i) == Z.arms(0)]


def reach(start, sides):
    seen, new = {start}, [start]
    for i in new:
        for f in sides:
            if f in FREE[i] and E[i, f][0] not in seen:
                seen.add(E[i, f][0])
                new.append(E[i, f][0])
    return seen


def stages():
    print("shapes with the arms as at home:", HOME)
    for k in (1, 2, 3):
        for sides in itertools.combinations(M.TURNS, k):
            print("".join(sides), "alone, from home:", len(reach(0, sides)), end="; ")
        print()
    for f in M.TURNS:
        print(f"arm {f} points at:", Counter(M.points_at(s, f) for s in Z.STATES))


def walk():
    """Rule: turn the side, always the same way round, until another side is free; then turn that one. Three free: `order`."""
    for ways in itertools.product("+-", repeat=4):
        way = dict(zip(M.TURNS, ways))
        for order in itertools.permutations(M.TURNS[1:]):
            ring = "U" + "".join(order)
            nxt = {}
            for i in range(N):
                if len(FREE[i]) < 2:
                    continue
                for f in FREE[i]:                       # came here by turning f
                    k = ring.index(f)
                    g = next(ring[(k + s) % 4] for s in (1, 2, 3) if ring[(k + s) % 4] in FREE[i])
                    j, n = i, 0
                    while True:
                        j, n = E[j, g + ("" if way[g] == "+" else "'")][0], n + 1
                        if len(FREE[j]) > 1:
                            break
                    nxt[i, f] = (j, g), n
            length, bad = {}, 0
            for s in nxt:
                p, n, seen = s, 0, set()
                while p[0] != 0 and p not in seen:
                    seen.add(p)
                    p, d = nxt[p]
                    n += d
                if p[0] == 0:
                    length[s] = n
                else:
                    bad += 1
            yield bad, sum(length.values()) / max(1, len(length)), max(length.values(), default=0), "".join(ways), ring


def cycles(m):
    seen, out = set(), []
    for a in HERE:
        n = 0
        while a not in seen:
            seen.add(a)
            a, n = m[a], n + 1
        if n > 1:
            out.append(n)
    return tuple(sorted(out, reverse=True))


def words(longest=6):
    """Words that can be played over and over from home and bring the shape back after at most 12 times."""
    out = []
    def go(i, w):
        if w:
            j, m, times, turns = 0, HERE, 0, 0
            while times < 12:
                ok = True
                for mv in w:
                    if (j, mv) not in E:
                        ok = False
                        break
                    j, step = E[j, mv]
                    m = then(m, step)
                if not ok:
                    break
                times += 1
                if j == 0:
                    if m != HERE and w[0][0] != w[-1][0]:
                        out.append((len(w), times, " ".join(w), cycles(m), m))
                    break
        if len(w) < longest:
            for mv in M.MOVES:
                if (i, mv) in E and (not w or w[-1][0] != mv[0]):
                    go(E[i, mv][0], w + [mv])
    go(0, [])
    return out


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "stages":
        stages()
    elif what == "walk":
        for r in sorted(walk())[:12]:
            print("never home: %d starts; turns on average %.0f, most %d; ways %s, order %s" % r)
    else:
        seen = set()
        print("pair places:", dict(enumerate(M.order(M.SOLVED))))
        for n, t, w, c, m in sorted(words(), key=lambda x: (x[0], x[1])):
            if len(seen) < 60 and m not in seen:
                seen.add(m)
                print(n, "x", t, "|", w, "|", c, m)
