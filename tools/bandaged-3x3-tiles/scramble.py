#!/usr/bin/env python3
"""A scramble for Boaz's photos whose way back is known: only allowed turns, checked with explore.py's model,
and the picture of how the cube must look after it. Clockwise is always as seen when looking at that side.

    python3 tools/bandaged-3x3-tiles/scramble.py OUT.png [SEED]
"""
import random, sys
import explore as E

DIR = {'U':(0,1,0),'D':(0,-1,0),'F':(0,0,1),'B':(0,0,-1),'R':(1,0,0),'L':(-1,0,0)}
COLOUR = {'U':'#f2f2ee','D':'#e6e000','F':'#1560c0','B':'#22a82a','R':'#ff7a1a','L':'#d01c1c'}
def tiles_solved():
    out = []; used = set()
    for f, l in zip('UFDBLR', (E.W, E.B, E.Y, E.G, E.R, E.O)):
        for a, b in l: out.append((f, DIR[f], (a, b))); used |= {(f, a), (f, b)}
    for f, (ax, s) in E.FACES.items():
        out += [(f, DIR[f], (p,)) for p in E.PLACES if p[ax] == s and (f, p) not in used]
    return out
def check(ts):
    assert len(ts) == 34 and len({(d, p) for _, d, ps in ts for p in ps}) == 54, 'not 34 tiles on 54 squares'
def turn_tiles(ts, f):
    ax, s = E.FACES[f]
    return [(c, E.rot(ax, s, d), tuple(E.turn_place(f, p) for p in ps)) if ps[0][ax] == s else (c, d, ps) for c, d, ps in ts]
def play(moves, st=None, ts=None):
    st = st or E.start(); ts = ts or tiles_solved()
    for f, n in moves:
        for _ in range(n):
            assert all(len({p[E.FACES[f][0]] == E.FACES[f][1] for p in ps}) == 1 for _, _, ps in ts), 'a tile is in the way'
            st = E.turn(st, f); assert st is not None, 'blocked'; ts = turn_tiles(ts, f)
    check(ts); return st, ts
back = lambda ms: [(f, 4 - n) for f, n in reversed(ms)]

def find(seed, length=12):
    r = random.Random(seed); best = None
    for _ in range(4000):
        st = E.start(); ms = []
        for _ in range(length):
            can = [(f, n) for f in 'UFRB' for n in (1, 3) if (not ms or f != ms[-1][0]) and E.turn(st, f)]
            if not can: break
            f, n = r.choice(can); ms.append((f, n))
            for _ in range(n): st = E.turn(st, f)
        if len(ms) < length or len({f for f, _ in ms}) < 4: continue
        _, ts = play(ms); mixed = sum(DIR[c] != d for c, d, _ in ts)
        if best is None or mixed > best[0]: best = (mixed, ms)
    return best

def draw(ts, out):
    from PIL import Image, ImageDraw, ImageFont
    q = 90; W = Image.new('RGB', (12*q + 180, 9*q + 190), 'white'); d = ImageDraw.Draw(W)
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    # column and row of a place on each side, all as in a cube folded open
    at = {'U': lambda x,y,z:(x,z), 'F': lambda x,y,z:(x,2-y), 'D': lambda x,y,z:(x,2-z),
          'R': lambda x,y,z:(2-z,2-y), 'B': lambda x,y,z:(2-x,2-y), 'L': lambda x,y,z:(z,2-y)}
    where = {'U':(1,0),'L':(0,1),'F':(1,1),'R':(2,1),'B':(3,1),'D':(1,2)}
    names = {'U':'white middle','L':'red middle','F':'blue middle','R':'orange middle','B':'green middle','D':'yellow middle'}
    for f, (cx, cy) in where.items():
        X = 30 + cx*(3*q + 40); Y = 45 + cy*(3*q + 55)
        d.text((X, Y - 34), names[f], font=font, fill='black'); d.rectangle((X, Y, X+3*q, Y+3*q), fill='#111')
        for c, dr, ps in ts:
            if dr != DIR[f]: continue
            cs = [at[f](*p) for p in ps]; xs = [a for a, _ in cs]; ys = [b for _, b in cs]
            d.rounded_rectangle((X+min(xs)*q+7, Y+min(ys)*q+7, X+max(xs)*q+q-7, Y+max(ys)*q+q-7), 10, fill=COLOUR[c])
    W.save(out)

if __name__ == '__main__':
    mixed, ms = find(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    st, ts = play(ms); st2, ts2 = play(back(ms), st, ts)
    assert st2 == E.start() and sorted(ts2) == sorted(tiles_solved()), 'the way back is wrong'
    words = {'U':'white','F':'blue','R':'orange','B':'green'}
    say = lambda l: [f"{f}{chr(39) if n == 3 else ''} {words[f]} {'counter-clockwise' if n == 3 else 'clockwise'}" for f, n in l]
    print('scramble:', *say(ms), sep='\n  '); print('back:', *say(back(ms)), sep='\n  '); print('tiles on another side:', mixed, 'of', len(ts))
    draw(ts, sys.argv[1])
