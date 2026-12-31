#!/usr/bin/env python3
"""Bandaged 3x3 with 2x1 tiles: every position, fast. A position is a shape (where pairs lie, whichever they are)
and which pair lies where. Says how many there are, how far from solved, and which short sequences come back
to the solved shape with only some pairs exchanged: what a method can be made of.

    python3 tools/bandaged-3x3-tiles/shapes.py          about a minute
"""
import itertools, sys
from collections import Counter, deque
import numpy as np
import explore as E

s0 = E.start()
pairs = [i for i, b in enumerate(E.BL) if len(b) == 2 and all(E.KIND[p] != 'centre' for p in b)]   # corner + edge
rest = [i for i in range(len(E.BL)) if i not in pairs]
def corner_first(b): return b if E.KIND[b[0]] == 'corner' else b[::-1]
def key(st): return (tuple(sorted(corner_first(st[i]) for i in pairs)), tuple(st[i] for i in rest))
def full(k):
    st = [None] * len(E.BL)
    for i, b in zip(pairs, k[0]): st[i] = b
    for i, b in zip(rest, k[1]): st[i] = b
    return tuple(st)
k0 = key(s0); num = {k0: 0}; todo = deque([k0]); edges = {}
MOV = [(f, n) for f in E.FACES for n in (1, 2, 3)]
while todo:
    k = todo.popleft()
    for mi, (f, n) in enumerate(MOV):
        t = full(k)
        for _ in range(n):
            t = E.turn(t, f)
            if t is None: break
        if t is None: continue
        k2 = key(t)
        if k2 not in num: num[k2] = len(num); todo.append(k2)
        slot = {b: j for j, b in enumerate(k2[0])}
        edges[num[k], mi] = (num[k2], tuple(slot[corner_first(t[i])] for i in pairs))   # slot a -> slot b
N = len(num)
perms = list(itertools.permutations(range(7))); pid = {p: i for i, p in enumerate(perms)}; P = np.array(perms)
# perm[slot] = which pair lies there. After an edge with map m: new[m[a]] = old[a]
maps = {m for _, m in edges.values()}; T = {}
W = 7 ** np.arange(7); look = np.full(7 ** 7, -1); look[(P * W).sum(1)] = np.arange(5040)
for m in maps:
    inv = np.argsort(m); T[m] = look[(P[:, inv] * W).sum(1)]
dist = np.full((N, 5040), -1, np.int8); dist[0, pid[tuple(range(7))]] = 0
way = np.full((N, 5040), -1, np.int8)
front = [(0, np.array([pid[tuple(range(7))]]))]; d = 0; hist = [1]
while front:
    new = {}
    for s, idx in front:
        for mi in range(len(MOV)):
            if (s, mi) not in edges: continue
            s2, m = edges[s, mi]; j = T[m][idx]; j = j[dist[s2, j] < 0]
            if len(j): dist[s2, j] = d + 1; way[s2, j] = mi; new.setdefault(s2, []).append(j)
    front = [(s, np.concatenate(v)) for s, v in new.items()]; d += 1; hist.append(sum(len(v) for _, v in front))
BACK = {}
for (s, mi), (s2, m) in edges.items(): BACK[s2, mi, m] = s
def moves(s, j):
    out = []
    while dist[s, j]:
        mi = int(way[s, j])
        for (s1, m1), (s2, m) in edges.items():
            if s2 == s and m1 == mi:
                i = int(np.nonzero(T[m] == j)[0][0])
                if dist[s1, i] == dist[s, j] - 1: break
        f, n = MOV[mi]; out.append(f + ["", "2", "'"][n - 1]); s, j = s1, i
    return ' '.join(out[::-1])
def cyc(p):
    seen = set(); c = []
    for a in range(7):
        n = 0
        while a not in seen: seen.add(a); a = p[a]; n += 1
        if n > 1: c.append(n)
    return tuple(sorted(c, reverse=True))
if __name__ == '__main__':
    print('shapes', N, 'positions', int((dist >= 0).sum()), 'face turns at most', len(hist) - 2)
    print('by distance', hist[:-1])
    ds = [int(dist[s][dist[s] >= 0].min()) for s in range(N)]
    print('shape home: turns, how many shapes', sorted(Counter(ds).items()))
    deg = Counter(len({MOV[mi][0] for (a, mi) in edges if a == s}) for s in range(N)); print('faces free, shapes', sorted(deg.items()))
    print('shapes where a face can turn:', Counter(f for s in range(N) for f in {MOV[mi][0] for (a, mi) in edges if a == s}))
    nm = [E.name(corner_first(E.BL[pairs[i]])[0]) for i in range(7)]
    order = [E.name(b[0]) for b in k0[0]]; print('pair places:', dict(enumerate(order)))
    home = [(int(dist[0, j]), cyc(perms[j]), j) for j in range(5040) if dist[0, j] >= 0]
    print('solved shape, even exchanges:', len(home))
    for c, n in Counter(c for _, c, _ in home).items(): print('  cycles', c, n, 'shortest', min(d for d, x, _ in home if x == c), 'longest', max(d for d, x, _ in home if x == c))
    for d, c, j in sorted(home)[1:15]: print('  ', d, c, perms[j], moves(0, j))
    print('3-cycles by length', sorted(Counter(d for d, c, _ in home if c == (3,)).items()))
    for d, c, j in sorted(x for x in home if x[1] == (3,))[:8]: print('  ', d, perms[j], moves(0, j))
