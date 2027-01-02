"""Computer model for the 3x3 beginner guide: the layer-by-layer method of
Boaz's cubesolve beginner solver (src/cube/domain/solver/_3x3/beginner/ and
_3x3/shared/L1Cross.py in https://github.com/boaznahum/cubesolve), with Boaz's
own way for step 1, the white cross (2026-12-25).

Pieces: 6 centres, 12 edges, 8 corners, each with a position and an
orientation (3x3 rotation matrix). Axes: x = right, y = up, z = towards you.

Notation: U D L R F B turn that face 90 deg clockwise, seen from outside;
' = the other way, 2 = 180 deg. E = the middle layer between U and D, turned
like D. x, y, z turn the whole cube like R, U, F.

Colours (cubesolve's scheme), by home face: U yellow, D white, F blue,
B green, R red, L orange.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import random

FACES = {"R": (0, 1), "L": (0, -1), "U": (1, 1), "D": (1, -1), "F": (2, 1), "B": (2, -1)}
SLICES = {"E": (1, -1)}
WHOLE = {"x": (0, 1), "y": (1, 1), "z": (2, 1)}
SUFFIX = {"": 1, "2": 2, "'": 3}
I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
NORMAL = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}
FACE_OF = {v: k for k, v in NORMAL.items()}
COLOUR = {"U": "yellow", "D": "white", "F": "blue", "B": "green", "R": "red", "L": "orange"}


def quarter(ax, s):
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


PIECES = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)]
SOLVED = {p: (p, I) for p in PIECES}


def kind(p):
    return {1: "centre", 2: "edge", 3: "corner"}[sum(1 for c in p if c)]


def move(st, name):
    f, suf = name[0], name[1:]
    if f in WHOLE:
        ax, s = WHOLE[f]
        layers = (-1, 0, 1)
    elif f in SLICES:
        ax, s = SLICES[f]
        layers = (0,)
    else:
        ax, s = FACES[f]
        layers = (s,)
    m = quarter(ax, s)
    for _ in range(SUFFIX[suf]):
        st = {(app(m, p) if p[ax] in layers else p): ((h, mul(m, o)) if p[ax] in layers else (h, o))
              for p, (h, o) in st.items()}
    return st


def run(seq, st=None):
    st = dict(SOLVED) if st is None else dict(st)
    for mv in seq.split():
        st = move(st, mv)
    return st


def inverse(seq):
    inv = {"": "'", "'": "", "2": "2"}
    return " ".join(m[0] + inv[m[1:]] for m in reversed(seq.split()))


def sticker(st, p, n):
    """Home face (normal) of the sticker seen at position p facing n."""
    return app(transpose(st[p][1]), n)


def col(st, p, n):
    return COLOUR[FACE_OF[sticker(st, p, n)]]


def centre(st, n):
    """Colour of the centre on the face with normal n."""
    return col(st, n, n)


def normals(p):
    return [tuple(p[i] if k == i else 0 for k in range(3)) for i in range(3) if p[i]]


def fits(st, p):
    """The piece at p shows, on each of its faces, that face's centre colour."""
    return all(col(st, p, n) == centre(st, n) for n in normals(p))


def colours(st, p):
    return frozenset(col(st, p, n) for n in normals(p))


def wanted(st, p):
    """Colours the piece at p should have (the centres around it)."""
    return frozenset(centre(st, n) for n in normals(p))


def where(st, cols):
    """Position of the piece with these colours."""
    for p in PIECES:
        if kind(p) != "centre" and colours(st, p) == cols:
            return p
    raise KeyError(cols)


def face_normal_with(st, colour):
    for n in NORMAL.values():
        if centre(st, n) == colour:
            return n


def solved(st):
    return all(fits(st, p) for p in PIECES)


def pos(name):
    """'UFR' -> (1, 1, 1)."""
    v = [0, 0, 0]
    for ch in name:
        n = NORMAL[ch]
        for i in range(3):
            v[i] += n[i]
    return tuple(v)


# ---- the method (as in cubesolve's BeginnerSolver3x3, but for step 1) -----------------------
# Step 1 cross and step 2 corners are built with the white face UP.
# Step 1 is Boaz's own way (2026-12-25), not cubesolve's: no middle-layer turns. One idea: turn the top so that the
# edge's place is where the edge can reach it, put the edge in, turn the top back. The place is empty, so the turn that
# puts the edge in moves no edge that is done.
CROSS_OUT = "R'"                       # an edge on top, turned to UR -> FR (then the top back)
CROSS_FLIPPED = "U' R' U F'"           # an edge in its place but flipped: the same, and in again
CROSS_RIGHT_SIDE = "F'"                # edge at FR, white facing right
CROSS_LEFT_SIDE = "F"                  # edge at FL, white facing left
CROSS_RIGHT_FRONT = "U' R U"           # edge at FR, white facing front
CROSS_LEFT_FRONT = "U L' U'"           # edge at FL, white facing front
CROSS_BACK_RIGHT_BACK = "U' R' U"      # edge at BR, white facing back
CROSS_BACK_LEFT_BACK = "U L U'"        # edge at BL, white facing back
CROSS_BACK_RIGHT_SIDE = "y U2 R U2 y'" # edge at BR, white facing right: the whole cube turns, so that nothing is turned on the back (Boaz, 2026-12-26)
CROSS_BACK_LEFT_SIDE = "y' U2 L' U2 y" # edge at BL, white facing left
CROSS_BACK_RIGHT_ADV = "U2 B U2"       # the same without turning the cube: the note "A little more advanced"
CROSS_BACK_LEFT_ADV = "U2 B' U2"
CROSS_BOTTOM_DOWN = "F2"               # edge at DF, white facing down
CROSS_BOTTOM_FRONT = "F' U' R U"       # edge at DF, white facing front: to FR, then as there
CROSS_DOWN_FRONT = "F' R' D' R F2"     # not on the page any more; the videos made before 2026-12-25 use it
# where the edge is, which face its white is on -> the moves
CROSS_CASES = {("FR", "R"): CROSS_RIGHT_SIDE, ("FL", "L"): CROSS_LEFT_SIDE,
               ("FR", "F"): CROSS_RIGHT_FRONT, ("FL", "F"): CROSS_LEFT_FRONT,
               ("BR", "B"): CROSS_BACK_RIGHT_BACK, ("BL", "B"): CROSS_BACK_LEFT_BACK,
               ("BR", "R"): CROSS_BACK_RIGHT_SIDE, ("BL", "L"): CROSS_BACK_LEFT_SIDE,
               ("DF", "D"): CROSS_BOTTOM_DOWN, ("DF", "F"): CROSS_BOTTOM_FRONT}
CORNER_WHITE_DOWN = "R' D2 R D"       # corner at DFR with white facing down: turn it
CORNER_WHITE_FRONT = "D' R' D R"      # corner at DFR, white facing front -> UFR
CORNER_WHITE_RIGHT = "D F D' F'"      # corner at DFR, white facing right -> UFR
CORNER_OUT = {"UFR": "R' D' R", "UBR": "B' D' B", "UBL": "B D' B'", "UFL": "F' D' F"}
# Step 3 onwards: yellow UP.
EDGE_RIGHT = "U R U' R' U' F' U F"    # UF -> FR
EDGE_LEFT = "U' L' U L U F U' F'"     # UF -> FL
FUR = "F U R U' R' F'"                # yellow cross: dot (then U and FRU), L shape
FRU = "F R U R' U' F'"                # yellow cross: line
DOT = FUR + " U " + FRU            # the same, all in one row, as the picture of the dot shows it
SWAP = "R U R' U R U2 R' U"           # swaps the UF and UL edges (yellow cross kept)
CYCLE = "U R U' L' U R' U' L"         # 3 top corners anticlockwise (from above), UFR stays
CYCLE_BACK = "L' U R U' L U R' U'"    # the reverse; not on the page any more (Boaz, 2026-12-25: one sequence, twice if needed).
                                      # The bandaged 5x5 and the videos made before that use it
TWIST = "R' D' R D R' D' R D"         # (R' D' R D) x2: turns UFR's corner a third


class Solver:
    """Runs the method on a state, recording every move. Mirrors cubesolve's steps."""

    def __init__(self, st):
        self.st, self.moves = st, []

    def play(self, seq):
        if seq:
            self.st = run(seq, self.st)
            self.moves += seq.split()

    # -- helpers in the current frame --
    def turn_until(self, cond, mv="y"):
        for _ in range(4):
            if cond():
                return
            self.play(mv)
        raise AssertionError("no turn works")

    def bring_up(self, colour):
        n = face_normal_with(self.st, colour)
        self.play({(0, 1, 0): "", (0, -1, 0): "x2", (0, 0, 1): "x", (0, 0, -1): "x'",
                   (1, 0, 0): "z'", (-1, 0, 0): "z"}[n])

    # -- step 1: white cross, white up --
    def cross(self):
        self.bring_up("white")
        targets = [frozenset({"white", c}) for c in ("blue", "red", "green", "orange")]
        for i, t in enumerate(targets):
            before = [u for u in targets if fits(self.st, where(self.st, u))]
            self.cross_edge(t)
            assert all(fits(self.st, where(self.st, u)) for u in before + targets[:i + 1])     # nothing that was done is lost

    def cross_edge(self, t):
        if fits(self.st, where(self.st, t)):
            return
        other = [c for c in t if c != "white"][0]
        self.turn_until(lambda: centre(self.st, NORMAL["F"]) == other)
        at = lambda k: where(self.st, t) == pos(k)
        if where(self.st, t)[1] == 1:              # on top, wrong: down, beside its place
            turn = {pos("UR"): "", pos("UB"): "U", pos("UL"): "U2", pos("UF"): "U'"}[where(self.st, t)]
            self.play(" ".join(m for m in (turn, CROSS_OUT, inverse(turn)) if m))
        elif where(self.st, t)[1] == -1:
            self.turn_until(lambda: at("DF"), "D")
        place = next(k for k in ("FR", "FL", "BR", "BL", "DF") if at(k))
        white = next(f for f in place if col(self.st, pos(place), NORMAL[f]) == "white")
        self.play(CROSS_CASES[place, white])
        assert fits(self.st, pos("UF"))

    # -- step 2: white corners, white up --
    def corners(self):
        for others in (("blue", "red"), ("red", "green"), ("green", "orange"), ("orange", "blue")):
            self.corner(frozenset({"white", *others}))

    def corner(self, t):
        # turn the cube so the target slot is at UFR
        self.turn_until(lambda: wanted(self.st, pos("UFR")) == t)
        p = where(self.st, t)
        if p == pos("UFR") and fits(self.st, p):
            return
        if p[1] == 1:
            self.turn_until(lambda: where(self.st, t) == pos("UFR"))          # always from the same place, then its own place back
            self.play(CORNER_OUT["UFR"])
            self.turn_until(lambda: wanted(self.st, pos("UFR")) == t)
        self.turn_until(lambda: where(self.st, t) == pos("DFR"), "D")
        if col(self.st, pos("DFR"), NORMAL["D"]) == "white":
            self.play(CORNER_WHITE_DOWN)
        if col(self.st, pos("DFR"), NORMAL["F"]) == "white":
            self.play(CORNER_WHITE_FRONT)
        else:
            self.play(CORNER_WHITE_RIGHT)
        assert fits(self.st, pos("UFR"))

    # -- step 3: middle layer, yellow up --
    def middle(self):
        self.bring_up("yellow")
        for _ in range(12):
            todo = [p for p in (pos("FR"), pos("FL"), pos("BR"), pos("BL")) if not fits(self.st, p)]
            if not todo:
                return
            top = [p for p in (pos("UF"), pos("UR"), pos("UB"), pos("UL"))
                   if "yellow" not in colours(self.st, p)]
            if top:
                t = colours(self.st, top[0])
                side = col(self.st, top[0], [n for n in normals(top[0]) if n[1] == 0][0])
                self.turn_until(lambda: centre(self.st, NORMAL["F"]) == side)
                self.turn_until(lambda: where(self.st, t) == pos("UF") and
                                col(self.st, pos("UF"), NORMAL["F"]) == side, "U")
                goes_right = wanted(self.st, pos("FR")) == t
                self.play(EDGE_RIGHT if goes_right else EDGE_LEFT)
            else:                                   # stuck in a wrong slot: lift it out
                p = todo[0]
                self.turn_until(lambda: not fits(self.st, pos("FR")) and
                                "yellow" not in colours(self.st, pos("FR")))
                self.play(EDGE_RIGHT)
        raise AssertionError("middle layer not done")

    # -- step 4: yellow cross, then its sides --
    def yellow_up(self, p):
        return col(self.st, p, NORMAL["U"]) == "yellow"

    def yellow_cross(self):
        e = {k: self.yellow_up(pos(k)) for k in ("UL", "UR", "UB", "UF")}
        n = sum(e.values())
        assert n in (0, 2, 4)
        if n == 4:
            return
        if n == 0:
            self.play(FUR)
            self.play("U")
            self.play(FRU)
        elif e["UL"] and e["UR"]:
            self.play(FRU)
        elif e["UB"] and e["UF"]:
            self.play("U")
            self.play(FRU)
        else:
            self.turn_until(lambda: self.yellow_up(pos("UL")) and self.yellow_up(pos("UB")), "U")
            self.play(FUR)
        assert all(self.yellow_up(pos(k)) for k in ("UL", "UR", "UB", "UF"))

    def cross_sides(self):
        self.turn_until(lambda: fits(self.st, pos("UR")), "U")
        if not fits(self.st, pos("UB")):
            if where(self.st, wanted(self.st, pos("UB"))) == pos("UL"):
                self.play("U'")
                self.play(SWAP)
                self.play("U")
            else:
                self.play(SWAP)
                self.play("U'")
                self.play(SWAP)
                self.play("U")
        if not fits(self.st, pos("UL")):
            self.play(SWAP)
        assert all(fits(self.st, pos(k)) for k in ("UF", "UR", "UB", "UL"))

    # -- step 5: yellow corners to their places --
    def in_place(self, p):
        return colours(self.st, p) == wanted(self.st, p)

    def corner_places(self):
        top = [pos(k) for k in ("UFR", "UFL", "UBL", "UBR")]
        if not any(self.in_place(p) for p in top):
            self.play(CYCLE)                         # from any angle; then one is in place
        assert any(self.in_place(p) for p in top)
        self.turn_until(lambda: self.in_place(pos("UFR")))
        if not all(self.in_place(p) for p in top):
            # one sequence only, once or twice (Boaz, 2026-12-25; cubesolve does the same)
            self.play(CYCLE)
            if not all(self.in_place(p) for p in top):
                self.play(CYCLE)
        assert all(self.in_place(p) for p in top)

    # -- step 6: twist yellow corners, turning only U between --
    def corner_twists(self):
        for _ in range(4):
            if col(self.st, pos("UFR"), NORMAL["U"]) != "yellow":
                n = 1 if col(self.st, pos("UFR"), NORMAL["R"]) == "yellow" else 2
                self.play(" ".join([TWIST] * n))
            self.play("U'")
        self.turn_until(lambda: solved(self.st), "U")

    def solve(self):
        self.cross()
        s1 = self.st
        self.corners()
        s2 = self.st
        self.middle()
        s3 = self.st
        self.yellow_cross()
        self.cross_sides()
        s4 = self.st
        self.corner_places()
        self.corner_twists()
        assert solved(self.st)
        return s1, s2, s3, s4


# ---- checks -------------------------------------------------------------------
CHECKS = [
    ("Step 1: edge on top, turned to the right (U, U2 or U'): down to the front right, then the top back", CROSS_OUT),
    ("Step 1: edge in its place but flipped", CROSS_FLIPPED),
    ("Step 1: edge at the front right, white facing right", CROSS_RIGHT_SIDE),
    ("Step 1: edge at the front left, white facing left", CROSS_LEFT_SIDE),
    ("Step 1: edge at the front right, white facing front", CROSS_RIGHT_FRONT),
    ("Step 1: edge at the front left, white facing front", CROSS_LEFT_FRONT),
    ("Step 1: edge at the back right, white facing back", CROSS_BACK_RIGHT_BACK),
    ("Step 1: edge at the back left, white facing back", CROSS_BACK_LEFT_BACK),
    ("Step 1: edge at the back right, white facing right", CROSS_BACK_RIGHT_SIDE),
    ("Step 1: edge at the back left, white facing left", CROSS_BACK_LEFT_SIDE),
    ("Step 1, a little more advanced: edge at the back right, white facing right", CROSS_BACK_RIGHT_ADV),
    ("Step 1, a little more advanced: edge at the back left, white facing left", CROSS_BACK_LEFT_ADV),
    ("Step 1: edge under its place, white facing down", CROSS_BOTTOM_DOWN),
    ("Step 1: edge under its place, white facing front", CROSS_BOTTOM_FRONT),
    ("Step 2: corner below its place, white facing front", CORNER_WHITE_FRONT),
    ("Step 2: corner below its place, white facing right", CORNER_WHITE_RIGHT),
    ("Step 2: corner below its place, white facing down", CORNER_WHITE_DOWN),
    *[(f"Step 2: corner stuck at {k}: take it down", v) for k, v in CORNER_OUT.items()],
    ("Step 3: middle edge to the right", EDGE_RIGHT),
    ("Step 3: middle edge to the left", EDGE_LEFT),
    ("Step 4: yellow cross, L shape (and dot)", FUR),
    ("Step 4: yellow cross, line (and dot)", FRU),
    ("Step 4: yellow cross, the dot in one row", DOT),
    ("Step 4: swap the front and left edges", SWAP),
    ("Step 5: cycle three corners anticlockwise; twice: clockwise", CYCLE),
    ("Step 6: twist the front-right corner", TWIST),
]


def moved(st):
    return {p for p, (h, o) in st.items() if h != p or o != I}


def layer(y):
    return {p for p in PIECES if p[1] == y}


def check_sequences():
    def keep(st, ps):
        return all(st[p] == (p, I) for p in ps)

    # Step 1 (white up): the white-blue edge anywhere, either way round; the other three edges of the cross are done and
    # must be done after every case. The page's words as a table: (where, which face white is on) -> moves, where it goes.
    done = lambda st: all(fits(st, pos(k)) for k in ("UR", "UB", "UL"))
    edge = frozenset({"white", "blue"})
    white = lambda st: next(n for n in normals(where(st, edge)) if col(st, where(st, edge), n) == "white")
    seen = {}
    todo = [run("z2")]                              # every place and way round, with the other three done
    while todo:
        st = todo.pop()
        key = where(st, edge), white(st)
        if done(st) and key not in seen:
            seen[key] = st
            todo += [run(seq, st) for seq in ("D", "F", "F'", "F2", *CROSS_CASES.values())]
    assert len(seen) == 18                          # 4 in the middle and 4 at the bottom, both ways, and 2 at its place
    for (at, face), seq in {**CROSS_CASES, ("UF", "F"): CROSS_FLIPPED}.items():
        st = run(seq, seen[pos(at), NORMAL[face]])
        assert done(st) and fits(st, pos("UF")), (at, face, seq)
    for (at, face), short in {("BR", "R"): CROSS_BACK_RIGHT_ADV, ("BL", "L"): CROSS_BACK_LEFT_ADV}.items():
        assert run(short, seen[pos(at), NORMAL[face]]) == run(CROSS_CASES[at, face], seen[pos(at), NORMAL[face]])      # the same cube
    assert not any("B" in seq for seq in CROSS_CASES.values())
    # on top, wrong: it sits in the place of another edge, so that one isn't done; those that were stay done
    for k, turn in (("UR", ""), ("UB", "U"), ("UL", "U2"), ("UF", "U'")):
        for bad in ("", "flip"):
            st = run("z2" + {"": " U" if k != "UF" else " F R U' R' U", "flip": " F R U' R'"}[bad])
            t = colours(st, pos(k))
            if "white" not in t or fits(st, pos(k)):
                continue
            ok = [j for j in ("UF", "UR", "UB", "UL") if fits(st, pos(j))]
            after = run(" ".join(m for m in (turn, CROSS_OUT, inverse(turn)) if m), st)
            assert where(after, t) == pos("FR") and all(fits(after, pos(j)) for j in ok)
    print("ok  Step 1: every case brings the edge to its place, or beside it; the cross edges that are done stay")

    # Step 2 (white up): each insert takes DFR to UFR and keeps the whole top layer otherwise
    for seq, face in ((CORNER_WHITE_FRONT, "F"), (CORNER_WHITE_RIGHT, "R")):
        st = run("z2 " + inverse(seq))
        assert where(st, wanted(st, pos("UFR"))) == pos("DFR")
        assert col(st, pos("DFR"), NORMAL[face]) == "white"
        top_ok = [p for p in layer(1) if p != pos("UFR")]
        assert all(fits(st, p) for p in top_ok)
        st = run(seq, st)
        assert all(fits(st, p) for p in layer(1))
    for nxt in (CORNER_WHITE_FRONT, CORNER_WHITE_RIGHT):
        st = run("z2 " + inverse(CORNER_WHITE_DOWN + " " + nxt))
        if col(st, pos("DFR"), NORMAL["D"]) == "white":
            break
    assert col(st, pos("DFR"), NORMAL["D"]) == "white"
    st = run(CORNER_WHITE_DOWN, st)
    assert where(st, wanted(st, pos("UFR"))) == pos("DFR") and col(st, pos("DFR"), NORMAL["D"]) != "white"
    assert all(fits(st, p) for p in layer(1) if p != pos("UFR"))
    print("ok  Step 2: D' R' D R / D F D' F' put the DFR corner in; R' D2 R D turns a white-down corner; "
          "the rest of the top layer stays")
    for k, seq in CORNER_OUT.items():
        st = run("z2 " + seq)
        assert where(st, frozenset(col(run("z2"), pos(k), n) for n in normals(pos(k)))) [1] == -1
        assert all(fits(st, p) for p in layer(1) if p != pos(k))
    print("ok  Step 2: R' D' R, B' D' B, B D' B', F' D' F take a top corner down, rest of the top layer stays")

    # Step 3 (yellow up): bottom two layers kept except the target slot
    for seq, slot in ((EDGE_RIGHT, "FR"), (EDGE_LEFT, "FL")):
        st = run(seq)
        assert keep(st, layer(-1) | {p for p in layer(0) if p != pos(slot)})
        inv = run(inverse(seq))
        assert inv[pos("UF")][0] == pos(slot) and sticker(inv, pos("UF"), NORMAL["F"]) == NORMAL["F"]
    print("ok  Step 3: middle-layer moves take UF to FR / FL, bottom layer kept")

    # Step 4
    st = run(FRU)
    assert keep(st, layer(-1) | layer(0))
    print("ok  Step 4: F R U R' U' F' and F U R U' R' F' keep the bottom two layers")
    # which three edges they move, and which of them turn over (#277): the pictures of step 4a show this
    for seq, ways in ((FRU, {"UF": ("UR", True), "UR": ("UB", False), "UB": ("UF", True)}),
                      (FUR, {"UF": ("UB", True), "UR": ("UF", True), "UB": ("UR", False)})):
        st = run(seq)
        assert keep(st, layer(-1) | layer(0)) and st[pos("UL")] == (pos("UL"), I)
        for a, (b, turned) in ways.items():
            assert st[pos(b)][0] == pos(a) and (col(st, pos(b), NORMAL["U"]) != "yellow") == turned, (seq, a)
    print("ok  Step 4: F R U R' U' F' and F U R U' R' F' move three top edges round and turn two of them over; the left one stays")
    # the Beginner way of 4a: only FUR, from a dot to a line, an L and the cross (Boaz, 2027-01-01)
    def ups(st):
        return {k for k in ("UF", "UR", "UB", "UL") if col(st, pos(k), NORMAL["U"]) == "yellow"}
    for cross in (SOLVED, run(SWAP), run("U " + CYCLE)):
        st = run(inverse(FUR + " U " + FUR + " " + FUR), cross)
        assert ups(st) == set()
        for seq, want in ((FUR, {"UF", "UB"}), ("U", {"UL", "UR"}), (FUR, {"UL", "UB"}), (FUR, {"UF", "UR", "UB", "UL"})):
            st = run(seq, st)
            assert ups(st) == want, (seq, ups(st))
    print("ok  Step 4, Beginner: F U R U' R' F' alone makes a line of a dot, an L of a line, the cross of an L")
    st = run(SWAP)
    assert keep(st, layer(-1) | layer(0))
    assert st[pos("UF")][0] == pos("UL") and st[pos("UL")][0] == pos("UF")
    assert all(col(st, pos(k), NORMAL["U"]) == "yellow" for k in ("UF", "UR", "UB", "UL"))
    assert st[pos("UR")] == (pos("UR"), I) and st[pos("UB")] == (pos("UB"), I)
    print("ok  Step 4: R U R' U R U2 R' U swaps the UF and UL edges, cross stays yellow, "
          "bottom two layers kept")
    # Step 5
    st = run(CYCLE)
    assert keep(st, layer(-1) | layer(0)) and all(fits(st, pos(k)) for k in ("UF", "UR", "UB", "UL"))
    assert st[pos("UFR")][0] == pos("UFR")
    cyc = {k: st[pos(k)][0] for k in ("UFL", "UBL", "UBR")}
    assert set(cyc.values()) == {pos("UFL"), pos("UBL"), pos("UBR")} and all(cyc[k] != pos(k) for k in cyc)
    print("ok  Step 5: U R U' L' U R' U' L cycles UFL, UBL, UBR; UFR and everything else stay")
    # directions, seen from above: CYCLE takes UBR -> UBL -> UFL -> UBR (anticlockwise),
    # CYCLE_BACK the other way; CYCLE twice moves the corners like CYCLE_BACK once
    def goes(seq):
        st = run(seq)
        return {st[p][0]: p for p in layer(1) if kind(p) == "corner" and st[p][0] != p}
    assert goes(CYCLE) == {pos("UBR"): pos("UBL"), pos("UBL"): pos("UFL"), pos("UFL"): pos("UBR")}
    assert goes(CYCLE_BACK) == {v: k for k, v in goes(CYCLE).items()}
    assert goes(CYCLE + " " + CYCLE) == goes(CYCLE_BACK)
    st = run(CYCLE_BACK)
    assert keep(st, layer(-1) | layer(0)) and all(fits(st, pos(k)) for k in ("UF", "UR", "UB", "UL"))
    print("ok  Step 5: the sequence goes anticlockwise, seen from above; twice moves the three corners clockwise, as its reverse")
    # Step 6
    st = run(TWIST)
    assert moved(st) & layer(1) == {pos("UFR")} and st[pos("UFR")][0] == pos("UFR")
    st3 = run(TWIST * 0 + " ".join([TWIST] * 3))
    assert st3 == SOLVED
    print("ok  Step 6: (R' D' R D) x2 twists only UFR in the top layer (the lower layers are disturbed); "
          "three times = back to start")


def check_method(n=300):
    rnd = random.Random(7)
    names = [f + s for f in FACES for s in SUFFIX]
    lengths = []
    for _ in range(n):
        scramble = " ".join(rnd.choice(names) for _ in range(25))
        s = Solver(run(scramble))
        s.solve()
        lengths.append(len(s.moves))
    print(f"ok  the whole method solves {n} random scrambles "
          f"({min(lengths)}-{max(lengths)} moves, rotations included)")


def check_step6_bottom():
    # Twists mess up the bottom, but after the last corner and U turns, it comes back.
    rnd = random.Random(3)
    for _ in range(100):
        s = Solver(run(" ".join(rnd.choice([f + x for f in FACES for x in SUFFIX]) for _ in range(25))))
        s.cross(); s.corners(); s.middle(); s.yellow_cross(); s.cross_sides(); s.corner_places()
        s.corner_twists()
        assert solved(s.st)
    print("ok  Step 6: twisting corner after corner, turning only U between, the bottom comes back every time")


def check_fewer_sequences():
    # The beginner mode of apps/beginner-3x3 uses fewer of the page's sequences: one for the yellow cross, and the corners go round one way only.
    rnd = random.Random(5)
    seen = set()
    for _ in range(100):
        s = Solver(run(" ".join(rnd.choice([f + x for f in FACES for x in SUFFIX]) for _ in range(25))))
        s.cross(); s.corners(); s.middle()
        names, start = [], dict(s.st)
        while True:
            up = {k for k in ("UF", "UR", "UB", "UL") if s.yellow_up(pos(k))}
            names.append({0: "dot", 4: "cross"}.get(len(up)) or ("line" if up in ({"UF", "UB"}, {"UL", "UR"}) else "L"))
            if len(up) == 4:
                break
            # held as on the page: the L at the left and the back, the line from left to right
            while up and not {"L": {"UB", "UL"}, "line": {"UL", "UR"}}[names[-1]] == {k for k in ("UF", "UR", "UB", "UL") if s.yellow_up(pos(k))}:
                s.play("U")
            s.play(FRU)
        assert names == ["dot", "L", "line", "cross"][4 - len(names):], names
        if names[0] == "dot":
            after = run(DOT, start)
            assert all(col(after, pos(k), NORMAL["U"]) == "yellow" for k in ("UF", "UR", "UB", "UL"))
            assert all(fits(after, p) for p in PIECES if p[1] != 1)
        seen.add(names[0])
    assert {"dot", "L", "line"} <= seen
    print("ok  F R U R' U' F' alone: a dot becomes an L, an L a line, a line the cross; the dot in one row, too")
    twice, back = run(CYCLE + " " + CYCLE), run(CYCLE_BACK)
    assert all(twice[pos(k)][0] == back[pos(k)][0] for k in ("UFR", "UBR", "UBL", "UFL"))
    print("ok  the corner sequence twice puts the corners where its reverse does")


TOP_CORNERS = ("UFR", "UFL", "UBL", "UBR")


def times_round(home="UFL"):
    """{place: how many times to do CYCLE until the corner from there is at home}: for the corner that belongs at home."""
    out = {}
    for k in TOP_CORNERS[1:]:
        st, n = SOLVED, 0
        while st[pos(home)][0] != pos(k):
            st, n = run(CYCLE, st), n + 1
            assert n < 3
        out[k] = n
    return out


def times_twist():
    """{face: how many times to do TWIST until the yellow that the top front right corner has on that face is on top}."""
    out = {}
    for k in range(3):
        st = run(" ".join([TWIST] * k))
        f = next(f for f in "URF" if col(st, pos("UFR"), NORMAL[f]) == "yellow")
        n = 0
        while col(st, pos("UFR"), NORMAL["U"]) != "yellow":
            st, n = run(TWIST, st), n + 1
            assert n < 3
        out[f] = n
    return out


def check_times():
    """The numbers in the pictures times-round and times-twist (#285), for every cube that can come to steps 5 and 6 (two layers
    and the yellow cross done): after so many times it is done, and not before. Round: for each of the three corners, not only
    the one of the picture."""
    assert times_round() == {"UFL": 0, "UBL": 1, "UBR": 2} and times_twist() == {"U": 0, "R": 1, "F": 2}
    steps = [q for k in ("", "U", "U2", "U'") for q in (f"{k} {CYCLE} {inverse(k)}", f"{k} {TWIST} U' {TWIST} {TWIST} U {inverse(k)}")]
    seen, todo = {}, [SOLVED]
    while todo:
        st = todo.pop()
        key = tuple(st[pos(k)] for k in TOP_CORNERS)
        if key not in seen:
            assert all(fits(st, p) for p in PIECES if pos("U")[1] != p[1] or kind(p) != "corner")
            seen[key] = st
            todo += [run(q, st) for q in steps]
    assert len(seen) == 12 * 27, len(seen)
    here = lambda st: [k for k in TOP_CORNERS if colours(st, pos(k)) == wanted(st, pos(k))]
    cycles = 0
    for st in seen.values():
        if here(st) == ["UFR"]:
            ends = [run(" ".join([CYCLE] * k), st) for k in (1, 2)]
            for home in TOP_CORNERS[1:]:
                n = times_round(home)[next(k for k in TOP_CORNERS if pos(k) == where(st, wanted(st, pos(home))))]
                assert [len(here(e)) == 4 for e in ends[:n]] == [False] * (n - 1) + [True]
            cycles += 1
        n = times_twist()[next(f for f in "URF" if col(st, pos("UFR"), NORMAL[f]) == "yellow")]
        ends = [run(" ".join([TWIST] * k), st) for k in range(1, n + 1)]
        assert [col(e, pos("UFR"), NORMAL["U"]) == "yellow" for e in ends] == [False] * (n - 1) + [True] * (n > 0)
        assert all(e[pos(k)] == st[pos(k)] for e in ends for k in TOP_CORNERS[1:])
    assert cycles == 2 * 27, cycles
    print(f"ok  The numbers in the pictures: {cycles} cubes with only the front right corner in its place, {len(seen)} cubes for how it is turned")


if __name__ == "__main__":
    check_sequences()
    check_times()
    check_fewer_sequences()
    check_method()
    check_step6_bottom()
    print("all checks passed")
