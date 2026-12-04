"""Computer model of the Polaris Cube, used to check every sequence on the page.

What Boaz found on his puzzle (see README.md):
  - Pieces: 8 corners, 6 stars, 24 leaves (3 around each corner).
  - From the solved cube nothing turns. Each corner is first twisted half a
    click; then the puzzle is in the "turning position" and can turn. At the
    end each corner is twisted back half a click. This model works in the
    turning position: START is the solved puzzle after those 8 half twists.
  - In the turning position each leaf sits in a gap of one star: one leaf
    per (corner, face). Each star has 4 leaves, one from each of its corners.

Moves (both go 120 deg = one click, 3 clicks = back to the start):
  - Turn, named by a corner in capitals, e.g. "URF": the half of the puzzle
    on that corner's side turns clockwise, seen from outside that corner.
    It moves 4 corners (that one and its 3 neighbours) and 3 stars. Each star
    takes its 4 leaves with it. So the corner you hold keeps all 3 of its
    leaves, and each neighbour keeps 2 (the third is on a star that stays).
  - Twist, named by a corner in small letters, e.g. "urf": that corner alone
    turns one click clockwise with its 3 leaves.
  - "'" goes the other way.

Geometry: the cube is centred at the origin with faces at x, y, z = +-1;
corners at (+-1, +-1, +-1). A corner sticker is (corner, face). A star is
its face. A leaf place is ("leaf", corner, face). Each place holds the name
of the piece now there, written as where it started.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
from itertools import product

AXIS = {"U": (0, 1, 0), "D": (0, -1, 0), "R": (1, 0, 0),
        "L": (-1, 0, 0), "F": (0, 0, 1), "B": (0, 0, -1)}
FACE = {v: k for k, v in AXIS.items()}
CORNERS = [p for p in product((-1, 1), repeat=3)]


def add(*vs):
    return tuple(map(sum, zip(*vs)))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def corner(name):
    """'URF' or 'urf' -> (1, 1, 1)."""
    return add(*(AXIS[c] for c in name.upper()))


def cname(p):
    """(1, 1, 1) -> 'URF' (always in the order U/D, R/L, F/B)."""
    return ("U" if p[1] > 0 else "D") + ("R" if p[0] > 0 else "L") + ("F" if p[2] > 0 else "B")


def faces_of(p):
    return [tuple(p[j] if j == i else 0 for j in range(3)) for i in range(3)]


def rot(a, v):
    """Turn v 120 deg clockwise about corner axis a, seen from outside the corner."""
    w = cross(a, v)
    d = dot(a, v)
    out = tuple(-x - y + d * z for x, y, z in zip(v, w, a))
    assert all(x % 2 == 0 for x in out)
    return tuple(x // 2 for x in out)


def label(place):
    if place[0] == "leaf":
        return f"leaf {cname(place[1])}.{FACE[place[2]]}"
    if place[0] == place[1]:
        return f"star {FACE[place[0]]}"
    return f"corner {cname(place[0])}.{FACE[place[1]]}"


def solved():
    s = {}
    for p in CORNERS:
        for n in faces_of(p):
            s[(p, n)] = label((p, n))
            s[("leaf", p, n)] = label(("leaf", p, n))
    for n in AXIS.values():
        s[(n, n)] = label((n, n))
    return s


START = solved()


def turn(s, name):
    """One click of the half on corner `name`'s side."""
    a = corner(name)
    t = dict(s)
    for place, piece in s.items():
        if place[0] == "leaf":
            _, c, f = place
            if dot(f, a) > 0:                       # the leaf goes with its star
                t[("leaf", rot(a, c), rot(a, f))] = piece
        else:
            p, n = place
            if dot(p, a) > 0:                       # corners and stars on that side
                t[(rot(a, p), rot(a, n))] = piece
    return t


def twist(s, name):
    """One click of corner `name` on its own, with its 3 leaves."""
    a = corner(name)
    t = dict(s)
    for place, piece in s.items():
        if place[0] == "leaf" and place[1] == a:
            t[("leaf", a, rot(a, place[2]))] = piece
        elif place[0] == a:
            t[(a, rot(a, place[1]))] = piece
    return t


def run(seq, s=START):
    """Apply a move string such as "URF urf' ULB"."""
    for m in seq.split():
        k = 2 if m.endswith("'") else 1
        name = m.rstrip("'")
        move = twist if name.islower() else turn
        for _ in range(k):
            s = move(s, name)
    return s


def moved(s):
    return {place for place in s if s[place] != START[place]}


def kinds(places):
    """How many corners, stars and leaves the places belong to."""
    c = {p[0] for p in places if p[0] != "leaf" and p[0] != p[1]}
    st = {p for p in places if p[0] != "leaf" and p[0] == p[1]}
    lv = {p for p in places if p[0] == "leaf"}
    return len(c), len(st), len(lv)


def leaves_at(s, c):
    """The leaves now in corner c's 3 places."""
    return {s[("leaf", c, f)] for f in faces_of(c)}


def where(s, piece):
    return next(place for place, x in s.items() if x == piece)


# Sequences and what each must do: {sequence: {star's face before: its face after}}.
# Every other star and every corner must end where it started. Each sequence on
# the page goes here first.
CHECKS = {
    # Boaz's star 3-cycle, confirmed on his puzzle (stars, corners and leaves):
    # Right down, Left down, Right up, Left up; turn the whole cube half way round; the same 4.
    "URF' ULF URF ULF' ULB' URB ULB URB'": {"B": "U", "U": "F", "F": "B"},
}


def main():
    assert len(START) == 8 * 3 + 6 + 24
    names = [cname(p) for p in CORNERS]
    for n in names:
        a = corner(n)
        assert run(f"{n} {n} {n}") == START and run(f"{n} {n}'") == START
        assert kinds(moved(run(n))) == (4, 3, 12)
        l = n.lower()
        assert run(f"{l} {l} {l}") == START and run(f"{l} {l}'") == START
        assert kinds(moved(run(l))) == (1, 0, 3)
        # what Boaz saw in one turn
        s = run(n)
        assert leaves_at(s, a) == leaves_at(START, a)                  # held corner: all 3 leaves
        for c in CORNERS:
            if dot(c, a) == 1:                                         # its 3 neighbours
                new = rot(a, c)
                kept = leaves_at(START, c) & leaves_at(s, new)
                assert len(kept) == 2                                  # 2 of 3 go with it
        for f in AXIS.values():
            if dot(f, a) > 0:                                          # each turning star
                mine = {START[("leaf", c, f)] for c in CORNERS if dot(c, f) > 0}
                g = rot(a, f)
                assert mine == {s[("leaf", c, g)] for c in CORNERS if dot(c, g) > 0}
    print("ok  turns: 3 clicks = back, each moves 4 corners + 3 stars + 12 leaves")
    print("ok  twists: 3 clicks = back, each moves 1 corner + 3 leaves")
    print("ok  in a turn the held corner keeps 3 leaves, its neighbours keep 2, each star keeps its 4")
    s = run("URF")
    assert s[((1, 1, 1), AXIS["R"])] == "corner URF.U"
    print("ok  URF turns clockwise (the U sticker of URF goes to R)")
    for seq, want in CHECKS.items():
        s = run(seq)
        got = {a: FACE[where(s, f"star {a}")[0]] for a in AXIS if where(s, f"star {a}")[0] != AXIS[a]}
        assert got == want, f"{seq}: stars {got}, want {want}"
        assert kinds(moved(s))[0] == 0, f"{seq}: a corner moved"
        print(f"ok  {seq}: stars {want}, corners unchanged")


if __name__ == "__main__":
    main()
