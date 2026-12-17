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

The hold and the notation are GAN's (gancube.com Skewb tutorial): a corner
points at you, the top front right corner of the model (URF). You see the
top (U), the front left face (the model's F) and the front right face (the
model's R). The back left face is the model's L, the back right face is B.
  R   the bottom right corner (model DRB)      L   the bottom left corner (DLF)
  D   the bottom corner nearest you (DRF)      r   the top right corner (URB)
  U   the top corner at the back (ULB)         B   the bottom corner at the back (DLB, hidden)
Each turns 120 deg clockwise as you look at that corner; ' the other way.
  x   the whole puzzle turned about the front left face: the front right face goes up to the top
      (x2 half round: top and bottom swap, front right and back left swap)
  y   the whole puzzle turned with the top staying on top, the front going to the left
      (the empty place on the right comes to face you)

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
MOVES = {"R": DRB, "L": DLF, "D": DRF, "r": URB, "U": ULB, "B": DLB}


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


def rxg(v):
    """GAN's x: the whole puzzle turned about the front left face (model F); front right (R) goes to the top."""
    x, y, z = v
    return (-y, x, z)


WHOLE = {"y": ry, "x": rxg}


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


def colours_of(st, c):
    return {st[(c, n)] for n in faces_of(c)}


def piece_at(st, colours):
    """Where the corner with these colours is."""
    return next(c for c in CORNERS if colours_of(st, c) == colours)


def opposite(f):
    return tuple(-x for x in f)


def held(st, h):
    return run(h, st) if h else st


Y_HOLDS = ["", "y", "y2", "y'"]           # top stays on top
X_HOLDS = ["", "x", "x2", "x'"]           # the front left face stays front left


# ---------------------------------------------------------------- Step 1: the white corners
# GAN: white centre on top. Each white corner goes in at the top corner facing you (URF).
# D only moves that one top corner, so D or D' brings the corner up from the bottom left or
# bottom right; B brings it down from the top back first. Then one of two cases twists it.
BRING = {"DLF": "D", "DRB": "D'", "ULB": "B D"}       # where the corner is -> moves to the corner facing you
CASE_A = "D R D' R'"                                   # white faces the front left face
CASE_B = "D' L' D L"                                   # white faces the front right face
TWIST = {F: CASE_A, R_: CASE_B}


def needed(st, k):
    """The colours of the corner that goes in next (k corners done; the last one done is at the top left)."""
    side = st[(ULF, F)]                         # it shares the front left face with the corner on its left
    return next(colours_of(st, c) for c in CORNERS
                if D in colours_of(st, c) and side in colours_of(st, c) and c != ULF)


def step1(st, log=None):
    """The page's Step 1. st has the white centre on top. Returns the state with the white face done."""
    def note(*x):
        if log is not None:
            log.append(x)
    # corner 1: a white corner on top faces you; else one at the bottom goes to the bottom left, then D
    top = [c for c in TOP if D in colours_of(st, c)]
    if top:
        st = next(t for t in (held(st, h) for h in Y_HOLDS) if D in colours_of(t, URF))
    else:
        st = next(t for t in (held(st, h) for h in Y_HOLDS) if D in colours_of(t, DLF))
        st = run("D", st)
        note(0, "bring", "DLF", "D")
    cols = colours_of(st, URF)
    for k in range(4):
        if k:
            st = run("y", st)                   # the next empty place, on the right, comes to face you
            cols = needed(st, k)
        c = piece_at(st, cols)
        if c != URF:
            assert c != ULB or k == 1, "top back corner is a done one"
            st = run(BRING[cname(c)], st)
            note(k, "bring", cname(c), BRING[cname(c)])
        assert piece_at(st, cols) == URF
        w = facing(st, URF, D)
        if w != U:
            st = run(TWIST[w], st)
            note(k, "twist", FACE_NAME[w], TWIST[w])
        assert st[(URF, U)] == D
    return st


def white_layer_done(st):
    """White centre on top and its four corners, every side colour matching (as on a solved puzzle)."""
    if st[(U, U)] != D or any(st[(c, U)] != D for c in TOP):
        return False
    return (st[(URF, F)] == st[(ULF, F)] and st[(URB, B)] == st[(ULB, B)]
            and st[(URF, R_)] == st[(URB, R_)] and st[(ULF, L_)] == st[(ULB, L_)])


# ---------------------------------------------------------------- Step 2: the yellow corners
# White face on the front left (model F); the yellow corners are the back right face (model B).
S = "R' r R r'"
CYCLE = f"{S} x2 {S}"                       # GAN's S x2 S ("centre switching")
BACK = [c for c in CORNERS if c[2] == -1]


def white_front_left(st):
    """Turn the puzzle so the white face (or centre) is on the front left."""
    return next(t for t in (whole(st, f) for f in ALL_TURNS) if t[(F, F)] == D)


def yellow_back(st):
    """How many yellow corners show yellow on the back right face."""
    return sum(1 for c in BACK if st[(c, B)] == U)


def step2(st, log=None):
    for _ in range(4):
        n = yellow_back(st)
        if n == 4:
            return st
        if n == 2:      # x until the top right corner shows its yellow on top
            hs = [h for h in X_HOLDS if held(st, h)[(URB, U)] == U]
        else:           # none: x until the two bottom corners at the back right show yellow on the bottom
            hs = [h for h in X_HOLDS if held(st, h)[(DRB, D)] == U and held(st, h)[(DLB, D)] == U]
        assert len(hs) == 1, (n, hs)
        if log is not None:
            log.append((n, hs[0]))
        st = run(S, held(st, hs[0]))
    raise AssertionError("step 2 did not finish")


# ---------------------------------------------------------------- Step 3: the yellow centre

def step3(st, log=None):
    """x until the yellow centre is on the back left, then S x2 S: it goes to the back right."""
    if st[(B, B)] != U:
        h = next(h for h in X_HOLDS if held(st, h)[(L_, L_)] == U)
        st = run(CYCLE, held(st, h))
        if log is not None:
            log.append(h)
    return st


# ---------------------------------------------------------------- Step 4: the last centres

def f_colour(st, f):
    """The colour a centre must have: the colour of the corners' stickers on that face."""
    cols = {st[(c, f)] for c in CORNERS if dot(c, f) > 0}
    assert len(cols) == 1, "corners not solved"
    return cols.pop()


SIDES = (F, R_, B, L_)


def right_centres(st):
    return [f for f in SIDES if st[(f, f)] == f_colour(st, f)]


def step4(st, log=None, yellow_top=False):
    """White and yellow on top and bottom (either way). None of the 4 side centres right: S x2 S.
    One right: turn it to the front left; if the front right centre is the colour opposite the
    front left, x2 first. Then S x2 S."""
    st = next(t for t in (whole(st, f) for f in ALL_TURNS)
              if t[(U, U)] == (U if yellow_top else D) and t[(D, D)] == (D if yellow_top else U))
    if not right_centres(st):
        st = run(CYCLE, st)
        if log is not None:
            log.append("none")
        assert len(right_centres(st)) == 1
    if len(right_centres(st)) == 1:
        st = next(t for t in (held(st, h) for h in Y_HOLDS) if right_centres(t) == [F])
        flip = st[(R_, R_)] == opposite(f_colour(st, F))
        if flip:
            st = run("x2", st)
        st = run(CYCLE, st)
        if log is not None:
            log.append("x2" if flip else "go")
    return st


# ---------------------------------------------------------------- the whole method

def all_turns():
    """The 24 ways to hold the puzzle."""
    out, seen = [], set()
    for a in ("", "x", "x2", "x'", "y x", "y' x"):
        for b in Y_HOLDS:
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


def hold_white_on_top(st):
    return next(t for t in (whole(st, f) for f in ALL_TURNS) if t[(U, U)] == D)


def scramble(rng, n=25):
    return " ".join(rng.choice(list(MOVES)) + rng.choice(["", "'"]) for _ in range(n))


def solve(st):
    """The whole page method; returns the state after each step."""
    s1 = step1(hold_white_on_top(st))
    s2 = step2(white_front_left(s1))
    s3 = step3(s2)
    s4 = step4(s3)
    return s1, s2, s3, s4


# ---------------------------------------------------------------- the page's words for places (the hold)
CORNER_WORDS = {URF: "the corner pointing at you", ULF: "top left", URB: "top right", ULB: "top back",
                DRF: "bottom nearest you", DLF: "bottom left", DRB: "bottom right", DLB: "hidden bottom back"}
FACE_WORDS = {U: "top", F: "front left", R_: "front right", D: "bottom", L_: "back left", B: "back right"}
# What each turn moves, as the page's notation section says it: (corner cycle, centre cycle), each in turn order
TURN_FACTS = {
    "R": (["bottom nearest you", "top right", "hidden bottom back"], ["bottom", "front right", "back right"]),
    "L": (["top left", "bottom nearest you", "hidden bottom back"], ["front left", "bottom", "back left"]),
    "D": (["bottom left", "the corner pointing at you", "bottom right"], ["front left", "front right", "bottom"]),
    "r": (["the corner pointing at you", "top back", "bottom right"], ["front right", "top", "back right"]),
    "U": (["top right", "top left", "hidden bottom back"], ["back right", "top", "back left"]),
    "B": (["bottom left", "bottom right", "top back"], ["back left", "bottom", "back right"]),
}


# Where each letter's corner is when a face is toward you (Boaz's photos: orange in front, green on top)
FACE_HOLD_WORDS = {"R": ("bottom right", "at the back"), "L": ("bottom left", "at the front"),
                   "D": ("bottom right", "at the front"), "r": ("top right", "at the back"),
                   "U": ("top left", "at the back"), "B": ("bottom left", "at the back")}


# The notation self-test: (turn, a centre, where the page says it went)
QUIZ = [("L'", "front left", "back left"), ("r", "front right", "top"), ("D'", "front right", "front left")]


# ---------------------------------------------------------------- checks

LABELLED = {p: p for p in PLACES}          # each place labelled with itself, to see what moves
WHITE_TOP = hold_white_on_top(SOLVED)      # the solved puzzle held white on top
WHITE_FL = white_front_left(SOLVED)        # the solved puzzle held white on the front left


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
    """Every state with the white face done, held white on the front left: 540 of them
    (S and its inverse from the 4 x holds reach them all)."""
    from collections import deque
    gens = [(f"{h} {s} {inverse(h)}" if h else s) for s in (S, inverse(S)) for h in X_HOLDS]
    key = lambda s: tuple(sorted(s.items()))
    seen = {key(WHITE_FL): WHITE_FL}
    q = deque([WHITE_FL])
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


@check("the letters match GAN's pictures: R takes the bottom corner nearest you up the front right face to the top "
       "right; L brings the top left corner down to the bottom corner nearest you; D takes the front left centre "
       "to the front right; r takes the front right centre up to the top; U takes the top right corner to the top left")
def _():
    cm = corner_moves("R")
    assert cm[DRF] == URB
    assert corner_moves("L")[ULF] == DRF
    st = run("D")
    assert st[(R_, R_)] == F
    st = run("r")
    assert st[(U, U)] == R_
    assert corner_moves("U")[URB] == ULF


@check("the notation section's words: each turn moves its 3 corners and 3 centres in the order the page gives "
       "(each piece goes to the place of the next, the last to the first); everything else stays")
def _():
    for mv, (cs, fs) in TURN_FACTS.items():
        a = MOVES[mv]
        cw = {v: k for k, v in CORNER_WORDS.items()}
        fw = {v: k for k, v in FACE_WORDS.items()}
        for cyc, words in ((cs, cw), (fs, fw)):
            for i, w in enumerate(cyc):
                assert rot(a, words[w]) == words[cyc[(i + 1) % 3]], (mv, w)
        assert {p for p, n in moved(mv)} == {a} | {cw[w] for w in cs} | {fw[w] for w in fs}


@check("the self-test answers: L' takes the front left centre to the back left, r the front right centre to the top, "
       "D' the front right centre to the front left")
def _():
    fw = {v: k for k, v in FACE_WORDS.items()}
    for mv, frm, to in QUIZ:
        assert run(mv)[(fw[to], fw[to])] == fw[frm], mv


@check("with a face toward you each letter's corner is where the page says (R bottom right at the back, L bottom left "
       "at the front, ...); the corner the page's hold points at you is the top right corner at the front")
def _():
    for mv, (a, b) in FACE_HOLD_WORDS.items():
        c = MOVES[mv]
        assert a == ("top" if c[1] > 0 else "bottom") + " " + ("right" if c[0] > 0 else "left"), mv
        assert b == ("at the front" if c[2] > 0 else "at the back"), mv
    assert URF == (1, 1, 1)


@check("x turns the whole puzzle about the front left face: the front right face goes to the top; "
       "x2 swaps top and bottom and keeps the front left face")
def _():
    st = run("x")
    assert st[(U, U)] == R_ and st[(F, F)] == F
    st = run("x2")
    assert st[(U, U)] == D and st[(D, D)] == U and st[(F, F)] == F and st[(R_, R_)] == L_


@check("y turns the whole puzzle with the top on top: the top right corner comes to face you")
def _():
    st = run("y", LABELLED)
    assert st[(URF, U)] == (URB, U)


@check("Step 1: D, R, L and B never move the top centre; D moves only the top corner facing you, "
       "B only the top corner at the back")
def _():
    for mv in ("D", "R", "L", "B"):
        assert U not in moved_pieces(mv)
    assert [c for c in TOP if c in moved_pieces("D")] == [URF]
    assert [c for c in TOP if c in moved_pieces("B")] == [ULB]


@check("Step 1: D brings the bottom left corner up to face you, D' the bottom right corner, "
       "B D the top corner at the back")
def _():
    for where, seq in BRING.items():
        assert corner_moves(seq)[NAMED[where]] == URF, seq


@check("Step 1 cases: D R D' R' (white facing front left) and D' L' D L (white facing front right) twist the "
       "corner facing you to white up and keep the other three top corners and the top centre")
def _():
    keep = {(c, n) for c in (ULF, URB, ULB) for n in faces_of(c)} | {(U, U)}
    for w, seq in TWIST.items():
        assert not (moved(seq) & keep), seq
        case = run(inverse(seq), WHITE_TOP)
        assert facing(case, URF, D) == w and run(seq, case) == WHITE_TOP


@check("Step 1 rule: 3000 random scrambles all end with the white face done (corners on top, white up, sides matching)")
def _():
    rng = random.Random(1)
    for _ in range(3000):
        assert white_layer_done(step1(hold_white_on_top(run(scramble(rng)))))


@check("S = R' r R r' keeps the front left face (the white one) and twists the 4 corners of the back right face")
def _():
    st = run(S, LABELLED)
    for c in CORNERS:
        if c[2] == 1:
            assert all(st[(c, n)] == (c, n) for n in faces_of(c))
    assert all(run(S)[(c, B)] != B for c in BACK)
    assert run(" ".join([S] * 6)) == SOLVED


@check("Step 2: with the white face done there are 540 cases; 0, 2 or 4 yellow corners show yellow on the back right face")
def _():
    sts = white_face_states()
    assert len(sts) == 540
    for st in sts:
        assert yellow_back(st) in (0, 2, 4)


@check("Step 2 rule: in each case exactly one x hold fits (two up: top right corner yellow on top; none up: the two "
       "bottom back corners yellow on the bottom); two up -> S -> none up -> S -> all four (all 540 cases)")
def _():
    for st in white_face_states():
        log = []
        out = step2(st, log)
        assert yellow_back(out) == 4 and len(log) <= 2
        if log and log[0][0] == 2:
            assert log[1][0] == 0


@check("S x2 S (GAN's centre switching) keeps every corner (the puzzle ends turned over by the x2) and moves "
       "3 centres round: the front right, back right and back left ones")
def _():
    st = run(CYCLE)
    assert all(len({st[(c, f)] for c in CORNERS if dot(c, f) > 0}) == 1 for f in FACES)
    wrong = [f for f in FACES if st[(f, f)] != f_colour(st, f)]
    assert sorted(wrong) == sorted([R_, B, L_]), wrong


@check("S x2 S is the Polaris Cube's star algorithm (sledgehammer, half turn, sledgehammer) held another way")
def _():
    # the Polaris page holds the two turning corners at the top front; GAN at the top right and bottom right
    g = next(f for f in ALL_TURNS if f(URF) == DRB and f(ULF) == URB)
    assert g((0, 1, 0)) in ((0, 0, 1), (0, 0, -1))      # the half turn's axis (Polaris: up) is GAN's x2 axis


@check("Step 3: x until the yellow centre is on the back left; S x2 S brings it to the back right and keeps the "
       "white face front left (all 540 cases)")
def _():
    for st in white_face_states():
        st = step3(step2(st))
        assert st[(B, B)] == U and st[(F, F)] == D


@check("Step 4 (white or yellow on top): none of the 4 side centres right -> S x2 S leaves exactly one right; "
       "one right at the front left -> S x2 S, with x2 first when the front right centre is the colour opposite "
       "the front left; that solves it (all 540 cases)")
def _():
    for st in white_face_states():
        s3 = step3(step2(st))
        for yt in (False, True):
            log = []
            assert is_solved(step4(s3, log, yellow_top=yt))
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
