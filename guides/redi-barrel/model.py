"""Computer model of the Redi Barrel, used to check every sequence on the page.

The puzzle: a barrel with 20 pieces. 8 corners, 4 long edges (on the side), 8 end edges (at the rims). Only the corners turn, each
by a third of a turn; the 3 edges round a corner go with it. A corner never changes its place, it only twists.

Places: x right, y up (the barrel's axis), z to the reader, as on a cube: a corner is (+-1, +-1, +-1), an edge has one 0. The side
towards the reader (front) is a GAP between two columns, with the hole in its middle; the four columns stand at the corners FL, FR,
BR, BL. So UF is the end edge at the front of the top end, FR the long edge of the column at the front right.

A state says how each piece is turned from its home: {home: rotation}. An edge has one way to lie in each place, a corner three.

Colours: as on Boaz's barrel, seen from either end, each colour is a corner and the end edge that comes next, clockwise.

Turns: R = the corner at the top right of the front, L = top left, D = bottom right; a letter alone is clockwise, looking at that
corner; with ' anticlockwise. (1 to 4 and "i", for the same corners and the bottom left one: the app and older tools.) Whole barrel: y = the side on the left comes to the front, flip = the barrel turned
over, the front stays in front (left and right change).

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import random
from functools import lru_cache
from itertools import product

CORNERS = list(product((-1, 1), repeat=3))
EDGES = [v for v in product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 2]
PIECES = CORNERS + EDGES
NUMBER = {"R": (1, 1, 1), "L": (-1, 1, 1), "D": (1, -1, 1), "1": (1, 1, 1), "2": (-1, 1, 1), "3": (1, -1, 1), "4": (-1, -1, 1)}
ID = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
Y = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))                     # (x, y, z) -> (z, y, -x): the left comes to the front
FLIP = ((-1, 0, 0), (0, -1, 0), (0, 0, 1))
UP, DOWN = (0, 1, 0), (0, -1, 0)


def dot(a, b): return sum(p * q for p, q in zip(a, b))
@lru_cache(None)
def app(m, v): return tuple(dot(r, v) for r in m)
@lru_cache(None)
def mul(a, b): return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))
@lru_cache(None)
def inv(m): return tuple(zip(*m))


@lru_cache(None)
def third(a):
    """A third of a turn about corner a, clockwise for somebody who looks at that corner from outside."""
    col = lambda v: tuple((a[i] * dot(a, v) - v[i] - c) // 2 for i, c in enumerate(
        (a[1] * v[2] - a[2] * v[1], a[2] * v[0] - a[0] * v[2], a[0] * v[1] - a[1] * v[0])))
    return inv(tuple(col(v) for v in ID))


@lru_cache(None)
def place(name):
    """'UF' -> (0, 1, 1), 'DFL' -> (-1, -1, 1)"""
    return tuple((p in name) - (m in name) for p, m in ("RL", "UD", "FB"))


@lru_cache(None)
def name(v): return "".join("" if not v[i] else p if v[i] > 0 else m for i, p, m in ((1, "U", "D"), (2, "F", "B"), (0, "R", "L")))
@lru_cache(None)
def kind(v): return "corner" if v in CORNERS else "end edge" if v[1] else "long edge"


# ---- the colours ---------------------------------------------------------------------------------
COLUMN = {(1, 1): "red", (-1, 1): "blue", (-1, -1): "yellow", (1, -1): "green"}              # (x, z) of a column


def clockwise_on(v):
    """The place an eighth of a turn on, clockwise, for somebody who looks at the end that v is in."""
    ring = [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]             # seen from above
    x, z = ring[(ring.index((v[0], v[2])) + v[1]) % 8]
    return (x, v[1], z)


COLOUR = {}
for _v in CORNERS:
    COLOUR[_v] = COLOUR[clockwise_on(_v)] = COLUMN[_v[0], _v[2]]
for _v in EDGES:
    if _v[1] == 0:
        COLOUR[_v] = COLUMN[_v[0], _v[2]]


# ---- the turns -----------------------------------------------------------------------------------
def start(): return {p: ID for p in PIECES}


def turn(st, a, times=1):
    """Corner a turned `times` thirds clockwise."""
    t = third(a)
    out = dict(st)
    for _ in range(times % 3):
        out = {p: mul(t, r) if app(r, p) == a or kind(p) != "corner" and dot(a, app(r, p)) == 2 else r for p, r in out.items()}
    return out


def whole(st, m):
    """The whole barrel turned. The homes turn too, so that a solved barrel stays a solved one: see solved()."""
    return {p: mul(m, r) for p, r in st.items()}


def run(seq, st=None):
    st = start() if st is None else st
    for m in seq.split():
        st = whole(st, Y if m == "y" else FLIP) if m in ("y", "flip") else turn(st, NUMBER[m[0]], 2 if m[1:] else 1)
    return st


def inverse(seq): return " ".join(m[0] if m[1:] else m + ("i" if m.isdigit() else "'") for m in reversed(seq.split()))
def at(st, where): return next(p for p, r in st.items() if app(r, p) == where)
def flat_end(st, p): return app(st[p], (0, p[1], 0))         # where the flat end of a corner or an end edge looks: UP or DOWN = it lies flat
def solved(st): return len(set(st.values())) == 1            # all pieces turned alike: in order, however the barrel is held


def effect(seq):
    """'UF>UR>UL': the piece at UF goes to UR, that one to UL, that one to UF. Twisted corners come after it: '1+' clockwise."""
    st, out, seen = run(seq), [], set()
    for p in EDGES:
        ring = []
        while p not in seen and app(st[p], p) != p:
            seen.add(p); ring.append(name(p)); p = app(st[p], p)
        if ring:
            k = ring.index(min(ring, key=lambda n: ("UF UR UL".split() + ring).index(n)))
            out.append(">".join(ring[k:] + ring[:k]))
    for p in CORNERS:
        if st[p] != ID:
            out.append(name(p) + ("+" if st[p] == third(p) else "-"))
    return " ".join(sorted(out))


# ---- what the page says --------------------------------------------------------------------------
CHECKS = [  # name, sequence, what it does
    ("first layer: the edge in the middle layer, front right, goes up to the front", "R L' R' L", "UF>FL>FR"),
    ("first layer: the edge in the middle layer, front left, goes up to the front", "L' R L R'", "UF>FR>FL"),
    ("middle layer: from the top front to the front right", "L R L' R'", "UF>FR>UL"),
    ("middle layer: from the top front to the front left", "R' L' R L", "UF>FL>UR"),
    ("middle layer: from the front left to the front right", "R L' R' L", "UF>FL>FR"),
    ("middle layer: from the front right to the front left", "L' R L R'", "UF>FR>FL"),
    ("last layer: front to right, right to left, left to front", "L R' L' R", "UF>UR>UL"),
    ("last layer: front to left, left to right, right to front", "R' L R L'", "UF>UL>UR"),
    ("last layer, two swapped: the front and the left one, with the twin below", "D' R L R' L' D", "UF>UL>DR"),
]
# What the photos of the solved barrel show. An end (5013 one, 5014 the other), clockwise: corner, end edge, corner, ...
# A side, a gap in the middle, the barrel standing: left column, right column, end edge at the top, end edge at the bottom.
PHOTO_ENDS = {"5013": "blue blue yellow yellow green green red red", "5014": "red red green green yellow yellow blue blue"}
PHOTO_SIDES = {"5015": "blue red red blue", "5016": "yellow blue blue yellow", "5017": "red green green red", "5018": "blue red red blue"}


def look_end(st, y):
    v, out = (1, y, 1), []
    for _ in range(8):
        out.append(COLOUR[at(st, v)]); v = clockwise_on(v)
    return out


def look_side(st): return [COLOUR[at(st, place(n))] for n in ("FL", "FR", "UF", "DF")]


def main():
    for what, seq, want in CHECKS:
        assert effect(seq) == want, (what, effect(seq))
        assert solved(run(seq + " " + inverse(seq))) and solved(run(" ".join([seq] * 3)))
        print("ok ", seq.ljust(10), want.ljust(9), what)
    seqs = [q for _, q, _ in CHECKS]
    swap = str.maketrans("RL", "LR")
    mirror = lambda q: " ".join(m[0].translate(swap) + ("" if m[1:] else "'") for m in q.split())
    for k in (0, 2, 4, 6):
        assert mirror(seqs[k]) == seqs[k + 1]
    assert seqs[0] == seqs[4] and seqs[1] == seqs[5] and inverse(seqs[6]) == seqs[7]
    print("ok  the recipes come in pairs, one the mirror of the other; the two of the first layer come back in the middle layer")
    assert effect(seqs[2] + " " + seqs[2]) == "UF>UL>FR" and effect(seqs[3] + " " + seqs[3]) == "UF>UR>FL"
    print("ok  twice the same recipe: from the top left to the front right, from the top right to the front left")
    # two swapped: what moves is the front edge, the left one, and the lower edge with the colour of the corners at the front right
    assert COLOUR[place("DR")] == COLOUR[place("UF")] == COLOUR[place("UFR")]
    print("ok  two swapped: the third edge has the colour of one of the two, so only two seem to move")

    assert effect("1") == "UF>UR>FR UFR+" and all(solved(run(" ".join([n] * 3))) for n in NUMBER) and run("R L D") == run("1 2 3") and run("R' L' D'") == run("1i 2i 3i")
    for c in COLUMN.values():
        assert sorted(kind(p) for p in PIECES if COLOUR[p] == c) == ["corner"] * 2 + ["end edge"] * 2 + ["long edge"]
    ways = lambda seq: [run(seq + " y" * k) for k in range(4)]
    for photo, want in PHOTO_ENDS.items():
        assert any(look_end(s, 1 if photo == "5013" else -1) == want.split() for s in ways("")), photo
    for photo, want in PHOTO_SIDES.items():
        left, right, top, bottom = want.split()
        assert any(look_side(s) == [left, right, top, bottom] for s in ways("")), photo
        assert any(look_side(s) == [right, left, bottom, top] for s in ways("flip")), photo       # the same photo, the other way up
    print("ok  solved: both ends and the sides have the colours of the six photos, either end up")

    # where an end edge can lie flat: one turn after the other, all its places
    for p in EDGES:
        if kind(p) != "end edge":
            continue
        ways_, todo = {p: ID}, [p]                           # place -> how the piece lies there
        while todo:
            q = todo.pop()
            for a in CORNERS:
                if dot(a, q) == 2:
                    r = mul(third(a), ways_[q]); v = app(r, p)
                    assert ways_.get(v, r) == r, "two ways to lie in one place"
                    if v not in ways_:
                        ways_[v] = r; todo.append(v)
        assert len(ways_) == 12
        flat = {v for v, r in ways_.items() if app(r, (0, p[1], 0)) in (UP, DOWN)}
        assert flat == {v for v in EDGES if v[1] and abs(v[0]) == abs(p[0])}
        twin = next(q for q in EDGES if q != p and q[1] and COLOUR[q] == COLOUR[p])
        assert twin not in flat and twin[1] == -p[1]
    print("ok  an edge has one way to lie in each place; the two end edges of one colour never lie flat in each other's place")

    random.seed(1)
    for _ in range(300):                                     # no scramble swaps two pieces only
        st = run(" ".join(random.choice("1234") + random.choice(["", "i"]) + random.choice(["", " y", " flip"]) for _ in range(40)))
        m = {p: app(mul(inv(st[CORNERS[0]]), st[p]), p) for p in EDGES}
        left, cycles = set(EDGES), 0
        while left:
            p = left.pop(); cycles += 1; q = m[p]
            while q != p: left.discard(q); q = m[q]
        assert (12 - cycles) % 2 == 0
    print("ok  two edges alone can never be swapped")


if __name__ == "__main__":
    main()
