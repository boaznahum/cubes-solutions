"""#320: the QA follows the text of the page on its own engine (not model.py, not solve_by_page.py), and sees only what a reader sees: the kind
and the colour of the piece in each place, and where the flat side of a corner looks. Two edges of one colour are the same for it.

    python3 tools/redi-barrel/qa_page.py [SCRAMBLES]      # default 1500; the recipes are read from index.html

(The page before 2 January 2027, 17:00, with the launch position: this file at 9cbe8110d.)
"""
import collections, html as H, pathlib, random, re, sys
import numpy as np
import qa_engine as qa
Y, FLIP = np.array([[0,0,1],[0,1,0],[-1,0,0]]), np.diag([-1,-1,1])
page = (pathlib.Path(__file__).parents[2] / "guides/redi-barrel/index.html").read_text()
text = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", page))).replace("’", "'")
DO = {k: H.unescape(v) for k, v in re.findall(r'<code data-case="([^"]+)">([^<]+)</code>', page)}
# the words before each recipe, as a reader meets them: the mark and the sentence must be the same recipe
WORDS = {"up right": "Front right:", "up left": "Front left:", "out": "wrong place is at the top front", "middle front right": "Its place is at the front right:", "middle front left": "Its place is at the front left:",
         "middle left right": "at the top left, its place is at the front right:", "middle right left": "at the top right, its place is at the front left:", "middle along right": "next one to the right", "middle along left": "next one to the left",
         "middle out": "on the opposite side", "last right": "the edge goes to the right", "last left": "the edge goes to the left", "last two": "until they are at the top front and the top left", "last opposite": "hold them at the top left and the top right", "last four": "All four are wrong Do"}
for k, w in WORDS.items():
    i = text.index(w) + len(w); first = re.search(r"[RLD]'?(?: [RLD]'?)+(?= |\.|,)", text[i:]).group(); assert (first + " ").startswith(DO[k] + " "), (k, first, DO[k])
assert set(DO) == set(WORDS), set(DO) ^ set(WORDS)
C = {"R": (1,1,1), "L": (-1,1,1), "D": (1,-1,1)}
UP = (0,1,0); UL, UF, UR, UB, FL, FR = (-1,1,0), (0,1,1), (1,1,0), (0,1,-1), (-1,0,1), (1,0,1)
RIGHT_OF = {UF: (1,1,1), UR: (1,1,-1), UB: (-1,1,-1), UL: (-1,1,1)}; TOP = list(RIGHT_OF); BOTTOM = [v for v in qa.CORNER.values() if v[1] < 0]

class Hand(qa.Barrel):
    def hold(s, m=Y, n=1):
        for _ in range(n % 4): s.m = {p: m @ r for p, r in s.m.items()}
    def turns(s, seq):
        for w in seq.split(): s.turn(C[w[0]], w.endswith("'"))
    def piece(s, v): return next(p for p in s.m if s.at(p) == v)
    def kind(s, v): p = s.piece(v); return "corner" if 0 not in p else "edge" if p[1] else "middle"
    def colour(s, v): return qa.home_colour(s.piece(v))
    def done(s, v): p = s.piece(v); return tuple(int(i) for i in s.m[p] @ (0, p[1], 0)) == (0, v[1], 0)           # a corner
    def fits(s, v): return s.kind(v) == "edge" and s.colour(v) == s.colour(RIGHT_OF[v])
    def middle_fits(s, v): return s.kind(v) == "middle" and s.colour(v) == s.colour((v[0], 1, v[2]))
    def until(s, test):
        for n in range(4):
            if test(): return n
            s.hold()
        raise AssertionError("turned all round, and it never looked so")
def one_end(b): return all(b.done(v) for v in RIGHT_OF.values()) and all(b.fits(v) for v in TOP)
def solved(b):
    a = one_end(b); b.hold(FLIP); z = one_end(b); b.hold(FLIP); return a and z and all(b.middle_fits(v) for v in qa.EDGES if not v[1])

def corners(b):
    for _ in range(4):
        n = 0
        while not b.done(C["R"]): b.turns("R"); n += 1; assert n < 3
        b.hold()
def bring(b, v):
    way, todo = {v: []}, [v]
    while not (FL in way or FR in way):
        p = todo.pop(0)
        for a in BOTTOM:
            if np.dot(a, p) == 2:
                for back in (False, True):
                    r = qa.cw(a); q = tuple(int(i) for i in (r.T if back else r) @ np.array(p))
                    if q not in way: way[q] = way[p] + [(a, back)]; todo.append(q)
    end = FL if FL in way else FR
    for a, back in way[end]: b.turn(a, back)
    used[len({a for a, _ in way[end]})] += 1
used = collections.Counter()
def step1(b, rnd):
    corners(b)
    for _ in range(4):
        want = b.colour(C["R"]); guard = 0
        while not b.fits(UF):
            guard += 1; assert guard < 8, "step 1b goes round"
            at = [v for v in qa.EDGES if b.kind(v) == "edge" and b.colour(v) == want]; low = [v for v in at if v[1] < 1]
            if FR in low: b.turns(DO["up right"])
            elif FL in low: b.turns(DO["up left"])
            elif low: bring(b, rnd.choice(low))
            else:
                v = rnd.choice(at); n = next(n for n in range(4) if tuple(int(i) for i in np.linalg.matrix_power(Y, n) @ v) == UF)
                b.hold(Y, n); b.turns(DO["out"]); b.hold(Y, -n)
        b.hold()
    assert one_end(b), "the first layer"
def step2(b, rnd):
    b.hold(FLIP); corners(b)
    for _ in range(12):
        top = [v for v in TOP if b.kind(v) == "middle"]; mid = [v for v in qa.EDGES if not v[1]]
        if top:
            c = b.colour(rnd.choice(top)); find = lambda: next(v for v in TOP if b.kind(v) == "middle" and b.colour(v) == c)
            for side in rnd.sample(["right", "left"], 2):                # "in front, on the right or on the left"; none of the cases: the other side
                b.until(lambda: b.colour(C["R" if side == "right" else "L"]) == c); k = {(UF, "right"): "front right", (UF, "left"): "front left", (UL, "right"): "left right", (UR, "left"): "right left"}.get((find(), side))
                if k: break
            else: raise AssertionError("no case of 2b fits")
            for _ in range(1 if "front" in k else 2): b.turns(DO["middle " + k])
            assert b.middle_fits(FR if k.endswith("right") else FL), k
        elif all(b.middle_fits(v) for v in mid): break
        else:
            bad = rnd.choice([v for v in mid if not b.middle_fits(v)]); c = b.colour(bad); find = lambda: next(v for v in qa.EDGES if b.kind(v) == "middle" and b.colour(v) == c)
            b.until(lambda: find() == FL)
            if b.colour(C["R"]) == c: b.turns(DO["middle along right"]); assert b.middle_fits(FR)
            else:
                b.until(lambda: find() == FR)
                if b.colour(C["L"]) == c: b.turns(DO["middle along left"]); assert b.middle_fits(FL)
                else: b.turns(DO["middle out"]); assert b.kind(UF) == "middle" or any(b.kind(v) == "middle" for v in TOP), "the page says: now it is at the top"
    else: raise AssertionError("step 2b doesn't end")
def step3(b):
    seen = []
    for _ in range(8):
        wrong = [v for v in TOP if not b.fits(v)]; seen.append(len(wrong))
        if not wrong: return tuple(seen)
        if len(wrong) == 3:
            b.until(lambda: b.fits(UB)); right = b.colour(UF) == b.colour(RIGHT_OF[UR]); left = b.colour(UF) == b.colour(C["L"]); assert right != left
            b.turns(DO["last right" if right else "last left"]); assert all(b.fits(v) for v in TOP), "three wrong: one recipe"
        elif len(wrong) == 2:
            bad = lambda: {v for v in TOP if not b.fits(v)}
            if tuple(np.sum(wrong, 0)) != (0, 2, 0): b.until(lambda: bad() == {UF, UL})
            else: b.until(lambda: bad() == {UL, UR}); b.turns(DO["last opposite"]); assert bad() == {UF, UL}, "the page says: now they are neighbours"
            b.turns(DO["last two"]); assert all(b.fits(v) for v in TOP), "two swapped: one recipe"
        else: assert len(wrong) == 4; b.turns(DO["last four"])
    raise AssertionError(("step 3 doesn't end", seen))
def mix(rnd):
    b = Hand()
    for _ in range(50): b.turn(rnd.choice(list(qa.CORNER.values())), rnd.random() < .5)
    b.hold(Y, rnd.randrange(4)); b.hold(FLIP, rnd.randrange(2)); return b
if __name__ == "__main__":
    N, rnd = int(sys.argv[1]) if len(sys.argv) > 1 else 1500, random.Random(4); counts = collections.Counter(); print("recipes read from the page:", DO)
    for k in range(N):
        b = mix(rnd); step1(b, rnd); step2(b, rnd); counts[step3(b)] += 1; assert solved(b), ("not solved", k)
    print("ok ", N, "solved by the page. Wrong edges counted in step 3:", dict(counts.most_common())); print("    bottom corners needed to bring an edge:", dict(used))
