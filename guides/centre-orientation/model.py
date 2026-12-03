"""Computer model for the centre-orientation page: a 3x3 that also tracks
which way each centre is turned (as on a picture cube, a supercube, or the
3x3 Octahedron's tips).

Notation: U D L R F B turn that face 90 deg clockwise, seen from outside;
' = the other way, 2 = 180 deg. Whole-cube turns and slice moves are not
modelled (the page says slice moves move centres).

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import random

# Axes: x = right, y = up, z = towards you (F).
TWIST_VISIBLE = True   # on a normal 3x3 the corner twist is visible
FACES = {"R": (0, 1), "L": (0, -1), "U": (1, 1), "D": (1, -1), "F": (2, 1), "B": (2, -1)}


def quarter(ax, s):
    """3x3 integer matrix: 90 deg clockwise seen from outside the tip (ax, s)."""
    # A clockwise turn seen from +axis is -90 deg about that axis (right-hand rule).
    i, j = [k for k in range(3) if k != ax]
    # -90 deg about +ax maps e_i -> -e_j and e_j -> e_i for (i, j, ax) a cyclic order.
    sign = 1 if (i, j, ax) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
    sign *= s
    m = [[1 if r == c else 0 for c in range(3)] for r in range(3)]
    m[i][i] = m[j][j] = 0
    m[j][i] = -sign  # image of e_i
    m[i][j] = sign   # image of e_j
    return m


def mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(3)) for c in range(3)] for r in range(3)]


def app(m, p):
    return tuple(sum(m[r][k] * p[k] for k in range(3)) for r in range(3))


I = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
CUBIES = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1)
          if (x, y, z) != (0, 0, 0)]
SOLVED = {p: (p, I) for p in CUBIES}   # position -> (home position, orientation)
SUFFIX = {"": 1, "2": 2, "'": 3}


def move(st, name):
    ax, s = FACES[name[0]]
    m = quarter(ax, s)
    for _ in range(SUFFIX[name[1:]]):
        new = {}
        for p, (home, o) in st.items():
            if p[ax] == s:
                new[app(m, p)] = (home, mul(m, o))
            else:
                new[p] = (home, o)
        st = new
    return st


def run(seq, st=None):
    st = dict(SOLVED) if st is None else st
    for mv in seq.split():
        st = move(st, mv)
    return st


def kind(p):
    return {1: "centre", 2: "edge", 3: "corner"}[sum(1 for c in p if c)]


def changed(st):
    """Pieces that are not home, or are home but turned (face twist is invisible)."""
    out = []
    for p, (home, o) in st.items():
        if p != home:
            out.append((kind(home), home, "moved"))
        elif o != I and kind(p) != "corner" or (o != I and TWIST_VISIBLE):
            out.append((kind(p), p, "turned"))
    return out


def centre_turn(st, face):
    """How far the centre of `face` is turned clockwise, seen from outside: 0, 90, 180, 270."""
    ax, s = FACES[face]
    p = tuple(s if k == ax else 0 for k in range(3))
    home, o = st[p]
    assert home == p
    m = I
    for q in range(4):
        if m == o:
            return 90 * q
        m = mul(quarter(ax, s), m)
    raise AssertionError("tip turned off its axis")


def parity(perm):
    seen, odd = set(), 0
    for a in perm:
        if a in seen:
            continue
        n, b = 0, a
        while b not in seen:
            seen.add(b)
            b = perm[b]
            n += 1
        odd ^= (n - 1) & 1
    return odd


# ---- checks -------------------------------------------------------------------
FIX = "U R L U2 R' L' U R L U2 R' L'"     # (U R L U2 R' L') x2

# Algorithms in the page's table: (name, moves, expected side-centre turns, 0/90/180/270)
TABLE = [
    ("Corner insert", "R U R' U'", {}),
    ("Middle edge to the right", "U R U' R' U' F' U F", {}),
    ("Middle edge to the left", "U' L' U L U F U' F'", {}),
    ("Top cross", "F R U R' U' F'", {}),
    ("Sune", "R U R' U R U2 R'", {}),
    ("T-perm", "R U R' U' R' F R2 U' R' U' R U R' F'", {}),
    ("U-perm", "R2 U R U R' U' R' U' R' U R'", {"R": 270}),
]
SIDES = "DLRFB"

CHECKS = [
    ("Example 1: the bottom centre and the cross edges turn together under D", "D'"),
    ("Example 2: F2 turns the front centre 180 deg and drops the UF edge to DF", "F2"),
] + [(f"Table: {n}", m) for n, m, _ in TABLE] + [
    ("Last centre: (U R L U2 R' L') x2 turns only the U centre, 180 deg", FIX),
]


def cross_edges(p):
    return kind(p) == "edge" and p[1] == -1


def check_example1():
    # Cross built around the bottom centre's arrow = the solved bottom turned by one D.
    st = run("D")
    assert centre_turn(st, "D") == 90
    for p, (home, o) in st.items():
        if cross_edges(home):
            assert p != home            # the cross edges sit one place round ...
    st = run("D'", st)                  # ... and one D' fixes centre and edges together
    assert changed(st) == []
    print("ok  " + CHECKS[0][0])


def check_example2():
    # Before: red edge on top (UF), red centre 180 deg off = solved front turned by F2.
    st = run("F2")
    assert centre_turn(st, "F") == 180
    assert st[(0, 1, 1)][0] == (0, -1, 1)   # the DF edge is at UF
    st = run("F2", st)
    assert changed(st) == []
    print("ok  " + CHECKS[1][0])


def check_table():
    for n, m, want in TABLE:
        st = run(m)
        got = {f: centre_turn(st, f) for f in SIDES if centre_turn(st, f)}
        assert got == want, (n, got)
        # the quick count on the page gives the same answer
        q = {"": 1, "'": -1, "2": 2}
        for f in SIDES:
            count = sum(q[x[1:]] for x in m.split() if x[0] == f) % 4
            assert count * 90 == centre_turn(st, f), (n, f)
        print(f"ok  Table: {n}: side centres turned {got or 'none'}")


def check_fix():
    st = run(FIX)
    assert changed(st) == [("centre", (0, 1, 0), "turned")] and centre_turn(st, "U") == 180
    print("ok  " + CHECKS[-1][0])


def check_last_centre_rule():
    # With every piece solved and five centres right, U is only 0 or 180 deg off.
    rnd = random.Random(2)
    names = [f + s for f in FACES for s in SUFFIX]
    seen = set()
    for _ in range(400):
        st = run(" ".join(rnd.choice(names) for _ in range(25)))
        corners = [p for p in CUBIES if kind(p) == "corner"]
        idx = {p: n for n, p in enumerate(corners)}
        perm = [0] * 8
        for p in corners:
            perm[idx[st[p][0]]] = idx[p]
        q = sum(centre_turn(st, f) // 90 for f in FACES)
        assert q % 2 == parity(perm)
        seen.add(q % 2)
    print("ok  centre quarter turns and corner swap parity always match (400 scrambles),")
    print("    so with all pieces solved and five centres right, U is 0 or 180 deg off")


if __name__ == "__main__":
    check_example1()
    check_example2()
    check_table()
    check_fix()
    check_last_centre_rule()
    print("all checks passed")
