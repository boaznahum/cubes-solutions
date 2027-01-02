"""The method of the Redi Barrel, checked from start to end before the guide is written (for PLAN.md).

    python3 tools/redi-barrel/method_check.py [SCRAMBLES]     # default 5000; prints what each sequence does, then solves scrambles

Only the corners turn: one turn takes the 3 edges round the corner with it, a third of a turn, and twists the corner.
Corner numbers, face towards you (Ruwix, and the notes): 1 top right, 2 top left, 3 bottom right, 4 bottom left;
"i" = anticlockwise, looking at that corner. U, D are the two flat ends of the barrel.
An edge has no flip: its place says how it lies, so places alone are the whole state, with the corners' twists.
"""
import random, sys
C = {1:(1,1,1),2:(-1,1,1),3:(1,-1,1),4:(-1,-1,1),5:(-1,-1,-1),6:(-1,1,-1),7:(1,-1,-1),8:(1,1,-1)}
E = dict(UF=(0,1,1),UR=(1,1,0),UB=(0,1,-1),UL=(-1,1,0),FR=(1,0,1),FL=(-1,0,1),BR=(1,0,-1),BL=(-1,0,-1),
         DF=(0,-1,1),DR=(1,-1,0),DB=(0,-1,-1),DL=(-1,-1,0))
def dot(a, b): return sum(p*q for p, q in zip(a, b))
def clockwise(a, v):
    d = dot(a, v); cr = (a[1]*v[2]-a[2]*v[1], a[2]*v[0]-a[0]*v[2], a[0]*v[1]-a[1]*v[0])
    return tuple(round((a[i]*d - v[i] - cr[i]) / 2) for i in range(3))
def side(v, k):                     # the side k quarter turns on comes to the front
    for _ in range(k % 4): v = (v[2], v[1], -v[0])
    return v
def over(v): return (-v[0], -v[1], v[2])        # the barrel turned over

class Barrel:
    def __init__(s): s.at = {v: v for v in E.values()}; s.tw = {c: 0 for c in C.values()}; s.n = 0   # place -> piece
    def turn(s, a, i):
        for _ in range(2 if i else 1):
            old = dict(s.at)
            for v in E.values():
                if dot(a, v) == 2: s.at[clockwise(a, v)] = old[v]
        s.tw[a] = (s.tw[a] + (2 if i else 1)) % 3; s.n += 1
    def do(s, seq, hold=lambda v: v):
        for m in seq.split(): s.turn(hold(C[int(m[0])]), m.endswith('i'))
    def where(s, piece): return next(p for p, q in s.at.items() if q == piece)
    def solved(s): return all(p == q for p, q in s.at.items()) and not any(s.tw.values())

# name, sequence, what it does: piece at the first place goes to the second, and so on round
CHECKS = [
    ("first end, every edge (white up)", "4i 2i 4 2", "UL DF FL"),
    ("middle 1: edge on the right, top",  "2i 1i 2 1", "UF UR FL"),
    ("middle 2: edge on the left, top",   "1 2 1i 2i", "UF UL FR"),
    ("middle 3: edge in front, to the right", "2 1 2i 1i", "UF FR UL"),
    ("middle 4: edge in front, to the left",  "1i 2i 1 2", "UF FL UR"),
    ("last end, three edges", "2 1i 2i 1", "UF UR UL"),
    ("last end, three edges, the other way", "1i 2 1 2i", "UF UL UR"),
]
def check():
    for name, seq, cyc in CHECKS:
        b = Barrel(); b.do(seq); c = [E[x] for x in cyc.split()]
        want = {v: v for v in E.values()}
        for i, v in enumerate(c): want[c[(i+1) % 3]] = v
        assert b.at == want and not any(b.tw.values()), name
        print("ok ", seq.ljust(11), cyc.replace(" ", " > ").ljust(14), name)

def flat_places(piece):
    """Places where this end edge lies with its flat end in a flat end of the barrel."""
    seen = {(piece, (0, piece[1], 0))}; todo = list(seen)
    while todo:
        p, m = todo.pop()
        for a in C.values():
            q = (clockwise(a, p), clockwise(a, m))
            if dot(a, p) == 2 and q not in seen: seen.add(q); todo.append(q)
    assert len(seen) == 12                                   # one way to lie in each place: an edge has no flip
    return {p for p, m in seen if m[1]}

def solve(b):
    """The four steps; returns the kind of the last step."""
    def corners(top):
        for a in C.values():
            if (a[1] == 1) == top:
                while b.tw[a]: b.turn(a, b.tw[a] == 1)
    corners(True)
    for k in range(4):                                       # step 1: each top edge through the place under it, on the left
        h = lambda v, k=k: side(v, k); goal = h(E['UL']); gate = h(E['FL'])
        if b.at[goal] == goal: continue
        if b.where(goal)[1] == 1:                            # in a wrong place of this end: out first
            j = next(j for j in range(4) if side(E['UL'], j) == b.where(goal)); b.do("4i 2i 4 2", lambda v: side(v, j))
        # only corners of the other end bring it to the gate: shortest way
        seen = {b.where(goal): []}; todo = [b.where(goal)]
        while gate not in seen:
            p = todo.pop(0)
            for a in C.values():
                if a[1] == -1 and dot(a, p) == 2:
                    for i in (0, 1):
                        q = clockwise(a, p); q = clockwise(a, q) if i else q
                        if q not in seen: seen[q] = seen[p] + [(a, i)]; todo.append(q)
        for a, i in seen[gate]: b.turn(a, i)
        b.do("4i 2i 4 2", h)
    assert all(b.at[v] == v for v in E.values() if v[1] == 1)
    # turned over: the finished end is down, from here "top" is y = -1
    corners(False)
    for k in range(4):                                       # step 2: the four long edges
        h = lambda v, k=k: over(side(v, k)); g = lambda v, k=k: over(side(v, k+1))   # goal = FL of h = FR of the side before
        goal = h(E['FL'])
        g = next(f for f in (lambda v, j=j: over(side(v, j)) for j in range(4)) if f(E['FR']) == goal)
        if b.at[goal] == goal: continue
        if b.where(goal)[1] == 0:
            j = next(j for j in range(4) if over(side(E['FL'], j)) == b.where(goal)); b.do("2i 1i 2 1", lambda v: over(side(v, j)))
        p = b.where(goal)
        if   p == h(E['UR']): b.do("2i 1i 2 1", h)
        elif p == h(E['UF']): b.do("1i 2i 1 2", h)
        elif p == g(E['UL']): b.do("1 2 1i 2i", g)
        elif p == g(E['UF']): b.do("2 1 2i 1i", g)
        else: raise AssertionError("a place without a case")
    top = [v for v in E.values() if v[1] == -1]              # step 3: the last end
    wrong = sum(b.at[v] != v for v in top); kind = {0: "done", 3: "three edges", 4: "four edges"}[wrong]
    for _ in range(2):
        if b.solved(): break
        ok = [v for v in top if b.at[v] == v]
        h = next(f for f in (lambda v, j=j: over(side(v, j)) for j in range(4)) if not ok or f(E['UB']) == ok[0])
        b.do("2 1i 2i 1" if b.at[h(E['UF'])] == h(E['UR']) or not ok else "1i 2 1 2i", h)
    assert b.solved(), "not solved"
    return kind

if __name__ == "__main__":
    check()
    # the two end edges of the red column (long edge FR): UF, and DR. Neither lies flat in the other's place
    assert E['DR'] not in flat_places(E['UF']) and E['UF'] not in flat_places(E['DR'])
    print("ok  two end edges of one colour: each lies flat only in its own place, not in the other's")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000; random.seed(1); kinds = {}; turns = []
    for _ in range(N):
        b = Barrel()
        for _ in range(40): b.turn(random.choice(list(C.values())), random.random() < .5)
        b.n = 0; k = solve(b); kinds[k] = kinds.get(k, 0) + 1; turns.append(b.n)
    print(N, "scrambles, all solved. Last step:", kinds, "turns: mean", round(sum(turns)/N), "most", max(turns))
