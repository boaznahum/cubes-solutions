"""Computer model for the Void Cube page: a 3x3 with no centres.

Pieces: 8 corners and 12 edges. Each piece has a position and an orientation
(a 3x3 rotation matrix). Axes: x = right, y = up, z = towards you (F).

Notation: U D L R F B turn that face 90 deg clockwise, seen from outside;
' = the other way, 2 = 180 deg. E = the middle layer between U and D, turned
like D (its front goes to the right). M = the middle layer between L and R,
turned like L (its front goes down).

Colours (by home face): U yellow, D white, F green, B blue, R orange, L red.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import random

FACES = {"R": (0, 1), "L": (0, -1), "U": (1, 1), "D": (1, -1), "F": (2, 1), "B": (2, -1)}
SLICES = {"M": (0, -1), "E": (1, -1)}   # (axis, the face it turns like)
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
    if name[0] in SLICES:
        ax, s = SLICES[name[0]]
        layer = 0
    else:
        ax, s = FACES[name[0]]
        layer = s
    m = quarter(ax, s)
    for _ in range(SUFFIX[name[1:]]):
        st = {(app(m, p) if p[ax] == layer else p): ((h, mul(m, o)) if p[ax] == layer else (h, o))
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
    assert sticker(st, UFL, (0, 0, 1)) == (1, 0, 0)          # orange on the front, left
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


if __name__ == "__main__":
    check_e()
    check_parity_rules()
    check_inserts()
    check_fix()
    check_reachable()
    check_ruwix()
    print("all checks passed")
