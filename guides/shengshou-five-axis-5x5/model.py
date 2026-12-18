"""Computer model of the ShengShou Five Axis 5x5 (5-Layer Pentahedron), used to
check every sequence on the page.

The puzzle (from the ShengShou leaflet and Boaz's puzzle): a triangular prism.
  - Top and bottom are equilateral triangles; three rectangular sides.
  - The top-bottom axis has 4 cuts: 5 horizontal layers. Outer layers turn 120 deg.
  - Each side axis goes through the middle of a side face, level, and has
    2 cuts parallel to that face. Its layers turn 180 deg.

ASSUMPTION (not yet checked against the puzzle): the side cuts lie at 1/5 and
2/5 of the way from the face to the opposite vertical edge. That is what gives
every side face 5 equal columns, as in the leaflet's drawings. Horizontal rows:
5 equal rows. Only the outer turns U, D, R, L, B are modelled; the leaflet's
inner-slice moves (TU, TD, TR, TL, TB, MR, ML) wait for their definitions.

Geometry. Seen from above, x right, y away from you, z up. The triangle has its
centre at the origin and height 1 (vertex to opposite side). The front vertical
edge points at you; the right face (red) is front-right, the left face (green)
front-left, the back face (blue) at the back. Top yellow, bottom white
(the leaflet's colours).

A sticker place is (face, point at the middle of the sticker). The state maps
each place to the face whose colour sits there.

Moves (outer layers only):
  U  top layer 120 deg clockwise, seen from above;     U' the other way
  D  bottom layer 120 deg clockwise, seen from below;  D' the other way
  R, L, B  the outer layer of the right, left, back face, a half turn (180 deg).
           A half turn is its own reverse: R' = R.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import math
from itertools import product

H = 1.0                      # triangle height (vertex to opposite side)
CUT = (0.2, 0.4)             # side cuts, as a share of H, from the face
W = H / math.sin(math.radians(60))   # width of a side face
ZH = W                       # prism height (side faces about square)
ROWS = [ZH * (k / 5 - 0.5) for k in range(6)]   # row boundaries, bottom to top

FACE_ANG = {"R": -30, "L": 210, "B": 90}        # outward normal directions
NORM = {f: (math.cos(math.radians(a)), math.sin(math.radians(a))) for f, a in FACE_ANG.items()}
RIN = H / 3                                     # inradius
SIDES = ["R", "B", "L"]
COLOUR = {"U": "yellow", "D": "white", "L": "green", "R": "red", "B": "blue"}


def dist(f, x, y):
    """Distance of (x, y) from side face f's plane (0 on the face, H at the far edge)."""
    nx, ny = NORM[f]
    return RIN - (x * nx + y * ny)


def band(d):
    """Which side layer a distance falls in: 0 outer, 1 middle, 2 the rest."""
    return 0 if d < CUT[0] else 1 if d < CUT[1] else 2


def row(z):
    return min(4, max(0, int((z - ROWS[0]) / (ZH / 5))))


def key(f, x, y, z):
    return (f, round(x, 4), round(y, 4), round(z, 4))


def _places():
    """Build each sticker place: the centroid of a region of a face."""
    groups = {}
    n = 120
    # top and bottom triangles: sample a fine grid, group by the 3 side bands
    for i, j in product(range(n + 1), repeat=2):
        x = -W / 2 + W * i / n
        y = -2 * H / 3 + H * j / n
        ds = [dist(f, x, y) for f in SIDES]
        if min(ds) <= 1e-9:
            continue
        b = tuple(band(d) for d in ds)
        for f, z in (("U", ZH / 2), ("D", -ZH / 2)):
            groups.setdefault((f, b), []).append((x, y, z))
    # side faces: sample along the face, group by the other two bands and the row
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
        places.append(key(g[0], sum(p[0] for p in pts) / m, sum(p[1] for p in pts) / m,
                          sum(p[2] for p in pts) / m))
    return places


PLACES = _places()
PLACE_SET = set(PLACES)
SOLVED = {p: p[0] for p in PLACES}
IDENT = {p: p for p in PLACES}          # a state that tracks pieces: place -> home place of the sticker there


def snap(f, x, y, z):
    """The sticker place on face f nearest to (x, y, z) (sampling leaves small errors)."""
    best = min((p for p in PLACES if p[0] == f),
               key=lambda p: (p[1] - x) ** 2 + (p[2] - y) ** 2 + (p[3] - z) ** 2)
    err = (best[1] - x) ** 2 + (best[2] - y) ** 2 + (best[3] - z) ** 2
    assert err < 0.02 ** 2, (f, x, y, z, best)
    return best


def _rot_z(x, y, ang):
    c, s = math.cos(ang), math.sin(ang)
    return x * c - y * s, x * s + y * c


def _move_point(m, f, x, y, z):
    """Where the sticker (f, x, y, z) goes under move m, or None if it stays."""
    if m in ("U", "U'", "D", "D'"):
        top = m[0] == "U"
        if (top and row(z) != 4) or (not top and row(z) != 0):
            return None
        # clockwise seen from above = -120 deg; D clockwise seen from below = +120 deg
        ang = math.radians(-120 if top else 120) * (-1 if m.endswith("'") else 1)
        nx, ny = _rot_z(x, y, ang)
        nf = f
        if f in SIDES:
            fx, fy = _rot_z(*NORM[f], ang)
            nf = min(SIDES, key=lambda g: (NORM[g][0] - fx) ** 2 + (NORM[g][1] - fy) ** 2)
        return nf, nx, ny, z
    # side half turn: rotate 180 deg about the face normal (level, through the centre)
    if band(dist(m, x, y)) != 0:
        return None
    ax, ay = NORM[m]
    p = x * ax + y * ay
    nx, ny = 2 * p * ax - x, 2 * p * ay - y
    if f == "U":
        nf = "D"
    elif f == "D":
        nf = "U"
    else:
        fx, fy = NORM[f]
        q = fx * ax + fy * ay
        rx, ry = 2 * q * ax - fx, 2 * q * ay - fy
        nf = min(SIDES, key=lambda g: (NORM[g][0] - rx) ** 2 + (NORM[g][1] - ry) ** 2)
    return nf, nx, ny, -z


def _perm(m):
    out = {}
    for p in PLACES:
        r = _move_point(m, p[0], p[1], p[2], p[3])
        q = p if r is None else snap(*r)
        out[p] = q
    assert len(set(out.values())) == len(PLACES), m
    return out


MOVES = {m: _perm(m) for m in ["U", "U'", "D", "D'", "R", "L", "B"]}


def parse(seq):
    return seq.replace("(", " ").replace(")", " ").split()


def apply(st, seq):
    for m in parse(seq):
        pm = MOVES[m]
        st = {pm[p]: c for p, c in st.items()}
    return st


def changed(st):
    return [p for p in PLACES if st[p] != SOLVED[p]]


# ---- pieces -------------------------------------------------------------
def cell(p):
    """The piece a sticker place belongs to: its 3 side bands and its row."""
    f, x, y, z = p
    return tuple(band(dist(g, x, y)) for g in SIDES) + (row(z),)


def is_corner(c):
    return c[3] in (0, 4) and sorted(c[:3]) == [0, 0, 2]


CORNERS = sorted({cell(p) for p in PLACES if is_corner(cell(p))})


def piece_moves(st):
    """Pieces (cells) whose stickers are not all solved."""
    return sorted({cell(p) for p in changed(st)})


def corner_name(c):
    """T/B + the vertical edge: F front, RB right-back, LB left-back."""
    b = c[:3]
    # bands are in SIDES order R, B, L: the front edge is near R and L, far from B
    e = {(0, 2, 0): "F", (0, 0, 2): "RB", (2, 0, 0): "LB"}.get(b)
    return ("T" if c[3] == 4 else "B") + "-" + str(e)


# ---- checks -------------------------------------------------------------
CHECKS = []


def check(name):
    def deco(fn):
        CHECKS.append((name, fn))
        return fn
    return deco


@check("geometry: 25 stickers per side face, 6 corners, every move is a real permutation")
def _():
    for f in SIDES:
        assert sum(1 for p in PLACES if p[0] == f) == 25, f
    assert len(CORNERS) == 6, CORNERS
    for m in MOVES:
        assert len(changed(apply(SOLVED, m))) > 0
    for m in "RLB":
        assert apply(SOLVED, m + " " + m) == SOLVED
    for m in "UD":
        assert apply(SOLVED, f"{m} {m} {m}") == SOLVED
        assert apply(SOLVED, f"{m} {m}'") == SOLVED


@check("corners never twist: the yellow/white sticker of a corner always faces up or down")
def _():
    import random
    rnd = random.Random(1)
    st = SOLVED
    for _ in range(300):
        st = apply(st, rnd.choice(list(MOVES)))
        for p in PLACES:
            if is_corner(cell(p)) and st[p] in ("U", "D"):
                assert p[0] in ("U", "D")


STEP8_CW = "R U R U R U R U' R U R U R U R"
STEP8_ACW = "R U' R U' R U' R U R U' R U' R U' R"
STEP7 = "R U R U' R U' R U R U' R"
STEP6 = "R U' R"


def inverse(seq):
    out = []
    for mv in reversed(parse(seq)):
        out.append(mv[:-1] if mv.endswith("'") else mv + "'" if mv in "UD" else mv)
    return " ".join(out)


def cells_of(c):
    return [p for p in PLACES if cell(p) == c]


def plain(c):
    """A piece with only one sticker colour (a top or bottom centre piece): all look alike."""
    return all(p[0] in ("U", "D") for p in PLACES if cell(p) == c)


def slot_map(seq):
    """For each piece that moves: home cell -> cell it ends in. Plain yellow or white centre
    pieces are left out: they all look the same, so where they go never shows."""
    st = apply(IDENT, seq)
    out = {}
    for p, home in st.items():
        if cell(p) != cell(home) and not plain(cell(home)):
            out[cell(home)] = cell(p)
    return out


def corner(name):
    return next(c for c in CORNERS if corner_name(c) == name)


def edge_group(layer, face):
    """The 3 pieces of a top (layer 4) or bottom (layer 0) edge on side face f."""
    i = SIDES.index(face)
    return sorted(c for c in {cell(p) for p in PLACES}
                  if c[3] == layer and c[i] == 0 and not is_corner(c))


@check("top and bottom edges never flip: their yellow/white sticker always faces up or down")
def _():
    import random
    rnd = random.Random(2)
    st = IDENT
    for _ in range(300):
        st = apply(st, rnd.choice(list(MOVES)))
        for p, home in st.items():
            if home[0] in ("U", "D"):
                assert p[0] in ("U", "D"), (p, home)


@check("step 8 case 1: the 3 top corners go one place round clockwise (seen from above); nothing else moves")
def _():
    sm = slot_map(STEP8_CW)
    assert sm == {corner("T-F"): corner("T-LB"), corner("T-LB"): corner("T-RB"),
                  corner("T-RB"): corner("T-F")}, sm
    # and nothing turns in place: every sticker of a moved corner lands on the same face kind
    assert all(apply(SOLVED, STEP8_CW)[p] == p[0] for p in PLACES if not is_corner(cell(p)))


@check("step 8 case 2 is the reverse of case 1 (anticlockwise)")
def _():
    assert parse(STEP8_ACW) == parse(inverse(STEP8_CW))
    sm = slot_map(STEP8_ACW)
    assert sm == {corner("T-F"): corner("T-RB"), corner("T-RB"): corner("T-LB"),
                  corner("T-LB"): corner("T-F")}, sm


@check("step 7: the top right-back corner goes to the bottom front; only top-layer pieces move besides")
def _():
    sm = slot_map(STEP7)
    assert sm[corner("T-RB")] == corner("B-F")
    for home, dest in sm.items():
        assert home[3] == 4 or home == corner("B-F"), home
        assert dest[3] == 4 or dest == corner("B-F"), dest


@check("step 6: the top edge on the left face goes to the bottom edge of the right face, "
       "white down; only top-layer pieces and bottom corners move besides")
def _():
    sm = slot_map(STEP6)
    top_l, bot_r = edge_group(4, "L"), edge_group(0, "R")
    assert sorted(sm[c] for c in top_l) == bot_r
    for home, dest in sm.items():
        ok = lambda c: c[3] == 4 or c in bot_r or (is_corner(c) and c[3] == 0)
        assert ok(home) and ok(dest), (home, dest)
    # the edge's side sticker ends on the right face
    st = apply(IDENT, STEP6)
    for p, home in st.items():
        if cell(home) in top_l and home[0] == "L":
            assert p[0] == "R"


if __name__ == "__main__":
    print(len(PLACES), "sticker places")
    for name, fn in CHECKS:
        print("check:", name)
        fn()
    print("all checks passed")
