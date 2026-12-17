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
  FR, FL, BR, BL   bottom corners (Step 1, white on top): front right, front left,
      back right, back left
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
MOVES = {"R": URF, "L": ULF, "FR": DRF, "FL": DLF, "BR": DRB, "BL": DLB}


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
CYCLE = f"{SLEDGE} y2 {SLEDGE} y2"            # Steps 3 and 4: back centre -> top -> front -> back
HOLDS = ["", "y", "y2", "y'"]                             # turn the whole puzzle, top stays on top


def held(st, h):
    return run(h, st) if h else st


# ---------------------------------------------------------------- Step 1: the white layer
# As in the speedcube.com.au tutorial: white centre on top, the slot to fill at the top front left,
# the corners already done at the back. Bring the corner to the bottom front right, twist it there
# with FR until white faces right, then FL' puts it up. The last corner has its own cases.
BRING = {"ULF": "FL", "DLB": "FL'", "URB": "BR'"}      # where the corner is -> one move to the bottom front right
INSERT = "FL'"                                          # bottom front right, white facing right -> the slot
LAST = [                                                # the last corner: (where, white faces, moves)
    ("DRF", "R", "FL'"),
    ("DLB", "B", "FL"),
    ("DRF", "F", "FR FL' FR'"),
    ("DLB", "L", "BL' FL BL"),
]
LAST_FIX = ("FL", "FL'")   # last corner with white down, or in the slot twisted: turn the corner below the slot,
                           # the way that leaves it at the bottom with white not facing down
NAMED = {cname(c): c for c in CORNERS}
FACE_BY_NAME = {v: k for k, v in FACE_NAME.items()}


def piece_at(st, colours):
    """Where the corner with these colours is."""
    return next(c for c in CORNERS if {st[(c, n)] for n in faces_of(c)} == colours)


def colours_of(st, c):
    return {st[(c, n)] for n in faces_of(c)}


def opposite(f):
    return tuple(-x for x in f)


def slot_colours(st, done):
    """The colours of the corner that belongs at the top front left, from the corners done (at the back)."""
    if not done:
        return None
    left = st[(ULB, L_)]                       # shares the left side with the back left corner
    return next(colours_of(st, c) for c in CORNERS
                if D in colours_of(st, c) and left in colours_of(st, c) and c != ULB)


def ok_at_slot(st, done):
    if st[(ULF, U)] != D:
        return False
    if done >= 1 and st[(ULF, L_)] != st[(ULB, L_)]:
        return False
    if done >= 2 and st[(ULF, F)] != opposite(st[(URB, B)]):
        return False
    return True


def step1(st, log=None):
    """The page's Step 1. st has the white centre on top. Returns the state with the white layer done."""
    def note(*x):
        if log is not None:
            log.append(x)
    # corner 1: any white corner; hold it at the bottom front right (drop one from the top if none is at the bottom)
    for _ in range(2):
        bottom = [c for c in BOTTOM if D in colours_of(st, c)]
        if bottom:
            break
        st = run("FR", st)
        note("drop", "FR")
    h = next(h for h in HOLDS if D in colours_of(held(st, h), DRF))
    st = held(st, h)
    cols = colours_of(st, DRF)
    for done in range(3):
        if done:
            st = run("y", st)                  # the corners done go to the back
            cols = slot_colours(st, done)
        c = piece_at(st, cols)
        if c == ULF and ok_at_slot(st, done):
            note(done, "already in")
            continue
        if c != DRF:
            st = run(BRING[cname(c)], st)
            note(done, "bring", cname(c), BRING[cname(c)])
        assert piece_at(st, cols) == DRF
        k = 0
        while facing(st, DRF, D) != R_:
            st = run("FR", st)
            k += 1
        st = run(INSERT, st)
        note(done, "twist", k)
        assert ok_at_slot(st, done), done
    # the last corner
    st = run("y", st)
    cols = slot_colours(st, 3)
    for _ in range(4):
        c = piece_at(st, cols)
        if c == ULF and st[(ULF, U)] == D:
            note(3, "done")
            return st
        white = facing(st, c, D)
        case = next((seq for w, f, seq in LAST if NAMED[w] == c and FACE_BY_NAME[f] == white), None)
        if case:
            note(3, "case", cname(c), FACE_NAME[white], case)
            st = run(case, st)
        else:
            fix = next(f for f in LAST_FIX if piece_at(run(f, st), cols) in BOTTOM
                       and facing(run(f, st), piece_at(run(f, st), cols), D) != D)
            note(3, "fix", cname(c), FACE_NAME[white], fix)
            st = run(fix, st)
    raise AssertionError("last corner not done")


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


# ---------------------------------------------------------------- Steps 3 and 4: the centres

def step3(st, log=None):
    """The yellow centre to the top: hold it at the back, centre cycle."""
    if st[(U, U)] != U:
        h = next(h for h in HOLDS if held(st, h)[(B, B)] == U)
        st = run(CYCLE, held(st, h))
        if log is not None:
            log.append(("3", h))
    return st


def rz(v):
    """The whole puzzle turned like the front face clockwise: the top goes to the right."""
    x, y, z = v
    return (y, -x, z)


def rx(v):
    """The whole puzzle turned like R: the front goes up, the top goes to the back."""
    x, y, z = v
    return (x, z, -y)


def turns_about_x():
    """The 8 ways to hold the puzzle with white and yellow on the left and right."""
    out = []
    for flip in (False, True):
        for k in range(4):
            def f(v, k=k, flip=flip):
                if flip:
                    v = (-v[0], v[1], -v[2])
                for _ in range(k):
                    v = rx(v)
                return v
            out.append(f)
    return out


SIDE_FACES = (U, F, D, B)


def right_centres(st, faces=SIDE_FACES):
    return [f for f in faces if st[(f, f)] == f_colour(st, f)]


def step4(st, log=None):
    """The last centres: white and yellow on the left and right, then the centre cycle once or twice."""
    st = whole(st, rz)                                # tilt: yellow to the right, white to the left
    assert st[(R_, R_)] == U and st[(L_, L_)] == D
    if not right_centres(st):
        st = run(CYCLE, st)
        if log is not None:
            log.append(("4", "none right"))
        assert len(right_centres(st)) == 1
    if len(right_centres(st)) < 4:
        st = next(t for t in (whole(st, f) for f in turns_about_x())
                  if t[(D, D)] == f_colour(t, D) and t[(U, U)] == f_colour(t, F))
        st = run(CYCLE, st)
        if log is not None:
            log.append(("4", "one right"))
    return st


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
    s4 = step4(s3)
    return s1, s2, s3, s4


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


@check("each turn done 3 times is no turn; it moves 4 corners and 3 centres (half the puzzle)")
def _():
    for mv in MOVES:
        assert run(f"{mv} {mv} {mv}") == SOLVED
        assert run(f"{mv} {mv}'") == SOLVED
        ps = {p for p, n in moved(mv)}
        assert sum(1 for p in ps if p in CORNERS) == 4 and sum(1 for p in ps if p in FACES) == 3


@check("R' = right down, L = left down, R = right up, L' = left up (the Polaris page's words): "
       "R takes the front centre up, L takes the top centre to the front")
def _():
    st = run("R")
    assert st[(U, U)] == F and st[(R_, R_)] == U and st[(F, F)] == R_
    st = run("L")
    assert st[(L_, L_)] == F and st[(U, U)] == L_ and st[(F, F)] == U


@check("Step 1: bottom turns never move the top centre; each moves only the top corner above it")
def _():
    for mv, above in (("FR", URF), ("FL", ULF), ("BR", URB), ("BL", ULB)):
        ps = {p for p, n in moved(mv)}
        assert U not in ps and [c for c in TOP if c in ps] == [above]


def corner_moves(seq):
    st = run(seq, LABELLED)
    return {c: next(d for d in CORNERS if st[(d, faces_of(d)[0])][0] == c) for c in CORNERS}


@check("Step 1: FL from the slot, FL' from the bottom back left and BR' from the top back right each bring "
       "the corner to the bottom front right; FR turns it in place there; FL' then puts it in the top front left slot, white up")
def _():
    for where, seq in BRING.items():
        assert corner_moves(seq)[NAMED[where]] == DRF, seq
    assert corner_moves("FR")[DRF] == DRF
    st = run(inverse(INSERT), WHITE_TOP)
    assert facing(st, DRF, D) == R_ and run(INSERT, st) == WHITE_TOP
    # FR and FL' never move the back corners (the ones done); FL and FL' don't move the back left one
    back = {(c, n) for c in (ULB, URB) for n in faces_of(c)}
    for seq in ("FR", "FR'", "FL", "FL'"):
        assert not (moved(seq) & back), seq


@check("Step 1, last corner: each case puts it in the slot, white up, and keeps the other three white corners")
def _():
    keep = {(c, n) for c in (URF, URB, ULB) for n in faces_of(c)} | {(U, U)}
    for where, white, seq in LAST:
        assert not (run(seq, WHITE_TOP).keys() - WHITE_TOP.keys())
        case = run(inverse(seq), WHITE_TOP)
        assert all(case[p] == WHITE_TOP[p] for p in keep), seq
        c = piece_at(case, colours_of(WHITE_TOP, ULF))
        assert c == NAMED[where] and facing(case, c, D) == FACE_BY_NAME[white], seq
        assert run(seq, case) == WHITE_TOP
    for seq in LAST_FIX:
        assert not (moved(seq) & keep)


@check("Step 1 rule: 3000 random scrambles all end with the white layer done; the last corner needs at most one fix move")
def _():
    rng = random.Random(1)
    for _ in range(3000):
        st = hold_white_on_top(run(scramble(rng)))
        log = []
        assert white_layer_done(step1(st, log))
        assert sum(1 for x in log if x[0] == 3 and x[1] == "fix") <= 1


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
            assert dot(ups[0], ups[1]) == -1


@check("Step 2 rule: from every case, at most 2 sledgehammers; the first one in the two-up case leaves none up")
def _():
    for st in all_bottom_solved_states():
        log = []
        out = step2(st, log)
        assert yellow_up(out) == 4 and len(log) <= 2
        if log and log[0][1] == 2:
            assert log[1][1] == 0


@check("centre cycle (right down, left down, right up, left up, turn round, the same 4, turn back): "
       "back -> top -> front -> back; every corner stays, in any hold")
def _():
    st = run(CYCLE)
    assert st[(U, U)] == B and st[(F, F)] == U and st[(B, B)] == F
    assert st[(R_, R_)] == R_ and st[(L_, L_)] == L_ and st[(D, D)] == D
    assert all(st[p] == SOLVED[p] for p in PLACES if p[0] in CORNERS)


@check("Step 3: with the yellow centre at the back, one centre cycle brings it to the top (all 540 cases)")
def _():
    for st in all_bottom_solved_states():
        st = step3(step2(st))
        assert st[(U, U)] == U


@check("Step 4: white and yellow left and right; no centre right -> one cycle leaves exactly one right; "
       "one right on the bottom, top centre the colour of the front -> one cycle solves it (all 540 cases)")
def _():
    for st in all_bottom_solved_states():
        log = []
        assert is_solved(step4(step3(step2(st)), log))
        assert len(log) <= 2


@check("the whole method solves 500 random scrambles")
def _():
    rng = random.Random(7)
    for _ in range(500):
        assert is_solved(solve(run(scramble(rng, 30)))[3])


def main():
    for name, fn in CHECKS:
        fn()
        print("ok  ", name)
    print("all checks pass")


if __name__ == "__main__":
    main()
