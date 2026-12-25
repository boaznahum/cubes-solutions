#!/usr/bin/env python3
"""Six photos, each turned any way: how many different cubes fit them?

The centre tells which face a photo shows, but not which way round it was taken: 4 ways for each photo, 4096 in all.
A way fits if every corner and edge exists once and the cube can be solved. More than one that fits: the app must ask.
Counted for scrambled cubes and for cubes in the middle of the guide's method. For PLAN.md.

Run:  python3 build/photo_ways.py [N]     (N cubes of each kind, 100 if left out)
"""
import itertools
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../guides/beginner-3x3'))
import model as m

FACES = 'UDFBRL'
CORNERS = [p for p in m.PIECES if m.kind(p) == 'corner']
EDGES = [p for p in m.PIECES if m.kind(p) == 'edge']
AXIS = {f: next(i for i in range(3) if m.NORMAL[f][i]) for f in FACES}
QUARTER = {f: m.quarter(AXIS[f], m.NORMAL[f][AXIS[f]]) for f in FACES}
HOME = {frozenset(m.COLOUR[m.FACE_OF[n]] for n in m.normals(p)): p for p in CORNERS + EDGES}
# the faces round a corner in one direction, to tell a real corner from its mirror image
ROUND = {}
for p in CORNERS:
    a, b, c = m.normals(p)
    ROUND[p] = (a, b, c) if p[0] * p[1] * p[2] > 0 else (a, c, b)


def photos(st):
    """What each photo shows, for each of the 4 ways: {face: [{square: colour} x 4]}."""
    out = {}
    for f in FACES:
        n, look = m.NORMAL[f], []
        now = {p: m.col(st, p, n) for p in CORNERS + EDGES if p[AXIS[f]] == n[AXIS[f]]}
        for _ in range(4):
            look.append(now)
            now = {m.app(QUARTER[f], p): c for p, c in now.items()}
        out[f] = look
    return out


def parity(places):
    left, odd = dict(places), 0
    while left:
        a = next(iter(left))
        while a in left:
            a, odd = left.pop(a), odd + 1
        odd -= 1
    return odd % 2


def solvable(at):
    """at(place, normal) = colour. Every piece once, no mirror corner, twists, flips and swaps add up."""
    homes, twist, flip = {}, 0, 0
    for p in CORNERS:
        cols = [at(p, n) for n in ROUND[p]]
        h = HOME.get(frozenset(cols)) if len(set(cols)) == 3 else None
        if h is None or h in homes.values():
            return False
        want = [m.COLOUR[m.FACE_OF[n]] for n in ROUND[h]]
        if cols not in (want, want[1:] + want[:1], want[2:] + want[:2]):
            return False
        homes[p] = h
        i, j = next(i for i, c in enumerate(cols) if c in ('yellow', 'white')), next(i for i, n in enumerate(ROUND[p]) if n[1])
        twist += i - j
    corner_swaps, homes = parity(homes), {}
    for p in EDGES:
        ns = m.normals(p)
        cols = [at(p, n) for n in ns]
        h = HOME.get(frozenset(cols))
        if h is None or h in homes.values():
            return False
        homes[p] = h
        key = next(i for i, c in enumerate(cols) if c in ('yellow', 'white') or (c in ('blue', 'green') and not {'yellow', 'white'} & set(cols)))
        flip += not (ns[key][1] or (ns[key][2] and not p[1]))
    return twist % 3 == 0 and flip % 2 == 0 and parity(homes) == corner_swaps


def ways(st):
    look, seen = photos(st), set()
    legal = set(HOME)
    # face by face, dropping a way as soon as an edge between two faces doesn't exist
    part = [{}]
    for i, f in enumerate(FACES):
        new = []
        for w in part:
            for k in range(4):
                ok = True
                for g in w:
                    a, b = m.NORMAL[f], m.NORMAL[g]
                    if AXIS[f] == AXIS[g]:
                        continue
                    e = tuple(x + y for x, y in zip(a, b))
                    if frozenset((look[f][k][e], look[g][w[g]][e])) not in legal:
                        ok = False
                        break
                if ok:
                    new.append({**w, f: k})
        part = new
    for w in part:
        at = lambda p, n: look[m.FACE_OF[n]][w[m.FACE_OF[n]]][p]
        if solvable(at):
            seen.add(tuple(tuple(sorted(look[f][w[f]].items())) for f in FACES))
    return len(seen)


def main(n):
    rnd = random.Random(5)
    names = [f + s for f in m.FACES for s in m.SUFFIX]
    kinds = {k: Counter() for k in ('scrambled', 'after step 1', 'after step 2', 'after step 3', 'after step 4')}
    for _ in range(n):
        st = m.run(' '.join(rnd.choice(names) for _ in range(25)))
        s = m.Solver(st)
        for k, c in zip(kinds, (st, *s.solve())):
            while m.centre(c, m.NORMAL['U']) != 'yellow':        # held as the colours above say: yellow on top, blue in front
                c = m.run('x2' if m.centre(c, m.NORMAL['U']) == 'white' else 'x', c)
            while m.centre(c, m.NORMAL['F']) != 'blue':
                c = m.run('y', c)
            w = ways(c)
            assert w >= 1, 'the real cube itself must fit'
            kinds[k][w] += 1
    for k, c in kinds.items():
        print(f'{k:14}', ', '.join(f'{v} cubes: {w} way{"s" if w > 1 else ""}' for w, v in sorted(c.items())))


main(int(sys.argv[1]) if len(sys.argv) > 1 else 100)
