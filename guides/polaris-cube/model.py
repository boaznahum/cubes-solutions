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
    # The same again with the whole cube turned half way round: every star is back.
    "URF' ULF URF ULF' ULB' URB ULB URB' ULB' URB ULB URB' URF' ULF URF ULF'": {},
}

# The page's four moves and where each sends the stars.
MOVES = {
    "URF'": ("Right down", {"U": "F", "F": "R", "R": "U"}),
    "URF": ("Right up", {"F": "U", "U": "R", "R": "F"}),
    "ULF": ("Left down", {"U": "F", "F": "L", "L": "U"}),
    "ULF'": ("Left up", {"F": "U", "U": "L", "L": "F"}),
}


def star_moves(s):
    """{star's face before: its face after}, for the stars that moved."""
    return {a: FACE[where(s, f"star {a}")[0]] for a in AXIS if where(s, f"star {a}")[0] != AXIS[a]}


STAR_ALG = "URF' ULF URF ULF' ULB' URB ULB URB'"      # held with the face `top` on top and `back` at the back


def in_hold(seq, top, back):
    """The sequence as done with face `top` on top and face `back` at the back (face letters)."""
    y, z = AXIS[top], tuple(-v for v in AXIS[back])          # up and front
    x = cross(y, z)                                           # right
    out = []
    for m in seq.split():
        c = corner(m.rstrip("'"))
        v = add(*(tuple(k * a for a in axis) for k, axis in zip(c, (x, y, z))))
        out.append(cname(v) + ("'" if m.endswith("'") else ""))
    return " ".join(out)


OPP = {"U": "D", "D": "U", "F": "B", "B": "F", "L": "R", "R": "L"}


def cyc(st, top, back):
    """What one run does to the stars: back -> top, top -> front, front -> back. st = {face: star on it}."""
    t = dict(st)
    t[top], t[OPP[back]], t[back] = st[back], st[top], st[OPP[back]]
    return t


def check_star_method():
    """The page's way of solving the stars, tried on every arrangement the stars can be in."""
    # 1. cyc() is what the model does, in all 24 holds, and no corner moves.
    home = {f: f for f in AXIS}
    for top in AXIS:
        for back in AXIS:
            if back in (top, OPP[top]):
                continue
            s = run(in_hold(STAR_ALG, top, back))
            assert kinds(moved(s))[0] == 0
            assert {f: s[(AXIS[f], AXIS[f])].split()[1] for f in AXIS} == cyc(home, top, back)
    # 2. Every arrangement reachable with corners solved (found by running the algorithm in every hold).
    key = lambda st: tuple(st[f] for f in "UDFBLR")
    seen, todo = {key(home): home}, [home]
    while todo:
        st = todo.pop()
        for top in AXIS:
            for back in AXIS:
                if back not in (top, OPP[top]):
                    n = cyc(st, top, back)
                    if key(n) not in seen:
                        seen[key(n)] = n
                        todo.append(n)
    assert len(seen) == 360
    # 3. The method, for every arrangement and every choice the reader can make.
    worst = 0
    for st0 in seen.values():
        for a in AXIS:                                   # first face; its opposite is second
            ring = [f for f in AXIS if f not in (a, OPP[a])]
            for b in ring:                               # third face
                for spare in ring:                       # the face held on top when a star sits opposite its home
                    st, runs = dict(st0), 0
                    for face, tops in ((a, ring), (OPP[a], None), (b, [f for f in ring if f not in (b, OPP[b])]), (OPP[b], None)):
                        at = next(f for f in AXIS if st[f] == face)
                        if at == face:
                            continue
                        if at == OPP[face]:              # star opposite its home: home in front, star at the back, twice
                            top = spare if spare in tops else tops[0]
                            st = cyc(cyc(st, top, at), top, at)
                            runs += 2
                        else:                            # star on a side: home on top, star at the back, once
                            st = cyc(st, face, at)
                            runs += 1
                        if face == OPP[a]:
                            assert st[a] == a            # the first face was not disturbed
                    assert st == home, (st0, a, b)
                    worst = max(worst, runs)
    return worst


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
        got = star_moves(s)
        assert got == want, f"{seq}: stars {got}, want {want}"
        assert kinds(moved(s))[0] == 0, f"{seq}: a corner moved"
        print(f"ok  {seq}: stars {want}, corners unchanged")
    for m, (name, want) in MOVES.items():
        assert star_moves(run(m)) == want, name
    print("ok  Right down, Right up, Left down, Left up move the stars as the page says")
    assert STAR_ALG in CHECKS
    worst = check_star_method()
    print(f"ok  stars method: solves all 360 star arrangements, at most {worst} runs of the algorithm")


if __name__ == "__main__":
    main()
