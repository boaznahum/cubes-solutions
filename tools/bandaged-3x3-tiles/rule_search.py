#!/usr/bin/env python3
"""Rules for the first part of the method, the shape (#243). The reader looks only at arms and at which sides are free:
turn a free side, not the one just turned, and stop where another side is free; if there is a choice, the arm of the turning
side points where its list says (first the best). Which lists always lead home, and how fast?

    python3 tools/bandaged-3x3-tiles/rule_search.py [SECONDS]        some seconds more than that; default 40
"""
import itertools
import random
import sys
import time

import maze as Z

M, E, N, FREE = Z.M, Z.EDGES, Z.N, Z.FREE
DIRS = {f: [g for g in "UDFBRL" if g not in (f, {"U": "D", "F": "B", "R": "L", "B": "F"}[f])] for f in M.TURNS}
POINT = [{f: M.points_at(s, f) for f in M.TURNS} for s in Z.STATES]
HOMEWARD = {f: POINT[0][f] for f in M.TURNS}
STARTS = [(i, None) for i in range(N)]


def step(i, came, lists, sides):
    """One turn by the rule: (shape, side turned). came: the side turned last."""
    can = [f for f in sides if f in FREE[i] and f != came] or [came]
    g = can[0]
    stops = [j for j in Z.room(i, g)[1:] if len(FREE[j]) > 1]
    if not stops:                                       # a dead end
        return None, g
    return min(stops, key=lambda j: lists[g].index(POINT[j][g])), g


def score(lists, sides):
    """(starts that never get home, turns on average, most), over all shapes and each side to begin with."""
    memo, bad, total, most, n = {}, 0, 0, 0, 0
    for i in range(N):
        for first in FREE[i]:
            path, s = [], (i, None, first)
            while s not in memo:
                if s[0] == 0:
                    memo[s] = 0
                    break
                memo[s] = None                          # on the way: met again = a circle
                path.append(s)
                j, came, f = s
                g = f or next(x for x in sides if x in FREE[j] and x != came)
                stops = [k for k in Z.room(j, g)[1:] if len(FREE[k]) > 1]
                if 0 in stops:
                    k = 0
                elif stops:
                    k = min(stops, key=lambda k: lists[g].index(POINT[k][g]))
                else:                                   # a dead end: back into the side that led here
                    s = (j, g, None)
                    continue
                s = (k, g, None)
            d = memo[s]
            for p in reversed(path):
                d = None if d is None else d + 1
                memo[p] = d
            if d is None:
                bad += 1
            else:
                total, most, n = total + d, max(most, d), n + 1
    return bad, total / max(1, n), most


def main():
    limit = time.time() + (float(sys.argv[1]) if len(sys.argv) > 1 else 40)
    rnd, found = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1), {}
    show = lambda r, l, s: print(f"never home {r[0]}, turns on average {r[1]:.1f}, most {r[2]}: " + ", ".join(f"{f}: {''.join(l[f]).lower()}" for f in M.TURNS) + f"; sides {''.join(s)}", flush=True)
    print("homeward:", HOMEWARD)
    while time.time() < limit:                          # climb from a random rule
        lists = {f: rnd.sample(DIRS[f], 4) for f in M.TURNS}
        sides = rnd.sample(M.TURNS, 4)
        best = score(lists, sides)
        better = True
        while better and time.time() < limit:
            better = False
            for f in [*M.TURNS, None]:
                for p in itertools.permutations(M.TURNS if f is None else DIRS[f]):
                    l2, s2 = (lists, list(p)) if f is None else ({**lists, f: list(p)}, sides)
                    r = score(l2, s2)
                    if r < best:
                        best, lists, sides, better = r, l2, s2, True
        found[best] = (lists, sides)
    for r in sorted(found)[:8]:
        show(r, *found[r])


if __name__ == "__main__":
    main()
