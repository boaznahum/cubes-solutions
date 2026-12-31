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
import random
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
        name = cname(v) if m[0].isupper() else cname(v).lower()
        out.append(name + ("'" if m.endswith("'") else ""))
    return " ".join(out)


OPP = {"U": "D", "D": "U", "F": "B", "B": "F", "L": "R", "R": "L"}


def cyc(st, top, back):
    """What one run does to the stars: back -> top, top -> front, front -> back. st = {face: star on it}."""
    t = dict(st)
    t[top], t[OPP[back]], t[back] = st[back], st[top], st[OPP[back]]
    return t


def check_star_method():
    """The page's way of solving the stars (Boaz's rule and the cases table), tried on every arrangement the stars can be in."""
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
    # 3. Three ways a run brings a star home, and the third star that moves with it (the table on the page).
    arr = list(seen.values())
    wrong = lambda st: [f for f in AXIS if st[f] != f]
    for st in arr:
        for place in wrong(st):
            h = st[place]                                           # this star's home
            if place == OPP[h]:                                     # opposite its home: star in front, home at the back
                assert all(cyc(st, top, h)[h] == h for top in AXIS if top not in (h, place))
            else:                                                   # next to its home
                assert cyc(st, h, place)[h] == h                    # home on top, star at the back (front also moves)
                assert cyc(st, place, OPP[h])[h] == h               # home in front, star on top (back also moves)
    # 4. The cases on the page, by how many stars are wrong.
    homes = lambda st: {f for f in AXIS if st[f] == f}
    holds = [(top, back) for top in AXIS for back in AXIS if back not in (top, OPP[top])]
    safe = lambda st: [n for n in (cyc(st, top, back) for top, back in holds) if homes(st) < homes(n)]
    at_corner = lambda st: len(wrong(st)) == 3 and not any(OPP[a] in wrong(st) for a in wrong(st))
    assert not any(len(wrong(st)) in (1, 2) for st in arr)          # one or two wrong stars never happens
    for st in arr:
        w = wrong(st)
        if len(w) == 3 and not at_corner(st):                       # two of the three opposite: one run
            top = next(f for f in w if OPP[f] not in w)
            assert st[top] in w and OPP[st[top]] in w               # the top star belongs in front or at the back
            assert cyc(st, top, OPP[st[top]]) == home               # hold its home in front: all three come home
        elif at_corner(st):                                         # the only case where the rule is stuck
            assert not safe(st)
            for place in w:
                n = cyc(st, st[place], place)                       # home on top, star at the back
                assert len(wrong(n)) == 3 and not at_corner(n)      # ... leaves the case above
        elif st != home:
            assert safe(st)                                         # a run brings a star home and moves no home star
    # 5. Boaz's rule, with every choice the reader can make: the most runs it can take.
    key2 = lambda st: tuple(st[f] for f in "UDFBLR")
    memo = {key2(home): 0}

    def most(st):
        k = key2(st)
        if k not in memo:
            nxt = safe(st) or [cyc(st, st[place], place) for place in wrong(st)]
            memo[k] = 1 + max(most(n) for n in nxt)
        return memo[k]
    by_wrong = {}
    for st in arr:
        by_wrong[len(wrong(st))] = max(by_wrong.get(len(wrong(st)), 0), most(st))
    assert by_wrong == {0: 0, 3: 2, 4: 3, 5: 4, 6: 5}, by_wrong
    return max(by_wrong.values())


def check_star_halves():
    """The self-check on the page: what each four moves of the star algorithm do, and two slips that do no harm."""
    right_first, left_first = "URF' ULF URF ULF'", "ULF URF' ULF' URF"
    swap = {"U": "F", "F": "U", "L": "R", "R": "L"}
    placed = lambda s: all(s[(c, f)].split()[1].split(".")[0] == cname(c) for c in CORNERS for f in faces_of(c))
    for top in AXIS:
        for back in AXIS:
            if back in (top, OPP[top]):
                continue
            want = {in_hold_face(a, top, back): in_hold_face(b, top, back) for a, b in swap.items()}
            for four in (right_first, left_first):
                s = run(in_hold(four, top, back))
                assert star_moves(s) == want and placed(s)          # front <-> top, left <-> right, corners in place
            # left first in both fours: the same run
            s = run(in_hold(left_first + " URB ULB' URB' ULB", top, back))
            assert kinds(moved(s))[0] == 0 and star_moves(s) == star_moves(run(in_hold(STAR_ALG, top, back)))
    assert run("URF' ULF ULF' URF") == START                         # undone in the wrong order: nothing moved


# ---- Step 3: the leaves --------------------------------------------------
# One hold stands for every setup on the page: rotation corner URF (on the
# right), source corner ULB (upper left), target corner DLF (lower left).
#   Up    = URF   the star at the target comes up to the source corner
#   Down  = URF'
#   twist = ulb   the upper corner, one click clockwise
# {sequence: {leaf place after: the place that leaf came from}}. No other leaf
# and no star may move, and no corner but the one that is twisted.
LEAF_CHECKS = {
    # The elevator (Up, twist, Down) with the leaf waiting in the back gap ...
    "URF ulb URF'": {"DLF.F": "ULB.B", "ULB.B": "ULB.L", "ULB.L": "DLF.F"},
    # ... and with the leaf waiting in the left gap: the twist goes the other way.
    "URF ulb' URF'": {"DLF.F": "ULB.L", "ULB.L": "ULB.B", "ULB.B": "DLF.F"},
    # The elevator the other way up: source below (DLF), target above (ULB). The star at
    # the target comes down to the source and goes back up. Holding the source and target
    # on the right with the rotation corner on the left is this same case.
    "URF' dlf URF": {"ULB.U": "DLF.L", "DLF.L": "DLF.D", "DLF.D": "ULB.U"},
    # The elevator to the far corner: the third corner the turn leaves in place (DRB). Turn
    # the other way first, so the star at DRB comes to the source, then twist and turn back.
    "URF' ulb URF": {"DRB.R": "ULB.B", "ULB.B": "ULB.L", "ULB.L": "DRB.R"},
    "URF' ulb' URF": {"DRB.R": "ULB.L", "ULB.L": "ULB.B", "ULB.B": "DRB.R"},
    # The short elevator for a leaf at its own corner (the lower corner, DLF) in the wrong
    # place: Up takes the leaf away in the star's gap, the corner twists, Down brings the
    # leaf back to the same gap, which is now another place on the corner. Seen in space the
    # leaf is back where it was and the corner's other two leaves moved; the leaf that was in
    # the right place goes to the third diagonal corner (DRB), whose leaf comes here.
    "URF dlf URF'": {"DLF.L": "DLF.D", "DLF.D": "DRB.R", "DRB.R": "DLF.L"},
    "URF dlf' URF'": {"DLF.L": "DRB.R", "DLF.D": "DLF.L", "DRB.R": "DLF.D"},
    # Up twist, Down twist, Up twist, Down: the upper corner's leaves go one place round.
    "URF ulb URF' ulb URF ulb URF'": {"ULB.L": "ULB.B", "ULB.B": "ULB.U", "ULB.U": "ULB.L"},
    # The same with every twist anticlockwise: the leaves go round the other way (= the line above done twice).
    "URF ulb' URF' ulb' URF ulb' URF'": {"ULB.L": "ULB.U", "ULB.U": "ULB.B", "ULB.B": "ULB.L"},
}
# Step 3 since 31 December 2026 (#227), in the page's own hold: source corner URF (Right), target corner DLF (Front), and only
# the half round ULB (Back) turns. In letters B' r B, and at the very end B' r B r B' r B, or that with r' in place of every r.
LEAF_CHECKS.update({
    "ULB' urf ULB": {"DLF.L": "URF.F", "URF.R": "DLF.L", "URF.F": "URF.R"},
    "ULB' urf ULB urf ULB' urf ULB": {"URF.U": "URF.R", "URF.R": "URF.F", "URF.F": "URF.U"},
    "ULB' urf' ULB urf' ULB' urf' ULB": {"URF.U": "URF.F", "URF.F": "URF.R", "URF.R": "URF.U"},
})
ROUND = "URF ulb URF' ulb URF ulb URF'"
LEAF_PLACES = [p for p in START if p[0] == "leaf"]


def leaf_moves(s):
    """{place after: place before} for the leaves that changed place, as 'ULB.U'."""
    return {label(p)[5:]: s[p][5:] for p in LEAF_PLACES if s[p] != START[p]}


def leaf_sets():
    """The groups of leaf places that turns and twists can carry a leaf between."""
    step = {p: set() for p in LEAF_PLACES}
    back = {START[p]: p for p in LEAF_PLACES}
    gens = [n for c in CORNERS for n in (cname(c), cname(c).lower())]
    for g in gens:
        s = run(g)
        for p in LEAF_PLACES:
            step[back[s[p]]].add(p)
    sets, seen = [], set()
    for p in LEAF_PLACES:
        if p in seen:
            continue
        group, todo = {p}, [p]
        while todo:
            for q in step[todo.pop()]:
                if q not in group:
                    group.add(q)
                    todo.append(q)
        seen |= group
        sets.append(group)
    return sets, gens


def even(s, group):
    """Is the change s an even permutation of the leaf places in `group`?"""
    back = {START[p]: p for p in LEAF_PLACES}
    left, swaps = set(group), 0
    while left:
        p = start = left.pop()
        while back[s[p]] != start:
            p = back[s[p]]
            left.discard(p)
            swaps += 1
    return swaps % 2 == 0


def check_leaves():
    sets, gens = leaf_sets()
    assert sorted(map(len, sets)) == [12, 12]
    for group in sets:
        cs = {p[1] for p in group}
        assert len(cs) == 4 and all(("leaf", c, f) in group for c in cs for f in faces_of(c))
        # every two of the four corners are opposite corners of one star
        assert all(sum(x != y for x, y in zip(a, b)) == 2 for a in cs for b in cs if a != b)
        assert all(even(run(g), group) for g in gens)
    # twins: the two leaves with the same two colours are never in the same set
    colours = lambda p: frozenset((p[2], rot(p[1], p[2])))
    for p in LEAF_PLACES:
        twin = [q for q in LEAF_PLACES if q != p and colours(q) == colours(p)]
        assert len(twin) == 1 and not any(p in g and twin[0] in g for g in sets)
    print("ok  leaves: two sets of 12, each the 3 places at 4 corners; every two of those corners are diagonal across a star")
    print("ok  leaves: the two leaves with the same colours are in different sets")
    print("ok  leaves: every turn and twist is an even change in each set (so the last corner of a set is right or one place round)")
    for seq, want in LEAF_CHECKS.items():
        s = run(seq)
        assert leaf_moves(s) == want, f"{seq}: leaves {leaf_moves(s)}, want {want}"
        twisted = {corner(m.rstrip("'")) for m in seq.split() if m[0].islower()}
        assert all(p[0] in twisted for p in moved(s) if p[0] != "leaf"), f"{seq}: something else moved"
        print(f"ok  {seq}: leaves {want}")
    # the same in every hold, and with the turn going the other way round
    holds = [(t, b) for t in AXIS for b in AXIS if b not in (t, OPP[t])]
    assert len(holds) == 24
    for top, bk in holds:
        for seq in (ROUND, ROUND.replace("URF'", "x").replace("URF", "URF'").replace("x", "URF")):
            s = run(in_hold(seq, top, bk))
            c = corner(in_hold("ULB", top, bk))
            assert kinds(moved(s)) == (0, 0, 3) and {p[1] for p in moved(s)} == {c}
            # clockwise twists send the leaves round anticlockwise
            assert all(s[("leaf", c, f)] == START[("leaf", c, rot(c, f))] for f in faces_of(c))
            # anticlockwise twists send them round clockwise: the same as doing the clockwise one twice
            back = run(in_hold(seq.replace("ulb", "ulb'"), top, bk))
            assert kinds(moved(back)) == (0, 0, 3) and {p[1] for p in moved(back)} == {c}
            assert all(back[("leaf", c, rot(c, f))] == START[("leaf", c, f)] for f in faces_of(c))
            assert back == run(in_hold(seq + " " + seq, top, bk))
        s = run(in_hold("URF ulb URF'", top, bk))
        tgt = ("leaf", corner(in_hold("DLF", top, bk)), AXIS[in_hold_face("F", top, bk)])
        assert s[tgt].startswith("leaf " + in_hold("ULB", top, bk))
    print("ok  leaves: the elevator and 'Up twist, Down twist, Up twist, Down' do the same in all 24 holds;")
    print("    clockwise twists send the corner's three leaves one place round anticlockwise,")
    print("    anticlockwise twists send them round clockwise (the same as doing it twice)")


def check_turn_cut():
    """What a turn moves and what it leaves (the page's 'A turn, and what it cuts' and its drawing)."""
    for a in CORNERS:
        s = run(cname(a))
        m = moved(s)
        stars = {p[0] for p in m if p[0] in FACE and p[0] == p[1]}
        assert stars == set(faces_of(a))                                   # the 3 stars that touch the corner
        corners = {p[0] for p in m if p[0] in CORNERS}
        assert corners == {a} | {c for c in CORNERS if dot(c, a) == 1}     # the corner and the 3 next to it
        leaves = {(p[1], p[2]) for p in m if p[0] == "leaf"}
        assert leaves == {(c, f) for f in faces_of(a) for c in CORNERS if dot(c, f) > 0}   # the 4 in each star's gaps
        for c in CORNERS:
            mine = {f for (cc, f) in leaves if cc == c}
            if dot(c, a) == -1:                                            # a diagonal corner: stays, loses one leaf
                assert len(mine) == 1 and dot(next(iter(mine)), a) > 0
            elif dot(c, a) == -3:                                          # the corner straight through the puzzle
                assert not mine
            elif dot(c, a) == 1:                                           # next to it: goes round with 2 of its 3 leaves
                assert len(mine) == 2


def check_elevator_ring():
    """Which three leaves one elevator moves, named by the source corner's own faces (the page's 'With practice' note)."""
    src, tgt = corner("ULB"), corner("DLF")
    for seq, a_face in (("URF ulb URF'", "B"), ("URF ulb' URF'", "L")):
        s = run(seq)
        slot = lambda st, f: st[(src, AXIS[f])]            # the corner sticker on that side names the place on the corner
        leaf = lambda st, c, f: st[("leaf", c, AXIS[f])]
        b_face = "L" if a_face == "B" else "B"
        sent, gap, third, wrong = leaf(START, src, a_face), leaf(START, src, "U"), leaf(START, src, b_face), leaf(START, tgt, "F")
        before = {leaf(START, src, f): slot(START, f) for f in "ULB"}
        after = {slot(s, f): leaf(s, src, f) for f in "ULB"}
        assert leaf(s, tgt, "F") == sent                    # 1. the leaf you send is at the target
        assert after[before[gap]] == wrong                  # 2. the target's wrong leaf sits where the gap leaf was
        assert after[before[sent]] == gap                   # 3. the gap leaf sits where the sent leaf was
        assert after[before[third]] == third                # the source corner's third leaf stays
        assert all(leaf(s, tgt, f) == leaf(START, tgt, f) for f in "DL")


def in_hold_face(face, top, back):
    y, z = AXIS[top], tuple(-v for v in AXIS[back])
    x = cross(y, z)
    k = AXIS[face]
    return FACE[add(*(tuple(k[i] * a for a in axis) for i, axis in enumerate((x, y, z))))]




def check_corners_from_skewb(n=2000, seed=1):
    """Step 1 (the corners) links to Step 1 of the Skewb page. Checked here with that page's own model
    (../skewb/model.py): its turns move corners and stars as these turns do, and its Step 1, held with
    the white star at the bottom, puts all 8 corners in place (relative to each other) on scrambles of
    turns and twists. How each corner is turned where it sits is left as it is."""
    import importlib.util
    import os
    import random
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skewb", "model.py")
    spec = importlib.util.spec_from_file_location("skewb_model", path)
    sk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sk)

    def to_skewb(ps):                       # a Skewb state: each corner sticker and star by its home face
        st = {(c, f): AXIS[ps[(c, f)].split(".")[1]] for c in CORNERS for f in faces_of(c)}
        st.update({(f, f): AXIS[ps[(f, f)].split()[1]] for f in AXIS.values()})
        return st
    for c in CORNERS:
        assert to_skewb(turn(START, cname(c))) == sk.turn(sk.SOLVED, c)
    placed = lambda st: all({st[(c, f)] for f in faces_of(c)} == set(faces_of(c)) for c in CORNERS)
    rng = random.Random(seed)
    for _ in range(n):
        s = START
        for _ in range(40):
            s = run(cname(rng.choice(CORNERS)) + rng.choice(("", "'")), s)
            if rng.random() < 0.3:
                s = run(cname(rng.choice(CORNERS)).lower(), s)
        st = sk.step1(sk.hold_white_down(to_skewb(s)))
        assert any(placed({k: f(v) for k, v in st.items()}) for f in sk.ALL_TURNS)


def check_star_face(n=2000, seed=2):
    """Step 2 names a star's face by its corners. After Step 1 the corners are in place but may be turned any
    way where they sit, so the colour they SHOW on a face is often not the same for all 4. What is always
    true: the 4 corners around a face have exactly one colour in common, and it is that face's colour.
    Returns how many faces (of n * 6) showed one colour on all 4 corners."""
    import random
    rng = random.Random(seed)
    same = 0
    for _ in range(n):
        s = START
        for c in CORNERS:
            s = run(" ".join([cname(c).lower()] * rng.randrange(3)) or "urf urf urf", s)
        for f in AXIS.values():
            around = [c for c in CORNERS if dot(c, f) > 0]
            have = [set(s[(c, faces_of(c)[0])].split()[1].split(".")[0]) for c in around]
            assert set.intersection(*have) == {FACE[f]}
            same += len({s[(c, f)].split(".")[1] for c in around}) == 1
    return same


# ---- Step 1, the corners (2026-12-26, the QA's rule) -------------------------------------------------------------
# Like Step 1 of the Skewb page, but nothing is twisted by hand: a corner's three colours always come in the same
# order round it, however it is twisted. Hold a white corner at the bottom front right. Then three times: turn the
# puzzle left; look straight at the corner you just did (now at the bottom front left), start at white and go round
# anticlockwise: the next colour is the one you need; the corner with white and that colour goes in at the bottom
# front right (Right down / Right up), unless it is there already. Right down = URF', Right up = URF. White is the B
# colour of Boaz's puzzle. Written apart from the QA's step1_no_twist.py, so that two programs agree.
WHITE = "B"


def turn_left(s):
    """Turn the whole puzzle a quarter, top stays on top: the right face comes to the front."""
    return whole(s, lambda v: (-v[2], v[1], v[0]))                     # R -> F, F -> L


def whole(s, rot_fn):
    """Turn the whole puzzle so that corner place rot_fn(p) gets what was at p (any rotation of vectors)."""
    return {(k[0], rot_fn(k[1]), rot_fn(k[2])) if k[0] == "leaf" else (rot_fn(k[0]), rot_fn(k[1])): v
            for k, v in s.items()}


def piece_at(s, p):
    return s[(p, faces_of(p)[0])].split()[1].split(".")[0]           # e.g. "URF": the corner's home name


def shows(s, p, f):
    return s[(p, f)].split(".")[1]                                      # the colour of corner p at face f's place


def round_anticlockwise(s, p):
    """The colours of the corner at p, in order round it anticlockwise, as you look straight at it."""
    fs = list(faces_of(p))
    a = fs[0]
    order = [a]
    while len(order) < 3:                                               # next face: anticlockwise seen from outside
        order.append(next(f for f in fs if f not in order and dot(p, cross(order[-1], f)) > 0))
    return [shows(s, p, f) for f in order]


def next_colour(s, p):
    """Start at white on the corner at p and go round anticlockwise: the next colour."""
    c = round_anticlockwise(s, p)
    return c[(c.index(WHITE) + 1) % 3]


DRF, DLF, ULF, URB, DLB = (corner(n) for n in ("DRF", "DLF", "ULF", "URB", "DLB"))
DOWN, FRONT = AXIS["D"], AXIS["F"]


def step1(s, log):
    for a in ROTATIONS:                                                 # any white corner at the bottom front right
        t = whole(s, a)
        if WHITE in piece_at(t, DRF):
            s = t
            break
    for k in range(3):
        s = turn_left(s)
        log.append("turn left")
        want = {WHITE, next_colour(s, DLF)}
        where = [p for p in CORNERS if want <= set(piece_at(s, p)) and p != DLF]
        assert len(where) == 1
        p = where[0]
        if p == DLB:                                                    # second corner only: it is behind
            assert k == 0
            s = whole(run("URF", whole(s, HALF_ROUND)), HALF_ROUND)
            log += ["half round", "Right up", "half round"]
            p = [q for q in CORNERS if want <= set(piece_at(s, q)) and q != DLF][0]
        if p == ULF:
            s = run("URF'", s)
            log.append("Right down")
        elif p == URB:
            s = run("URF", s)
            log.append("Right up")
        else:
            assert p == DRF, cname(p)                                   # there already: skip
    return s


HALF_ROUND = lambda v: (-v[0], v[1], -v[2])                             # noqa: E731


def _rotations():
    out, seen = [], set()
    gens = [lambda v: (-v[2], v[1], v[0]), lambda v: (v[0], -v[2], v[1])]
    frontier = [lambda v: v]
    while frontier:
        f = frontier.pop()
        key = tuple(f(c) for c in CORNERS)
        if key in seen:
            continue
        seen.add(key)
        out.append(f)
        frontier += [(lambda f, g: (lambda v: g(f(v))))(f, g) for g in gens]
    assert len(out) == 24
    return out


ROTATIONS = _rotations()


def home_or_none(s):
    """The puzzle held so that every corner is at the place of its name; None when they aren't all in place."""
    return next((t for t in (whole(s, r) for r in ROTATIONS) if all(piece_at(t, c) == cname(c) for c in CORNERS)), None)


def check_white_then_yellow():
    """Step 1's rule on every arrangement that the turns can make of the 8 corners (twists move no corner to another place): when the
    four corners of one side, white or any other, sit round one side of the puzzle as they should, the other four are in place too.
    -> (how many arrangements, how many of them, held in any way, have the four white corners right)."""
    at = {c: i for i, c in enumerate(CORNERS)}
    turns = [[at[rot(a, c)] if dot(c, a) > 0 else at[c] for c in CORNERS] for a in CORNERS]       # where each place goes
    start = tuple(range(8))
    seen, todo = {start}, [start]
    while todo:
        p = todo.pop()
        for t in turns:
            q = [0] * 8
            for i, k in enumerate(p):
                q[t[i]] = k
            q = tuple(q)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    holds = [[at[r(c)] for c in CORNERS] for r in ROTATIONS]
    white = 0
    for p in seen:
        for side in AXIS.values():
            four = [at[c] for c in CORNERS if dot(c, side) > 0]
            for h in holds:                                                  # the puzzle held so: piece k is right when it is at h[k]
                if all(p[h[k]] == k for k in four):
                    assert all(p[h[k]] == k for k in range(8)), "four corners of a side are right, the other four are not"
                    white += FACE[side] == WHITE
    return len(seen), white


def corners_placed(s):
    """All 8 corners in their places relative to each other (each may be turned where it sits)."""
    return any(all(piece_at(whole(s, a), p) == cname(p) for p in CORNERS) for a in ROTATIONS)


def faces_agree(s):
    """What the reader looks at before Step 1: every face has one colour that all 4 of its corners have."""
    for f in AXIS.values():
        have = [set(piece_at(s, c)) for c in CORNERS if dot(c, f) > 0]
        if not set.intersection(*have):
            return False
    return True


def check_step1_look_first(n=3000, seed=5):
    """The sentence before Step 1: when every face has one colour all its 4 corners have, all 8 corners are in place
    (and the other way round). Returns how many of n scrambles had them in place already."""
    import random
    rng = random.Random(seed)
    placed = 0
    for _ in range(n):
        s = START
        for _ in range(40):
            s = run(cname(rng.choice(CORNERS)) + rng.choice(("", "'")), s)
            if rng.random() < 0.3:
                s = run(cname(rng.choice(CORNERS)).lower() + rng.choice(("", "'")), s)
        s = whole(s, rng.choice(ROTATIONS))
        assert faces_agree(s) == corners_placed(s)
        placed += corners_placed(s)
    assert placed > 0
    return placed


def check_step1(n=2000, seed=3, clockwise=False):
    """Step 1 on n scrambles (turns and twists, any hold): all 8 corners in place. Returns the most Right turns.
    clockwise=True reads the corner the wrong way round, which must fail (the page must say anticlockwise)."""
    import random
    global next_colour
    rng = random.Random(seed)
    lens, keep = [], next_colour
    if clockwise:
        next_colour = lambda s, p: round_anticlockwise(s, p)[(round_anticlockwise(s, p).index(WHITE) - 1) % 3]  # noqa
    try:
        for _ in range(n):
            s = START
            for _ in range(40):
                s = run(cname(rng.choice(CORNERS)) + rng.choice(("", "'")), s)
                if rng.random() < 0.3:
                    s = run(cname(rng.choice(CORNERS)).lower() + rng.choice(("", "'")), s)
            s = whole(s, rng.choice(ROTATIONS))
            log = []
            try:
                s = step1(s, log)
            except AssertionError:
                if clockwise:
                    lens.append(None)
                    continue
                raise
            ok = corners_placed(s)
            if clockwise:
                lens.append(ok or None)
                continue
            assert ok
            lens.append(sum(m.startswith("Right") for m in log))
    finally:
        next_colour = keep
    return max(x for x in lens if x) if not clockwise else sum(1 for x in lens if x)


# ---- The letters (2026-12-29, #217): how the page writes the moves -----------------------------------------------
# A letter is a corner place, as the reader holds the puzzle (front star facing you, one arm up). A capital is a turn, a
# small letter a twist; plain is one click clockwise as you look straight at that corner, ' one click anticlockwise.
LETTERS = {"R": "URF", "L": "ULF", "B": "URB", "l": "ulf", "d": "drf"}
# Where each turn sends the stars, in the words of the page's table: {place: place}.
LETTER_STARS = {"R": "F U R", "R'": "U F R", "L": "U F L", "L'": "F U L", "B": "R U B", "B'": "U R B"}
STARS_IN_LETTERS = "R' L R L'"                             # then the whole puzzle half way round, then the same four again
# Step 3 in letters, all in one hold: source corner l (top front left), target corner d (bottom front right), the front
# star between them, turning corner B (top back right). {leaf place after: the place that leaf came from}.
GET_READY = "l d"                                          # Step 3's example of points 1 and 2, before B l' B'
LETTER_LEAVES = {
    "B l' B'": {"DRF.R": "ULF.F", "ULF.F": "ULF.L", "ULF.L": "DRF.R"},        # the leaf waits in the front star's gap
    "B l B'": {"DRF.R": "ULF.L", "ULF.L": "ULF.F", "ULF.F": "DRF.R"},         # the leaf waits in the left star's gap
    "B' l' B": {"DLB.B": "ULF.F", "ULF.F": "ULF.L", "ULF.L": "DLB.B"},        # the far corner, bottom back left
    "B' l B": {"DLB.B": "ULF.L", "ULF.L": "ULF.F", "ULF.F": "DLB.B"},
    "B d B'": {"DRF.F": "DRF.D", "DRF.D": "DLB.B", "DLB.B": "DRF.F"},         # a leaf at its own corner, in the wrong place
    "B d' B'": {"DRF.F": "DLB.B", "DRF.D": "DRF.F", "DLB.B": "DRF.D"},
    "B l B' l B l B'": {"ULF.F": "ULF.L", "ULF.L": "ULF.U", "ULF.U": "ULF.F"},      # one corner's three leaves, one place round
    "B l' B' l' B l' B'": {"ULF.F": "ULF.U", "ULF.U": "ULF.L", "ULF.L": "ULF.F"},
}
# The letters since 31 December 2026 (Boaz: "Because we use f let's maintain also F, and replace T with B"): B is now the top back LEFT
# corner, F and f the bottom front left one, r the small letter of R; l and d are gone. The page still has the letters above.
LETTERS_NEW = {"R": "URF", "L": "ULF", "B": "ULB", "F": "DLF", "r": "urf", "f": "dlf"}
LEAVES_NEW = {
    "B' r B": {"DLF.L": "URF.F", "URF.R": "DLF.L", "URF.F": "URF.R"},                    # a leaf from Right to Front, or a wrong one back to Right
    "B' r B r B' r B": {"URF.U": "URF.R", "URF.R": "URF.F", "URF.F": "URF.U"},           # the very end: Right's own three leaves, one place round
    "B' r' B r' B' r' B": {"URF.U": "URF.F", "URF.F": "URF.R", "URF.R": "URF.U"},
}
# The side colours round white, seen from above with white at the bottom, going round anticlockwise (Step 1).
RING = ("L", "D", "R", "U")                                 # blue, red, green, orange on Boaz's puzzle


def spelled(letters):
    """A sequence of the page in the model's names: "R' L" -> "URF' ULF"."""
    return " ".join(LETTERS[m.rstrip("'")] + ("'" if m.endswith("'") else "") for m in letters.split())


# The whole puzzle: y a quarter round the up-down line, clockwise from above, so that the front goes to the left; y2 twice that.
WHOLE = {"y": lambda v: (-v[2], v[1], v[0]), "y2": HALF_ROUND}


def play(letters, s=START):
    """A sequence of the page, also with y and y2: the puzzle as the reader then holds it."""
    for m in letters.split():
        s = whole(s, WHOLE[m]) if m in WHOLE else run(spelled(m), s)
    return s


STAR_RUN = "R' L R L' y2 R' L R L' y2"                     # the star moves of Step 2: the same five twice; the hold at the end is that of the start


def star_places(s):
    """{side: the side its star belongs to}, as the reader holds the puzzle: every side by the place of the letter."""
    return {f: s[(AXIS[f], AXIS[f])].split()[1] for f in AXIS}


FIRST_STAR = "B"                                            # white: the star to begin with when none is in place


def star_next(st, first=None):
    """Step 2 as the page tells it (Boaz, 2026-12-30), for the stars st = {side: home of the star there} and the star the reader began
    with: (case, [(top, back)] the holds the page allows, the stars that are safe there at the left, the right and the bottom).
    1. A first star in place; none: bring white home. 2. Its opposite, the first one at the bottom. 3. The last four, those two at the
    left and right: one of them in place goes to the bottom; none: the star moves once in any such hold."""
    if all(a == b for a, b in st.items()):
        return "done", [], ()
    at = {star: side for side, star in st.items()}
    if first is None:
        assert not any(a == b for a, b in st.items()), "a star is in place: begin with it"
        w = FIRST_STAR
        if at[w] == OPP[w]:                                  # white in front, its home at the back
            return "white opposite", [(t, w) for t in AXIS if t not in (w, OPP[w])], ()
        return "white", [(w, at[w])], ()
    assert st[first] == first
    second = OPP[first]
    if st[second] != second:
        return "opposite star", [(second, at[second])], (first,)
    four = [f for f in AXIS if f not in (first, second)]
    placed = [f for f in four if st[f] == f]
    if not placed:
        return "none of four", [(t, b) for t in four for b in four if b not in (t, OPP[t])], (first, second)
    assert len(placed) == 1, "two or three of the last four are never in place"
    return "one of four", [(t, b) for t in four for b in four if OPP[t] == placed[0] and st[b] == t], (first, second, placed[0])


def star_arrangements():
    """All 360 arrangements of the stars that runs can make, {key: st}."""
    key = lambda st: "".join(st[f] for f in "UDFBLR")                        # noqa: E731
    home = {f: f for f in AXIS}
    seen, todo = {key(home): home}, [home]
    while todo:
        st = todo.pop()
        for n in (cyc(st, t, b) for t in AXIS for b in AXIS if b not in (t, OPP[t])):
            if key(n) not in seen:
                seen[key(n)] = n
                todo.append(n)
    assert len(seen) == 360
    return seen


def check_star_rule():
    """The rule of Step 2 on all 360 arrangements, with every choice the reader can make. How often the star moves: at most, by part."""
    most = {}

    def solve(st, first, n):
        case, holds, safe = star_next(st, first)
        if case == "done":
            most["all"] = max(most.get("all", 0), sum(n.values()))
            return
        assert holds and all(not {h[0], h[1], OPP[h[1]]} & set(safe) for h in holds), "a safe star would move"
        part = {"white": "first", "white opposite": "first", "opposite star": "second"}.get(case, "last")
        n = dict(n, **{part: n.get(part, 0) + 1})
        most[part] = max(most.get(part, 0), n[part])
        for t, b in holds:
            after = cyc(st, t, b)
            if part == "first":
                assert after[FIRST_STAR] == FIRST_STAR
            elif part == "second":
                assert after[first] == first and after[OPP[first]] == OPP[first]
            elif case == "none of four":
                assert sum(after[f] == f for f in AXIS) == 3               # the two at the sides, and exactly one more
            else:
                assert all(k == v for k, v in after.items())
            solve(after, first or FIRST_STAR, n)

    for st in star_arrangements().values():
        for first in [f for f in AXIS if st[f] == f] or [None]:
            solve(st, first, {})
    return most


STAR_DEMO = (("U", "B"), ("L", "B"))                       # the star moves, move by move: the orange star at the back, its home on top
# The page's example of Step 2 from start to end, [(top, back)]: white, yellow, and twice the last four. White goes from the top to the
# bottom, then to the left; each time as little is turned as can be.
STAR_STORY = (("B", "L"), ("F", "L"), ("D", "L"), ("U", "L"))
STAR_WHITE = (("U", "B"), ("U", "R"), ("F", "U"))          # white just opposite its own face, and no star in place


def star_example(holds):
    """[(before, after, top, back)] for the star moves in these holds, made backwards from the solved puzzle."""
    undo = " ".join(m[:-1] if m.endswith("'") else m + "'" for m in reversed(STAR_ALG.split()))
    after, out = START, []
    for top, back in holds[::-1]:
        before = run(in_hold(undo, top, back), after)
        out.insert(0, (before, after, top, back))
        after = before
    return out


def left_of(top, back):
    """The side at the left in this hold."""
    return FACE[tuple(-x for x in cross(AXIS[top], AXIS[OPP[back]]))]


def check_star_example():
    ex, cases, first = star_example(STAR_STORY), [], None
    for before, after, top, back in ex:
        st = star_places(before)
        case, holds, safe = star_next(st, first)
        assert (top, back) in holds and st[back] == top, (case, holds)          # each time the star at the back comes home
        assert run(in_hold(STAR_ALG, top, back), before) == after and star_places(after)[top] == top
        cases.append(case)
        first = FIRST_STAR
    assert cases == ["white", "opposite star", "none of four", "one of four"] and ex[-1][1] == START
    assert all(a[1] == b[0] for a, b in zip(ex, ex[1:]))
    assert left_of(*STAR_STORY[2]) == "B" and left_of(*STAR_STORY[3]) == "F"       # the last hold: half way round first
    before, after, top, back = star_example(STAR_WHITE)[0]
    case, holds, _ = star_next(star_places(before))
    assert case == "white opposite" and (top, back) in holds and star_places(after)["B"] == "B"
    before, after, top, back = star_example(STAR_DEMO)[0]
    assert star_places(before)[back] == top == star_places(after)[top]
    assert play(STAR_RUN) == run(STAR_ALG)                                   # the star moves end in the hold they began with


def step1_chain():
    """The example of Step 1 as the page shows it: [(state, next move or None)], from the first corner in its place at Down to all four."""
    s, out = whole(step1_example()[0][0], lambda v: (v[2], v[1], -v[0])), []
    for m in STEP1_MOVES.split():
        out.append((s, m))
        s = play(m, s)
    assert s == step1_example()[-1][1]
    return out + [(s, None)]


def white_down():
    """The solved puzzle with white at the bottom, red in front, green on the right: as Step 1 holds it."""
    return whole(START, lambda v: (v[0], v[2], -v[1]))


STEP1_EXAMPLE = (("R'", "ULF"), ("R", "URB"), ("R'", "ULF"))      # the second, third and fourth white corner: its move, and where it is before


STEP1_MOVES = "y R' y R y R'"                              # the same, with the quarter turn of the whole puzzle before each


def step1_example():
    """The page's example of Step 1, [(before, after, move, place)] for the second, third and fourth corner. Before each the
    corner just done is at the bottom front left. Made backwards from the solved corners, so all come in with white down."""
    left = lambda v: (-v[2], v[1], v[0])                     # the whole puzzle a quarter: bottom front right -> front left  # noqa
    back = lambda v: (v[2], v[1], -v[0])                     # noqa
    after, out = whole(whole(white_down(), left), left), []
    for m, place in STEP1_EXAMPLE[::-1]:
        before = run(spelled(m[0] if m.endswith("'") else m + "'"), after)
        out.insert(0, (before, after, m, place))
        after = whole(before, back)
    return out


STEP1_HIDDEN = "y2 R y2 R"                                  # corner 2 is at the bottom back left: up to the top, then down as always


def step1_hidden():
    """Step 1's special case as a chain, as step1_chain: corner 1 at the bottom front left, corner 2 at the bottom back left."""
    s = step1_example()[0][1]                                # 1 and 2 side by side
    for m in ("R'", "y2", "R'", "y2"):                      # the undo, last move first
        s = play(m, s)
    out = []
    for m in STEP1_HIDDEN.split():
        out.append((s, m))
        s = play(m, s)
    return out + [(s, None)]


def check_step1_hidden():
    solved, chain = white_down(), step1_hidden()
    one, two = (piece_at(solved, corner(c)) for c in ("DLF", "DRF"))
    assert [(piece_at(chain[0][0], corner(a)), piece_at(chain[0][0], corner(b))) for a, b in (("DLF", "DLB"),)] == [(one, two)]
    where = [next(cname(c) for c in CORNERS if piece_at(s, c) == two) for s, _ in chain]
    assert [corner(w) for w in where] == [corner(w) for w in ("DLB", "DRF", "ULF", "URB", "DRF")], where
    assert piece_at(chain[-1][0], corner("DLF")) == one


def check_step1_example():
    """Forwards, as the reader does it: turn the whole puzzle left, the simple cube says which corner comes next (the
    neighbour at the right of the corner just done), it is where the page says, and the move brings it beside the last one."""
    left = lambda v: (-v[2], v[1], v[0])                     # noqa
    names = ("DRF", "DRB", "DLB", "DLF")                     # round the bottom, anticlockwise from above
    done = white_down()
    order = [piece_at(done, corner(n)) for n in ("DLF",) + names[:3]]                                     # the first is white-blue-red
    ex = step1_example()
    s = ex[0][0]
    for k, (before, after, m, place) in enumerate(ex):
        assert s == before
        assert [piece_at(s, corner(n)) for n in ("DLF", "DLB", "DRB")[:k + 1]] == order[k::-1]              # those done, the last one in front
        assert piece_at(s, corner(place)) == order[k + 1]
        s = run(spelled(m), s)
        assert s == after and piece_at(s, DRF) == order[k + 1]
        assert all(s[(corner(n), DOWN)].split(".")[1] == WHITE for n in ("DLF", "DLB", "DRB")[:k + 1] + ("DRF",))
        s = whole(s, left)
    assert corners_placed(s)


def check_letters():
    for m, way in LETTER_STARS.items():
        a, b, c = way.split()
        assert star_moves(run(spelled(m))) == {a: b, b: c, c: a}, m
    four, y2 = spelled(STARS_IN_LETTERS), HALF_ROUND
    assert whole(run(four, whole(run(four), y2)), y2) == run(STAR_ALG)              # half way round between the two fours
    assert star_moves(run(four)) == {"F": "U", "U": "F", "L": "R", "R": "L"}
    assert [f for f in "FLRB" if star_places(play("y"))[f] == {"F": "R", "L": "F", "B": "L", "R": "B"}[f]] == list("FLRB")      # y: front to the left
    assert play("y y") == play("y2") and star_places(play("y2"))["F"] == "B"
    for seq, want in LETTER_LEAVES.items():
        s = run(spelled(seq))
        assert leaf_moves(s) == want, (seq, leaf_moves(s))
        assert all(p[0] == corner(LETTERS["l" if "l" in seq else "d"]) for p in moved(s) if p[0] != "leaf"), seq
    # The short elevator, as the page says it: the leaf waits in the right star's gap; its right place is in the front star's
    # gap (B d B') or in the bottom star's (B d' B').
    for seq, f in (("B d B'", "F"), ("B d' B'", "D")):
        s = run(spelled(seq))
        assert s[(DRF, AXIS["R"])] == START[(DRF, AXIS[f])] and s[("leaf", DRF, AXIS["R"])] == START[("leaf", DRF, AXIS["R"])]


def spelled_new(letters):
    return " ".join(LETTERS_NEW[m.rstrip("'")] + ("'" if m.endswith("'") else "") for m in letters.split())


def leaves_done(s, c):
    """Has the corner at place c its own three leaves, each in its right place, however it is twisted?"""
    return all(s[("leaf", c, f)][5:] == s[(c, f)][7:] for f in faces_of(c))


def step3_new(s, seen=None, pick=random.choice):
    """Step 3 as Boaz wants it (30 December 2026, "3 target 2 source", "rotate only 5"): every leaf goes from Right to Front with
    B' r B, a wrong leaf at its own corner first to Right with the same three, corners in the wrong order wait for the very end.
    First the four bottom corners, then the last four. Gives the solved puzzle back and how many sequences it took."""
    right_, front, seen, n = corner("URF"), corner("DLF"), seen if seen is not None else set(), 0
    do = lambda m: run(spelled_new(m), s)                    # noqa: E731
    at = lambda leaf: next(q for q in s if q[0] == "leaf" and s[q] == "leaf " + leaf)      # noqa: E731
    place = lambda p: next(c for c in CORNERS if piece_at(s, c) == p)                          # noqa: E731
    wrong = lambda c: [f for f in faces_of(c) if s[("leaf", c, f)][5:] != s[(c, f)][7:]]       # noqa: E731
    mine = lambda c: {s[(c, f)][7:] for f in faces_of(c)}                                      # noqa: E731
    waits = lambda c: len(wrong(c)) == 3 and {s[("leaf", c, f)][5:] for f in faces_of(c)} == mine(c)      # noqa: E731   one place round
    bottom = {piece_at(s, c) for c in CORNERS if c[1] < 0}
    for group in (bottom, {piece_at(s, c) for c in CORNERS} - bottom):
        while True:
            todo = [p for p in sorted(group) if wrong(place(p)) and not waits(place(p))]
            if not todo:
                break
            me = pick(todo)
            s = pick([t for t in (whole(s, q) for q in ROTATIONS) if piece_at(t, front) == me])
            while wrong(front) and not waits(front):
                n += 1
                assert n < 80
                done = {piece_at(s, c) for c in CORNERS if leaves_done(s, c)}
                away = [f for f in wrong(front) if at(s[(front, f)][7:])[1] != front]
                if away:                                     # a leaf that belongs here waits at another corner
                    leaf = s[(front, pick(away))][7:]
                    q = at(leaf)[1]
                    assert dot(q, front) == -1, "the leaf waits at no diagonal corner"
                    if q != right_:
                        seen.add("3 round Front")
                        s = next(t for t in (whole(s, k) for k in ROTATIONS if k(front) == front) if next(x for x in t if x[0] == "leaf" and t[x] == "leaf " + leaf)[1] == right_)
                    if at(leaf)[2] != AXIS["F"]:
                        seen.add("3 source twist")
                        s = next(t for t in (do("r"), do("r'")) if t[("leaf", right_, AXIS["F"])] == "leaf " + leaf)
                    if s[(front, AXIS["L"])][7:] != leaf:
                        seen.add("3 target twist")
                        s = next(t for t in (do("f"), do("f'")) if t[(front, AXIS["L"])][7:] == leaf)
                    seen.add("3 fetch")
                    keep = [s[("leaf", front, f)] for f in faces_of(front) if f != AXIS["L"]]
                    s = do("B' r B")
                    assert s[("leaf", front, AXIS["L"])] == "leaf " + leaf and keep == [s[("leaf", front, f)] for f in faces_of(front) if f != AXIS["L"]]
                else:                                        # all three are here, but two are swapped: one of them goes to Right first
                    seen.add("3 two swapped")
                    assert len(wrong(front)) == 2
                    free = [t for t in (whole(s, k) for k in ROTATIONS if k(front) == front) if not leaves_done(t, right_)]
                    assert free, "no unfinished corner to work with"
                    s = pick(free)
                    leaf = s[("leaf", front, pick(wrong(front)))]
                    while s[("leaf", front, AXIS["L"])] != leaf:
                        s = do("f")
                    s = do("B' r B")
                    assert at(leaf[5:])[1] == right_
                assert done <= {piece_at(s, c) for c in CORNERS if leaves_done(s, c)}, "a finished corner was mixed up"
    for me in sorted(piece_at(s, c) for c in CORNERS if not leaves_done(s, c)):
        assert waits(place(me))
        s = next(t for t in (whole(s, q) for q in ROTATIONS) if piece_at(t, right_) == me)
        before, n = s, n + 1
        ways = [m for m in ("B' r B r B' r B", "B' r' B r' B' r' B") if leaves_done(run(spelled_new(m), before), right_)]
        assert len(ways) == 1
        seen.add("3 last clockwise twists" if "'" not in ways[0].split()[1] else "3 last anticlockwise twists")
        s = do(ways[0])
        assert all(s[q] == v for q, v in before.items() if q[0] != right_ and q[1] != right_)
    assert all(leaves_done(s, c) for c in CORNERS)
    return s, n


def check_step3_new(n=400, seed=11):
    """The sequences in the new letters, and whole puzzles solved with these rules alone."""
    for seq, want in LEAVES_NEW.items():
        s = run(spelled_new(seq))
        assert leaf_moves(s) == want, (seq, leaf_moves(s))
        assert all(p[0] == corner("URF") for p in moved(s) if p[0] != "leaf"), seq
    state, most, seen = random.getstate(), 0, set()
    random.seed(seed)
    small = [cname(c).lower() for c in CORNERS]
    for _ in range(n):                                       # the corners and stars in place, the leaves mixed as only elevators and twists can
        s = START
        for _ in range(30):
            top, back = random.choice([(t, b) for t in AXIS for b in AXIS if b not in (t, OPP[t])])
            s = run(random.choice(small) + " " + in_hold("ULB' urf ULB", top, back), s)
        s, k = step3_new(s, seen)
        most = max(most, k)
    random.setstate(state)
    return most, sorted(seen)


def check_ring():
    """Step 1's introduction: with white at the bottom the side colours always come in the order RING, anticlockwise seen
    from above, and each white corner, however it is twisted, has white and, anticlockwise from white as you look at the
    corner, the later of its two ring colours: so the next corner is the one with white and that colour."""
    held = whole(START, lambda v: (v[0], v[2], -v[1]))
    assert held[(DOWN, DOWN)] == "star " + WHITE
    sides = [held[(AXIS[f], AXIS[f])].split()[1] for f in "FRBL"]                       # anticlockwise from above
    k = sides.index(RING[0])
    assert tuple(sides[k:] + sides[:k]) == RING
    for i, name in enumerate(("DRF", "DRB", "DLB", "DLF")):
        for clicks in range(3):
            s = run(" ".join([name.lower()] * clicks), held)
            assert set(piece_at(s, corner(name))) == {WHITE, sides[i], sides[(i + 1) % 4]}
            assert next_colour(s, corner(name)) == sides[(i + 1) % 4]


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
    print(f"ok  stars rule (keep home stars on left, right, bottom; bring one more home): works for all 360")
    print(f"    arrangements, stuck only with three wrong stars at a corner, never more than {worst} runs")
    check_star_halves()
    print("ok  star algorithm: each four swaps front/top and left/right with every corner in place; left first works too")
    check_turn_cut()
    print("ok  a turn moves the corner, the 3 stars around it with their 12 leaves and the 3 corners next to it;")
    print("    the 3 diagonal corners stay and each loses one leaf; the far corner and far stars stay")
    check_leaves()
    check_elevator_ring()
    print("ok  one elevator moves three leaves in a ring: sent leaf -> target, target's wrong leaf -> the gap leaf's place, gap leaf -> the sent leaf's place")
    check_letters()
    most, seen = check_step3_new(100)
    print(f"ok  the letters of 31 December (R L B F, r f; B is the top back left corner): {', '.join(LEAVES_NEW)} move the leaves as written")
    print(f"ok  the new Step 3 (every leaf from Right to Front): 100 mixed puzzles solved with its rules alone, at most {most} sequences; met: {len(seen)} cases")
    print("ok  the letters R L B l d: where each turn sends the stars, and every sequence of the page written with them")
    check_ring()
    print("ok  Step 1's introduction: round white the side colours always come in one order, and a white corner names the next")
    most = check_star_rule()
    assert most == {"first": 1, "second": 1, "last": 2, "all": 4}, most
    print("ok  Step 2's rule (a first star, its opposite, the last four): all 360 arrangements, whatever the reader chooses; the star moves")
    print("    at most once, once and twice; a safe star never moves; of the last four 0, 1 or 4 are in place, never 2 or 3")
    check_star_example()
    step1_chain()
    check_step1_hidden()
    print("ok  Step 2's example, Step 1's hidden corner 2 (y2 R y2 R), and Step 1's as one chain of moves with y")
    check_step1_example()
    print("ok  Step 1's example: three corners, one after the other, each found and brought in as the page shows it")
    n, white = check_white_then_yellow()
    print(f"ok  Step 1: whenever the four corners of one side are right, the other four are too: true for all {n} arrangements the")
    print(f"    turns can make of the corners ({white} of them have the four white corners right)")
    check_corners_from_skewb()
    same = check_star_face()
    print(f"ok  a star's face: the 4 corners around a face have exactly one colour in common, that face's, however")
    print(f"    they are turned where they sit (2000 random twists of the corners; all 4 showed it on {same} of 12000 faces)")
    most = check_step1()
    look = check_step1_look_first()
    print(f"ok  before Step 1: every face has one colour all its 4 corners have <=> all 8 corners in place")
    print(f"    ({look} of 3000 scrambles had them in place already)")
    wrong = check_step1(500, 4, clockwise=True)
    assert wrong == 0, wrong
    print(f"ok  Step 1: a white corner at the bottom front right; then 3 times: turn left, start at white on the corner")
    print(f"    you just did and go round anticlockwise: the corner with white and the next colour comes down (Right")
    print(f"    down / Right up), nothing twisted by hand. All 8 corners in place on 2000 scrambles with twists, at most")
    print(f"    {most} Right turns; read clockwise it places them on none of 500")
    print("ok  corners: Step 1 of the Skewb page (white star at the bottom) puts all 8 corners in place, 2000 scrambles with twists")


if __name__ == "__main__":
    main()
