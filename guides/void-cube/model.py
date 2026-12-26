"""Computer model for the Void Cube page: a 3x3 with no centres.

Pieces: 8 corners and 12 edges. Each piece has a position and an orientation
(a 3x3 rotation matrix). Axes: x = right, y = up, z = towards you (F).

Notation: U D L R F B turn that face 90 deg clockwise, seen from outside;
' = the other way, 2 = 180 deg. E = the middle layer between U and D, turned
like D (its front goes to the right). M = the middle layer between L and R,
turned like L (its front goes down).

Colours (by home face): U yellow, D white, F blue, B green, R red, L orange (as in cubesolve
and the 3x3 beginner guide).

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import os
import random

FACES = {"R": (0, 1), "L": (0, -1), "U": (1, 1), "D": (1, -1), "F": (2, 1), "B": (2, -1)}
SLICES = {"M": (0, -1), "E": (1, -1)}   # (axis, the face it turns like)
WHOLE = {"x": (0, 1), "y": (1, 1), "z": (2, 1)}
SUFFIX = {"": 1, "2": 2, "'": 3}
I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def quarter(ax, s):
    """90 deg clockwise seen from outside the face (ax, s)."""
    i, j = [k for k in range(3) if k != ax]
    sign = (1 if (i, j, ax) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1) * s
    m = [[1 if r == c else 0 for c in range(3)] for r in range(3)]
    m[i][i] = m[j][j] = 0
    m[j][i] = -sign
    m[i][j] = sign
    return tuple(tuple(r) for r in m)


def mul(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(3)) for c in range(3)) for r in range(3))


def app(m, p):
    return tuple(sum(m[r][k] * p[k] for k in range(3)) for r in range(3))


def transpose(o):
    return tuple(tuple(o[c][r] for c in range(3)) for r in range(3))


def kind(p):
    return {2: "edge", 3: "corner"}[sum(1 for c in p if c)]


PIECES = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1)
          if sum(1 for c in (x, y, z) if c) >= 2]          # no centres, no core
SOLVED = {p: (p, I) for p in PIECES}                       # position -> (home, orientation)


def move(st, name):
    if name[0] in WHOLE:                                   # the beginner guide's cross turns the whole cube
        ax, s = WHOLE[name[0]]
        layers = (-1, 0, 1)
    elif name[0] in SLICES:
        ax, s = SLICES[name[0]]
        layers = (0,)
    else:
        ax, s = FACES[name[0]]
        layers = (s,)
    m = quarter(ax, s)
    for _ in range(SUFFIX[name[1:]]):
        st = {(app(m, p) if p[ax] in layers else p): ((h, mul(m, o)) if p[ax] in layers else (h, o))
              for p, (h, o) in st.items()}
    return st


def run(seq, st=None):
    st = dict(SOLVED) if st is None else dict(st)
    for mv in seq.split():
        st = move(st, mv)
    return st


def sticker(st, p, n):
    """Home face (normal) of the sticker seen at position p, facing n."""
    home, o = st[p]
    return app(transpose(o), n)


def layer_of(p):
    return {1: "top", 0: "middle", -1: "bottom"}[p[1]]


def moved(st):
    """Positions whose piece is not home or is turned."""
    return {p for p, (h, o) in st.items() if h != p or o != I}


def parity(st, k):
    """0 = even, 1 = odd number of swaps among the pieces of kind k."""
    pos = [p for p in PIECES if kind(p) == k]
    perm = {p: st[p][0] for p in pos}          # position -> home of the piece there
    seen, odd = set(), 0
    for a in pos:
        if a in seen:
            continue
        n, b = 0, a
        while b not in seen:
            seen.add(b)
            b = perm[b]
            n += 1
        odd ^= (n - 1) & 1
    return odd


def faces_one_colour(st):
    """Void Cube solved test: every face shows one colour (any turn of the whole cube)."""
    for ax in range(3):
        for s in (1, -1):
            n = tuple(s if k == ax else 0 for k in range(3))
            cols = {sticker(st, p, n) for p in PIECES if p[ax] == s}
            if len(cols) != 1:
                return False
    return True


# ---- the page's states and sequences -----------------------------------------
# The parity case: everything solved but the two front top corners swapped
# (yellow stays on top). The piece from UFR sits at UFL and the other way round.
UFL, UFR = (-1, 1, 1), (1, 1, 1)
Y_TURN = quarter(1, 1)     # a quarter turn about the up axis


def parity_case():
    st = dict(SOLVED)
    st[UFL] = (UFR, transpose(Y_TURN) if app(transpose(Y_TURN), UFR) == UFL else Y_TURN)
    st[UFR] = (UFL, transpose(st[UFL][1]))
    # each piece must be carried by its orientation from home to where it is now
    for p in (UFL, UFR):
        h, o = st[p]
        assert app(o, h) == p
        assert sticker(st, p, (0, 1, 0)) == (0, 1, 0)        # yellow still on top
    assert sticker(st, UFL, (0, 0, 1)) == (1, 0, 0)          # the R colour on the front, left
    return st


UL, UR = (-1, 1, 0), (1, 1, 0)


def edge_case():
    """The same parity, seen another way: everything solved but UL and UR edges swapped."""
    st = dict(SOLVED)
    y2 = mul(Y_TURN, Y_TURN)
    st[UL], st[UR] = (UR, y2), (UL, y2)
    for p in (UL, UR):
        assert app(st[p][1], st[p][0]) == p and sticker(st, p, (0, 1, 0)) == (0, 1, 0)
    return st


# Middle-layer inserts (the usual beginner moves), seen with the slot in front.
RIGHT = "U R U' R' U' F' U F"     # edge at UF (front colour on front) goes to FR
LEFT = "U' L' U L U F U' F'"      # edge at UF goes to FL
# The same moves for each of the 4 middle slots, written without turning the cube:
# (front face, right face, left face) for each slot's view.
VIEWS = [("F", "R", "L"), ("R", "B", "F"), ("B", "L", "R"), ("L", "F", "B")]


def relabel(seq, front, right, left):
    back = {"F": "B", "R": "L", "B": "F", "L": "R"}[front]
    mp = {"F": front, "R": right, "L": left, "B": back, "U": "U", "D": "D"}
    return " ".join(mp[m[0]] + m[1:] for m in seq.split())


INSERTS = [relabel(a, *v) for v in VIEWS for a in (RIGHT, LEFT)]
MIDDLE = [p for p in PIECES if p[1] == 0]
BOTTOM = [p for p in PIECES if p[1] == -1]


def middle_done(st):
    return all(st[p] == (p, I) for p in MIDDLE + BOTTOM)


def resolve_middle(st):
    """Re-solve the middle edges like a person: bring one down from the top if you can;
    if none is on top, push a top edge into a wrong slot to lift the middle one out."""
    seq = []
    for _ in range(20):
        if middle_done(st):
            return st, seq
        good = {p for p in MIDDLE if st[p] == (p, I)}
        best = None
        for k in ("", "U", "U2", "U'"):
            for ins in INSERTS:
                s = (k + " " + ins).strip()
                t = run(s, st)
                g = {p for p in MIDDLE if t[p] == (p, I)}
                if good < g and all(t[p] == (p, I) for p in BOTTOM):
                    best = s
                    break
            if best:
                break
        if best is None:      # no middle edge on top: lift one out of a wrong slot
            for ins in INSERTS:
                t = run(ins, st)
                if all(t[p] == st[p] for p in good | set(BOTTOM)):
                    best = ins
                    break
        seq.append(best)
        st = run(best, st)
    raise AssertionError("middle not solved")


def ll_group_ok(st):
    """A last-layer case a normal 3x3 method can finish: only top pieces off,
    corner and edge swaps both even or both odd, twists and flips add up."""
    if any(st[p] != (p, I) for p in MIDDLE + BOTTOM):
        return False
    if parity(st, "corner") != parity(st, "edge"):
        return False
    up = (0, 1, 0)
    twist = 0
    for p in PIECES:
        if p[1] == 1 and kind(p) == "corner":
            h, o = st[p]
            v = app(o, up)                                  # where its yellow sticker points
            # 0 if up, else 1 or 2 by which side, read clockwise from above
            if v == up:
                continue
            sides = [n for n in ((p[0], 0, 0), (0, 0, p[2]))]
            cw = sides if (p[0] * p[2] < 0) else sides[::-1]
            twist += 1 + cw.index(v)
    flips = sum(1 for p in PIECES if p[1] == 1 and kind(p) == "edge" and app(st[p][1], up) != up)
    return twist % 3 == 0 and flips % 2 == 0


# Ruwix's one-sequence parity algorithm (https://ruwix.com/twisty-puzzles/void-cube/).
RUWIX = "M U M U' M' U' M' U2 M U'"


# ---- checks -------------------------------------------------------------------
CHECKS = [
    ("E turns the middle layer like D: the front middle edge goes to the right", "E"),
    ("E: top and bottom layers don't move; only the 4 middle edges move, one place each", "E"),
    ("E' works too; E2 keeps the parity", "E'"),
    ("M moves bottom-layer edges (that's why the page uses E)", "M"),
    ("Middle insert to the right", RIGHT),
    ("Middle insert to the left", LEFT),
    ("Ruwix: one sequence instead of E + re-solving the middle", RUWIX),
]


def check_e():
    st = run("E")
    fl, fr, br = (-1, 0, 1), (1, 0, 1), (1, 0, -1)
    assert st[fr][0] == fl and st[br][0] == (1, 0, 1)   # front-left -> front-right -> back-right
    assert sticker(st, fr, (0, 0, 1)) == (-1, 0, 0)      # front shows the left colour after E
    print("ok  " + CHECKS[0][0])
    assert moved(st) == set(MIDDLE)
    assert all(layer_of(p) == "middle" for p in moved(st))
    for p in MIDDLE:
        h = st[p][0]
        assert h != p and abs(h[0] - p[0]) + abs(h[2] - p[2]) == 2   # one place along
    print("ok  " + CHECKS[1][0])


def check_parity_rules():
    for f in FACES:
        st = run(f)
        assert parity(st, "corner") == 1 and parity(st, "edge") == 1, f
    for sl in ("M", "E"):
        st = run(sl)
        assert parity(st, "corner") == 0 and parity(st, "edge") == 1, sl
        st = run(sl + "2")
        assert parity(st, "corner") == 0 and parity(st, "edge") == 0, sl
    print("ok  a face quarter turn swaps corners odd and edges odd; a middle quarter turn only edges odd")
    rnd = random.Random(1)
    names = [f + s for f in FACES for s in SUFFIX]
    for _ in range(300):
        st = run(" ".join(rnd.choice(names) for _ in range(25)))
        assert parity(st, "corner") == parity(st, "edge")
    print("ok  after face turns only (300 scrambles) corner and edge swaps are both even or both odd")
    st = parity_case()
    assert parity(st, "corner") == 1 and parity(st, "edge") == 0
    assert moved(st) == {UFL, UFR}
    print("ok  the parity case (two top corners swapped) is odd/even: face turns alone can't fix it in place")
    st = edge_case()
    assert parity(st, "corner") == 0 and parity(st, "edge") == 1
    a, _ = resolve_middle(run("E", st))
    assert ll_group_ok(a)
    print("ok  two top edges swapped is the same parity, and the same fix (E, re-solve the middle) works")


def check_fix():
    p0 = parity_case()
    st = run("E", p0)
    assert {q for q in moved(st) if layer_of(q) != "middle"} == {UFL, UFR}   # top and bottom as before
    assert all(st[q] == p0[q] for q in PIECES if q[1] != 0)
    assert parity(st, "corner") == parity(st, "edge") == 1
    after, seq = resolve_middle(st)
    assert ll_group_ok(after), "last layer not a normal case"
    assert all(after[q] == (q, I) for q in BOTTOM)
    print(f"ok  parity case, E, then the middle re-solved with {len(seq)} inserts: "
          "a normal last-layer case, bottom never moved")
    for alt in ("E'",):
        a, _ = resolve_middle(run(alt, p0))
        assert ll_group_ok(a)
    print("ok  " + CHECKS[2][0].split(";")[0])
    # E2 doesn't help: after it the middle is two places off and parity stays odd/even
    st = run("E2", p0)
    assert parity(st, "corner") != parity(st, "edge")
    print("ok  E2 keeps the parity")
    st = run("M")
    assert any(layer_of(q) == "bottom" for q in moved(st))
    print("ok  " + CHECKS[3][0])
    return p0, run("E", p0), after


def check_inserts():
    for seq, slot in ((RIGHT, (1, 0, 1)), (LEFT, (-1, 0, 1))):
        st = run(seq)
        assert all(st[q] == (q, I) for q in BOTTOM + [m for m in MIDDLE if m != slot])
        # undo: the inverse takes the edge at the slot to UF, front colour on front
        inv = run(" ".join(m[0] + {"": "'", "'": "", "2": "2"}[m[1:]] for m in reversed(seq.split())))
        uf = (0, 1, 1)
        assert inv[uf][0] == slot and sticker(inv, uf, (0, 0, 1)) == (0, 0, 1)
    print("ok  " + CHECKS[4][0] + " / " + CHECKS[5][0] + ": UF edge to FR / FL, bottom kept")


def check_reachable():
    """The parity case really happens on a Void Cube: from it, E + face turns make every face one colour.
    Finish the last layer by search to show it."""
    _, _, after = check_fix_quiet()
    # breadth-first over last-layer algorithms
    algs = ["U", "R U R' U R U2 R'", "F R U R' U' F'", "R U R' U' R' F R2 U' R' U' R U R' F'"]
    key = lambda s: tuple(sorted((p, s[p]) for p in PIECES if p[1] == 1))
    frontier, seen = [after], {key(after)}
    for depth in range(12):
        nxt = []
        for s in frontier:
            if faces_one_colour(s):
                print(f"ok  the last layer then solves with ordinary 3x3 algorithms ({depth} algorithms): "
                      "every face one colour")
                return
            for a in algs:
                t = run(a, s)
                k = key(t)
                if k not in seen:
                    seen.add(k)
                    nxt.append(t)
        frontier = nxt
    raise AssertionError("last layer not solved")


def solve_last_layer(st, depth=12):
    """Number of ordinary last-layer algorithms that make every face one colour, or None."""
    algs = ["U", "R U R' U R U2 R'", "F R U R' U' F'", "R U R' U' R' F R2 U' R' U' R U R' F'"]
    key = lambda s: tuple(sorted((p, s[p]) for p in PIECES if p[1] == 1))
    frontier, seen = [st], {key(st)}
    for d in range(depth):
        nxt = []
        for s in frontier:
            if faces_one_colour(s):
                return d
            for a in algs:
                t = run(a, s)
                k = key(t)
                if k not in seen:
                    seen.add(k)
                    nxt.append(t)
        frontier = nxt
    return None


def check_ruwix():
    st = run(RUWIX)
    # on a solved cube: UF and UR swapped, UL flipped; nothing else (the M turns move the
    # imaginary centres, so the parity changes)
    assert moved(st) == {(0, 1, 1), (1, 1, 0), (-1, 1, 0)}
    assert st[(0, 1, 1)][0] == (1, 1, 0) and st[(1, 1, 0)][0] == (0, 1, 1) and st[(-1, 1, 0)][0] == (-1, 1, 0)
    assert parity(st, "corner") == 0 and parity(st, "edge") == 1
    print("ok  Ruwix on a solved cube: UF and UR swap, UL flips, nothing else moves")
    for name, p0 in (("two corners", parity_case()), ("two edges", edge_case())):
        a = run(RUWIX, p0)
        assert all(a[q] == p0[q] for q in PIECES if q[1] != 1)     # bottom two layers as before
        assert ll_group_ok(a)
    print("ok  Ruwix on either parity case (two corners / two edges): bottom two layers as before, "
          "a normal last-layer case")
    n = solve_last_layer(run(RUWIX, parity_case()))
    assert n is not None
    print(f"ok  ...which ordinary last-layer algorithms finish ({n} algorithms): every face one colour")


def check_fix_quiet():
    p0 = parity_case()
    st = run("E", p0)
    after, _ = resolve_middle(st)
    return p0, st, after


# ---- solving with the 3x3 beginner guide (../beginner-3x3/) ----------------------
# The page sends readers to that guide and lists what changes without centres.
COLOUR = {(0, 1, 0): "yellow", (0, -1, 0): "white", (0, 0, 1): "blue", (0, 0, -1): "green",
          (1, 0, 0): "red", (-1, 0, 0): "orange"}
X2 = mul(quarter(0, 1), quarter(0, 1))      # turn the whole cube over (like R2): white comes up
Y = quarter(1, 1)                           # turn the whole cube like U


def whole(st, m):
    """Turn the whole cube by the rotation m."""
    return {app(m, p): (h, mul(m, o)) for p, (h, o) in st.items()}


def colour(st, p, n):
    return COLOUR[sticker(st, p, n)]


UP, FRONT, RIGHT_N, BACK, LEFT_N = (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 0, -1), (-1, 0, 0)
TOP_EDGES = {"F": (0, 1, 1), "R": (1, 1, 0), "B": (0, 1, -1), "L": (-1, 1, 0)}
TOP_CORNERS = [(1, 1, 1), (1, 1, -1), (-1, 1, -1), (-1, 1, 1)]


def white_up_blue_front():
    """Solved cube, turned over so white is on top, then turned so blue is in front."""
    st = whole(SOLVED, X2)
    for _ in range(4):
        if colour(st, TOP_EDGES["F"], FRONT) == "blue":
            return st
        st = whole(st, Y)
    raise AssertionError


def mirrored_cross():
    """White on top, blue in front, but the right and left cross edges swapped:
    a white cross with its side colours in the wrong order (the mirror image)."""
    st = white_up_blue_front()
    r, l = TOP_EDGES["R"], TOP_EDGES["L"]
    y2 = mul(Y, Y)
    st[r], st[l] = (st[l][0], mul(y2, st[l][1])), (st[r][0], mul(y2, st[r][1]))
    for p in (r, l):
        assert colour(st, p, UP) == "white"
    return st


def white_layer_fits(st):
    """Top layer one colour and each side's top row one colour."""
    if any(colour(st, p, UP) != colour(st, TOP_EDGES["F"], UP) for p in PIECES if p[1] == 1):
        return False
    for n in (FRONT, RIGHT_N, BACK, LEFT_N):
        ax = [i for i in range(3) if n[i]][0]
        if len({colour(st, p, n) for p in PIECES if p[1] == 1 and p[ax] == n[ax]}) != 1:
            return False
    return True


def corner_fillings(st):
    """Every way to put the 4 white corners in the top corners, white up (each corner has one
    such orientation per place). Yields the resulting states."""
    import itertools
    pieces = [st[p] for p in TOP_CORNERS]
    for perm in itertools.permutations(range(4)):
        t = dict(st)
        for p, k in zip(TOP_CORNERS, perm):
            h, o = pieces[k]
            src = app(o, h)                       # where that piece sits now
            # turn it about the up axis from src to p (white stays up)
            m = I
            for _ in range(4):
                if app(m, src) == p:
                    break
                m = mul(Y, m)
            t[p] = (h, mul(m, o))
        yield t


def from_side(seq, st, p):
    """Turn the whole cube (y turns) so the top corner at p is at the front right, do seq,
    turn the cube back. Returns the new state."""
    m = I
    for _ in range(4):
        if app(m, p) == (1, 1, 1):
            break
        m = mul(Y, m)
    return whole(run(seq, whole(st, m)), transpose(m))


CYCLE = "U R U' L' U R' U' L"    # the 3x3 beginner guide's Step 5


def top_corners_in_place(st):
    """Top corners in their places (any twist), the rest of the cube solved."""
    return [p for p in TOP_CORNERS if st[p][0] == p]


def check_beginner_guide():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "beginner", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "beginner-3x3", "model.py"))
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    for name, seq in b.CHECKS:
        mine, theirs = run(seq), b.run(seq)
        assert all(mine[p] == theirs[p] for p in PIECES), name
    print(f"ok  all {len(b.CHECKS)} sequences of the 3x3 beginner guide do the same to a Void Cube's "
          "corners and edges")
    # Step 1's middle-layer trick: E, F, E back. Skipping 'E back' leaves the parity.
    assert parity(run("E F E'"), "corner") == parity(run("E F E'"), "edge")
    assert parity(run("E F"), "corner") != parity(run("E F"), "edge")
    print("ok  Step 1: E F E' keeps corner and edge swaps in step; E F without turning back leaves the parity")

    st = white_up_blue_front()
    order = [colour(st, TOP_EDGES[k], n) for k, n in (("F", FRONT), ("R", RIGHT_N), ("B", BACK), ("L", LEFT_N))]
    assert order == ["blue", "orange", "green", "red"], order
    corner = (1, 1, 1)
    assert colour(st, corner, FRONT) == "blue" and colour(st, corner, RIGHT_N) == "orange"
    print("ok  white on top, blue in front: orange right, green back, red left; the white-blue-orange corner "
          "shows the same order")
    good = sum(white_layer_fits(t) for t in corner_fillings(st))
    bad = sum(white_layer_fits(t) for t in corner_fillings(mirrored_cross()))
    assert good == 1 and bad == 0
    print("ok  the cross in this order takes the white corners (1 way); in mirror order "
          "(orange and red swapped) no way to place them fits")

    # Step 5 and the parity: bottom two layers and top edges done, top corners in any order.
    import itertools
    seen = {0: set(), 1: set()}
    for perm in itertools.permutations(TOP_CORNERS):
        st = dict(SOLVED)
        for p, h in zip(TOP_CORNERS, perm):
            m = I
            for _ in range(4):
                if app(m, h) == p:
                    break
                m = mul(Y, m)
            st[p] = (h, m)
        odd = parity(st, "corner")
        # the beginner guide's Step 5; "no corner in place: do the cycle once from any side"
        starts = [st] if top_corners_in_place(st) else [from_side(CYCLE, st, c) for c in TOP_CORNERS]
        for st in starts:
            inplace = top_corners_in_place(st)
            if not inplace:
                seen[odd].add("none in place")
                continue
            corner = inplace[0]                  # turn the cube so it's at the front right
            assert from_side(CYCLE, SOLVED, corner)[corner] == (corner, I)
            for _ in range(2):
                if len(top_corners_in_place(st)) < 4:
                    st = from_side(CYCLE, st, corner)
            assert all(st[p] == (p, I) for p in PIECES if p[1] < 1)
            n = len(top_corners_in_place(st))
            if n == 2:
                a, b = [p for p in TOP_CORNERS if st[p][0] != p]
                assert st[a][0] == b and st[b][0] == a
            seen[odd].add(n)

    # Step 4b works with or without the parity: every order of the 4 top edges (yellow up).
    SWAP = "R U R' U R U2 R' U"
    fits = lambda st, k: st[TOP_EDGES[k]][0] == TOP_EDGES[k]
    for perm in itertools.permutations(TOP_EDGES.values()):
        st = dict(SOLVED)
        for p, h in zip(TOP_EDGES.values(), perm):
            m = I
            while app(m, h) != p:
                m = mul(Y, m)
            st[p] = (h, m)
        for _ in range(4):                       # U until the right edge fits
            if fits(st, "R"):
                break
            st = run("U", st)
        if not fits(st, "B"):
            st = run("U' " + SWAP + " U" if st[TOP_EDGES["L"]][0] == TOP_EDGES["B"]
                     else SWAP + " U' " + SWAP + " U", st)
        if not fits(st, "L"):
            st = run(SWAP, st)
        assert all(fits(st, k) for k in TOP_EDGES) and all(st[p] == (p, I) for p in PIECES if p[1] < 1)
    print("ok  Step 4b fits all 24 orders of the top edges, parity or not: the parity shows at Step 5")
    assert seen[0] == {4}, seen
    assert seen[1] == {2, "none in place"}, seen
    print("ok  Step 5: without the parity it ends with all 4 corners in place; with it, never: "
          "2 in place and the other 2 swapped, or none in place even after the cycle")


# ---- the fix, step by step: re-solving the middle after E ----------------------
# After E every middle edge sits one slot along and every top edge has yellow, so the
# beginner guide's "no edge on top: lift one" applies. Then each edge you place lifts out
# the edge that was in its slot, the next one to place. Five inserts in all.
def yellow_edge(st, p):
    return UP in (sticker(st, p, UP), sticker(st, p, (p[0], 0, p[2])))


def side_with_bottom(st, home):
    """The side face whose bottom row shows the colour of home face `home`."""
    for n in (FRONT, RIGHT_N, BACK, LEFT_N):
        if sticker(st, (n[0], -1, n[2]), n) == home:
            return n


def two_layers_done(st):
    """Bottom and middle layers solved, whatever way the whole cube is turned about the up axis."""
    for k in range(4):
        m = I
        for _ in range(k):
            m = mul(Y, m)
        t = whole(st, m)
        if all(t[p] == (p, I) for p in MIDDLE + BOTTOM):
            return True
    return False


def fix_steps(st):
    """Re-solve the middle like the beginner guide. Returns a list of
    (state as held, before the U turns; y turns; U turns; insert; edge placed (side, top) or None)
    and the final state."""
    steps = [(st, 0, 0, RIGHT, None)]            # lift: no edge on top is free of yellow
    st = run(RIGHT, st)
    for _ in range(10):
        if two_layers_done(st):
            return steps, st
        free = [p for p in PIECES if p[1] == 1 and kind(p) == "edge" and not yellow_edge(st, p)]
        assert len(free) == 1, "exactly one edge free of yellow on top"
        p = free[0]
        side = sticker(st, p, (p[0], 0, p[2]))
        n, k = side_with_bottom(st, side), 0
        while n != FRONT:                        # turn the cube (y) so that colour is in front
            st, n, k = whole(st, Y), app(Y, n), k + 1
        held, u = st, 0
        while not (st[TOP_EDGES["F"]][0] and sticker(st, TOP_EDGES["F"], FRONT) == side
                   and not yellow_edge(st, TOP_EDGES["F"])):
            st, u = run("U", st), u + 1
        top = sticker(st, TOP_EDGES["F"], UP)
        alg = {RIGHT_N: RIGHT, LEFT_N: LEFT}[side_with_bottom(st, top)]
        steps.append((held, k, u, alg, (side, top)))
        st = run(alg, st)
    raise AssertionError("middle not re-solved")


def check_fix_steps():
    p1 = run("E", parity_case())
    steps, end = fix_steps(p1)
    assert len(steps) == 5 and ll_group_ok(end)
    assert [s[3] for s in steps] == [RIGHT, LEFT, RIGHT, LEFT, RIGHT]
    assert [s[1] % 4 for s in steps] == [0, 0, 2, 0, 2] and [s[2] for s in steps] == [0, 2, 0, 2, 0]
    print("ok  the example: lift with the right insert, then U2 left, y2 right, U2 left, y2 right; "
          "the middle is done and the last insert lifted a yellow edge")
    for st, *_ in steps:                     # the white face stays done (as held, white down)
        assert any(all(whole(st, m)[q] == (q, I) for q in BOTTOM)
                   for m in (I, Y, mul(Y, Y), transpose(Y)))
    # any parity case: E, then always 1 lift + 4 placings, each lifting the next edge
    rnd = random.Random(2)
    algs = ["U", "R U R' U R U2 R'", "F R U R' U' F'", "R U R' U' R' F R2 U' R' U' R U R' F'"]
    for i in range(300):
        st = parity_case() if rnd.random() < .5 else edge_case()
        for _ in range(8):
            st = run(rnd.choice(algs), st)
        steps, end = fix_steps(run(rnd.choice(["E", "E'"]), st))
        assert len(steps) == 5 and two_layers_done(end)
        assert all(yellow_edge(end, p) for p in PIECES if p[1] == 1 and kind(p) == "edge")
        m = next(m for m in (I, Y, mul(Y, Y), transpose(Y))
                 if all(whole(end, m)[q] == (q, I) for q in MIDDLE + BOTTOM))
        assert ll_group_ok(whole(end, m))        # a normal last layer: Steps 4 to 6 finish it
    print("ok  300 parity cases: after E (or E'), always 5 inserts: 1 lift, then 4 placings, "
          "each lifting out the next edge to place; the last lifts a yellow edge")


if __name__ == "__main__":
    check_e()
    check_parity_rules()
    check_inserts()
    check_fix()
    check_reachable()
    check_ruwix()
    check_beginner_guide()
    check_fix_steps()
    print("all checks passed")
