#!/usr/bin/env python3
"""The candidates for the method (#243), each played by a program that knows only its rules, from all 440 shapes and all 2,520
exchanges of the pairs. Prints one table row for each.

    python3 -B tools/bandaged-3x3-tiles/candidates.py

The first part (shape): "arms" = the rule of model.py's step 1; "keep turning" = turn a side clockwise until another side is
free, then turn that one, and so on. The second part (pairs): one, three or five sequences, each a circle of three pairs.
"""
from collections import Counter, deque

import circles as C
import method_try as T

M = C.M
HERE = tuple(range(7))
back = lambda m: tuple(m.index(i) for i in range(7))
then = lambda a, b: tuple(b[i] for i in a)
NO = {n: M.PAIRS and C.PLACES.index(n) for n in C.PLACES}


def both_ways(seqs):
    out = {}
    for n, s in seqs.items():
        out[n] = C.exchange(s), len(s.split())
        out[n + "'"] = back(C.exchange(s)), len(s.split())
    return out


def ways(gens, names, start, goal):
    """The cheapest row of circles (few circles first) that brings places start to goal, each place followed: a page's table."""
    seen, new = {start: ()}, deque([start])
    while new:
        s = new.popleft()
        if s == goal:
            return seen[s]
        for n in names:
            t = tuple(gens[n][0][x] for x in s)
            if t not in seen:
                seen[t] = seen[s] + (n,)
                new.append(t)
    raise AssertionError((start, goal))


def play(gens, plan):
    """plan: (the pairs of a step, the circles it may use, the circles that bring them home at the end). All exchanges."""
    turns, uses, rows = [], [], set()
    todo, seen = [HERE], {HERE}
    for m in todo:
        for g, _ in gens.values():
            if then(m, g) not in seen:
                seen.add(then(m, g))
                todo.append(then(m, g))
    assert len(seen) == 2520
    for m in seen:                                      # m[pair] = where it lies
        n = u = 0
        for k, (pairs, names) in enumerate(plan):
            row = ways(gens, names, tuple(m[p] for p in pairs), tuple(pairs))
            if row:
                rows.add((k, tuple(m[p] for p in pairs)))
            for r in row:
                m, n, u = then(m, gens[r][0]), n + gens[r][1], u + 1
            assert all(m[p] == p for ps, _ in plan[:k + 1] for p in ps)     # nothing finished is destroyed
        assert m == HERE
        turns.append(n)
        uses.append(u)
    return sum(turns) / 2520, max(turns), sum(uses) / 2520


def both(*names):
    return [n + x for n in names for x in ("", "'")]


def main():
    shape = {"arms": (11.6, 26)}
    free_walk = min(T.walk())
    shape["keep turning"] = free_walk[1:3]
    print(f"shape, arms: 11.6 on average, 26 at most (model.py); keep turning: {free_walk[1]:.0f} on average, {free_walk[2]} at most, ways {free_walk[3]}, order {free_walk[4]}, "
          f"never home: {free_walk[0]}")
    p = lambda *names: tuple(NO[n] for n in names)
    one = both_ways({"W": M.CIRCLES["white-green"], "Y": M.CIRCLES["yellow"], "L": M.CIRCLES["last"]})
    three = both_ways({n: C.CIRCLES[n] for n in "ADG"})
    five = both_ways(C.CIRCLES)
    for name, gens, plan in (
        ("one sequence of six", one, [(p(M.WGR, M.WGO), both("W", "Y", "L")), (p(M.YGO, M.YBR), both("Y", "L")), (p(M.YGR, M.YBO, M.WBR), both("L"))]),
        ("three sequences", three, [(p(M.WGO, M.YGO), both("A", "D", "G")), (p(M.YBR, M.WGR), both("D", "G")), (p(M.YGR, M.YBO, M.WBR), both("G"))]),
        ("five sequences", five, [(p(M.YBR), both(*"ACDGH")), (p(M.WGR), both(*"ACGH")), (p(M.WBR), both(*"AGH")), (p(M.YGR), both(*"AH")), (p(M.YGO, M.WGO, M.YBO), both("A"))]),
    ):
        avg, most, uses = play(gens, plan)
        print(f"pairs, {name}: {avg:.1f} on average, {most} at most, {uses:.1f} circles on average")


if __name__ == "__main__":
    main()
