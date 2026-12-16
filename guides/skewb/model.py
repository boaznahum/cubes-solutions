"""Computer model of the Skewb, used to check every sequence on the page.

The puzzle: 8 corners and 6 centres. Each turn goes round one corner: that
corner, the 3 corners next to it and the 3 centres around it (half the
puzzle) turn a third of a turn (120 deg). Three turns the same way = no turn.

Geometry: the puzzle is centred at the origin, faces at x, y, z = +-1,
x = right, y = up, z = towards you (front). Corners at (+-1, +-1, +-1).
A sticker place is (piece position, face normal); a centre's place is
(face, face). A state maps each place to the colour on it, written as the
home face of that colour (so the solved state maps each place to its face).

Colours (by home face), as on the site's 3x3 pages: U yellow, D white,
F blue, B green, R red, L orange.

Moves, as the page names them (for the hold the page gives):
  R   the top front right corner turns clockwise, seen from outside that corner
  L   the top front left corner, the same way
  FR, FL, BR   bottom corners (Step 1, white on top): front right, front left,
      back right
  '   the other way
  y   the whole puzzle turned a quarter like the top face clockwise
      (the front goes to the left); y' the other way, y2 half round
  flip   the whole puzzle turned over: top and bottom swap, front stays front

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import random
from itertools import product

CORNERS = list(product((-1, 1), repeat=3))
FACES = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
U, D, F, B, R_, L_ = (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0)
FACE_NAME = {R_: "R", L_: "L", U: "U", D: "D", F: "F", B: "B"}
COLOUR = {U: "yellow", D: "white", F: "blue", B: "green", R_: "red", L_: "orange"}

URF, ULF, URB, ULB = (1, 1, 1), (-1, 1, 1), (1, 1, -1), (-1, 1, -1)
DRF, DLF, DRB, DLB = (1, -1, 1), (-1, -1, 1), (1, -1, -1), (-1, -1, -1)
TOP = [URF, ULF, URB, ULB]
BOTTOM = [DRF, DLF, DRB, DLB]
MOVES = {"R": URF, "L": ULF, "FR": DRF, "FL": DLF, "BR": DRB}


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def rot(a, v):
    """Turn v 120 deg clockwise about corner axis a, seen from outside the corner
    (the same rule as the Polaris Cube model, which was checked on a real puzzle)."""
    w = cross(a, v)
    d = dot(a, v)
    out = tuple(-x - y + d * z for x, y, z in zip(v, w, a))
    return tuple(x // 2 for x in out)


def faces_of(c):
    return [tuple(c[j] if j == i else 0 for j in range(3)) for i in range(3)]


PLACES = [(c, n) for c in CORNERS for n in faces_of(c)] + [(f, f) for f in FACES]
SOLVED = {p: p[1] for p in PLACES}


def cname(c):
    """(1, 1, 1) -> 'URF' (always U/D, then R/L, then F/B)."""
    return ("U" if c[1] > 0 else "D") + ("R" if c[0] > 0 else "L") + ("F" if c[2] > 0 else "B")


def turn(st, a, times=1):
    """Turn the half of the puzzle on corner a's side, `times` thirds clockwise."""
    for _ in range(times % 3):
        st = {((rot(a, p), rot(a, n)) if dot(p, a) > 0 else (p, n)): col for (p, n), col in st.items()}
    return st


def ry(v):
    """The whole puzzle turned like the top face clockwise: front -> left."""
    x, y, z = v
    return (-z, y, x)


def rflip(v):
    """The whole puzzle turned over about the front-back axis: top <-> bottom, right <-> left."""
    x, y, z = v
    return (-x, -y, z)


def whole(st, f):
    return {(f(p), f(n)): col for (p, n), col in st.items()}


def move(st, mv):
    name, suf = (mv[:-1], mv[-1]) if mv[-1] in "'2" else (mv, "")
    times = {"": 1, "'": 2, "2": 2}[suf]
    if name == "y":
        for _ in range({"": 1, "'": 3, "2": 2}[suf]):
            st = whole(st, ry)
        return st
    if name == "flip":
        return whole(st, rflip)
    assert suf != "2", mv
    return turn(st, MOVES[name], times)


def run(seq, st=None):
    st = dict(SOLVED) if st is None else dict(st)
    for mv in seq.split():
        st = move(st, mv)
    return st


def inverse(seq):
    out = []
    for mv in reversed(seq.split()):
        if mv.endswith("2"):
            out.append(mv)
        elif mv.endswith("'"):
            out.append(mv[:-1])
        elif mv == "flip":
            out.append(mv)
        else:
            out.append(mv + "'")
    return " ".join(out)


def is_solved(st):
    """Every face one colour (the way the puzzle is held doesn't matter)."""
    return all(len({st[p] for p in PLACES if p[1] == f}) == 1 for f in FACES)


def centre(st, f):
    return st[(f, f)]


def sticker(st, c, n):
    return st[(c, n)]


def corner_colours(st, c):
    return {n: st[(c, n)] for n in faces_of(c)}


def facing(st, c, colour):
    """The face the given colour of corner c looks at (None if c has no such colour)."""
    for n in faces_of(c):
        if st[(c, n)] == colour:
            return n
    return None


SLEDGE = "R' L R L'"
HEDGE = "L R' L' R"
CYCLE = f"{SLEDGE} y2 {SLEDGE} y2"                       # Step 3a: back centre -> top -> front -> back
SIDES = f"{SLEDGE} y' {SLEDGE} y2 {SLEDGE} y' {HEDGE}"    # Step 3b: left -> front -> right -> left
SIDES_BACK = f"{SLEDGE} y {SLEDGE} y2 {SLEDGE} y {HEDGE}"     # Step 3b, the other way
HOLDS = ["", "y", "y2", "y'"]                             # turn the whole puzzle, top stays on top


def held(st, h):
    return run(h, st) if h else st


# ---------------------------------------------------------------- Step 1: the white layer
# Held white centre on top. The slot to fill is the top front right corner (URF).
# Each case: where the white corner is and which way its white sticker faces -> the moves.
INSERTS = [
    ("DRB", "B", "FR'"),
    ("DLF", "L", "FR"),
    ("DRB", "R", "BR FR' BR'"),
    ("DLF", "F", "FL' FR FL"),
    ("DRB", "D", "FR FL' FR FL"),
    ("DLF", "D", "FR' BR FR' BR'"),
]
TAKE_OUT = "FR"     # a white corner in the slot, but twisted or not fitting: this brings it down
NAMED = {cname(c): c for c in CORNERS}
FACE_BY_NAME = {v: k for k, v in FACE_NAME.items()}


def white_layer_slots(st):
    """Top corners with white up whose side colours agree with every white-up top neighbour.
    (Only used to check the result; the rule below keeps its own list of placed corners.)"""
    return [c for c in TOP if st[(c, U)] == D]


def fits(st, placed):
    """The slot URF has white up and its sides match the placed neighbours ULF (front) and URB (right),
    and the placed diagonal ULB (opposite colours on the far sides)."""
    if st[(URF, U)] != D:
        return False
    if ULF in placed and st[(ULF, F)] != st[(URF, F)]:
        return False
    if URB in placed and st[(URB, R_)] != st[(URF, R_)]:
        return False
    if ULB in placed:
        opp = {f: tuple(-x for x in f) for f in FACES}
        if st[(ULB, L_)] != opp[st[(URF, R_)]] or st[(ULB, B)] != opp[st[(URF, F)]]:
            return False
    return True


def turn_place(c, h):
    """Where the place c (in the old hold) is after the whole-puzzle turn h."""
    for mv in h.split():
        for _ in range({"y": 1, "y'": 3, "y2": 2}[mv]):
            c = ry(c)
    return c


def step1(st, log=None):
    """The page's Step 1 rule. st has the white centre on top. Returns the state with the white layer done."""
    placed = []                               # places (in the current hold) of the corners put in
    for _ in range(40):
        if len(placed) == 4:
            return st
        done = False
        for h in HOLDS:                       # try each slot at the front right
            t = held(st, h)
            pl = [turn_place(c, h) for c in placed]
            if URF in pl:
                continue
            for where, white, seq in INSERTS:
                c = NAMED[where]
                if st_white_facing(t, c) == FACE_BY_NAME[white]:
                    u = run(seq, t)
                    if fits(u, pl) and all(u[(p, n)] == t[(p, n)] for p in pl for n in faces_of(p)):
                        if log is not None:
                            log.append((h, where, white, seq))
                        st, placed, done = u, pl + [URF], True
                        break
            if done:
                break
        if done:
            continue
        # nothing goes in: a white corner sits in a free top slot (wrong or twisted). Take it out.
        for h in HOLDS:
            t = held(st, h)
            pl = [turn_place(c, h) for c in placed]
            if URF not in pl and st_white_facing(t, URF) is not None:
                if log is not None:
                    log.append((h, "URF", "out", TAKE_OUT))
                st, placed, done = run(TAKE_OUT, t), pl, True
                break
        assert done, "step 1 is stuck"
    raise AssertionError("step 1 did not finish")


def st_white_facing(st, c):
    return facing(st, c, D)


def white_layer_done(st):
    """White centre on top and its four corners, every side colour matching (as on a solved puzzle)."""
    if st[(U, U)] != D:
        return False
    if any(st[(c, U)] != D for c in TOP):
        return False
    return (st[(URF, F)] == st[(ULF, F)] and st[(URB, B)] == st[(ULB, B)]
            and st[(URF, R_)] == st[(URB, R_)] and st[(ULF, L_)] == st[(ULB, L_)])


# ---------------------------------------------------------------- Step 2: the top corners
# From here white is down (after the flip), yellow corners on top.

def yellow_up(st):
    return sum(1 for c in TOP if st[(c, U)] == U)


def step2(st, log=None):
    for _ in range(5):
        n = yellow_up(st)
        if n == 4:
            return st
        for h in HOLDS:
            t = held(st, h)
            if n == 0 and facing(t, URF, U) == R_ and facing(t, URB, U) == R_:
                break
            if n == 2 and facing(t, URF, U) == F:
                break
        else:
            raise AssertionError("no hold for step 2")
        if log is not None:
            log.append((h, n))
        st = run(SLEDGE, t)
    raise AssertionError("step 2 did not finish")


# ---------------------------------------------------------------- Step 3: the centres

def step3(st, log=None):
    if st[(U, U)] != U:                                   # 3a: yellow centre to the top
        h = next(h for h in HOLDS if held(st, h)[(B, B)] == U)
        st = run(CYCLE, held(st, h))
        if log is not None:
            log.append(("3a", h))
    for _ in range(3):                                    # 3b: the side centres
        right = [f for f in (F, R_, B, L_) if st[(f, f)] == f_colour(st, f)]
        if len(right) == 4:
            return st
        if right:
            h = next(h for h in HOLDS if held(st, h)[(B, B)] == f_colour(held(st, h), B))
            t = held(st, h)
            seq = SIDES if t[(F, F)] == f_colour(t, R_) else SIDES_BACK
        else:
            h, t, seq = "", st, SIDES
        if log is not None:
            log.append(("3b", h, seq == SIDES))
        st = run(seq, t)
    raise AssertionError("step 3 did not finish")


def f_colour(st, f):
    """The colour a side centre must have: the colour of the corners' stickers on that face."""
    cols = {st[(c, f)] for c in CORNERS if dot(c, f) > 0}
    assert len(cols) == 1, "corners not solved"
    return cols.pop()


def hold_white_on_top(st):
    """Turn the whole puzzle so the white centre is on top."""
    for f in (lambda v: v, rflip,
              lambda v: (v[0], -v[2], v[1]), lambda v: (v[0], v[2], -v[1]),
              lambda v: (-v[1], v[0], v[2]), lambda v: (v[1], -v[0], v[2])):
        t = whole(st, f)
        if t[(U, U)] == D:
            return t
    raise AssertionError


def scramble(rng, n=25):
    names = ["R", "L", "FR", "FL", "BR"]
    return " ".join(rng.choice(names) + rng.choice(["", "'"]) for _ in range(n))


def solve(st):
    """The whole page method; returns the final state and the state after each step."""
    st = hold_white_on_top(st)
    s1 = step1(st)
    s1f = run("flip", s1)
    s2 = step2(s1f)
    s3 = step3(s2)
    return s1, s2, s3


# ---------------------------------------------------------------- checks

LABELLED = {p: p for p in PLACES}          # each place labelled with itself, to see what moves
WHITE_TOP = run("flip")                    # the solved puzzle held white on top


def moved(seq):
    st = run(seq, LABELLED)
    return {p for p in PLACES if st[p] != p}


def all_bottom_solved_states():
    """Every state with the white layer done and held white down: 540 of them
    (sledgehammers and hedgeslammers from all four holds reach them all)."""
    from collections import deque
    gens = [(f"{h} {s} {inverse(h)}" if h else s) for s in (SLEDGE, HEDGE) for h in HOLDS]
    key = lambda s: tuple(sorted(s.items()))
    seen = {key(SOLVED): SOLVED}
    q = deque([SOLVED])
    while q:
        s = q.popleft()
        for g in gens:
            t = run(g, s)
            k = key(t)
            if k not in seen:
                seen[k] = t
                q.append(t)
    return list(seen.values())


CHECKS = []


def check(name):
    def deco(fn):
        CHECKS.append((name, fn))
        return fn
    return deco


@check("y turns the whole puzzle like the top face clockwise: the front goes to the left")
def _():
    st = run("y")
    assert st[(L_, L_)] == F and st[(F, F)] == R_


@check("Step 3b: with no side centre right, one side cycle (any hold) leaves exactly one right")
def _():
    for st in all_bottom_solved_states():
        st = step2(st)
        if st[(U, U)] != U:
            continue
        right = lambda s: [f for f in (F, R_, B, L_) if s[(f, f)] == f_colour(s, f)]
        if not right(st):
            assert len(right(run(SIDES, st))) == 1


@check("each turn done 3 times is no turn; it moves 4 corners and 3 centres (half the puzzle)")
def _():
    for mv in MOVES:
        assert run(f"{mv} {mv} {mv}") == SOLVED
        assert run(f"{mv} {mv}'") == SOLVED
        ps = {p for p, n in moved(mv)}
        assert sum(1 for p in ps if p in CORNERS) == 4 and sum(1 for p in ps if p in FACES) == 3


@check("R: the front goes up, the top goes right, the right goes to the front (arrows on the page)")
def _():
    st = run("R")
    assert st[(U, U)] == F and st[(R_, R_)] == U and st[(F, F)] == R_
    st = run("L")      # L: the front goes left, the left goes up, the top goes to the front
    assert st[(L_, L_)] == F and st[(U, U)] == L_ and st[(F, F)] == U


@check("Step 1: bottom turns never move the top centre, and each bottom turn moves only the top corner above it")
def _():
    for mv, above in (("FR", URF), ("FL", ULF), ("BR", URB)):
        ps = {p for p, n in moved(mv)}
        assert U not in ps and [c for c in TOP if c in ps] == [above]


@check("Step 1: each insert puts the corner in the front right slot, white up, and keeps the top centre and the other top corners")
def _():
    keep = {(c, n) for c in (ULF, URB, ULB) for n in faces_of(c)} | {(U, U)}
    for where, white, seq in INSERTS:
        assert not (moved(seq) & keep), seq
        case = run(inverse(seq), WHITE_TOP)
        c = NAMED[where]
        assert facing(case, c, D) == FACE_BY_NAME[white], (where, white)
        assert run(seq, case) == WHITE_TOP
    # taking a corner out: FR sends the slot's corner to the bottom
    assert {p for p, n in moved(TAKE_OUT)} & set(TOP) == {URF}


@check("Step 1 rule: 2000 random scrambles all end with the white layer done")
def _():
    rng = random.Random(1)
    for _ in range(2000):
        st = hold_white_on_top(run(scramble(rng)))
        assert white_layer_done(step1(st))


@check("sledgehammer R' L R L' keeps the bottom layer; it twists all 4 top corners and swaps 2 pairs of centres")
def _():
    st = run(SLEDGE)
    for p in PLACES:
        if p[0][1] == -1 and (p[0] in CORNERS or p[0] == D):
            assert st[p] == SOLVED[p]
    assert all(st[(c, U)] != U for c in TOP)
    assert st[(U, U)] == F and st[(F, F)] == U and st[(R_, R_)] == L_ and st[(L_, L_)] == R_
    assert is_solved(run(" ".join([SLEDGE] * 6)))


@check("Step 2: the top corners are always in their places; 0, 2 or 4 show yellow on top; the 2 are diagonal")
def _():
    for st in all_bottom_solved_states():
        for c in TOP:
            assert {st[(c, n)] for n in faces_of(c)} == {SOLVED[(c, n)] for n in faces_of(c)}
        n = yellow_up(st)
        assert n in (0, 2, 4)
        if n == 2:
            ups = [c for c in TOP if st[(c, U)] == U]
            assert dot(ups[0], ups[1]) == -1           # diagonal: (1,1,1) and (-1,1,-1)


@check("Step 2 rule: from every case, at most 2 sledgehammers; the first one in the two-up case leaves none up")
def _():
    for st in all_bottom_solved_states():
        log = []
        out = step2(st, log)
        assert yellow_up(out) == 4 and len(log) <= 2
        if log and log[0][1] == 2:
            assert log[1][1] == 0


@check("centre cycle (sledgehammer, y2, sledgehammer): back -> top -> front -> back; corners stay")
def _():
    st = run(CYCLE)
    assert st[(U, U)] == B and st[(F, F)] == U and st[(B, B)] == F
    assert st[(R_, R_)] == R_ and st[(L_, L_)] == L_
    assert all(st[p] == SOLVED[p] for p in PLACES if p[0] in CORNERS)


@check("side cycle: left -> front -> right -> left (the other version: right -> front -> left); top, back, corners stay")
def _():
    st = run(SIDES)
    assert st[(F, F)] == L_ and st[(R_, R_)] == F and st[(L_, L_)] == R_
    st2 = run(SIDES_BACK)
    assert st2[(F, F)] == R_ and st2[(L_, L_)] == F and st2[(R_, R_)] == L_
    for s in (st, st2):
        assert s[(U, U)] == U and s[(B, B)] == B
        assert all(s[p] == SOLVED[p] for p in PLACES if p[0] in CORNERS)
    assert run(f"{SIDES} {SIDES}") == run(SIDES_BACK)


@check("Step 3 rule: all 540 cases solve; at most 1 centre cycle and 2 side cycles")
def _():
    for st in all_bottom_solved_states():
        st = step2(st)
        log = []
        assert is_solved(step3(st, log))
        assert sum(1 for x in log if x[0] == "3a") <= 1 and sum(1 for x in log if x[0] == "3b") <= 2


@check("the whole method solves 500 random scrambles")
def _():
    rng = random.Random(7)
    for _ in range(500):
        s1, s2, s3 = solve(run(scramble(rng, 30)))
        assert is_solved(s3)


def main():
    for name, fn in CHECKS:
        fn()
        print("ok  ", name)
    print("all checks pass")


if __name__ == "__main__":
    main()
