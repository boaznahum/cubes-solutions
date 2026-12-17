"""Computer model of the 3x3 Octahedron (Trajber's Octahedron), used to check
every sequence on the page.

The puzzle is a 3x3 cube mechanism inside an octahedron (see README.md
"Assumptions"):
  - each of the 6 tips is a 3x3 centre; its 4 small stickers show which way
    it is turned,
  - each of the 8 triangle faces has a 3x3 corner in its middle (one sticker,
    so its twist can't be seen),
  - each of the 12 octahedron edges is a 3x3 edge (two strips).

So the model is a 3x3 where we also track how each centre is turned.

How it is held (see the page): the tip to fix points up (U). Any other tip
points at you (F); R and L are the tips on your right and left.
  U, R, L, D, F, B = turn the part around that tip 90 deg clockwise, as seen
  from outside, looking at that tip.  ' = the other way, 2 = 180 deg.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import random

# Axes: x = right, y = up, z = towards you.
TIPS = {"R": (0, 1), "L": (0, -1), "U": (1, 1), "D": (1, -1), "F": (2, 1), "B": (2, -1)}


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
    ax, s = TIPS[name[0]]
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
    return {1: "tip", 2: "edge", 3: "face"}[sum(1 for c in p if c)]


def changed(st):
    """Pieces that are not home, or are home but turned (face twist is invisible)."""
    out = []
    for p, (home, o) in st.items():
        if p != home:
            out.append((kind(home), home, "moved"))
        elif o != I and kind(p) != "face":
            out.append((kind(p), p, "turned"))
    return out


def tip_turn(st, tip):
    """How far the tip piece at `tip` is turned clockwise from outside: 0, 90, 180, 270."""
    ax, s = TIPS[tip]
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

WIKI = "L R U2 L' R' U L R U2 L' R' U"   # (L R U2 L' R' U)2, as the Speedsolving wiki writes it
HOEY = "U L R U2 L' R' U L R U2 L' R'"   # (U LR UU L'R')^2, Dan Hoey on Cube-Lovers

# Solving with the tips right (page section 3).
# Side tips, one flow with the tip to fix in front: F2 D (park the cross edge),
# turn the tip with F, F2 or F' until it is upside down, D' F2 (edge back; the
# F2 also flips the tip right).
PARK, UNPARK = "F2 D", "D' F2"
MIDDLE = ["F", "F2", "F'"]
SIDE = [f"{PARK} {m} {UNPARK}" for m in MIDDLE]
CORNER_IN = "D' R' D R"     # the triangle from the lower face right under its place goes up
CORNER_OUT = "R' D' R D"    # a wrong triangle in the top layer goes down to that lower face
# The beginner 3x3 page's sequences for layers 2 and 3 (its steps 3, 4 and 5):
BEGINNER = ["U R U' R' U' F' U F", "U' L' U L U F U' F'", "F R U R' U' F'",
            "F U R U' R' F'", "R U R' U R U2 R' U", "U R U' L' U R' U' L",
            "L' U R U' L U R' U'"]

CHECKS = [
    ("Fix the top tip: (U R L U2 R' L') x2 turns only the top tip, by 180 deg", FIX),
    ("Sources' forms (L R U2 L' R' U)2 and (U LR UU L'R')^2 do the same", WIKI),
] + [("Side tip in front: " + q, q) for q in SIDE] + [
    ("Top-layer triangle up from below: " + CORNER_IN, CORNER_IN),
    ("Wrong top-layer triangle down: " + CORNER_OUT, CORNER_OUT),
] + [("Beginner 3x3 layer 2/3 sequence keeps the side tips: " + q, q) for q in BEGINNER]


def inverse(seq):
    return " ".join(m[0] if m.endswith("'") else m if m.endswith("2") else m + "'"
                    for m in reversed(seq.split()))


TOP_EDGES = [(1, 1, 0), (-1, 1, 0), (0, 1, 1), (0, 1, -1)]
TOP_FACES = [(1, 1, 1), (-1, 1, 1), (1, 1, -1), (-1, 1, -1)]
SIDE_TIPS = ["R", "L", "F", "B"]


def check_directions():
    # The page says: U moves the front part to the left, R moves it up, L moves it down.
    assert app(quarter(*TIPS["U"]), (0, 0, 1)) == (-1, 0, 0)
    assert app(quarter(*TIPS["R"]), (0, 0, 1)) == (0, 1, 0)
    assert app(quarter(*TIPS["L"]), (0, 0, 1)) == (0, -1, 0)
    for t in TIPS:
        assert changed(run(f"{t} {t} {t} {t}")) == []
    print("ok  turn directions as on the page; four quarter turns of any tip do nothing")


def check_fix():
    st = run(FIX)
    ch = changed(st)
    assert ch == [("tip", (0, 1, 0), "turned")], ch
    assert tip_turn(st, "U") == 180
    print(f"ok  {CHECKS[0][0]}")
    for seq in (WIKI, HOEY):
        st = run(seq)
        assert changed(st) == [("tip", (0, 1, 0), "turned")] and tip_turn(st, "U") == 180
    print(f"ok  {CHECKS[1][0]}")
    # Every choice of front tip gives the same result (the page says any tip can face you).
    # Turning the whole puzzle about the U axis relabels F,R,B,L in a cycle.
    ring = ["F", "R", "B", "L"]
    for k in range(4):
        rel = {t: ring[(ring.index(t) + k) % 4] for t in ring}
        rel.update(U="U", D="D")
        seq = " ".join(rel[m[0]] + m[1:] for m in FIX.split())
        st = run(seq)
        assert changed(st) == [("tip", (0, 1, 0), "turned")] and tip_turn(st, "U") == 180
    print("ok  same result whichever side tip faces you")


def check_solve():
    upside = []
    for m, seq in zip(MIDDLE, SIDE):
        before = run(inverse(seq))       # cross and top tip right, front tip turned
        assert all(before[p] == SOLVED[p] for p in TOP_EDGES + [(0, 1, 0)])
        assert [t for t in TIPS if tip_turn(before, t)] == ["F"]
        st = run(PARK, before)
        assert all(st[p][0] not in TOP_EDGES for p in CUBIES if p[2] == 1)  # cross edges out of the front layer
        st = run(m, st)
        assert tip_turn(st, "F") == 180    # the middle turn leaves the tip upside down
        upside.append(st)
        after = run(UNPARK, st)
        assert after == SOLVED
        print(f"ok  side tip in front: {seq} fixes it; in the middle the tip is upside down; "
              "the cross is out of the front layer while F turns")
    assert upside[0] == upside[1] == upside[2]
    print("ok  the three middle turns all lead to the same state (the flow forks and joins)")
    st = run(inverse(CORNER_IN))
    assert st[(1, -1, 1)][0] == (1, 1, 1)
    st = run(CORNER_IN, st)
    assert st[(1, 1, 1)][0] == (1, 1, 1)
    for seq, check in ((CORNER_IN, lambda st: st[(1, 1, 1)][0] == (1, -1, 1)),
                       (CORNER_OUT, lambda st: st[(1, -1, 1)][0] == (1, 1, 1))):
        st = run(seq)
        assert check(st)
        assert all(st[p] == SOLVED[p] for p in TOP_EDGES + TOP_FACES[1:] + [(0, 1, 0)])
        assert all(tip_turn(st, t) == 0 for t in TIPS)
    print(f"ok  {CORNER_IN} brings the triangle up from the face below; {CORNER_OUT} takes it "
          "down there; the rest of the top layer and all tips stay")
    for seq in BEGINNER:
        st = run(seq)
        assert all(tip_turn(st, t) == 0 for t in SIDE_TIPS + ["D"]), seq
    print("ok  the beginner page's layer 2 and 3 sequences never turn a side tip or the bottom tip")


def check_rule():
    # The page's rule: with every piece in place, the tips' turns add up to an
    # even number of quarter turns. So one tip at 180 deg can happen; one at 90 deg can't.
    rnd = random.Random(1)
    names = [t + s for t in TIPS for s in SUFFIX]
    for _ in range(300):
        st = run(" ".join(rnd.choice(names) for _ in range(25)))
        faces = [p for p in CUBIES if kind(p) == "face"]
        idx = {p: n for n, p in enumerate(faces)}
        perm = [0] * 8
        for p in faces:
            perm[idx[st[p][0]]] = idx[p]
        q = sum(tip_turn(st, t) // 90 for t in TIPS)
        assert q % 2 == parity(perm)
    print("ok  tip turns (in quarters) and the face-piece swap parity always match (300 scrambles)")


if __name__ == "__main__":
    check_directions()
    check_fix()
    check_solve()
    check_rule()
    print("all checks passed")
