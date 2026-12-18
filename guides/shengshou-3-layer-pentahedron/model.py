"""Computer model of the ShengShou 3-Layer Pentahedron (a 3-layer triangular prism), used
to check every sequence on the page. It is also what the ShengShou Five Axis 5x5 becomes
after its step 4 (centres built, edges paired).

The puzzle: a triangular prism, top and bottom equilateral triangles, three square-ish
rectangular sides.
  - Top and bottom layers turn 120 deg. 3 horizontal layers.
  - Each side axis goes through the middle of a side face, level; its outer layer turns 180 deg.

ASSUMPTION (drawing only): each side cut is at 1/4 of the triangle's height from its face,
so the top has 3 corners, 3 edges and a small centre triangle. The depth only changes how
wide pieces are drawn, not which piece goes where, as long as it is less than 1/3 (then the
side layer misses the top centre).

Geometry. Seen from above, x right, y away from you, z up. The triangle has its centre at the
origin and height 1. The front vertical edge points at you; the right face (red) is
front-right, the left face (green) front-left, the back face (blue) at the back. Top yellow,
bottom white.

Moves:
  U  top layer 120 deg clockwise, seen from above;     U' the other way
  D  bottom layer 120 deg clockwise, seen from below;  D' the other way
  R, L, B  the outer layer of the right, left, back face, a half turn. R' = R.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import math
import random
from itertools import product

H = 1.0
CUT = 0.25                    # side cut depth, share of H (assumption, see above)
W = H / math.sin(math.radians(60))
ZH = W
ROWS = [ZH * (k / 3 - 0.5) for k in range(4)]
FACE_ANG = {"R": -30, "L": 210, "B": 90}
NORM = {f: (math.cos(math.radians(a)), math.sin(math.radians(a))) for f, a in FACE_ANG.items()}
RIN = H / 3
SIDES = ["R", "B", "L"]
COLOUR = {"U": "yellow", "D": "white", "L": "green", "R": "red", "B": "blue"}


def dist(f, x, y):
    nx, ny = NORM[f]
    return RIN - (x * nx + y * ny)


def band(d):
    return 0 if d < CUT else 1


def row(z):
    return min(2, max(0, int((z - ROWS[0]) / (ZH / 3))))


def key(f, x, y, z):
    return (f, round(x, 4), round(y, 4), round(z, 4))


def _places():
    groups = {}
    n = 120
    for i, j in product(range(n + 1), repeat=2):
        x = -W / 2 + W * i / n
        y = -2 * H / 3 + H * j / n
        ds = [dist(f, x, y) for f in SIDES]
        if min(ds) <= 1e-9:
            continue
        b = tuple(band(d) for d in ds)
        for f, z in (("U", ZH / 2), ("D", -ZH / 2)):
            groups.setdefault((f, b), []).append((x, y, z))
    for f in SIDES:
        nx, ny = NORM[f]
        tx, ty = -ny, nx
        cx, cy = RIN * nx, RIN * ny
        for i in range(1, n):
            s = -W / 2 + W * i / n
            x, y = cx + s * tx, cy + s * ty
            b = tuple(band(dist(g, x, y)) for g in SIDES if g != f)
            for k in range(1, n):
                z = ROWS[0] + ZH * k / n
                groups.setdefault((f, b, row(z)), []).append((x, y, z))
    places = []
    for g, pts in groups.items():
        m = len(pts)
        if m < 10:
            continue
        places.append(key(g[0], sum(p[0] for p in pts) / m, sum(p[1] for p in pts) / m,
                          sum(p[2] for p in pts) / m))
    return places


PLACES = _places()
SOLVED = {p: p[0] for p in PLACES}
IDENT = {p: p for p in PLACES}          # tracks pieces: place -> home place of the sticker there


def snap(f, x, y, z):
    best = min((p for p in PLACES if p[0] == f),
               key=lambda p: (p[1] - x) ** 2 + (p[2] - y) ** 2 + (p[3] - z) ** 2)
    err = (best[1] - x) ** 2 + (best[2] - y) ** 2 + (best[3] - z) ** 2
    assert err < 0.02 ** 2, (f, x, y, z, best)
    return best


def _rot_z(x, y, ang):
    c, s = math.cos(ang), math.sin(ang)
    return x * c - y * s, x * s + y * c


def _move_point(m, f, x, y, z):
    name = m.rstrip("'")
    if name in ("U", "D"):
        r, sign = (2, 1) if name == "U" else (0, -1)
        if row(z) != r:
            return None
        ang = math.radians(-120) * sign * (-1 if m.endswith("'") else 1)
        nx, ny = _rot_z(x, y, ang)
        nf = f
        if f in SIDES:
            fx, fy = _rot_z(*NORM[f], ang)
            nf = min(SIDES, key=lambda g: (NORM[g][0] - fx) ** 2 + (NORM[g][1] - fy) ** 2)
        return nf, nx, ny, z
    if band(dist(name, x, y)) != 0:
        return None
    ax, ay = NORM[name]
    p = x * ax + y * ay
    nx, ny = 2 * p * ax - x, 2 * p * ay - y
    if f in ("U", "D"):
        nf = "D" if f == "U" else "U"
    else:
        fx, fy = NORM[f]
        q = fx * ax + fy * ay
        rx, ry = 2 * q * ax - fx, 2 * q * ay - fy
        nf = min(SIDES, key=lambda g: (NORM[g][0] - rx) ** 2 + (NORM[g][1] - ry) ** 2)
    return nf, nx, ny, -z


def _perm(m):
    out = {}
    for p in PLACES:
        r = _move_point(m, *p)
        out[p] = p if r is None else snap(*r)
    assert len(set(out.values())) == len(PLACES), m
    return out


MOVES = {m: _perm(m) for m in ["U", "U'", "D", "D'", "R", "L", "B"]}


def parse(seq):
    return seq.replace("(", " ").replace(")", " ").split()


def apply(st, seq):
    for mv in parse(seq):
        pm = MOVES[mv]
        st = {pm[p]: c for p, c in st.items()}
    return st


def inverse(seq):
    return " ".join(mv[:-1] if mv.endswith("'") else mv + "'" if mv in ("U", "D") else mv
                    for mv in reversed(parse(seq)))


def turn_names(seq, k):
    """The same sequence with the whole puzzle turned k thirds round, top still on top:
    the face called R becomes B, B becomes L, L becomes R (once per k)."""
    rot = {"R": "B", "B": "L", "L": "R"}
    out = []
    for t in parse(seq):
        b = t.rstrip("'")
        for _ in range(k):
            b = rot.get(b, b)
        out.append(b + t[1:])
    return " ".join(out)


# ---- pieces --------------------------------------------------------------
def cell(p):
    """The piece a sticker place belongs to: (band from R, from B, from L, row 0..2)."""
    f, x, y, z = p
    return tuple(band(dist(g, x, y)) for g in SIDES) + (row(z),)


CELLS = sorted({cell(p) for p in PLACES})


def kind(c):
    zeros = c[:3].count(0)
    if c[3] == 1:
        return "side edge" if zeros == 2 else "side centre"
    return {2: "corner", 1: "edge", 0: "centre"}[zeros]


def stickers(c):
    return [p for p in PLACES if cell(p) == c]


def faces_of(c):
    return frozenset(p[0] for p in stickers(c))


def name(c):
    """A piece's name by the faces it touches, e.g. 'U-R' (top edge on the red face), 'R-L'
    (front side edge), 'D-R-B' (bottom corner at the right-back edge), 'R' (side centre)."""
    order = "UDRLB"
    return "-".join(sorted(faces_of(c), key=order.index))


PIECE = {name(c): c for c in CELLS}
CORNERS = [c for c in CELLS if kind(c) == "corner"]
EDGES = [c for c in CELLS if kind(c) == "edge"]
SIDE_EDGES = [c for c in CELLS if kind(c) == "side edge"]


def where(st, home_name):
    """The name of the place where the piece that belongs at home_name is now."""
    hc = PIECE[home_name]
    return name(next(cell(p) for p, h in st.items() if cell(h) == hc))


def at(st, place_name):
    """The name of the piece that sits at place_name."""
    pc = PIECE[place_name]
    return name(next(cell(h) for p, h in st.items() if cell(p) == pc))


def ok(st, c):
    """Piece c's place holds its own piece, the right way round."""
    return all(SOLVED[p] == st[p][0] for p in stickers(c))


def solved(st):
    return all(st[p][0] == p[0] for p in PLACES)


# ---- the sequences on the page ---------------------------------------------------
FLIP = "R L R L B L B L"                          # step 1b: flips the back-right and back-left side edges
STEP2 = "R U' R"                                  # step 2: top edge above the left face -> bottom of the right face
STEP3 = "R U R U' R U' R U R U' R"                # step 3: top right-back corner -> bottom front corner
STEP4_CW = "R U R U R U R U' R U R U R U R"       # step 4: top corners one place clockwise (from above)
STEP4_ACW = "R U' R U' R U' R U R U' R U' R U' R"  # step 4: anticlockwise


# ---- the recipe, as the page tells it ---------------------------------------------
def s1_place(st):
    used = []
    if at(st, "R-L") != "R-L":
        used.append("R" if where(st, "R-L") == "R-B" else "L")
        st = apply(st, used[-1])
    if at(st, "R-B") != "R-B":
        used.append("B")
        st = apply(st, "B")
    return used, st


def side_edges_ok(st):
    return all(ok(st, c) for c in SIDE_EDGES)


def s1_flip(st):
    if side_edges_ok(st):
        return [], st
    for k in range(3):
        seq = turn_names(FLIP, k)
        t = apply(st, seq)
        if side_edges_ok(t):
            return [seq], t
    raise AssertionError("no flip fits")


# whole-puzzle turns: "turn it so face X is where R is" = rename moves
def held(seq, right_face):
    """seq written for the hold with right_face on the right, in the model's names."""
    k = {"R": 0, "B": 1, "L": 2}[right_face]     # R->B->L->R per k
    return turn_names(seq, k)


def s2(st):
    """Bottom edges: hold the target on the right; lift a wrong one first; U it above the left face; R U' R."""
    used = []
    for face in ("R", "B", "L"):
        tgt = "D-" + face
        if ok(st, PIECE[tgt]):
            continue
        w = where(st, tgt)
        if w.startswith("D"):                       # lift it: R U' R with that place on the right
            seq = held(STEP2, w[2])
            used.append(seq); st = apply(st, seq)
            w = where(st, tgt)
        feed = "U-" + {"R": "L", "B": "R", "L": "B"}[face]   # top edge above the left face in that hold
        for u in ("", "U", "U'"):
            t = apply(st, u) if u else st
            if where(t, tgt) == feed:
                break
        seq = (u + " " + held(STEP2, face)).strip()
        used.append(seq); st = apply(t, held(STEP2, face))
        assert ok(st, PIECE[tgt]), (tgt, used)
    return used, st


def s3(st):
    """Bottom corners: the target at the front (in that hold); lift a wrong one; U it to the top right-back."""
    used = []
    corners = {"R": "D-R-L", "B": "D-R-B", "L": "D-L-B"}  # the bottom corner 'at the front' when face is on the right
    for face, tgt in corners.items():
        if ok(st, PIECE[tgt]):
            continue
        w = where(st, tgt)
        if w.startswith("D"):
            lf = {"D-R-L": "R", "D-R-B": "B", "D-L-B": "L"}[w]
            seq = held(STEP3, lf)
            used.append(seq); st = apply(st, seq)
        feed = {"R": "U-R-B", "B": "U-L-B", "L": "U-R-L"}[face]
        for u in ("", "U", "U'"):
            t = apply(st, u) if u else st
            if where(t, tgt) == feed:
                break
        seq = (u + " " + held(STEP3, face)).strip()
        used.append(seq); st = apply(t, held(STEP3, face))
        assert ok(st, PIECE[tgt]), (tgt, used)
    return used, st


def s4(st):
    used = []
    for u in ("", "U", "U'"):
        t = apply(st, u) if u else st
        if all(ok(t, PIECE[n]) for n in ("U-R", "U-L", "U-B")):
            break
    else:
        raise AssertionError("U doesn't match the top edges")
    if u:
        used.append(u)
    st = t
    for seq in ("", STEP4_CW, STEP4_ACW):
        t = apply(st, seq) if seq else st
        if solved(t):
            return used + ([seq] if seq else []), t
    raise AssertionError("no corner case fits")


def solve(st):
    out = []
    for fn in (s1_place, s1_flip, s2, s3, s4):
        used, st = fn(st)
        out += used
    return out, st


def scramble(rnd, n=30):
    return " ".join(rnd.choice(list(MOVES)) for _ in range(n))


# ---- checks -------------------------------------------------------------
CHECKS = []


def check(nm):
    def deco(fn):
        CHECKS.append((nm, fn))
        return fn
    return deco


@check("geometry: 9 stickers per side face, 7 on top and bottom; 6 corners, 6 edges, 3 side edges")
def _():
    for f in "RLB":
        assert sum(1 for p in PLACES if p[0] == f) == 9
    for f in "UD":
        assert sum(1 for p in PLACES if p[0] == f) == 7
    assert (len(CORNERS), len(EDGES), len(SIDE_EDGES)) == (6, 6, 3)


@check("every move is a real move: R, L, B twice and U, D three times do nothing")
def _():
    for mv, k in (("R", 2), ("L", 2), ("B", 2), ("U", 3), ("D", 3)):
        assert apply(IDENT, " ".join([mv] * k)) == IDENT


@check("centres never move: side centres stay (only turn half round), top and bottom centres stay")
def _():
    rnd = random.Random(1)
    st = apply(IDENT, scramble(rnd, 200))
    for c in CELLS:
        if kind(c) in ("centre", "side centre"):
            assert all(cell(st[p]) == c for p in stickers(c))


@check("corners and top/bottom edges never twist: their yellow/white sticker always faces up or down")
def _():
    rnd = random.Random(2)
    st = IDENT
    for _ in range(400):
        st = apply(st, rnd.choice(list(MOVES)))
        for p, h in st.items():
            if h[0] in "UD":
                assert p[0] in "UD"


@check("step 1a: R swaps the front and right-back side edges, L the front and left-back, B the two back ones")
def _():
    st = apply(IDENT, "R")
    assert where(st, "R-L") == "R-B" and where(st, "R-B") == "R-L" and where(st, "L-B") == "L-B"
    st = apply(IDENT, "B")
    assert where(st, "R-B") == "L-B" and where(st, "L-B") == "R-B" and where(st, "R-L") == "R-L"
    st = apply(IDENT, "L")
    assert where(st, "R-L") == "L-B" and where(st, "L-B") == "R-L" and where(st, "R-B") == "R-B"


@check("step 1b: R L R L B L B L flips the back-right and back-left side edges in place; no top or "
       "bottom edge moves, 4 corners do")
def _():
    st = apply(IDENT, FLIP)
    bad = [name(c) for c in CELLS if not ok(st, c)]
    assert sorted(n for n in bad if PIECE[n] in SIDE_EDGES) == ["L-B", "R-B"], bad
    assert all(where(st, n) == n for n in ("R-B", "L-B"))
    assert not any(PIECE[n] in EDGES for n in bad)
    assert sum(1 for n in bad if PIECE[n] in CORNERS) == 4


@check("step 2: R U' R takes the top edge above the left face to the bottom of the right face, "
       "white down; side edges and the other bottom edges stay")
def _():
    st = apply(IDENT, STEP2)
    assert where(st, "U-L") == "D-R"
    pre = apply(IDENT, inverse(STEP2))
    for c in SIDE_EDGES + [PIECE["D-B"], PIECE["D-L"]]:
        assert ok(pre, c), name(c)


@check("step 3: the sequence takes the top right-back corner to the bottom front; only top-layer "
       "pieces move besides")
def _():
    st = apply(IDENT, STEP3)
    assert where(st, "U-R-B") == "D-R-L"
    pre = apply(IDENT, inverse(STEP3))
    for c in CELLS:
        if c[3] < 2 and name(c) != "D-R-L":
            assert ok(pre, c), name(c)


@check("step 4: case 1 moves the 3 top corners one place clockwise (seen from above), case 2 "
       "anticlockwise; nothing else changes")
def _():
    st = apply(IDENT, STEP4_CW)
    assert [where(st, n) for n in ("U-R-L", "U-L-B", "U-R-B")] == ["U-L-B", "U-R-B", "U-R-L"]
    assert all(ok(st, c) for c in CELLS if c not in CORNERS or c[3] == 0)
    assert apply(apply(IDENT, STEP4_CW), STEP4_ACW) == IDENT


@check("no parity: from any mix, once the bottom is done, a U turn matches the top edges and the "
       "top corners are solved, or one place round (never two swapped)")
def _():
    rnd = random.Random(4)
    for _ in range(300):
        s4(s3(s2(s1_flip(s1_place(apply(IDENT, scramble(rnd)))[1])[1])[1])[1])


@check("the whole recipe solves 300 random mixes; in step 1 at most two of R, L, B place the side "
       "edges, then they are all right or exactly two flipped")
def _():
    rnd = random.Random(7)
    flips = 0
    for _ in range(300):
        st = apply(IDENT, scramble(rnd))
        used, st1 = s1_place(st)
        assert len(used) <= 2
        assert all(where(st1, n) == n for n in ("R-L", "R-B", "L-B"))
        nbad = sum(1 for c in SIDE_EDGES if not ok(st1, c))
        assert nbad in (0, 2), nbad
        flips += nbad == 2
        used, st = solve(st)
        assert solved(st), used
    assert flips > 50


if __name__ == "__main__":
    print(len(PLACES), "sticker places")
    for nm, fn in CHECKS:
        print("check:", nm)
        fn()
    print("all checks passed")
