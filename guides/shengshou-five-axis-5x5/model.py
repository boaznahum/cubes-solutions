"""Computer model of the ShengShou Five Axis 5x5 (5-Layer Pentahedron), used to
check every sequence on the page.

The puzzle (from the ShengShou leaflet and Boaz's puzzle): a triangular prism.
  - Top and bottom are equilateral triangles; three rectangular sides.
  - The top-bottom axis has 4 cuts: 5 horizontal layers. Outer layers turn 120 deg.
  - Each side axis goes through the middle of a side face, level, and has
    2 cuts parallel to that face. Its layers turn 180 deg.

Side cuts: the second cut of each side axis passes through the centre of the
triangle (Boaz's photo of the top, 2026-12-18: the top pieces meet at a point in
the middle, with no small piece there). The first cut's depth (1/6 here) only
changes how wide the columns are drawn, not which piece is where. Horizontal
rows: 5 equal rows. Boaz confirmed the second layer from the top turns 120 deg on
its own, and a side face's middle layer turns 180 deg on its own.

Geometry. Seen from above, x right, y away from you, z up. The triangle has its
centre at the origin and height 1 (vertex to opposite side). The front vertical
edge points at you; the right face (red) is front-right, the left face (green)
front-left, the back face (blue) at the back. Top yellow, bottom white
(the leaflet's colours).

A sticker place is (face, point at the middle of the sticker). The state maps
each place to the face whose colour sits there.

Moves:
  U  top layer 120 deg clockwise, seen from above;     U' the other way
  D  bottom layer 120 deg clockwise, seen from below;  D' the other way
  R, L, B  the outer layer of the right, left, back face, a half turn (180 deg).
           A half turn is its own reverse: R' = R.
  u, E, d  the 2nd, 3rd and 4th horizontal layers (u and E turn like U, d like D)
  r, l, b  the middle layer of the right, left, back face, a half turn

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import math
from itertools import product

H = 1.0                      # triangle height (vertex to opposite side)
CUT = (1 / 6, 1 / 3)         # side cuts, as a share of H, from the face (the second passes through the centre)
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
        if m < 10:                    # a single point (the 3 inner cuts meet at the centre): no sticker
            continue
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


HROWS = {"U": (4, 1), "u": (3, 1), "E": (2, 1), "d": (1, -1), "D": (0, -1)}   # layer row, direction sign
SIDE_LAYER = {"R": ("R", 0), "r": ("R", 1), "L": ("L", 0), "l": ("L", 1), "B": ("B", 0), "b": ("B", 1)}


def _move_point(m, f, x, y, z):
    """Where the sticker (f, x, y, z) goes under move m, or None if it stays.
    Horizontal layers, top to bottom: U, u, E, d, D. U, u and E turn clockwise seen from
    above; d and D clockwise seen from below. Side layers: R (outer), r (middle), and the
    same for L and B; each a half turn."""
    name = m.rstrip("'")
    if name in HROWS:
        r, sign = HROWS[name]
        if row(z) != r:
            return None
        ang = math.radians(-120) * sign * (-1 if m.endswith("'") else 1)
        nx, ny = _rot_z(x, y, ang)
        nf = f
        if f in SIDES:
            fx, fy = _rot_z(*NORM[f], ang)
            nf = min(SIDES, key=lambda g: (NORM[g][0] - fx) ** 2 + (NORM[g][1] - fy) ** 2)
        return nf, nx, ny, z
    # side half turn: rotate 180 deg about the face normal (level, through the centre)
    face, layer = SIDE_LAYER[name]
    if band(dist(face, x, y)) != layer:
        return None
    ax, ay = NORM[face]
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


MOVES = {m: _perm(m) for m in ["U", "U'", "u", "u'", "E", "E'", "d", "d'", "D", "D'",
                                "R", "r", "L", "l", "B", "b"]}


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
        out.append(mv[:-1] if mv.endswith("'") else mv + "'" if mv[0] in "UuEdD" else mv)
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


# ---- the leaflet's inner moves -------------------------------------------
# The leaflet never defines them. The reading below is the one under which its
# sequences do tidy jobs (checked here). Boaz confirmed the layers exist and that TR
# turns the outer and middle layer as one block, a half turn of two clicks (2026-12-18):
#   TU / TD   the second layer from the top / bottom   (model: u, d)
#   TR TL TB  the outer and middle layer of that face together, a half turn (model: R r ...)
#   MR ML     the middle layer of that face alone (model: r, l)
LEAFLET = {"TU": "u", "TD": "d", "TR": "R r", "TL": "L l", "TB": "B b", "MR": "r", "ML": "l", "MB": "b"}


def leaflet(seq):
    """Translate a sequence in the leaflet's notation into model moves."""
    out = []
    for t in parse(seq):
        prime = t.endswith("'")
        base = t.rstrip("'")
        for x in LEAFLET.get(base, base).split():
            out.append(x + ("'" if prime and x[0] in "UuEdD" else ""))
    return " ".join(out)


# ---- the page's notation ---------------------------------------------------
# Consistent on all five axes (Boaz, 2026-12-18): T = the outer and inner layer together,
# M = the inner layer alone. It differs from the leaflet only for the top and bottom:
# the leaflet's TU / TD (the inner layer alone) are MU / MD here.
PAGE = {"TU": "U u", "TD": "D d", "TR": "R r", "TL": "L l", "TB": "B b",
        "MU": "u", "MD": "d", "MR": "r", "ML": "l", "MB": "b"}


def notation(seq):
    """Translate a sequence in the page's notation into model moves."""
    out = []
    for t in parse(seq):
        prime = t.endswith("'")
        base = t.rstrip("'")
        for x in PAGE.get(base, base).split():
            out.append(x + ("'" if prime and x[0] in "UuEdD" else ""))
    return " ".join(out)


def visible_moved(seq):
    """Cells whose stickers change colour."""
    return sorted({cell(p) for p in changed(apply(SOLVED, seq))})


@check("leaflet step 2, case 1: a 3-cycle of three side-edge pieces, nothing else")
def _():
    cs = visible_moved(leaflet("TU (R TD' R TD R) TU' (R TD' R TD R)"))
    assert len(cs) == 3 and all(c[3] in (1, 2, 3) and sorted(c[:3]) == [0, 0, 2] for c in cs), cs


@check("leaflet step 3, case 3: swaps two top centre pieces with two bottom ones, nothing else")
def _():
    cs = visible_moved(leaflet("ML MR ML MR"))
    assert len(cs) == 4 and all(plain(c) for c in cs), cs


@check("leaflet step 4, last two edges: swaps two pairs of top edge pieces, nothing else")
def _():
    x = "(MR L MR TL MR ML)"
    cs = visible_moved(leaflet(f"{x} U {x} U' {x}"))
    assert len(cs) == 4 and all(c[3] == 4 and not is_corner(c) and not plain(c) for c in cs), cs


# ---- step 1: side centres -----------------------------------------------
def is_side_centre(c):
    """One of the 9 centre pieces of a side face (rows 2 to 4, not on a vertical edge)."""
    return c[3] in (1, 2, 3) and sum(1 for b in c[:3] if b == 0) == 1


def centre_spot(p):
    """(face, row 2..4 from the top, column 2..4 from the left as you look straight at the face)."""
    f, x, y, z = p
    nx, ny = NORM[f]
    s = (x * -ny + y * nx)          # along the face: the tangent (-ny, nx) points to the viewer's right
    col = 4 if s > W / 6 else 2 if s < -W / 6 else 3
    return f, 5 - row(z), col


S1_ROW = "MU' R MU"                      # leaflet: TU' R TU
S1_COL = "TB R TB"
S1_CASE1 = "MD MR MD' R MD MR MD'"       # leaflet: TD MR TD' R TD MR TD'
S1_CASE2 = "MD' ML MD L MD' ML MD"       # leaflet: TD' ML TD L TD' ML TD


@check("page notation: step 1 sequences are the leaflet's, renamed (TU, TD in the leaflet = MU, MD here)")
def _():
    for page, leaf in ((S1_ROW, "TU' R TU"), (S1_COL, "TB R TB"),
                       (S1_CASE1, "TD MR TD' R TD MR TD'"), (S1_CASE2, "TD' ML TD L TD' ML TD")):
        assert apply(IDENT, notation(page)) == apply(IDENT, leaflet(leaf)), page


def centre_colour_changes(seq):
    st = apply(SOLVED, notation(seq))
    return sorted((centre_spot(p), st[p]) for p in PLACES if is_side_centre(cell(p)) and st[p] != p[0])


@check("step 1: R turns only the right face's centre block (half round); no other face's centre piece moves")
def _():
    st = apply(IDENT, "R")
    for p, h in st.items():
        if is_side_centre(cell(h)):
            assert p[0] == h[0] == "R" or p == h, (p, h)
            if h[0] == "R":
                f, r, c = centre_spot(h)
                assert centre_spot(p) == ("R", 6 - r, 6 - c)


@check("step 1: MU' R MU swaps the right face's bottom centre row with the left face's top centre row; back untouched")
def _():
    ch = centre_colour_changes(S1_ROW)
    assert ch == sorted([(("R", 4, c), "L") for c in (2, 3, 4)] + [(("L", 2, c), "R") for c in (2, 3, 4)]), ch


@check("step 1: TB R TB swaps the right face's left centre column with the left face's left centre column; back untouched")
def _():
    ch = centre_colour_changes(S1_COL)
    assert ch == sorted([(("R", r, 2), "L") for r in (2, 3, 4)] + [(("L", r, 2), "R") for r in (2, 3, 4)]), ch


@check("step 1 case 1: swaps the top-right centre corner of the right face with that of the left face; nothing else")
def _():
    assert centre_colour_changes(S1_CASE1) == sorted([(("R", 2, 4), "L"), (("L", 2, 4), "R")])


@check("step 1 case 2: swaps the top-left centre corner of the right face with that of the left face; nothing else")
def _():
    assert centre_colour_changes(S1_CASE2) == sorted([(("R", 2, 2), "L"), (("L", 2, 2), "R")])


S1_C1 = "R " + S1_CASE1          # the leaflet's case 1 with R in front: a pure 3-cycle
S1_C2 = "L " + S1_CASE2
S1_C2UP = "L MU ML MU' L MU ML MU'"   # case 2 upside down (MU for MD'): the other diagonal


def centre_moves(seq):
    """Side-centre pieces that move: (from spot, to spot)."""
    st = apply(IDENT, notation(seq))
    return sorted((centre_spot(h), centre_spot(p)) for p, h in st.items()
                  if is_side_centre(cell(h)) and cell(p) != cell(h))


@check("step 1: MU' R MU also swaps the pieces left and right of the right face's centre; nothing else")
def _():
    mv = dict(centre_moves(S1_ROW))
    assert mv[("R", 3, 2)] == ("R", 3, 4) and mv[("R", 3, 4)] == ("R", 3, 2) and len(mv) == 8, mv


@check("step 1: TB R TB also swaps the pieces above and below the right face's centre; nothing else")
def _():
    mv = dict(centre_moves(S1_COL))
    assert mv[("R", 2, 3)] == ("R", 4, 3) and mv[("R", 4, 3)] == ("R", 2, 3) and len(mv) == 8, mv


@check("step 1 case 1 (R + leaflet case 1): 3-cycle of centre corners, left top-right -> right top-right "
       "-> right bottom-left -> left top-right; no other centre piece moves")
def _():
    assert centre_moves(S1_C1) == sorted([(("L", 2, 4), ("R", 2, 4)), (("R", 2, 4), ("R", 4, 2)),
                                          (("R", 4, 2), ("L", 2, 4))]), centre_moves(S1_C1)
    assert centre_moves(S1_C1 + " " + S1_C1) == sorted((b, a) for a, b in centre_moves(S1_C1))


@check("step 1 case 2 (L + leaflet case 2): 3-cycle of centre corners, right top-left -> left top-left "
       "-> left bottom-right -> right top-left; no other centre piece moves")
def _():
    assert centre_moves(S1_C2) == sorted([(("R", 2, 2), ("L", 2, 2)), (("L", 2, 2), ("L", 4, 4)),
                                          (("L", 4, 4), ("R", 2, 2))]), centre_moves(S1_C2)


@check("step 1: a piece above or below a centre stays above or below one; left or right stays left or right")
def _():
    arms = [p for p in PLACES if is_side_centre(cell(p)) and (centre_spot(p)[1] == 3) != (centre_spot(p)[2] == 3)]
    assert len(arms) == 12
    upright = lambda p: centre_spot(p)[2] == 3
    for mv in MOVES:
        for p in arms:
            assert upright(p) == upright(MOVES[mv][p]), (mv, p)


def is_cross(p):
    """A sticker place of a side face's middle piece or one of the 4 pieces around it."""
    if not is_side_centre(cell(p)):
        return False
    f, r, c = centre_spot(p)
    return r == 3 or c == 3


def wrong_cross(st):
    """(spot, colour) of the cross stickers that have the wrong colour."""
    return sorted((centre_spot(p), st[p]) for p in PLACES if is_cross(p) and st[p] != p[0])


MIDDLES = sorted({cell(p) for p in PLACES if is_side_centre(cell(p)) and centre_spot(p)[1:] == (3, 3)})


@check("step 1: the 3 side faces' middle pieces never change their order round the puzzle "
       "(every move turns them round together or leaves them, never swaps two)")
def _():
    assert len(MIDDLES) == 3
    for mv in MOVES:
        pm = cell_perm(mv)
        assert perm_parity(pm, MIDDLES) == 0, mv


@check("solved: with yellow on top, the side faces go green -> blue -> red clockwise seen from above")
def _():
    # clockwise seen from above = U's direction: U takes the right face's top row to the left face
    st = apply(SOLVED, "U")
    top_row = lambda f: {st[p] for p in PLACES if p[0] == f and row(p[3]) == 4}
    # after U, each face's top row shows the colour of the face it came from (clockwise from that one)
    assert top_row("L") == {"R"} and top_row("B") == {"L"} and top_row("R") == {"B"}


S1A = {("row", "L"): "MU'", ("row", "B"): "MU", ("col", "L"): "MB", ("col", "B"): "ML"}   # 1a, our own: single turns


def s1a_solve(st):
    """1a as the page says it: the cross of the right face, with only R, L, B and one inner turn for each piece."""
    used, good = [], None

    def do(seq):
        nonlocal st
        used.append(seq)
        st = apply(st, notation(seq))

    def cross(face):                              # {(row, column): colour} of the 4 pieces round the middle
        return {centre_spot(p)[1:]: st[p][0] for p in PLACES
                if p[0] == face and is_cross(p) and centre_spot(p)[1:] != (3, 3)}

    def bring(face, ok, spot):                    # turn that face's block until the spot has what is wanted
        if not ok(cross(face)[spot]):
            do(face)
        assert ok(cross(face)[spot]), (face, spot)
    colour = next(st[p][0] for p in PLACES if p[0] == "R" and centre_spot(p) == ("R", 3, 3))
    want, wrong = (lambda c: c == colour), (lambda c: c != colour)
    while any(wrong(c) for c in cross("R").values()):
        kind = "row" if any(wrong(cross("R")[k]) for k in ((2, 3), (4, 3))) else "col"
        spots = ((2, 3), (4, 3)) if kind == "row" else ((3, 2), (3, 4))
        face = next(f for f in "LB" if any(want(cross(f)[k]) for k in spots))
        if kind == "row":                         # both above their middle
            to, src = (2, 3), (2, 3)
        else:                                     # both by the back edge, or both by the edge the move joins
            to, src = ((3, 4), (3, 2)) if face == "L" else ((3, 2), (3, 4))
        bring("R", wrong, to)
        bring(face, want, src)
        now = sum(map(want, cross("R").values()))
        do(S1A[kind, face])
        assert sum(map(want, cross("R").values())) == now + 1
    return used, st


@check("step 1a recipe: from 500 random mixes, R, L, B and one inner turn (MU', MU, MB, ML) for each piece build "
       "the cross of the right face, in at most 4 rounds")
def _():
    import random
    rnd = random.Random(1)
    names = [a + b for a in ("U", "D", "MU", "MD") for b in ("", "'")] + ["R", "L", "B", "MR", "ML", "MB"]
    for _ in range(500):
        st = SOLVED
        for _ in range(40):
            st = apply(st, notation(rnd.choice(names)))
        used, st = s1a_solve(st)
        assert len({st[p][0] for p in PLACES if p[0] == "R" and is_cross(p)}) == 1
        assert sum(u in S1A.values() for u in used) <= 4 and len(used) <= 12, used


S1_EXAMPLE = ["R", "L", S1_ROW, S1_COL]     # the worked example in 1b


@check("step 1b worked example: R, L, MU' R MU, TB R TB fix the four wrong cross pieces as the page says")
def _():
    st = apply(SOLVED, inverse(notation(" ".join(S1_EXAMPLE))))
    want = [
        [(("L", 3, 4), "R"), (("L", 4, 3), "R"), (("R", 2, 3), "L"), (("R", 3, 2), "L")],   # start
        [(("L", 3, 4), "R"), (("L", 4, 3), "R"), (("R", 3, 4), "L"), (("R", 4, 3), "L")],   # after R
        [(("L", 2, 3), "R"), (("L", 3, 2), "R"), (("R", 3, 4), "L"), (("R", 4, 3), "L")],   # after L
        [(("L", 3, 2), "R"), (("R", 3, 2), "L")],                                           # after the row swap
        [],                                                                                 # after the column swap
    ]
    assert wrong_cross(st) == want[0], wrong_cross(st)
    for mv, w in zip(S1_EXAMPLE, want[1:]):
        st = apply(st, notation(mv))
        assert wrong_cross(st) == w, (mv, wrong_cross(st))


@check("step 1: a centre corner stays on its kind of diagonal (top-left/bottom-right or top-right/bottom-left)")
def _():
    kind = lambda p: (centre_spot(p)[1] == 2) == (centre_spot(p)[2] == 2)
    corners = [p for p in PLACES if is_side_centre(cell(p)) and centre_spot(p)[1] != 3 and centre_spot(p)[2] != 3]
    assert len(corners) == 12
    for mv in MOVES:
        pm = MOVES[mv]
        for p in corners:
            assert kind(p) == kind(pm[p]), (mv, p)


# ---- parity -------------------------------------------------------------
def cell_perm(mv):
    pm = MOVES[mv]
    return {cell(p): cell(pm[p]) for p in PLACES}


def perm_parity(pm, cells):
    seen, par = set(), 0
    for c in cells:
        if c in seen:
            continue
        n, x = 0, c
        while x not in seen:
            seen.add(x)
            x = pm[x]
            n += 1
        par ^= (n - 1) & 1
    return par


ALL_CELLS = sorted({cell(p) for p in PLACES})
SIDE_WINGS = [c for c in ALL_CELLS if sorted(c[:3]) == [0, 0, 2] and c[3] in (1, 3)]
SIDE_MIDS = [c for c in ALL_CELLS if sorted(c[:3]) == [0, 0, 2] and c[3] == 2]
FLAT_MIDS = [c for c in ALL_CELLS if c[3] in (0, 4) and sorted(c[:3]) == [0, 2, 2]]


@check("parity: every move swaps the corners, and the side edges' outer pieces, an even number of times")
def _():
    for mv in MOVES:
        pm = cell_perm(mv)
        assert perm_parity(pm, CORNERS) == 0, mv
        assert perm_parity(pm, SIDE_WINGS) == 0, mv


@check("parity: every move swaps side-edge middles and top/bottom-edge middles equally often (odd with odd)")
def _():
    for mv in MOVES:
        pm = cell_perm(mv)
        assert perm_parity(pm, SIDE_MIDS) == perm_parity(pm, FLAT_MIDS), mv


@check("parity: one side edge upside down on its own can't happen (it would be one swap of outer pieces)")
def _():
    c1, c3 = (0, 2, 0, 1), (0, 2, 0, 3)          # the front side edge's pieces in rows 2 and 4
    assert c1 in SIDE_WINGS and c3 in SIDE_WINGS
    flip = {c: c for c in SIDE_WINGS}
    flip[c1], flip[c3] = c3, c1
    assert perm_parity(flip, SIDE_WINGS) == 1     # odd, but every move is even (check above)


def _orbits():
    parent = {c: c for c in ALL_CELLS}

    def root(c):
        while parent[c] != c:
            c = parent[c]
        return c
    for mv in MOVES:
        for a, b in cell_perm(mv).items():
            parent[root(a)] = root(b)
    out = {}
    for c in ALL_CELLS:
        out.setdefault(root(c), []).append(c)
    return list(out.values())


FLAT_WING_ORBITS = [o for o in _orbits() if all(c[3] in (0, 4) for c in o)
                    and sorted(o[0][:3]) == [0, 1, 2]]


@check("parity: the two kinds of top/bottom edge outer pieces are always swapped equally often; "
       "so with two edges left the only case is the one the leaflet's last step 4 sequence fixes")
def _():
    assert len(FLAT_WING_ORBITS) == 2, FLAT_WING_ORBITS
    a, b = FLAT_WING_ORBITS
    for mv in MOVES:
        pm = cell_perm(mv)
        assert perm_parity(pm, a) == perm_parity(pm, b), mv
    # the leaflet's sequence swaps one pair of each kind: exactly that case
    x = "(MR L MR TL MR ML)"
    st = apply(IDENT, leaflet(f"{x} U {x} U' {x}"))
    moved = {cell(h): cell(p) for p, h in st.items() if cell(p) != cell(h) and not plain(cell(h))}
    assert sum(1 for c in moved if c in a) == 2 and sum(1 for c in moved if c in b) == 2, moved
    # and it swaps plain yellow/white centre pieces an odd number of times: that hidden swap is the cause
    pm = {cell(h): cell(p) for p, h in st.items()}
    plains = [o for o in _orbits() if all(plain(c) for c in o)]
    assert sorted(perm_parity(pm, o) for o in plains) == [0, 1]



# ---- 1c: one face at a time (Boaz, 2026-12-19) ----------------------------------------
# Turn the puzzle (over if needed) so the face to fix is on the RIGHT and a face holding a
# corner it needs is on the LEFT; the left face is only a store. Look at the two columns next
# to the front edge: left col 4, right col 2. Case 1: the piece at the top of the left column,
# a wrong corner at the bottom of the right column. Case 2: piece at the bottom, wrong corner
# at the top. L / R first bring them there. The right face gains one good corner each time.
SPOT = {centre_spot(p): p for p in PLACES if is_side_centre(cell(p))}


def _hold_maps():
    """The 6 ways to hold the puzzle (a third round k times, turned over or not), each as a map
    from a physical place to where it is in the held view."""
    rot = {}
    for f, x, y, z in PLACES:
        nx, ny = _rot_z(x, y, math.radians(120))
        rot[(f, x, y, z)] = snap({"R": "B", "B": "L", "L": "R"}.get(f, f), nx, ny, z)
    flip = {(f, x, y, z): snap({"U": "D", "D": "U", "R": "L", "L": "R", "B": "B"}[f], -x, y, -z)
            for f, x, y, z in PLACES}
    out = []
    for over in (False, True):
        for k in range(3):
            t = {}
            for p in PLACES:
                q = flip[p] if over else p
                for _ in range(k):
                    q = rot[q]
                t[p] = q
            out.append(t)
    return out


HOLDS = _hold_maps()
MIDDLE = {f: SPOT[(f, 3, 3)] for f in SIDES}


def face_done(st, f):
    """All 9 centre pieces of face f show the colour of its middle piece."""
    return all(st[SPOT[(f, r, c)]][0] == st[MIDDLE[f]][0] for r in (2, 3, 4) for c in (2, 3, 4))


def s1c_round(st):
    """One case of the one-face-at-a-time recipe. Returns (hold, moves, new state) or None when
    every side face is done. The face fixed is the first one not done, in R, B, L order."""
    target = next((f for f in SIDES if not face_done(st, f)), None)
    if target is None:
        return None
    for t in HOLDS:
        hs = {t[p]: v for p, v in st.items()}                # what you see, held this way
        if hs[MIDDLE["R"]] != st[MIDDLE[target]]:
            continue                                          # the face to fix must be on the right
        want = hs[MIDDLE["R"]][0]
        good = lambda h, f, r, c: h[SPOT[(f, r, c)]][0] == want
        for top in (True, False):                             # case 1: piece at the top of the left column
            seq = []
            h = hs
            if not good(h, "L", 2 if top else 4, 4):
                h2 = apply(h, notation("L"))
                if not good(h2, "L", 2 if top else 4, 4):
                    continue
                h, seq = h2, seq + ["L"]
            if good(h, "R", 4 if top else 2, 2):              # the right face's spot at the other height
                h2 = apply(h, notation("R"))
                if good(h2, "R", 4 if top else 2, 2):
                    continue
                h, seq = h2, seq + ["R"]
            case = S1_C2UP if top else S1_C2
            h = apply(h, notation(case))
            back = {v: p for p, v in t.items()}
            return t, seq + [case], {back[p]: v for p, v in h.items()}
    raise AssertionError("no hold gives a case for face " + target)


@check("step 1c cases, Boaz's way: each moves three centre corners and only ONE on the right face. "
       "Case 2 (L MD' ML MD L MD' ML MD): left column bottom -> right column top. Upside down "
       "(L MU ML MU' L MU ML MU'): left column top -> right column bottom")
def _():
    assert centre_moves(S1_C2UP) == sorted([(("L", 2, 4), ("R", 4, 2)), (("R", 4, 2), ("L", 4, 2)),
                                            (("L", 4, 2), ("L", 2, 4))]), centre_moves(S1_C2UP)
    for seq, src, dst in ((S1_C2, ("L", 4, 4), ("R", 2, 2)), (S1_C2UP, ("L", 2, 4), ("R", 4, 2))):
        mv = dict(centre_moves(seq))
        assert len(mv) == 3 and mv[src] == dst
        assert [a for a in mv if a[0] == "R"] == [dst] and [b for b in mv.values() if b[0] == "R"] == [dst]


@check("step 1c recipe, one face at a time: the face to fix on the right, its source on the left; "
       "each case adds a good corner to the right face; from any mix all three faces get done")
def _():
    import random
    rnd = random.Random(19)
    gens = ["R", "L", "B", S1_C1, S1_C2] + [turn_names(g, k) for g in (S1_C1, S1_C2) for k in (1, 2)]
    for _ in range(300):
        st = IDENT
        for _ in range(20):
            st = apply(st, notation(rnd.choice(gens)))
        for _ in range(40):
            r = s1c_round(st)
            if r is None:
                break
            t, seq, st2 = r
            right = next(g for g in SIDES if t[MIDDLE[g]] == MIDDLE["R"])
            n = lambda s: sum(s[SPOT[(right, r_, c)]][0] == s[MIDDLE[right]][0] for r_ in (2, 4) for c in (2, 4))
            assert n(st2) == n(st) + 1, (seq, n(st), n(st2))      # one more good corner on the right
            for g in SIDES:                                      # finished faces at the back stay finished
                if g != right and t[MIDDLE[g]] != MIDDLE["L"] and face_done(st, g):
                    assert face_done(st2, g)
            st = st2
        assert all(face_done(st, f) for f in SIDES)


# ---- step 2: pairing the side edges -----------------------------------------------
# A side (vertical) edge has an upper wing, a middle piece and a lower wing (rows 3, 2, 1).
# Edges: F (front, between L and R), BR (back-right), BL (back-left); slots FU, FM, FL, BRU, ...
# A wing never flips in its slot: it shows its colours one way at any upper slot and the
# other way at any lower slot.
#
# The page's method (Boaz, 2026-12-19, "as we did in the centres"): build the FRONT edge one
# wing at a time; the BACK-RIGHT edge is only a store (whatever happens to it doesn't matter);
# the back-left edge is kept. Two sequences, each a pure 3-cycle of the front wing it fills and
# the store's two wings (found by search; same shape as the leaflet's [MU, R MD' R MD R]):
#   S2_TOP: front top wing  <- the store's BOTTOM wing; done twice: <- the store's TOP wing
#   S2_BOT: front bottom wing <- the store's TOP wing;  done twice: <- the store's BOTTOM wing
S2_TOP = "MU' R MD R MD' R MU R MD R MD' R"
S2_BOT = "MD R MU' R MU R MD' R MU' R MU R"
S2_TOP_BACK = "R MD R MD' R MU' R MD R MD' R MU"   # S2_TOP backwards = S2_TOP twice (Boaz, 2026-12-20:
S2_BOT_BACK = "R MU' R MU R MD R MU' R MU R MD'"   # one 12-move sequence for cases 2 and 4 instead of twice)
S2_CASE1 = "MU R MD' R MD R MU' R MD' R MD R"      # the leaflet's two cases (used only to mix here)
S2_CASE2 = "MU' R MD' R MD R MU R MD' R MD R"      # leaflet: TU' (R TD' R TD R) TU (R TD' R TD R)


def _first(fs):
    """Of an edge's two faces, the one on your left as you stand in front of that edge."""
    a, b = fs
    return a if (SIDES.index(b) - SIDES.index(a)) % 3 == 1 else b


def is_side_edge(c):
    return sorted(c[:3]) == [0, 0, 2] and c[3] in (1, 2, 3)


def edge_slot(c):
    fs = "".join(sorted(SIDES[i] for i in range(3) if c[i] == 0))
    return {"LR": "F", "BR": "BR", "BL": "BL"}[fs] + {3: "U", 2: "M", 1: "L"}[c[3]]


def edge_state(st):
    """slot -> (home slot of the piece there, reversed?), for side-edge pieces. reversed: the
    piece's left colour (seen from in front of its home edge) is not on the slot's left face."""
    out = {}
    for p, h in st.items():
        hc, pc = cell(h), cell(p)
        if is_side_edge(hc) and h[0] == _first([SIDES[i] for i in range(3) if hc[i] == 0]):
            out[edge_slot(pc)] = (edge_slot(hc), p[0] != _first([SIDES[i] for i in range(3) if pc[i] == 0]))
    return out


def edge_paired(st, e):
    """Sticker check: the edge's wing, middle and wing show the same colour on each face."""
    cols = {}
    for p, h in st.items():
        c = cell(p)
        if is_side_edge(c) and edge_slot(c)[:-1] == e:
            cols.setdefault(p[0], set()).add(h[0])
    return all(len(v) == 1 for v in cols.values())


@check("step 2: S2_TOP brings the store's (back-right) bottom wing to the front's top, twice its top "
       "wing; S2_BOT brings the store's top wing to the front's bottom, twice its bottom wing; each is a "
       "3-cycle of that front wing and the store's two wings, and nothing else on the puzzle moves")
def _():
    for seq, tgt, once, twice in ((S2_TOP, "FU", "BRL", "BRU"), (S2_BOT, "FL", "BRU", "BRL")):
        for s_, src in ((seq, once), (seq + " " + seq, twice)):
            st = apply(SOLVED, notation(s_))
            moved = sorted({edge_slot(cell(p)) for p in changed(st)})
            assert moved == sorted([tgt, "BRU", "BRL"]), (s_, moved)
            es = edge_state(apply(IDENT, notation(s_)))
            assert es[tgt][0] == src, (s_, es[tgt])
        assert apply(IDENT, notation(" ".join([seq] * 3))) == IDENT


@check("step 2: S2_TOP_BACK and S2_BOT_BACK (the sequences read backwards) do the same as S2_TOP and S2_BOT "
       "done twice")
def _():
    for back, seq in ((S2_TOP_BACK, S2_TOP), (S2_BOT_BACK, S2_BOT)):
        assert apply(IDENT, notation(back)) == apply(IDENT, notation(seq + " " + seq)), back


def turned_over(seq):
    """A sequence as you do it with the puzzle turned over (front edge still toward you), written in the
    normal hold: the right and left faces trade places, and so do the top and bottom layers."""
    sw = {"R": "L", "L": "R", "B": "B", "U": "D", "D": "U", "MU": "MD", "MD": "MU", "TU": "TD", "TD": "TU",
          "MR": "ML", "ML": "MR", "TR": "TL", "TL": "TR", "MB": "MB", "TB": "TB"}
    return " ".join(sw[t.rstrip("'")] + ("'" if t.endswith("'") else "") for t in parse(seq))


@check("step 2, Boaz's way for the front bottom wing (2026-12-20): turn the puzzle over, B, case 1 (or 2), "
       "B, turn back. It moves only the front bottom wing and the store's two wings: store bottom -> front "
       "bottom (case 1), store top -> front bottom (case 2); the centres and the back-left edge stay")
def _():
    for seq, src in ((S2_TOP, "BRL"), (S2_TOP_BACK, "BRU")):
        st = apply(IDENT, notation("B " + turned_over(seq) + " B"))
        moved = {k for k, v in edge_state(st).items() if k != v[0]}
        assert moved == {"FL", "BRU", "BRL"}, moved
        assert edge_state(st)["FL"][0] == src
        assert all(st[p] == p for p in PLACES if not is_side_edge(cell(p)) and not is_side_centre(cell(p)))
        assert all(st[p][0] == p[0] for p in PLACES if is_side_centre(cell(p)))


@check("step 2: a wing never flips in its slot (reversed exactly when it is at the other height)")
def _():
    for mv in MOVES:
        for slot, (home, rev) in edge_state(apply(IDENT, mv)).items():
            if slot[-1] != "M":
                assert rev == (slot[-1] != home[-1]), (mv, slot, home, rev)


@check("step 2 reading rule: a store (back-right) wing with the front middle's colours that shows on the red "
       "face the same colour as the front middle shows there belongs at the other height on the front edge (do "
       "its sequence once); one showing the other colour belongs at the same height (twice)")
def _():
    import random
    rnd = random.Random(5)
    gens = ["R", "L", "B", S2_CASE1, S2_CASE2, S2_TOP, S2_BOT]
    seen = set()
    for _ in range(400):
        st = IDENT
        for _ in range(12):
            st = apply(st, notation(rnd.choice(gens)))
        es = edge_state(st)
        home, rev = es["FM"]
        e = home[:-1]
        top = e + ("L" if rev else "U")
        on_red = lambda slot: next(st[p][0] for p in PLACES if p[0] == "R" and is_side_edge(cell(p))
                                   and edge_slot(cell(p)) == slot)
        for slot in ("BRU", "BRL"):
            h, _ = es[slot]
            if h[:-1] != e or h[-1] == "M":
                continue
            goes = "U" if h == top else "L"                  # its height on the front edge
            same = on_red(slot) == on_red("FM")
            assert same == (goes != slot[-1]), (slot, h, goes, same)
            seen.add((slot, goes))
    assert len(seen) == 4, seen


def s2_front(st, first):
    """The page's step 2 recipe for the front edge, the back-right edge as the store. first: the
    first edge, when the back-left edge isn't built yet (then B may bring a wing from it).
    Returns (sequences used, new state)."""
    used = []

    def do(x):
        nonlocal st
        used.append(x)
        st = apply(st, notation(x))

    for _ in range(12):
        if edge_paired(st, "F"):
            return used, st
        es = edge_state(st)
        home, rev = es["FM"]                      # the front middle piece decides the edge
        e = home[:-1]
        top, bot = (e + "L", e + "U") if rev else (e + "U", e + "L")
        where = {h: s_ for s_, (h, _) in es.items()}
        want, slot = (top, "FU") if where[top] != "FU" else (bot, "FL")
        at = where[want]
        over = lambda x: "B " + turned_over(x) + " B"   # the bottom wing: turn over, B, case, B, turn back
        if at.startswith("BL"):                   # on the back-left edge: B puts it in the store
            assert first, "the back-left edge is built: its wings are its own"
            do("B")
        elif at == "FL":                          # the top wing sits at the front's bottom: out to the store
            do(over(S2_TOP))
        elif slot == "FU":                        # case 1 (store bottom) or case 2 (store top)
            do(S2_TOP if at == "BRL" else S2_TOP_BACK)
        else:                                     # the same, turned over
            do(over(S2_TOP) if at == "BRL" else over(S2_TOP_BACK))
    raise AssertionError("step 2 recipe did not finish")


@check("step 2 recipe: from random mixes, build the front edge (store: back-right; B may fetch a wing "
       "from the back-left), then L (built edge to the back-left), build the new front edge from the store "
       "alone; the third edge is then paired too, and the side centres are kept")
def _():
    import random
    rnd = random.Random(2)
    gens = ["R", "L", "B", S2_CASE1, S2_CASE2]
    counts = []
    for _ in range(300):
        st = IDENT
        for _ in range(20):
            st = apply(st, notation(rnd.choice(gens)))
        u1, st = s2_front(st, True)
        st = apply(st, "L")                       # the built edge goes to the back-left
        u2, st = s2_front(st, False)
        counts.append(len(u1) + len(u2))
        assert all(edge_paired(st, e) for e in ("F", "BR", "BL"))
        assert all(st[p][0] == p[0] for p in PLACES if is_side_centre(cell(p)))
    assert max(counts) <= 8, max(counts)


# ---- step 3: the top and bottom centres ---------------------------------------------
# Six plain pieces on top, six at the bottom. Three of each point at a corner ("V": next
# to the front, back-right or back-left corner) and three sit by a side ("S": next to the
# R, B or L face). The two kinds never mix.
S3_CASE1 = "TR U TR U' TR U' TR U TR U' TR"     # leaflet step 3 case 1 (same in both notations)
S3_CASE2 = "MR L MR TL MR ML"                    # leaflet step 3 case 2
S3_CASE3 = "ML MR ML MR"                         # leaflet step 3 case 3


def plain_spot(c):
    """('top' or 'bot', 'V' or 'S', where): where = front / back-right / back-left for V, the face for S."""
    lay = "top" if c[3] == 4 else "bot"
    ones = [SIDES[i] for i in range(3) if c[i] == 1]
    if len(ones) == 2:
        return lay, "V", {"BR": "back-right", "BL": "back-left", "LR": "front"}["".join(sorted(ones))]
    return lay, "S", ones[0]


PSPOT = {plain_spot(cell(p)): p for p in PLACES if plain(cell(p))}


def keeps_steps_1_2(st):
    return (all(st[p][0] == p[0] for p in PLACES if is_side_centre(cell(p)))
            and all(edge_paired(st, e) for e in ("F", "BR", "BL")))


@check("step 3 cases keep steps 1 and 2; case 1 fixes a white corner piece at the top's back-right "
       "with a yellow one at the bottom's front, case 2 the side pieces by the right face, case 3 two pairs")
def _():
    def swaps(seq):                               # the wrong pieces in the state each case fixes
        st = apply(SOLVED, inverse(notation(seq)))
        return sorted(plain_spot(cell(p)) for p in PLACES if plain(cell(p)) and st[p] != p[0])
    for seq in (S3_CASE1, S3_CASE2, S3_CASE3):
        assert keeps_steps_1_2(apply(IDENT, notation(seq))), seq
    assert swaps(S3_CASE1) == [("bot", "V", "front"), ("top", "V", "back-right")]
    assert swaps(S3_CASE2) == [("bot", "S", "R"), ("top", "S", "R")]
    assert swaps(S3_CASE3) == sorted([("bot", "V", "front"), ("bot", "V", "back-left"),
                                      ("top", "V", "front"), ("top", "V", "back-left")])


def s3_solve(st):
    """The step 3 recipe. Returns (moves, state)."""
    used = []
    wrong = lambda st, k: st[PSPOT[k]][0] != ("U" if k[0] == "top" else "D")

    def do(seq):
        nonlocal st
        used.append(seq)
        st = apply(st, notation(seq))

    for kind, top_spot, bot_spot, case in (("V", "back-right", "front", S3_CASE1),
                                           ("S", "R", "R", S3_CASE2)):
        for _ in range(4):
            if not any(wrong(st, ("top", kind, w)) for (l, k, w) in PSPOT if l == "top" and k == kind):
                break
            for _ in range(3):                    # U until a white piece is at the spot
                if wrong(st, ("top", kind, top_spot)):
                    break
                do("U")
            for _ in range(3):                    # D until a yellow piece is at the bottom spot
                if wrong(st, ("bot", kind, bot_spot)):
                    break
                do("D")
            do(case)
    return used, st


@check("step 3 recipe: from random mixes, U/D set-up and the case per kind put all yellow on "
       "top and all white at the bottom, keeping steps 1 and 2")
def _():
    import random
    rnd = random.Random(3)
    gens = ["U", "D", "R", "L", "B", S3_CASE1, S3_CASE2, S3_CASE3]
    for _ in range(150):
        st = IDENT
        for _ in range(20):
            st = apply(st, notation(rnd.choice(gens)))
        _, st = s3_solve(st)
        assert all(st[p][0] == p[0] for p in PLACES if plain(cell(p)))
        assert keeps_steps_1_2(st)


# ---- step 4: the top and bottom edges ----------------------------------------------
# A top or bottom edge is three pieces: the middle and two end pieces. These pieces never
# turn round, so an end piece can only go to six of the twelve end places: its orbit.
C1 = "TR U R U' TR"                           # leaflet step 4, case 1
C2 = "TL U' L U TL"                           # leaflet step 4, case 2 (the mirror)
S4_RIGHT = "D' " + C1 + " D " + C1           # bottom-left front end -> top-right front end
S4_LEFT = "D " + C2 + " D' " + C2            # bottom-right front end -> top-left front end
S4_BOT_A = "R " + C1 + " D " + C1 + " D' R"  # the three right-tool pieces on the bottom go round
S4_BOT_B = "L " + C2 + " D' " + C2 + " D L"  # the three left-tool pieces on the bottom go round
S4_X = "MR L MR TL MR ML"
S4_PARITY = f"{S4_X} U {S4_X} U' {S4_X}"     # leaflet step 4, last: top-right <-> top-left ends
S4_PARITY_BOT = S4_PARITY.replace("L", "B").replace("U", "D")   # the same on the bottom: right <-> back


def is_flat_edge(c):
    """A piece of a top or bottom edge (not a corner, not a centre)."""
    return c[3] in (0, 4) and not plain(c) and not is_corner(c) and sorted(c[:3]).count(0) == 1


def flat_slot(c):
    """'t' or 'b', the side face whose edge it is, and the end: the face of the nearer
    corner's other side, or M for the middle. E.g. tR-L: the top-right edge, its front end."""
    lay = "t" if c[3] == 4 else "b"
    i = [j for j in range(3) if c[j] == 0][0]
    o = [(SIDES[j], c[j]) for j in range(3) if j != i]
    if o[0][1] == o[1][1]:
        return f"{lay}{SIDES[i]}-M"
    return f"{lay}{SIDES[i]}-{min(o, key=lambda t: t[1])[0]}"


ORBIT_A = {"tR-L", "tL-B", "tB-R", "bL-R", "bB-L", "bR-B"}     # the right tool's pieces
ORBIT_B = {"tL-R", "tR-B", "tB-L", "bR-L", "bB-R", "bL-B"}     # the left tool's pieces
FSPOT = {}
for _p in PLACES:
    if is_flat_edge(cell(_p)):
        FSPOT.setdefault(flat_slot(cell(_p)), _p)


def flat_state(st):
    """slot -> the slot the piece there belongs to (st made from IDENT)."""
    return {s: flat_slot(cell(st[p])) for s, p in FSPOT.items()}


def wanted(fs, slot):
    """Where the piece is that belongs at slot, next to the middle piece now in slot's edge."""
    home_edge = fs[slot[:2] + "-M"][:2]
    orbit = ORBIT_A if slot in ORBIT_A else ORBIT_B
    return next(s for s in orbit if fs[s][:2] == home_edge and fs[s] in orbit)


def flat_paired(st, edge):
    fs = flat_state(st)
    return all(fs[edge + e][:2] == fs[edge + "-M"][:2] for e in ("-R", "-B", "-L") if edge + e in fs)


def s4_solve(st):
    """Top edges with the right and left tools (bottom as the store), then the bottom edges."""
    used = []

    def do(seq):
        nonlocal st
        used.append(seq)
        st = apply(st, notation(seq))

    for _ in range(3):
        for target, tool, src in (("tR-L", S4_RIGHT, "bL-R"), ("tL-R", S4_LEFT, "bR-L")):
            w = wanted(flat_state(st), target)
            if w == target:
                continue
            if w[0] == "t":                       # on top: turn it to the target, drop it, turn back
                k = next(k for k in range(3) if goes(w, "U " * k) == target)
                do(" ".join(["U"] * k + [tool] + ["U'"] * k))
                w = wanted(flat_state(st), target)
            j = next(j for j in range(3) if goes(w, "D " * j) == src)
            do(" ".join(["D"] * j + [tool]))
            assert wanted(flat_state(st), target) == target
        do("U")
    fs = flat_state(st)
    a = [s for s in ORBIT_A if s[0] == "b" and fs[s][:2] != fs[s[:2] + "-M"][:2]]
    if len(a) == 2:                               # two swapped: parity
        do(S4_PARITY_BOT)
    for tool in (S4_BOT_A, S4_BOT_A, S4_BOT_B, S4_BOT_B):
        orbit = ORBIT_A if tool == S4_BOT_A else ORBIT_B
        fs = flat_state(st)
        if any(fs[s][:2] != fs[s[:2] + "-M"][:2] for s in orbit if s[0] == "b"):
            do(tool)
    return used, st


def goes(slot, moves):
    """Where the piece in slot goes with these (model) moves."""
    st = apply(IDENT, moves.strip())
    return next(flat_slot(cell(p)) for p, h in st.items() if h == FSPOT[slot])


@check("step 4 tools: the right and left tools, the two bottom tools and both parity sequences "
       "only move top/bottom edge end pieces (and corners), and keep steps 1 to 3")
def _():
    want = {S4_RIGHT: {"bL-R": "tR-L", "tR-L": "bR-B", "bR-B": "bL-R"},
            S4_LEFT: {"bR-L": "tL-R", "tL-R": "bL-B", "bL-B": "bR-L"},
            S4_BOT_A: {"bB-L": "bR-B", "bR-B": "bL-R", "bL-R": "bB-L"},
            S4_BOT_B: {"bB-R": "bL-B", "bL-B": "bR-L", "bR-L": "bB-R"},
            S4_PARITY: {"tR-L": "tL-B", "tL-B": "tR-L", "tR-B": "tL-R", "tL-R": "tR-B"},
            S4_PARITY_BOT: {"bB-L": "bR-B", "bR-B": "bB-L", "bB-R": "bR-L", "bR-L": "bB-R"}}
    for seq, mv in want.items():
        st = apply(IDENT, notation(seq))
        got = {flat_slot(cell(h)): flat_slot(cell(p)) for p, h in st.items()
               if is_flat_edge(cell(h)) and cell(p) != cell(h)}
        assert got == mv, (seq, got)
        assert all(is_corner(cell(p)) or is_flat_edge(cell(p)) or cell(p) == cell(h)
                   or SOLVED[p] == SOLVED[h] for p, h in st.items()), seq
        col = apply(SOLVED, notation(seq))
        assert keeps_steps_1_2(col) and all(col[p][0] == p[0] for p in PLACES if plain(cell(p))), seq


@check("step 4 recipe: from random mixes, the top edges with the right/left tools, then the bottom "
       "with the bottom tools (once or twice each), after the parity sequence if two are swapped")
def _():
    import random
    rnd = random.Random(4)
    gens = ["U", "D", "R", "L", "B", C1, C2, S4_PARITY]
    npar = 0
    for _ in range(200):
        st = IDENT
        for _ in range(25):
            st = apply(st, notation(rnd.choice(gens)))
        used, st = s4_solve(st)
        npar += S4_PARITY_BOT in used
        assert all(flat_paired(st, e) for e in ("tR", "tB", "tL", "bR", "bB", "bL")), used
    assert 40 < npar < 160, npar



@check("step 4, fuller end on top (Boaz, 2026-12-20): turning the puzzle over first when the bottom has more "
       "matching end pieces still pairs every edge, and saves sequences on average")
def _():
    import random

    def good_top(st):
        fs = flat_state(st)
        return sum(fs[s][:2] == fs[s[:2] + "-M"][:2] for s in fs if s[0] == "t" and not s.endswith("-M"))

    def turned(st):                               # the whole puzzle turned over, pieces renamed with it
        return {FLIP[p]: FLIP[v] for p, v in st.items()}

    def n_seq(st):
        used, st = s4_solve(st)
        assert all(flat_paired(st, e) for e in ("tR", "tB", "tL", "bR", "bB", "bL")), used
        return sum(u != "U" for u in used)

    rnd = random.Random(7)
    gens = ["U", "D", "R", "L", "B", C1, C2, S4_PARITY]
    plain_n = fuller_n = 0
    for _ in range(300):
        st = IDENT
        for _ in range(25):
            st = apply(st, notation(rnd.choice(gens)))
        t = turned(st)
        plain_n += n_seq(st)
        fuller_n += n_seq(t if good_top(t) > good_top(st) else st)
    assert fuller_n < 0.9 * plain_n, (plain_n, fuller_n)


# 4b is done with the puzzle turned over (Boaz, 2026-12-18): turned like a steering wheel, half
# round about the axis from the front edge to the back face's middle. The front edge still faces
# you; the bottom is now on top, and the left and right faces swap. (x, y, z) -> (-x, y, -z).
FLIP = {(f, x, y, z): snap({"U": "D", "D": "U", "R": "L", "L": "R", "B": "B"}[f], -x, y, -z)
        for f, x, y, z in PLACES}


def flipped(st):
    """What you see after turning the puzzle over."""
    return {FLIP[p]: v for p, v in st.items()}


def flip_names(seq):
    """The same moves, named as they look with the puzzle turned over: U <-> D, R <-> L."""
    sw = {"U": "D", "D": "U", "R": "L", "L": "R"}
    out = []
    for t in seq.split():
        pre = t[:len(t) - len(t.lstrip("("))]
        body = t.lstrip("(")
        post = body[len(body.rstrip("')")):]
        core = body.rstrip("')")
        prime = "'" if "'" in post else ""
        close = post.replace("'", "")
        core = core[:-1] + sw.get(core[-1], core[-1])
        out.append(pre + core + prime + close)
    return " ".join(out)


S4F_A = flip_names(S4_BOT_A)                  # with white on top: the 4b sequences
S4F_B = flip_names(S4_BOT_B)
S4F_PARITY = flip_names(S4_PARITY_BOT)
S4F_A_REV = "L U TL D L D' TL U' TL D L D' TL L"     # A backwards: a shortcut for doing A twice
S4F_B_REV = "R U' TR D' R D TR U TR D' R D TR R"     # B backwards: a shortcut for doing B twice


@check("step 4b reversed A and B: each is the sequence run backwards, and the same as doing it twice")
def _():
    for fwd, rev in ((S4F_A, S4F_A_REV), (S4F_B, S4F_B_REV)):
        assert apply(apply(IDENT, notation(fwd)), notation(rev)) == IDENT, rev     # undoes it
        assert apply(IDENT, notation(rev)) == apply(IDENT, notation(fwd + " " + fwd)), rev


@check("step 4b turned over: turning the puzzle over and doing the renamed sequence is the same as "
       "the sequence with the puzzle upright (checked on random states)")
def _():
    import random
    rnd = random.Random(7)
    assert all(FLIP[FLIP[p]] == p for p in PLACES)
    for up, over in ((S4_BOT_A, S4F_A), (S4_BOT_B, S4F_B), (S4_PARITY_BOT, S4F_PARITY)):
        for _ in range(5):
            st = apply(IDENT, " ".join(rnd.choice(["U", "D", "R", "L", "B", "u", "r", "b"]) for _ in range(30)))
            assert flipped(apply(st, notation(up))) == apply(flipped(st), notation(over)), over


@check("step 4a shortcut: 4b's sequences done with yellow on top cycle (or swap) top end pieces only, "
       "keep the bottom edges and steps 1 to 3")
def _():
    want = {S4F_A: {"tL-B": "tR-L", "tR-L": "tB-R", "tB-R": "tL-B"},
            S4F_B: {"tL-R": "tB-L", "tB-L": "tR-B", "tR-B": "tL-R"},
            S4F_PARITY: {"tL-B": "tB-R", "tB-R": "tL-B", "tL-R": "tB-L", "tB-L": "tL-R"}}
    for seq, mv in want.items():
        st = apply(IDENT, notation(seq))
        got = {flat_slot(cell(h)): flat_slot(cell(p)) for p, h in st.items()
               if is_flat_edge(cell(h)) and cell(p) != cell(h)}
        assert got == mv, (seq, got)
        col = apply(SOLVED, notation(seq))
        assert keeps_steps_1_2(col) and all(col[p][0] == p[0] for p in PLACES if plain(cell(p))), seq


# ---- step 5: the side edges in place -----------------------------------------------
S5_FLIP = "R L R L B L B L"                       # leaflet step 5: (R L R L)(B L B L)


def turn_names(seq, k):
    """The same sequence with the whole puzzle turned k thirds round, top still on top:
    R -> B -> L -> R in the names (U, D and the inner-layer prefixes stay)."""
    rot = {"R": "B", "B": "L", "L": "R"}
    out = []
    for t in seq.split():
        base = t.rstrip("'")
        for _ in range(k):
            base = base[:-1] + rot.get(base[-1], base[-1]) if base[-1] in "RBL" else base
        out.append(base + t[len(t.rstrip("'")):])
    return " ".join(out)


def side_edges_ok(st):
    """Each side edge in its place, right way up: its stickers match the faces they are on."""
    return all(st[p][0] == p[0] for p in PLACES if is_side_edge(cell(p)))


@check("step 5: (R L R L)(B L B L) turns the back-right and back-left edges upside down in place; "
       "it moves no top or bottom edge or centre, only 4 corners besides")
def _():
    st = apply(SOLVED, notation(S5_FLIP))
    moved = {cell(p) for p in PLACES if st[p] != p[0]}
    assert {edge_slot(c)[:-1] for c in moved if is_side_edge(c)} == {"BR", "BL"}
    assert all(is_side_edge(c) or is_corner(c) for c in moved)
    assert sum(1 for c in moved if is_corner(c)) == 4


def s5_solve(st):
    """Place the side edges with R, L, B; then flip the two upside-down ones, if any."""
    used = []

    def do(seq):
        nonlocal st
        used.append(seq)
        st = apply(st, notation(seq))

    def at(slot):                                 # the faces the middle piece there belongs to
        return edge_slot(cell(st[SPOT_E[slot]]))[:-1]

    if at("FM") != "F":
        do("R" if at("BRM") == "F" else "L")
    if at("BRM") != "BR":
        do("B")
    if not side_edges_ok(st):
        for k in range(3):                        # turn the puzzle so the good edge is in front
            trial = apply(st, notation(turn_names(S5_FLIP, k)))
            if side_edges_ok(trial):
                used.append(turn_names(S5_FLIP, k))
                st = trial
                break
    return used, st


SPOT_E = {edge_slot(cell(p)): p for p in PLACES if is_side_edge(cell(p)) and edge_slot(cell(p)).endswith("M")}


@check("step 5 recipe: after steps 1-4, at most two of R, L, B put the side edges in place; then "
       "they are all right way up, or exactly two are upside down and the flip fixes them")
def _():
    import random
    rnd = random.Random(5)
    for _ in range(200):
        st = IDENT
        for _ in range(15):
            st = apply(st, notation(rnd.choice(["R", "L", "B", "U", "D", "U'", "D'"])))
        used, st = s5_solve(st)
        assert side_edges_ok(st), used

if __name__ == "__main__":
    print(len(PLACES), "sticker places")
    for name, fn in CHECKS:
        print("check:", name)
        fn()
    print("all checks passed")
