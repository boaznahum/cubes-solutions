"""Line 4 (#320): the QA follows the text of the page on its own engine (not model.py, not solve_by_page.py), also with the one
mistake that "Only two look wrong" is about: the wrong one of two end edges of one colour is put in the first end.

    python3 tools/redi-barrel/qa_page.py [SCRAMBLES]      # default 1500; the recipes are read from index.html
"""
import collections, pathlib, random, re, sys
import numpy as np
import qa_engine as qa
Y, FLIP = np.array([[0,0,1],[0,1,0],[-1,0,0]]), np.diag([-1,-1,1])
html = (pathlib.Path(__file__).parents[2] / "guides/redi-barrel/index.html").read_text()
def recipe(title):                                       # the first four turns after this sentence of the page
    text = re.sub(r"<[^>]+>", " ", html); i = text.index(title) + len(title)
    return re.search(r"\b[1-4]i?(?: [1-4]i?){3}\b", text[i:]).group()
LIFT = recipe("this one fits" if "this one fits" in html else "this is the right one")
LONG = {("L","right"): recipe("The edge is at the top right:"), ("R","left"): recipe("The edge is at the top left:")}
full = html
html = full[full.index("The edge is at the top right:"):]; LONG["L","front"] = recipe("The edge is at the top in front:")
html = full[full.index("The edge is at the top left:"):]; LONG["R","front"] = recipe("The edge is at the top in front:")
html = full
OUT = recipe("If one is wrong, turn the whole barrel until it is at the")
RIGHT, LEFT = recipe("The corner at the back right:"), recipe("The corner at the front left:")
i = re.sub(r"<[^>]+>", " ", html); ALL4 = re.search(r"Do\s+((?:[1-4]i? ){3}[1-4]i?)\s+once, from any side", i).group(1)

class Hand(qa.Barrel):
    def hold(s, m, n=1):
        for _ in range(n % 4): s.m = {p: m @ r for p, r in s.m.items()}
    def piece(s, v): return next(p for p in s.m if s.at(p) == v)
    def kind(s, v): p = s.piece(v); return "corner" if 0 not in p else "end" if p[1] else "long"
    def colour(s, v): return qa.home_colour(s.piece(v))
    def flat(s, v): p = s.piece(v); return tuple(int(i) for i in s.m[p] @ (0, p[1], 0))
    def done(s): f = next(iter(s.m.values())); return all((r == f).all() for r in s.m.values())
UP = (0,1,0); UL, UF, UR, UB, FL, FR = (-1,1,0), (0,1,1), (1,1,0), (0,1,-1), (-1,0,1), (1,0,1)
C = qa.CORNER; BOTTOM = [v for v in C.values() if v[1] < 0]; RING = {UL: C[2], UF: C[1], UR: C[8], UB: C[6]}

def corners(b):
    for _ in range(4):
        while b.flat(C[1]) != UP: b.do("1")
        b.hold(Y)

def bring(b, v):
    """Corners of the bottom only, until the edge is in the long place at the front left."""
    todo, way = [v], {v: []}
    while FL not in way:
        p = todo.pop(0)
        for a in BOTTOM:
            if np.dot(a, p) == 2:
                for back in (False, True):
                    r = qa.cw(a); q = tuple(int(i) for i in (r.T if back else r) @ np.array(p))
                    if q not in way: way[q] = way[p] + [(a, back)]; todo.append(q)
    for a, back in way[FL]: b.turn(a, back)

def step1(b, mistake=0, rnd=None):
    corners(b)
    for _ in range(4):
        want, guard, careless = b.colour(C[2]), 0, rnd is not None and rnd.random() < mistake
        fits = lambda v: b.kind(v) == "end" and b.colour(v) == want
        good = lambda: fits(UL) and (b.flat(UL) == UP or careless)
        while not good():
            guard += 1; assert guard < 12, "step 1b goes round"
            if fits(FL) and (careless or b.flat(FL) == (-1,0,0)): b.do(LIFT); continue
            spots = [v for v in qa.EDGES if fits(v) and v != FL]; low = [v for v in spots if v[1] < 1]
            if low: bring(b, low[0])
            else:
                n = next(n for n in range(4) if tuple(np.linalg.matrix_power(Y, n) @ spots[0]) == UL)
                b.hold(Y, n); b.do(LIFT); b.hold(Y, 4 - n)
        b.hold(Y)

def step2(b):
    b.hold(FLIP); corners(b)
    for _ in range(14):
        top = [v for v in RING if b.kind(v) == "long"]
        if top:
            c = b.colour(top[0])
            for _ in range(4):
                if b.colour(C[2]) == c: break
                b.hold(Y)
            at = next(v for v in RING if b.kind(v) == "long" and b.colour(v) == c)
            if at == UR: b.do(LONG["L","right"])
            elif at == UF: b.do(LONG["L","front"])
            else:
                while b.colour(C[1]) != c: b.hold(Y)
                at = next(v for v in RING if b.kind(v) == "long" and b.colour(v) == c); assert at in (UF, UL), "the page says: in front or on the left"
                b.do(LONG["R","front" if at == UF else "left"])
        elif all(b.colour(v) == b.colour((v[0], 1, v[2])) for v in qa.EDGES if not v[1]): return
        else:
            while b.colour(FL) == b.colour(C[2]): b.hold(Y)
            b.do(OUT)
    raise AssertionError("step 2 doesn't end")

def wrong(b): return [v for v in RING if b.colour(v) != b.colour(RING[v])]
def step3(b):
    """The numbers of wrong edges that the reader counts, one after the other."""
    seen = [len(wrong(b))]
    for _ in range(3):
        if seen[-1] == 4: b.do(ALL4)
        elif seen[-1] == 3:
            while UB in wrong(b): b.hold(Y)
            b.do(RIGHT if b.colour(UF) == b.colour(RING[UR]) else LEFT)
        else: break
        seen.append(len(wrong(b)))
    return seen
def stick_out(b): return sum(b.kind(v) == "end" and b.flat(v) not in (UP, (0,-1,0)) for v in qa.EDGES if v[1])

def mix(rnd):
    b = Hand()
    for _ in range(50): b.turn(rnd.choice(list(C.values())), rnd.random() < .5)
    b.hold(Y, rnd.randrange(4)); b.hold(FLIP, rnd.randrange(2)); return b
if __name__ == "__main__":
    N, rnd = int(sys.argv[1]) if len(sys.argv) > 1 else 1500, random.Random(4); print("recipes read from the page:", LIFT, LONG, OUT, RIGHT, LEFT)
    counts = collections.Counter()
    for _ in range(N):
        b = mix(rnd); step1(b); step2(b); counts[tuple(step3(b))] += 1; assert b.done()
    print("ok ", N, "solved by the page, without a mistake. Wrong edges counted in step 3:", dict(counts))
    counts = collections.Counter()
    for _ in range(N):
        b = mix(rnd); step1(b, .35, rnd); step2(b); seen = step3(b); out = stick_out(b); counts[tuple(seen), out] += 1
        if not b.done():
            assert out, "not solved, and nothing sticks out"
            b.hold(FLIP); step1(b); step2(b); step3(b); assert b.done(), "the way out doesn't work"
    print("ok ", N, "with a reader's mistake, then the page's way out. (wrong edges counted one after the other), edges not flat at the end:")
    for k, n in counts.most_common(): print("   ", n, k)
