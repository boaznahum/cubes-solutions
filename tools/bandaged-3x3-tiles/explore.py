#!/usr/bin/env python3
"""Bandaged 3x3 with 2x1 tiles: which pieces are joined (read from Boaz's photos), which turns are
possible, and how many positions there are. For the plan of the guide; the guide's own model is
guides/bandaged-3x3-tiles/model.py, once it exists.

    python3 tools/bandaged-3x3-tiles/explore.py

Hold: white up, blue in front, red left (so orange right, green back, yellow down).
Places are (x, y, z): x 0 red .. 2 orange, y 0 yellow .. 2 white, z 0 green .. 2 blue.
"""
from collections import Counter

# one line for each 2x1 tile, side by side as on the photos
W = [((0,2,z),(1,2,z)) for z in (0,1,2)] + [((2,2,0),(2,2,1))]
B = [((0,2,2),(1,2,2))] + [((x,1,2),(x,0,2)) for x in (0,1,2)]
Y = [((0,0,1),(1,0,1)), ((0,0,0),(1,0,0)), ((2,0,1),(2,0,0))]
G = [((0,y,0),(1,y,0)) for y in (0,1,2)]
R = [((0,0,2),(0,1,2)), ((0,0,1),(0,1,1))]
O = [((2,y,0),(2,y,1)) for y in (0,1,2)] + [((2,0,2),(2,1,2))]
TILES = W + B + Y + G + R + O

PLACES = [(x,y,z) for x in range(3) for y in range(3) for z in range(3) if (x,y,z) != (1,1,1)]
KIND = {p: {0:'centre',1:'edge',2:'corner'}[sum(c != 1 for c in p) - 1] for p in PLACES}
COL = {(0,0):'red',(0,2):'orange',(1,0):'yellow',(1,2):'white',(2,0):'green',(2,2):'blue'}
def name(p): return '-'.join(COL[i,p[i]] for i in (1,2,0) if p[i] != 1)

def blocks():
    up = {p: p for p in PLACES}
    def f(p):
        while up[p] != p: p = up[p]
        return p
    for a, b in TILES: up[f(a)] = f(b)
    out = {}
    for p in PLACES: out.setdefault(f(p), []).append(p)
    return list(out.values())

# clockwise quarter turns seen from outside; a rotation of (place) and of direction vectors
FACES = {'U':(1,2),'D':(1,0),'F':(2,2),'B':(2,0),'R':(0,2),'L':(0,0)}
def rot(axis, side, v):
    x, y, z = v
    cw = side == 2
    if axis == 1: r = (-z, y, x) if cw else (z, y, -x)
    elif axis == 2: r = (y, -x, z) if cw else (-y, x, z)
    else: r = (x, z, -y) if cw else (x, -z, y)
    return r
def turn_place(f, p):
    a, s = FACES[f]
    if p[a] != s: return p
    v = rot(a, s, tuple(c-1 for c in p))
    return tuple(c+1 for c in v)

BL = blocks()
# state: for each block, the places of its cubies, in order. Orientation of a pair follows from its two
# places except a twist about its own axis, which a corner-edge pair can't have (3 faces of a corner,
# but the edge must stay an edge); the single corner needs its own sticker direction; a centre's twist is not seen.
SINGLE = [i for i, b in enumerate(BL) if len(b) == 1][0]
IDX = {p: i for i, p in enumerate(PLACES)}

def start():
    st = [tuple(b) for b in BL]
    st[SINGLE] = (BL[SINGLE][0], (0,1,0))      # place and where its white sticker looks
    return tuple(st)

def turn(st, f):
    a, s = FACES[f]
    new = []
    for i, b in enumerate(st):
        if i == SINGLE:
            p, d = b
            new.append((turn_place(f, p), rot(a, s, d)) if p[a] == s else b)
            continue
        inside = sum(p[a] == s for p in b)
        if inside == 0: new.append(b)
        elif inside == len(b): new.append(tuple(turn_place(f, p) for p in b))
        else: return None
    return tuple(new)

def main():
    print(len(TILES), 'tiles,', len(BL), 'blocks:')
    for b in sorted(BL, key=len):
        print('  ', len(b), ' + '.join(f'{KIND[p]} {name(p)}' for p in b))
    s0 = start()
    print('turns when solved:', [f for f in FACES if turn(s0, f)])
    # BFS over all positions
    seen = {s0: 0}; layer = [s0]; d = 0; used = Counter(); branch = Counter()
    while layer:
        nxt = []
        for s in layer:
            n = 0
            for f in FACES:
                t = s
                for k in range(3):
                    t = turn(t, f)
                    if t is None: break
                    if k == 0: n += 1; used[f] += 1
                    if t not in seen: seen[t] = d+1; nxt.append(t)
            branch[n] += 1
        d += 1; layer = nxt
        print('moves', d, 'new', len(nxt), 'all', len(seen), flush=True)
        if len(seen) > 6_000_000: print('stopped: too many for this program'); break
    print('faces that ever turn:', dict(used)); print('how many faces can turn, over positions:', sorted(branch.items()))
if __name__ == '__main__': main()
