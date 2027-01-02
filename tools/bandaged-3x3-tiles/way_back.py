#!/usr/bin/env python3
"""From the six sides as seen on photos (any way round) to the turns that solve the cube, shortest, checked.

    python3 tools/bandaged-3x3-tiles/way_back.py SIDES.json [OUT.png]

SIDES.json: {"U": ["R1 R2 R2", "W3 W3 G4", "Y5 Y6 G4"], ...}: the side with the white middle is U, blue F, orange R,
green B, red L, yellow D; a letter is the colour, equal numbers on one side are one tile.
"""
import itertools, json, sys
import explore as E, scramble as S

LET = dict(U='W', D='Y', F='B', B='G', R='O', L='R')
def cells(f):
    """(row, column) on the side, seen from outside -> place"""
    x = {'U':lambda r,c:(c,2,r),'F':lambda r,c:(c,2-r,2),'D':lambda r,c:(c,0,2-r),'R':lambda r,c:(2,2-r,2-c),'B':lambda r,c:(2-c,2-r,0),'L':lambda r,c:(0,2-r,c)}[f]
    return {(r, c): x(r, c) for r in range(3) for c in range(3)}
def spots(grid, f, k):
    """the side turned k quarter turns: (place, direction) -> colour, the other place of its tile"""
    g = grid
    for _ in range(k): g = [list(r) for r in zip(*g[::-1])]
    at = cells(f); by = {}
    for (r, c), p in at.items(): by.setdefault(g[r][c], []).append(p)
    return {(p, S.DIR[f]): (g[r][c][0], next((q for q in by[g[r][c]] if q != p), None)) for (r, c), p in at.items()}
def rotations():
    out = {}
    for w in itertools.product('UFR', repeat=4):
        for n in range(5):
            m = lambda v, w=w[:n]: __import__('functools').reduce(lambda v, f: E.rot(*E.FACES[f], v), w, v)
            out[tuple(m(v) for v in ((1,0,0),(0,1,0),(0,0,1)))] = m
    assert len(out) == 24; return list(out.values())
ROT = rotations()
place = lambda m, p: tuple(c + 1 for c in m(tuple(c - 1 for c in p)))
SOLVED = {(p, d): (LET[c], next((q for q in ps if q != p), None)) for c, d, ps in S.tiles_solved() for p in ps}
def options():
    """for each block, each way it can lie: what it shows, and its entry in a state"""
    out = []
    for i, b in enumerate(E.BL):
        o = {}
        for m in ROT:
            ps = tuple(place(m, p) for p in b)
            show = frozenset(((place(m, p), m(d)), (c, q and place(m, q))) for (p, d), (c, q) in SOLVED.items() if p in b)
            o[show] = (ps[0], m((0,1,0))) if i == E.SINGLE else ps
        out.append(o)
    return out
def read(sides):
    grids = {f: [r.split() for r in rows] for f, rows in sides.items()}; opts = options(); found = set()
    turned = {f: [spots(grids[f], f, k) for k in range(4)] for f in grids}
    for ks in itertools.product(range(4), repeat=6):
        seen = {}
        for f, k in zip(grids, ks): seen.update(turned[f][k])
        st = []
        for o in opts:
            hit = [v for show, v in o.items() if all(seen[a] == b for a, b in show)]
            if not hit: break
            st.append(hit)
        else: found |= set(itertools.product(*st))
    return found
def solve(st):
    """breadth first from both ends"""
    goal = E.start(); A = {st: []}; B = {goal: []}; a, b = [st], [goal]
    while a and b:
        if st == goal: return []
        fwd = len(a) <= len(b); layer, mine, other = (a, A, B) if fwd else (b, B, A); nxt = []
        for s in layer:
            for f in 'UFRB':
                t = s
                for n in (1, 2, 3):
                    t = E.turn(t, f)
                    if t is None: break
                    if t not in mine:
                        mine[t] = mine[s] + [(f, n)]; nxt.append(t)
                        if t in other: return A[t] + [(f, 4 - n) for f, n in reversed(B[t])]
        if fwd: a = nxt
        else: b = nxt
if __name__ == '__main__':
    found = read(json.load(open(sys.argv[1]))); print('cubes that fit the photos:', len(found))
    name = {'U':'white','F':'blue','R':'orange','B':'green'}; how = {1:'clockwise',2:'half turn',3:'counter-clockwise'}
    for st in found:
        ms = solve(st)
        if ms is None: print('can not be reached by turns'); continue
        t = st
        for f, n in ms:
            for _ in range(n): t = E.turn(t, f); assert t
        assert t == E.start()
        print(len(ms), 'turns, checked:')
        for i, (f, n) in enumerate(ms, 1): print(f"{i:3} {f}{ {1:'',2:'2',3:chr(39)}[n]:2} {name[f]}, {how[n]}")
        if len(sys.argv) > 2: S.draw(S.play([(f, 4 - n) for f, n in reversed(ms)])[1], sys.argv[2])
