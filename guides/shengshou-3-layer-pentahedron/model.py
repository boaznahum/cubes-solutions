"""Computer model of the ShengShou Five Axis 3x3 (3-Layer Pentahedron), a 3-layer triangular prism, used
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

Holds: steps 1 and 2 are done white on top (the first layer is built where you see it), step 3
yellow on top. The model's frame is always the hold: U is whatever is on top.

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


# ---- holds -----------------------------------------------------------------
# Steps 1 and 2 are done WHITE ON TOP (the first layer is built where you can see it, as on a 3x3
# beginner method); step 3 with yellow on top. Turning over "like a steering wheel" (the front edge
# still points at you) is a 180 deg turn about the axis from the front edge to the back face's
# centre: (x, y, z) -> (-x, y, -z). Faces U<->D and R<->L swap, B stays.
# The model's own frame is always "as you hold it": U is whatever is on top. White-on-top
# pictures colour a piece by HOLD_OVER (U white, R green, L red).
HOLD_OVER = {"U": "D", "D": "U", "R": "L", "L": "R", "B": "B"}
FLIP = {p: snap(HOLD_OVER[p[0]], -p[1], p[2], -p[3]) for p in PLACES}


def turn_over(st):
    """The same physical puzzle, turned over like a steering wheel: places and homes both move."""
    return {FLIP[p]: FLIP[h] for p, h in st.items()}


# ---- the sequences on the page (named for the hold they are done in) ------------------------
FLIP_SIDE = "R L R L B L B L"                     # step 1b: flips the back-right and back-left side edges
FIRST_EDGE = "R D R"
LIFT_CORNER = "R D' R D R D R D' R D R D"         # 2b lift: top front corner -> bottom front corner, straight
                                                   # down; the last D only brings it into view
LIFT_EDGE = "R D R D'"                             # 2a lift (Boaz, 2026-12-19): top of the right face -> bottom of
                                                   # the same face; the D' only brings it back into view                              # step 2a: bottom edge under the left face -> top of the right face
FIRST_CORNER = "R D' R D R D R D' R D R"          # step 2b: bottom corner at the back right -> top front corner
LAST_CW = "R U R U R U R U' R U R U R U R"        # step 3: top corners one place clockwise (from above)
LAST_ACW = "R U' R U' R U' R U R U' R U' R U' R"  # step 3: anticlockwise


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
        seq = turn_names(FLIP_SIDE, k)
        t = apply(st, seq)
        if side_edges_ok(t):
            return [seq], t
    raise AssertionError("no flip fits")


def held(seq, right_face):
    """seq done with the whole puzzle turned (top still on top) so right_face is on the right,
    written in the names of the first hold."""
    return turn_names(seq, {"R": 0, "B": 1, "L": 2}[right_face])


LEFT_OF = {"R": "L", "B": "R", "L": "B"}          # with this face on the right, the face on the left
BACK_OF = {"R": "B", "B": "L", "L": "R"}          # ... and the back face


def corner_name(a, b):
    return name(next(c for c in CORNERS if c[3] == 2 and {a, b} <= faces_of(c)))


def s2_edges(st):
    """First-layer edges, on top: that place on the right; lift a wrong one; D it under the left face; R D R."""
    used = []
    for face in ("R", "B", "L"):
        tgt = "U-" + face
        if ok(st, PIECE[tgt]):
            continue
        w = where(st, tgt)
        if w.startswith("U"):                       # in the top layer, wrong place: lift it
            seq = held(FIRST_EDGE, w[2])
            used.append(seq); st = apply(st, seq)
        feed = "D-" + LEFT_OF[face]
        for d in ("", "D", "D'"):
            t = apply(st, d) if d else st
            if where(t, tgt) == feed:
                break
        used.append((d + " " + held(FIRST_EDGE, face)).strip())
        st = apply(t, held(FIRST_EDGE, face))
        assert ok(st, PIECE[tgt]), (tgt, used)
    return used, st


def s2_corners(st):
    """First-layer corners, on top: that place at the top front; lift a wrong one; D it to the back
    right of the bottom; R D' R D R D R D' R D R."""
    used = []
    for face in ("R", "B", "L"):                   # with face on the right, the top front corner
        tgt = corner_name(face, LEFT_OF[face])
        if ok(st, PIECE[tgt]):
            continue
        w = where(st, tgt)
        if w.startswith("U"):
            f = next(g for g in "RBL" if corner_name(g, LEFT_OF[g]) == w)
            seq = held(FIRST_CORNER, f)
            used.append(seq); st = apply(st, seq)
        feed = "D-" + "-".join(sorted({face, BACK_OF[face]}, key="RLB".index))
        for d in ("", "D", "D'"):
            t = apply(st, d) if d else st
            if where(t, tgt) == feed:
                break
        used.append((d + " " + held(FIRST_CORNER, face)).strip())
        st = apply(t, held(FIRST_CORNER, face))
        assert ok(st, PIECE[tgt]), (tgt, used)
    return used, st


def s3(st):
    """Turned over: line up the top edges with U, then the top corners."""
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
    for seq in ("", LAST_CW, LAST_ACW):
        t = apply(st, seq) if seq else st
        if solved(t):
            return used + ([seq] if seq else []), t
    raise AssertionError("no corner case fits")


def solve(st):
    """st as held white on top. Returns the moves and the final state (held yellow on top)."""
    out = []
    for fn in (s1_place, s1_flip, s2_edges, s2_corners):
        used, st = fn(st)
        out += used
    st = turn_over(st)
    out.append("(turn over)")
    used, st = s3(st)
    return out + used, st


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


@check("turning over like a steering wheel is a real turn of the whole puzzle: a move done held "
       "one way is the move with R<->L, U<->D swapped held the other way")
def _():
    rnd = random.Random(3)
    sw = {"R": "L", "L": "R", "B": "B", "U": "D", "D": "U"}
    for _ in range(30):
        st = apply(IDENT, scramble(rnd))
        mv = rnd.choice(list(MOVES))
        other = sw[mv[0]] + mv[1:]
        assert turn_over(apply(st, mv)) == apply(turn_over(st), other)
    assert turn_over(turn_over(IDENT)) == IDENT


@check("step 1b: R L R L B L B L flips the back-right and back-left side edges in place; no top or "
       "bottom edge moves, 4 corners do")
def _():
    st = apply(IDENT, FLIP_SIDE)
    bad = [name(c) for c in CELLS if not ok(st, c)]
    assert sorted(n for n in bad if PIECE[n] in SIDE_EDGES) == ["L-B", "R-B"], bad
    assert all(where(st, n) == n for n in ("R-B", "L-B"))
    assert not any(PIECE[n] in EDGES for n in bad)
    assert sum(1 for n in bad if PIECE[n] in CORNERS) == 4


@check("step 2a: R D R takes the bottom edge under the left face to the top of the right face; the "
       "side edges and the other top edges stay. It also lifts a top edge on the right face down.")
def _():
    st = apply(IDENT, FIRST_EDGE)
    assert where(st, "D-L") == "U-R"
    assert where(st, "U-R").startswith("D")
    for c in SIDE_EDGES + [PIECE["U-L"], PIECE["U-B"]]:
        assert ok(st, c), name(c)


@check("step 2b: R D' R D R D R D' R D R takes the bottom corner at the back right to the top front; "
       "only bottom-layer pieces move besides. It also lifts the top front corner down.")
def _():
    st = apply(IDENT, FIRST_CORNER)
    assert where(st, "D-R-B") == "U-R-L"
    assert where(st, "U-R-L").startswith("D")
    for c in CELLS:
        if c[3] > 0 and name(c) != "U-R-L":
            assert ok(st, c), name(c)


@check("step 3: case 1 moves the 3 top corners one place clockwise (seen from above), case 2 "
       "anticlockwise; nothing else changes")
def _():
    st = apply(IDENT, LAST_CW)
    assert [where(st, n) for n in ("U-R-L", "U-L-B", "U-R-B")] == ["U-L-B", "U-R-B", "U-R-L"]
    assert all(ok(st, c) for c in CELLS if c not in CORNERS or c[3] == 0)
    assert apply(apply(IDENT, LAST_CW), LAST_ACW) == IDENT


@check("the whole recipe solves 300 random mixes. Step 1a needs at most two of R, L, B, and leaves 0 or "
       "2 flipped side edges; after turning over, one U lines up the top edges and the corners are "
       "solved or one place round (no parity)")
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


@check("2a lift: R D R D' takes the top edge of the right face to the bottom of the same face; side edges and "
       "the other top edges stay")
def _():
    st = apply(IDENT, LIFT_EDGE)
    where = {cell(h): cell(p) for p, h in st.items()}
    assert where[PIECE["U-R"]] == PIECE["D-R"], where[PIECE["U-R"]]
    for nm in ("U-L", "U-B", "R-L", "R-B", "L-B"):
        assert all(st[p] == p for p in PLACES if cell(p) == PIECE[nm]), nm


@check("2b lift: R D' R D R D R D' R D R D takes the top front corner straight down to the bottom front "
       "corner; the side edges and the top edges stay")
def _():
    st = apply(IDENT, LIFT_CORNER)
    where = {cell(h): cell(p) for p, h in st.items()}
    assert where[PIECE["U-R-L"]] == PIECE["D-R-L"], where[PIECE["U-R-L"]]
    for nm in ("U-R", "U-L", "U-B", "R-L", "R-B", "L-B"):
        assert all(st[p] == p for p in PLACES if cell(p) == PIECE[nm]), nm


if __name__ == "__main__":
    print(len(PLACES), "sticker places")
    for nm, fn in CHECKS:
        print("check:", nm)
        fn()
    print("all checks passed")
