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

The page's notation is the Polaris Cube page's (Boaz, 2026-12-17): hold a face
toward you (the front), top up. Only the two top corners of the front face turn:
  R   the Right corner (top front right): R = Right up, R' = Right down
  L   the Left corner (top front left):   L = Left down, L' = Left up
  (clockwise as you look at that corner; ' the other way)
Whole-puzzle turns, said in words on the page:
  y   turn a quarter to the left, top stays on top (the front goes to the left); y' to the right; y2 half round
  side   lay the puzzle on its side: the top goes to the right (bottom to the left); side' stands it up again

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
MOVES = {"R": URF, "L": ULF}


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


def rz(v):
    """Lay the puzzle on its side: the top goes to the right, the bottom to the left."""
    x, y, z = v
    return (y, -x, z)


WHOLE = {"y": ry, "side": rz}


def move(st, mv):
    name, suf = (mv[:-1], mv[-1]) if mv[-1] in "'2" else (mv, "")
    if name in WHOLE:
        for _ in range({"": 1, "'": 3, "2": 2}[suf]):
            st = whole(st, WHOLE[name])
        return st
    assert suf != "2", mv
    return turn(st, MOVES[name], {"": 1, "'": 2}[suf])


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


NAMED = {cname(c): c for c in CORNERS}
FACE_BY_NAME = {v: k for k, v in FACE_NAME.items()}
WORDS = {"R'": "Right down", "R": "Right up", "L": "Left down", "L'": "Left up"}


def colours_of(st, c):
    return {st[(c, n)] for n in faces_of(c)}


def piece_at(st, colours):
    """Where the corner with these colours is."""
    return next(c for c in CORNERS if colours_of(st, c) == colours)


def opposite(f):
    return tuple(-x for x in f)


def held(st, h):
    return run(h, st) if h else st


TURNS = ["", "y", "y2", "y'"]               # quarter turns, top stays on top


def f_colour(st, f):
    """The colour a centre must have: the colour of the corners' stickers on that face."""
    cols = {st[(c, f)] for c in CORNERS if dot(c, f) > 0}
    assert len(cols) == 1, "corners not solved"
    return cols.pop()


# ---------------------------------------------------------------- Step 1: the white corners
# White centre at the bottom. Each white corner goes in at the bottom front right (the slot).
# Right up / Right down move only that one bottom corner, so they bring the corner down from
# the top: Right down from the top front left, Right up from the top back right. Then one of
# two cases twists it in place (GAN's D R D' R' and D' L' D L, held the Polaris way).
BRING = {"ULF": "R'", "URB": "R"}             # where the corner is on top -> the move that brings it to the slot
FROM_BACK = "y2 R y2"                         # second corner only: at the bottom back left -> up to the top
TWIST = {F: "L R L' R'", R_: "R L R' L'"}     # white faces the front / the right


def needed(st):
    """The next corner: white, and the front colour of the corner done at the bottom front left."""
    side = st[(DLF, F)]
    return next(colours_of(st, c) for c in CORNERS if D in colours_of(st, c) and side in colours_of(st, c) and c != DLF)


def step1(st, log=None):
    """The page's Step 1. st has the white centre at the bottom. Returns the state with the white face done."""
    def note(*x):
        if log is not None:
            log.append(x)
    # corner 1: any white corner. At the bottom: turn so it is at the bottom front right.
    # On top: turn so it is at the top front left.
    whites = [c for c in CORNERS if D in colours_of(st, c)]
    if any(c in BOTTOM for c in whites):
        st = next(t for t in (held(st, h) for h in TURNS) if D in colours_of(t, DRF))
    else:
        st = next(t for t in (held(st, h) for h in TURNS) if D in colours_of(t, ULF))
    cols = colours_of(st, DRF) if D in colours_of(st, DRF) else colours_of(st, ULF)
    for k in range(4):
        if k:
            st = run("y", st)                 # turn left: the next empty place comes to the bottom front right
            cols = needed(st)
        c = piece_at(st, cols)
        if c == DLB:
            assert k == 1, "only the second corner can be at the bottom back left"
            st = run(FROM_BACK, st)
            note(k, "from back")
            c = piece_at(st, cols)
        if c != DRF:
            st = run(BRING[cname(c)], st)
            note(k, "bring", cname(c))
        assert piece_at(st, cols) == DRF
        w = facing(st, DRF, D)
        if w != D:
            st = run(TWIST[w], st)
            note(k, "twist", FACE_NAME[w])
        assert st[(DRF, D)] == D
    return st


def white_face_done(st):
    """White centre at the bottom and its four corners, white down, every side colour matching."""
    if st[(D, D)] != D or any(st[(c, D)] != D for c in BOTTOM):
        return False
    return (st[(DRF, F)] == st[(DLF, F)] and st[(DRB, B)] == st[(DLB, B)]
            and st[(DRF, R_)] == st[(DRB, R_)] and st[(DLF, L_)] == st[(DLB, L_)])


# ---------------------------------------------------------------- Step 2: the yellow corners

SLEDGE = "R' L R L'"                         # Right down, Left down, Right up, Left up (GAN's S, held the Polaris way)


def yellow_up(st):
    return sum(1 for c in TOP if st[(c, U)] == U)


def step2(st, log=None):
    for _ in range(4):
        n = yellow_up(st)
        if n == 4:
            return st
        hs = []
        for h in TURNS:
            t = held(st, h)
            if n == 0 and facing(t, URF, U) == R_ and facing(t, URB, U) == R_:
                hs.append(h)
            if n == 2 and facing(t, URF, U) == F:
                hs.append(h)
        assert hs, "no hold for step 2"
        if log is not None:
            log.append((n, hs[0]))
        st = run(SLEDGE, held(st, hs[0]))
    raise AssertionError("step 2 did not finish")


# ---------------------------------------------------------------- Steps 3 and 4: the centres
STAR = f"{SLEDGE} y2 {SLEDGE}"               # the Polaris star algorithm: four, turn half round, the same four


def step3(st, log=None):
    """The yellow centre to the top: turn so it is at the back, then the star algorithm."""
    if st[(U, U)] != U:
        h = next(h for h in TURNS if held(st, h)[(B, B)] == U)
        st = run(STAR, held(st, h))
        if log is not None:
            log.append(h)
        assert st[(U, U)] == U
    return st


SIDES4 = (U, F, D, B)                         # the four centres that can be wrong once laid on the side


def right_centres(st):
    return [f for f in SIDES4 if st[(f, f)] == f_colour(st, f)]


def step4(st, log=None):
    """The last centres. White down, yellow up to begin.
    None of the four side centres right: lay it on its side, star algorithm, stand it up (now one is right).
    One right: turn so it is on the right, lay it on its side (it goes to the bottom).
    If the top centre belongs at the back, turn half round. Star algorithm."""
    def note(x):
        if log is not None:
            log.append(x)
    sides = (F, R_, B, L_)
    if not [f for f in sides if st[(f, f)] == f_colour(st, f)]:
        st = run(f"side {STAR}", st)
        note("none")
        st = next(t for t in (whole(st, f) for f in ALL_TURNS) if t[(D, D)] == D)   # stand it up, white down
    right = [f for f in sides if st[(f, f)] == f_colour(st, f)]
    if len(right) == 4:
        return st
    assert len(right) == 1, right
    st = next(t for t in (held(st, h) for h in TURNS) if t[(R_, R_)] == f_colour(t, R_))
    st = run("side", st)
    assert st[(D, D)] == f_colour(st, D) and {st[(L_, L_)], st[(R_, R_)]} == {D, U}
    if st[(U, U)] == f_colour(st, B):
        st = run("y2", st)
        note("half round")
    st = run(STAR, st)
    note("star")
    return st


# ---------------------------------------------------------------- the whole method

def all_turns():
    """The 24 ways to hold the puzzle."""
    out, seen = [], set()
    for a in ("", "side", "side'", "side side", "y side", "y' side"):
        for b in TURNS:
            seq = f"{a} {b}".split()
            def f(v, seq=seq):
                for mv in seq:
                    name, suf = (mv[:-1], mv[-1]) if mv[-1] in "'2" else (mv, "")
                    for _ in range({"": 1, "'": 3, "2": 2}[suf]):
                        v = WHOLE[name](v)
                return v
            k = (f(U), f(F))
            if k not in seen:
                seen.add(k)
                out.append(f)
    assert len(out) == 24
    return out


ALL_TURNS = all_turns()


def hold_white_down(st):
    return next(t for t in (whole(st, f) for f in ALL_TURNS) if t[(D, D)] == D)


def scramble(rng, n=25):
    out = []
    for _ in range(n):
        out.append(rng.choice(["R", "R'", "L", "L'"]))
        if rng.random() < 0.4:
            out.append(rng.choice(["y", "side"]))
    return " ".join(out)


def solve(st):
    """The whole page method; returns the state after each step."""
    s1 = step1(hold_white_down(st))
    s2 = step2(s1)
    s3 = step3(s2)
    s4 = step4(s3)
    return s1, s2, s3, s4


# ---------------------------------------------------------------- checks

LABELLED = {p: p for p in PLACES}          # each place labelled with itself, to see what moves


def moved(seq, st=None):
    st0 = LABELLED if st is None else st
    st = run(seq, st0)
    return {p for p in PLACES if st[p] != st0[p]}


def moved_pieces(seq):
    return {p for p, n in moved(seq)}


def corner_moves(seq):
    st = run(seq, LABELLED)
    return {c: next(d for d in CORNERS if st[(d, faces_of(d)[0])][0] == c) for c in CORNERS}


def white_face_states():
    """Every state with the white face done, white down: 540 of them (sledgehammers and their
    inverses from the four quarter-turn holds reach them all)."""
    from collections import deque
    gens = [(f"{h} {s} {inverse(h)}" if h else s) for s in (SLEDGE, inverse(SLEDGE)) for h in TURNS]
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


@check("each turn done 3 times is no turn; it moves 4 corners and 3 centres (half the puzzle)")
def _():
    for mv in MOVES:
        assert run(f"{mv} {mv} {mv}") == SOLVED
        assert run(f"{mv} {mv}'") == SOLVED
        ps = moved_pieces(mv)
        assert sum(1 for p in ps if p in CORNERS) == 4 and sum(1 for p in ps if p in FACES) == 3


@check("the Polaris page's words: Right down (R') top -> front -> right -> top; Right up (R) the reverse; "
       "Left down (L) top -> front -> left -> top; Left up (L') the reverse")
def _():
    st = run("R'")
    assert st[(F, F)] == U and st[(R_, R_)] == F and st[(U, U)] == R_
    st = run("R")
    assert st[(U, U)] == F and st[(R_, R_)] == U and st[(F, F)] == R_
    st = run("L")
    assert st[(F, F)] == U and st[(L_, L_)] == F and st[(U, U)] == L_
    st = run("L'")
    assert st[(U, U)] == F and st[(L_, L_)] == U and st[(F, F)] == L_


@check("whole-puzzle turns: a quarter left sends the front to the left; half round swaps front and back; "
       "laying it on its side sends the top to the right and the bottom to the left")
def _():
    st = run("y")
    assert st[(L_, L_)] == F and st[(U, U)] == U
    st = run("y2")
    assert st[(B, B)] == F and st[(F, F)] == B and st[(U, U)] == U
    st = run("side")
    assert st[(R_, R_)] == U and st[(L_, L_)] == D and st[(F, F)] == F


@check("Step 1: Right up and Right down move only one bottom corner, the bottom front right; Left moves only "
       "the bottom front left; neither moves the bottom centre")
def _():
    assert [c for c in BOTTOM if c in moved_pieces("R")] == [DRF]
    assert [c for c in BOTTOM if c in moved_pieces("L")] == [DLF]
    assert D not in moved_pieces("R") | moved_pieces("L")


@check("Step 1: Right down brings the top front left corner to the bottom front right, Right up the top back "
       "right corner; turn half round, Right up, turn back brings the bottom back left corner up to the top")
def _():
    for where, seq in BRING.items():
        assert corner_moves(seq)[NAMED[where]] == DRF, seq
    assert corner_moves(FROM_BACK)[DLB] in TOP
    keep = {(DLF, n) for n in faces_of(DLF)}
    assert not (moved(FROM_BACK) & keep)


@check("Step 1 cases: L R L' R' (white facing front) and R L R' L' (white facing right) twist the corner at the "
       "bottom front right to white down and keep the other three bottom corners and the bottom centre")
def _():
    keep = {(c, n) for c in (DLF, DRB, DLB) for n in faces_of(c)} | {(D, D)}
    for w, seq in TWIST.items():
        assert not (moved(seq) & keep), seq
        case = run(inverse(seq))
        assert facing(case, DRF, D) == w and run(seq, case) == SOLVED


@check("Step 1 rule: 3000 random scrambles all end with the white face done (white down, sides matching)")
def _():
    rng = random.Random(1)
    for _ in range(3000):
        assert white_face_done(step1(hold_white_down(run(scramble(rng)))))


@check("sledgehammer (Right down, Left down, Right up, Left up) keeps the white face and twists all 4 top corners")
def _():
    st = run(SLEDGE, LABELLED)
    for c in BOTTOM:
        assert all(st[(c, n)] == (c, n) for n in faces_of(c))
    assert st[(D, D)] == (D, D)
    assert all(run(SLEDGE)[(c, U)] != U for c in TOP)


@check("Step 2: 540 cases with the white face done; the top corners are in their places; 0, 2 or 4 show "
       "yellow on top, the 2 diagonal")
def _():
    sts = white_face_states()
    assert len(sts) == 540
    for st in sts:
        for c in TOP:
            assert colours_of(st, c) == colours_of(SOLVED, c)
        n = yellow_up(st)
        assert n in (0, 2, 4)
        if n == 2:
            ups = [c for c in TOP if st[(c, U)] == U]
            assert dot(ups[0], ups[1]) == -1


@check("Step 2 rule: in every case a hold fits; two up -> sledgehammer -> none up -> sledgehammer -> all four")
def _():
    for st in white_face_states():
        log = []
        out = step2(st, log)
        assert yellow_up(out) == 4 and len(log) <= 2
        if log and log[0][0] == 2:
            assert log[1][0] == 0


@check("the star algorithm (four, turn half round, the same four) keeps every corner and moves back -> top -> "
       "front -> back, named as held at the start; the left, right and bottom centres stay (as on the Polaris page)")
def _():
    st = run(STAR + " y2")              # turned back to the start hold, to name the faces
    assert st[(U, U)] == B and st[(F, F)] == U and st[(B, B)] == F
    assert st[(R_, R_)] == R_ and st[(L_, L_)] == L_ and st[(D, D)] == D
    assert all(st[p] == SOLVED[p] for p in PLACES if p[0] in CORNERS)


@check("Step 3: turn so the yellow centre is at the back; one star algorithm brings it to the top (all 540 cases)")
def _():
    for st in white_face_states():
        assert step3(step2(st))[(U, U)] == U


@check("Step 4 begins with 4, 1 or 0 of the side centres right, never 2 or 3; all four right = solved (all 540 cases)")
def _():
    seen = set()
    for st in white_face_states():
        t = step3(step2(st))
        n = sum(t[(f, f)] == f_colour(t, f) for f in (F, R_, B, L_))
        assert (n == 4) == is_solved(t)
        seen.add(n)
    assert seen == {0, 1, 4}


@check("Step 4: none of the 4 side centres right -> lay it on its side, star -> exactly one right; one right -> "
       "turn it to the right, lay it on its side (it goes to the bottom), turn half round if the top centre "
       "belongs at the back, star -> solved (all 540 cases)")
def _():
    for st in white_face_states():
        log = []
        assert is_solved(step4(step3(step2(st)), log))
        assert log.count("star") <= 1 and log.count("none") <= 1


@check("Step 4, one right, laid on its side: the top centre has the colour of the front, or has it after half round; "
       "none right: after the star, tipping the top to the right again stands it up, white at the bottom, one right")
def _():
    sides = (F, R_, B, L_)
    for st in white_face_states():
        t = step3(step2(st))
        right = [f for f in sides if t[(f, f)] == f_colour(t, f)]
        if not right:
            for h in TURNS:
                up = run(f"side {STAR} side", held(t, h))
                assert up[(D, D)] == D and up[(U, U)] == U
                assert sum(up[(f, f)] == f_colour(up, f) for f in sides) == 1
        if len(right) == 1:
            t = next(x for x in (held(t, h) for h in TURNS) if x[(R_, R_)] == f_colour(x, R_))
            t = run("side", t)
            if t[(U, U)] != f_colour(t, F):
                t = run("y2", t)
            assert t[(U, U)] == f_colour(t, F) and is_solved(run(STAR, t))


@check("the whole method solves 500 random scrambles")
def _():
    rng = random.Random(7)
    for _ in range(500):
        assert is_solved(solve(run(scramble(rng, 30)))[3])


# ---------------------------------------------------------------- the same as the Polaris Cube page
def _polaris():
    """The Polaris Cube page's model (../polaris-cube/model.py)."""
    import importlib.util
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "polaris-cube", "model.py")
    spec = importlib.util.spec_from_file_location("polaris_model", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


FN = {U: "U", D: "D", F: "F", B: "B", R_: "R", L_: "L"}
HOLDS = [f"{a} {b}".strip() for a in ("", "side", "side'", "side side", "y side", "y' side") for b in TURNS]


def centre_map(st):
    """{face: the face whose centre is on it}, in face letters."""
    return {FN[f]: FN[st[(f, f)]] for f in FACES}


def star_in(h, st):
    """The star algorithm done in hold h; then back to the first hold (so faces keep their names)."""
    return run(" ".join(x for x in (h, STAR, "y2", inverse(h)) if x), st)


@check("the same as the Polaris Cube page: each of the four moves moves the centres as the Polaris model "
       "moves the stars, the star algorithm is the same sequence, and the Polaris rule for the stars "
       "(its cyc) matches the Skewb centres in all 24 holds on all 360 centre arrangements")
def _():
    po = _polaris()
    for word, (pname, pcyc) in zip(("R'", "R", "L", "L'"), po.MOVES.values()):
        assert WORDS[word] == pname
        st = run(word)
        assert {FN[st[(f, f)]]: FN[f] for f in FACES if st[(f, f)] != f} == pcyc, word
    # The star algorithm, written with the corner names of the Polaris model: after half round
    # the Right corner is the one first at the top back left (ULB), and Left the top back right (URB).
    named, half = [], False
    for mv in STAR.split():
        if mv == "y2":
            half = not half
            continue
        c = MOVES[mv[0]]
        c = (-c[0], c[1], -c[2]) if half else c
        named.append(cname(c) + mv[1:])
    assert " ".join(named) == po.STAR_ALG, named
    holds = {}
    for h in HOLDS:
        st = run(h)
        holds[(FN[st[(U, U)]], FN[st[(B, B)]])] = h
    assert len(holds) == 24
    seen, todo = {}, [SOLVED]
    while todo:
        st = todo.pop()
        for h in HOLDS:
            n = star_in(h, st)
            k = tuple(sorted(centre_map(n).items()))
            if k not in seen:
                seen[k] = n
                todo.append(n)
    assert len(seen) == 360                                                  # as many as the Polaris stars
    for st in seen.values():
        m = centre_map(st)
        for (top, back), h in holds.items():
            assert centre_map(star_in(h, st)) == po.cyc(m, top, back)
    a, b = run("L R' L' R y2 L R' L' R"), run(STAR)                           # the Polaris page's harmless slips
    assert a == b
    assert run("R' L L' R") == SOLVED


def main():
    for name, fn in CHECKS:
        fn()
        print("ok  ", name)
    print("all checks pass")


if __name__ == "__main__":
    main()
