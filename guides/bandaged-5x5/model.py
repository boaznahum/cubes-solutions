"""Computer model for the bandaged 5x5 (a 5x5 with some pieces joined in pairs
by one long tile).

Coordinates: x = right, y = up, z = towards you, each -2..2. A piece is at a
position p; a sticker is (p, n), n = the outward normal of the face it is on.
150 stickers; a state is a tuple: state[i] = the home sticker now at slot i.

Notation (the page's): U D L R F B turn that face (the outer layer) 90 deg
clockwise seen from outside; ' = the other way, 2 = 180 deg.
  u d l r f b = the second layer alone, turned like its face.
  Uw Dw Lw Rw Fw Bw = outer + second layer together ("wide").
  M E S = the middle layer, turned like L, D, F.
  x y z = the whole cube, like R, U, F.

Colours (as the 3x3 beginner guide): U yellow, D white, F blue, B green,
R red, L orange.

Bars: a bar joins two neighbouring pieces. Two kinds are seen on Boaz's
puzzle (photo, 2026-12-19): a corner + the wing next to it, and an edge
middle + the T-centre next to it. A turn is allowed only if no bar has one
piece in the turning layers and the other outside them.

Run:  python3 model.py        (prints each check; fails loudly if one is wrong)
"""
import itertools
import os
import random

N = 5
R2 = range(-2, 3)
AX = {"x": 0, "y": 1, "z": 2}
NORMAL = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}
FACE_OF = {v: k for k, v in NORMAL.items()}
COLOUR = {"U": "yellow", "D": "white", "F": "blue", "B": "green", "R": "red", "L": "orange"}


def rot(p, ax, k):
    """Rotate point p about axis ax by k quarter turns, counter-clockwise seen
    from the + end of the axis (right-hand rule)."""
    p = list(p)
    i, j = [(1, 2), (2, 0), (0, 1)][ax]
    for _ in range(k % 4):
        p[i], p[j] = -p[j], p[i]
    return tuple(p)


POSITIONS = [(x, y, z) for x in R2 for y in R2 for z in R2 if 2 in map(abs, (x, y, z))]
STICKERS = []
for p in POSITIONS:
    for ax in range(3):
        if abs(p[ax]) == 2:
            n = [0, 0, 0]
            n[ax] = 1 if p[ax] > 0 else -1
            STICKERS.append((p, tuple(n)))
SIDX = {s: i for i, s in enumerate(STICKERS)}
NS = len(STICKERS)
assert NS == 150


def kind(p):
    a = sorted(abs(c) for c in p)
    return {(2, 2, 2): "corner", (0, 2, 2): "midge", (1, 2, 2): "wing", (1, 1, 2): "x",
            (0, 1, 2): "t", (0, 0, 2): "centre"}[tuple(a)]


def piece_stickers(p):
    return [i for i, (q, n) in enumerate(STICKERS) if q == p]


PIECE_ST = {p: piece_stickers(p) for p in POSITIONS}

# ---------------------------------------------------------------- moves
# A move: (axis, set of layers along that axis, quarter turns counter-
# clockwise seen from + end).
FACE_MOVE = {"R": (0, 1, -1), "L": (0, -1, 1), "U": (1, 1, -1), "D": (1, -1, 1),
             "F": (2, 1, -1), "B": (2, -1, 1)}  # axis, side, k for clockwise


def move_spec(name):
    base = name.rstrip("'2")
    suf = name[len(base):]
    times = {"": 1, "'": 3, "2": 2}[suf]
    if base in ("x", "y", "z"):
        ax = AX[base]
        k = -1
        layers = set(R2)
    elif base in ("M", "E", "S"):
        ax, k = {"M": (0, 1), "E": (1, 1), "S": (2, -1)}[base]
        layers = {0}
    elif base.endswith("w"):
        ax, side, k = FACE_MOVE[base[0]]
        layers = {2 * side, side}
    elif base.upper() in FACE_MOVE and base.islower():
        ax, side, k = FACE_MOVE[base.upper()]
        layers = {side}
    elif base in FACE_MOVE:
        ax, side, k = FACE_MOVE[base]
        layers = {2 * side}
    else:
        raise ValueError(name)
    return ax, frozenset(layers), (k * times) % 4


_PERM = {}


def perm(name):
    """perm[i] = slot that the sticker in slot i goes to."""
    if name not in _PERM:
        ax, layers, k = move_spec(name)
        out = []
        for (p, n) in STICKERS:
            if p[ax] in layers:
                out.append(SIDX[(rot(p, ax, k), rot(n, ax, k))])
            else:
                out.append(SIDX[(p, n)])
        _PERM[name] = out
    return _PERM[name]


SOLVED = tuple(range(NS))


def apply(state, name):
    pm = perm(name)
    new = [0] * NS
    for i, s in enumerate(state):
        new[pm[i]] = s
    return tuple(new)


def run(seq, state=SOLVED, bars=None, check=False):
    """Apply a sequence. With check=True, raise if a turn is blocked by a bar."""
    for mv in seq.split():
        if check and bars is not None and not allowed(state, mv, bars):
            raise Blocked(mv)
        state = apply(state, mv)
    return state


class Blocked(Exception):
    pass


def invert(seq):
    out = []
    for mv in reversed(seq.split()):
        if mv.endswith("2"):
            out.append(mv)
        elif mv.endswith("'"):
            out.append(mv[:-1])
        else:
            out.append(mv + "'")
    return " ".join(out)


# ---------------------------------------------------------------- pieces
def where(state):
    """home piece position -> current position."""
    loc = {}
    for slot, s in enumerate(state):
        hp = STICKERS[s][0]
        loc[hp] = STICKERS[slot][0]
    return loc


def colour_at(state, slot):
    return FACE_OF[STICKERS[state[slot]][1]]


def facelet(state, face, row, col):
    """Colour (home face letter) of the sticker at row, col (1..5) of a face, seen from outside
    with the usual holding: U seen with F at the bottom, D with F at the top, sides with U on top."""
    return colour_at(state, SIDX[grid_sticker(face, row, col)])


def grid_sticker(face, row, col):
    a, b = col - 3, 3 - row  # right, up in the face's own view
    n = NORMAL[face]
    if face == "F":
        p = (a, b, 2)
    elif face == "B":
        p = (-a, b, -2)
    elif face == "R":
        p = (2, b, -a)
    elif face == "L":
        p = (-2, b, a)
    elif face == "U":
        p = (a, 2, -b)
    else:  # D
        p = (a, -2, b)
    return (p, n)


# ---------------------------------------------------------------- bars
def allowed(state, mv, bars):
    ax, layers, k = move_spec(mv)
    loc = where(state)
    for a, b in bars:
        pa, pb = loc[a], loc[b]
        if (pa[ax] in layers) != (pb[ax] in layers):
            return False
    return True


def blocked_cuts(state, bars):
    """Outer cuts crossed by a bar, as face letters: 'U' = the cut between the
    top layer and the second layer."""
    loc = where(state)
    out = set()
    for a, b in bars:
        pa, pb = loc[a], loc[b]
        for ax in range(3):
            if pa[ax] != pb[ax]:
                lo, hi = sorted((pa[ax], pb[ax]))
                face = {(0, 1): "R", (0, -1): "L", (1, 1): "U", (1, -1): "D", (2, 1): "F", (2, -1): "B"}
                if (lo, hi) == (1, 2):
                    out.add(face[(ax, 1)])
                elif (lo, hi) == (-2, -1):
                    out.add(face[(ax, -1)])
                else:
                    out.add("inner")
    return out


def neighbours(p):
    for ax in range(3):
        for d in (-1, 1):
            q = list(p)
            q[ax] += d
            q = tuple(q)
            if q in PIECE_ST:
                yield q


def all_bar_slots():
    """Every possible bar of the three kinds seen, as (piece, piece, face it shows on)."""
    out = []
    for p in POSITIONS:
        if kind(p) not in ("corner", "midge", "wing"):
            continue
        for q in neighbours(p):
            if (kind(p), kind(q)) in (("corner", "wing"), ("midge", "t"), ("wing", "x")):
                # the tile is on a face both pieces share
                for ax in range(3):
                    if abs(p[ax]) == 2 and p[ax] == q[ax]:
                        out.append((p, q, ax))
    return out


def random_layout(rng, n_corner=3, n_midge=3):
    """A random layout: bars that share no piece, one per face (the face the
    tile is on), n_corner of the corner + wing kind."""
    slots = all_bar_slots()
    while True:
        faces = list(NORMAL)
        rng.shuffle(faces)
        kinds = ["corner"] * n_corner + ["midge"] * n_midge
        used = set()
        bars = []
        ok = True
        for face, kd in zip(faces, kinds):
            n = NORMAL[face]
            ax = [i for i in range(3) if n[i]][0]
            cand = [(p, q) for p, q, a in slots if a == ax and p[ax] == 2 * n[ax] and kind(p) == kd
                    and p not in used and q not in used]
            if not cand:
                ok = False
                break
            p, q = rng.choice(cand)
            used |= {p, q}
            bars.append((p, q))
        if ok:
            return bars


# The layout of the long tiles when solved: the maker's net (Calvin's Puzzle
# 5x5x5 Bandage Cube B455, shop listing found by Boaz, 2026-12-20). On each of
# the four side faces, the two rows next to the yellow face are five upright
# tiles: every corner, edge half and edge middle next to yellow is joined to the
# piece under it (a corner to an edge half, an edge half to an X-centre, an edge
# middle to a T-centre). 16 pairs, 20 tiles. It agrees with what Boaz's six
# photos of the scrambled puzzle showed (each side colour with 2 corner tiles,
# 1 edge-middle tile and 2 edge-half tiles).
BARS = sorted((p, (p[0], 1, p[2])) for p in POSITIONS
              if p[1] == 2 and max(abs(p[0]), abs(p[2])) == 2)

# The first guess (one photo, 2026-12-19): only the corner and edge-middle tiles.
# The earlier draft of steps 2 to 4 (TOOLS below) was built for it; it is kept
# for the rework and is not on the page.
BARS_GUESS = sorted({(p, q) for p, q, a in all_bar_slots()
                     if p[1] == 2 and q[1] == 1 and kind(p) in ("corner", "midge")})


# ---------------------------------------------------------------- big 3x3
def big_reduced(state):
    """True if every face looks like a big 3x3: 2x2 squares at the corners,
    1x2 strips from each edge middle to the centre."""
    for f in NORMAL:
        g = [[facelet(state, f, r, c) for c in range(1, 6)] for r in range(1, 6)]
        for r0, c0 in ((0, 0), (0, 3), (3, 0), (3, 3)):
            if len({g[r0][c0], g[r0][c0 + 1], g[r0 + 1][c0], g[r0 + 1][c0 + 1]}) != 1:
                return False
        if g[0][2] != g[1][2] or g[4][2] != g[3][2] or g[2][0] != g[2][1] or g[2][4] != g[2][3]:
            return False
    return True


def solved(state):
    for f in NORMAL:
        cols = {facelet(state, f, r, c) for r in range(1, 6) for c in range(1, 6)}
        if len(cols) != 1:
            return False
    return True


def moved_pieces(state):
    loc = where(state)
    return {p for p in POSITIONS if loc[p] != p or any(state[i] != i for i in PIECE_ST[p])}



# ---------------------------------------------------------------- the method
# Every sequence on the page. Each is a commutator that moves exactly three
# pieces (checked in CHECKS) and that no long tile blocks when the frame is
# solved (checked for every bar of the assumed layout).
TOOLS = {
    # Step 2a: top edges. Target: top front edge, right half.
    "A": "F2 r B2 r' F2 r B2 r'",    # from the bottom front edge, left half
    "B": "D2 F d' F' D2 F d F'",     # from the bottom front edge, right half
    "C": "F' r B2 r' F r B2 r'",     # from the front-right upright edge, low half
    # Step 2b: bottom edges. Target: bottom front edge, right half.
    "V": "F' r' B r F r' B' r",      # from the front-left upright edge, low half
    # Step 2c: the four low halves of the upright edges.
    "Q": "F d B D2 B' d' B D2 B' F'",  # back-left -> front-right -> back-right; front-left stays
    # Step 3: X-centres, always lifted from the bottom face.
    "XU": "r2 D f2 D' r2 D f2 D'",   # bottom back-right -> top front-right
    "XFR": "D f d' f' D' f d f'",    # bottom front-right -> front, lower right
    "XFL": "D' f' d f D f' d' f",    # bottom front-left -> front, lower left
    "XUR": "r' f' R f r f' R' f",    # bottom front-left -> front, upper right
    "XUL": "l f L' f' l' f L f'",    # bottom front-right -> front, upper left
    # Step 4: T-centres, lifted from the bottom face.
    "TU": "D M d2 M' D' M d2 M'",    # bottom front -> top front
    "TFR": "D f E' f' D' f E f'",    # bottom front -> front, right of the centre
    "TFL": "D' f' E f D f' E' f",    # bottom front -> front, left of the centre
    "TFD": "D S d' S' D' S d S'",    # bottom right -> front, under the centre
}


def mirror(seq):
    """The same sequence seen in a mirror (left and right swapped)."""
    out = []
    for mv in seq.split():
        base = mv.rstrip("'2")
        suf = mv[len(base):]
        b = {"R": "L", "L": "R", "r": "l", "l": "r", "Rw": "Lw", "Lw": "Rw"}.get(base, base)
        out.append(b + ("2" if suf == "2" else ("" if suf == "'" else "'")))
    return " ".join(out)


for _k in ("A", "B", "C", "V"):
    TOOLS[_k + "m"] = mirror(TOOLS[_k])
PARITY = "d'"  # one turn of the second layer from the bottom: turns the low edge halves round
# The parity case drawn on the page: the front-left and front-right low halves swapped.
PARITY_CASE = PARITY + " " + "F d B D2 B' d' B D2 B' F'"   # d', then Q

# Each tool: (source, target, buffer) piece positions. The piece at source goes
# to target, the one at target to buffer, the one at buffer to source.
TOOL_CYCLE = {
    "A": ((-1, -2, 2), (1, 2, 2), (-1, -2, -2)),
    "B": ((1, -2, 2), (1, 2, 2), (-1, -2, -2)),
    "C": ((2, -1, 2), (1, 2, 2), (-1, -2, -2)),
    "V": ((-2, -1, 2), (1, -2, 2), (-2, -1, -2)),
    "Q": ((-2, -1, -2), (2, -1, 2), (2, -1, -2)),
    "XU": ((1, -2, -1), (1, 2, 1), (-1, -2, -1)),
    "XFR": ((1, -2, 1), (1, -1, 2), (-1, -2, 1)),
    "XFL": ((-1, -2, 1), (-1, -1, 2), (1, -2, 1)),
    "XUR": ((-1, -2, 1), (1, 1, 2), (1, -2, 1)),
    "XUL": ((1, -2, 1), (-1, 1, 2), (-1, -2, 1)),
    "TU": ((0, -2, 1), (0, 2, 1), (-1, -2, 0)),
    "TFR": ((0, -2, 1), (1, 0, 2), (-1, -2, 0)),
    "TFL": ((0, -2, 1), (-1, 0, 2), (1, -2, 0)),
    "TFD": ((1, -2, 0), (0, -1, 2), (0, -2, 1)),
}
for _k in ("A", "B", "C", "V"):
    TOOL_CYCLE[_k + "m"] = tuple((-p[0], p[1], p[2]) for p in TOOL_CYCLE[_k])


def tool_cycle(seq):
    loc = where(run(seq))
    return {p: loc[p] for p in POSITIONS if loc[p] != p}


def legal(seq, state=SOLVED, bars=None):
    bars = BARS if bars is None else bars
    try:
        run(seq, state, bars, check=True)
        return True
    except Blocked:
        return False


# ---------------------------------------------------------------- step 1: frame
def frame_ok(state):
    """Corners, edge middles and centres all home and turned right."""
    for p in POSITIONS:
        if kind(p) in ("corner", "midge", "centre"):
            if any(state[i] != i for i in PIECE_ST[p]):
                return False
    return True


def _beginner():
    import importlib.util
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "beginner-3x3", "model.py")
    spec = importlib.util.spec_from_file_location("beginner", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def to_3x3(state, bg):
    """The frame (corners, edge middles, centres) as a 3x3 state of the beginner model."""
    st = {}
    for slot_p in bg.PIECES:
        p5 = tuple(2 * c for c in slot_p)
        pairs = []
        for i in PIECE_ST[p5]:
            hp, hn = STICKERS[state[i]]
            pairs.append((hn, STICKERS[i][1]))
        home = tuple(c // 2 for c in STICKERS[state[PIECE_ST[p5][0]]][0])
        # orientation: rotation o with o * home_normal = current normal
        for o in ROTATIONS:
            if all(bg.app(o, hn) == n for hn, n in pairs):
                st[slot_p] = (home, o)
                break
        else:
            raise AssertionError("no rotation")
    return st


def _rotations():
    out = set()
    I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    gens = []
    for ax in range(3):
        m = [list(r) for r in I3]
        i, j = [(1, 2), (2, 0), (0, 1)][ax]
        m[i][i] = m[j][j] = 0
        m[i][j] = -1
        m[j][i] = 1
        gens.append(tuple(tuple(r) for r in m))
    todo = [I3]
    out.add(I3)
    while todo:
        a = todo.pop()
        for g in gens:
            b = tuple(tuple(sum(a[r][k] * g[k][c] for k in range(3)) for c in range(3)) for r in range(3))
            if b not in out:
                out.add(b)
                todo.append(b)
    return sorted(out)


ROTATIONS = _rotations()
WHOLE_TURNS = [(a + " " + b).strip() for a in ("", "x", "x2", "x'", "z", "z'") for b in ("", "y", "y2", "y'")]
WIDE = {"U": "Uw", "D": "Dw", "R": "Rw", "L": "Lw", "F": "Fw", "B": "Bw"}


def wide(seq):
    """Beginner 3x3 moves -> the same on the big 3x3: faces become wide turns."""
    out = []
    for mv in seq.split():
        out.append(WIDE.get(mv[0], mv[0]) + mv[1:])
    return " ".join(out)


# ---------------------------------------------------------------- steps 2-4
class Solver:
    """Follows the page step by step, checking that no long tile ever blocks a turn."""

    def __init__(self, state, bars=None):
        self.st = state
        self.bars = BARS_GUESS if bars is None else bars
        self.moves = []
        self.used = {}

    def play(self, seq, name=None):
        if not seq:
            return
        self.st = run(seq, self.st, self.bars, check=True)
        self.moves += seq.split()
        if name:
            self.used[name] = self.used.get(name, 0) + 1

    def do(self, tool, turn=0, setup="", inverse=False):
        """Hold the cube turned by y^turn, do the set-up, the tool (or backwards), undo the set-up."""
        y = {0: "", 1: "y", 2: "y2", 3: "y'"}[turn % 4]
        t = invert(TOOLS[tool]) if inverse else TOOLS[tool]
        seq = " ".join(s for s in (y, setup, t, invert(setup) if setup else "", invert(y) if y else "") if s)
        self.play(seq, tool + ("'" if inverse else ""))

    def loc(self):
        return where(self.st)

    # -- step 1
    def frame(self):
        bg = _beginner()
        # hold the cube by its centres: yellow up, blue in front
        for r in WHOLE_TURNS:
            st = run(r, self.st)
            if all(st[PIECE_ST[c][0]] == PIECE_ST[c][0] for c in POSITIONS if kind(c) == "centre"):
                self.play(r)
                break
        s = bg.Solver(to_3x3(self.st, bg))
        s.solve()
        self.play(wide(" ".join(s.moves)), "frame")
        # the beginner method turns the cube over; hold it yellow up, blue in front again
        for r in WHOLE_TURNS:
            if frame_ok(run(r, self.st)):
                self.play(r)
                break
        assert frame_ok(self.st), "frame"

    # -- helpers
    @staticmethod
    def yturn(p, k):
        """Where position p is seen after turning the cube y k times."""
        return rot(p, 1, -k)  # y turns like U: clockwise from above

    def turn_to(self, p, target):
        for k in range(4):
            if self.yturn(p, k) == target:
                return k
        return None

    @staticmethod
    def dspin(p, target):
        """Number of D turns taking bottom position p to target (D turns like y', seen from above)."""
        for m in range(4):
            if rot(p, 1, m) == target:
                return m
        return None

    def piece_ok(self, home):
        return all(self.st[i] == i for i in PIECE_ST[home])

    # -- step 2: edges (wings)
    def wings(self):
        W = [p for p in POSITIONS if kind(p) == "wing" and not any(home_q == p for _, home_q in self.bars)]
        top = [p for p in W if p[1] == 2]
        bottom = [p for p in W if p[1] == -2]
        low = [p for p in W if p[1] == -1]
        self.wings_top(top)
        self.wings_bottom(bottom)
        self.wings_low(low)

    def wings_top(self, top):
        for t in top:
            for _ in range(6):
                if self.piece_ok(t):
                    break
                # hold the cube so the empty place is the top front edge, right half (A, B, C)
                # or left half (the mirrored A, B, C)
                k = self.turn_to(t, (1, 2, 2))
                tools = ("A", "B", "C")
                if k is None:
                    k = self.turn_to(t, (-1, 2, 2))
                    tools = ("Am", "Bm", "Cm")
                p = self.yturn(self.loc()[t], k)
                if p[1] == -2:  # in the bottom: spin the bottom so it is in the front edge
                    for tool in tools[:2]:
                        m = self.dspin(p, TOOL_CYCLE[tool][0])
                        if m is not None:
                            self.do(tool, k, {0: "", 1: "D", 2: "D2", 3: "D'"}[m])
                            break
                elif p[1] == -1:  # in a low upright edge: spin that layer so it is at the front
                    m = self.dspin(p, TOOL_CYCLE[tools[2]][0])
                    self.do(tools[2], k, {0: "", 1: "d", 2: "d2", 3: "d'"}[m])
                else:  # in the top, wrong place: drop it to the bottom with A (or mirrored A)
                    k2 = self.turn_to(p, (1, 2, 2))
                    if k2 is not None:
                        self.do("A", (k + k2) % 4)
                    else:
                        self.do("Am", (k + self.turn_to(p, (-1, 2, 2))) % 4)
            assert self.piece_ok(t), ("top wing", t)

    def wings_bottom(self, bottom):
        for t in bottom:
            for _ in range(6):
                if self.piece_ok(t):
                    break
                p0 = self.loc()[t]
                if p0[1] == -1:  # in a low upright edge: turn it to the front, spin the bottom
                    for tool in ("V", "Vm"):
                        k = self.turn_to(p0, TOOL_CYCLE[tool][0])
                        m = self.dspin(self.yturn(t, k), TOOL_CYCLE[tool][1])
                        if m is not None:
                            self.do(tool, k, {0: "", 1: "D", 2: "D2", 3: "D'"}[m])
                            break
                    else:
                        raise AssertionError("V")
                else:  # in the bottom, wrong place: V or mirrored V kicks it into a low upright edge
                    for tool in ("V", "Vm"):
                        k = self.turn_to(p0, TOOL_CYCLE[tool][1])
                        if k is not None:
                            self.do(tool, k)
                            break
            assert self.piece_ok(t), ("bottom wing", t)

    def wings_low(self, low):
        for _ in range(8):
            loc = self.loc()
            wrong = [p for p in low if not self.piece_ok(p)]
            if not wrong:
                return
            # permutation of the four low halves
            perm = {p: loc[p] for p in low}
            cyc, seen = [], set()
            for p in low:
                if p in seen:
                    continue
                c, q = [], p
                while q not in seen:
                    seen.add(q)
                    c.append(q)
                    q = perm[q]
                cyc.append(c)
            lengths = sorted(len(c) for c in cyc)
            if lengths in ([1, 1, 2], [4]):  # odd: one turn of d' makes it even
                self.play(PARITY, "parity")
                continue
            if lengths == [1, 3]:
                fixed = [c[0] for c in cyc if len(c) == 1][0]
                k = self.turn_to(fixed, (-2, -1, 2))
                # Q sends back-left -> front-right -> back-right; try both ways
                for inv in (False, True):
                    trial = run(" ".join(s for s in ({0: "", 1: "y", 2: "y2", 3: "y'"}[k],
                                                     invert(TOOLS["Q"]) if inv else TOOLS["Q"],
                                                     {0: "", 1: "y'", 2: "y2", 3: "y"}[k]) if s), self.st)
                    if all(trial[i] == i for p in low for i in PIECE_ST[p]):
                        self.do("Q", k, inverse=inv)
                        break
                else:
                    raise AssertionError("Q")
                continue
            # two swaps: one Q makes it a 3-cycle
            self.do("Q", 0)
        assert all(self.piece_ok(p) for p in low), "low wings"

    # -- steps 3 and 4: centres through the bottom face
    def colour_of(self, pos):
        """Home face of the sticker on the outside of a centre piece at pos."""
        i = [j for j in PIECE_ST[pos]][0]
        return FACE_OF[STICKERS[self.st[i]][1]]

    @staticmethod
    def face_of(pos):
        return [f for f, n in NORMAL.items() if any(n[i] and pos[i] == 2 * n[i] for i in range(3))][0]

    def centres(self, kd, top_tool, lifts):
        slots = [p for p in POSITIONS if kind(p) == kd and not any(q == p for _, q in self.bars)]

        def wrong(f):
            return [p for p in slots if self.face_of(p) == f and self.colour_of(p) != f]

        # the top face
        for _ in range(12):
            w = wrong("U")
            if not w:
                break
            self.lift_or_drop(kd, "U", w[0], top_tool, lifts, slots)
        assert not wrong("U")
        # the four sides; the bottom comes out by itself
        for f in "FRBL":
            for _ in range(12):
                w = wrong(f)
                if not w:
                    break
                self.lift_or_drop(kd, f, w[0], None, lifts, slots)
            assert not wrong(f), (kd, f)
        assert not wrong("D"), (kd, "D")

    def lift_or_drop(self, kd, f, t, top_tool, lifts, slots):
        """Fill slot t (on face f) with its colour from the bottom; first drop one there if needed."""
        want = f
        on_d = [p for p in slots if self.face_of(p) == "D" and self.colour_of(p) == want]
        if f == "U":
            src, tgt, buf = TOOL_CYCLE[top_tool]
            k = self.turn_to(t, tgt)
            if on_d:
                for p in on_d:
                    m = self.dspin(self.yturn(p, k), src)
                    if m is not None:
                        self.do(top_tool, k, {0: "", 1: "D", 2: "D2", 3: "D'"}[m])
                        return
            self.drop(want, slots, lifts, avoid="U")
            return
        # side face: turn it to the front
        k = {"F": 0, "R": 1, "B": 2, "L": 3}[f]
        tf = self.yturn(t, k)
        name = [n for n in lifts if TOOL_CYCLE[n][1] == tf][0]
        src = TOOL_CYCLE[name][0]
        for p in on_d:
            m = self.dspin(self.yturn(p, k), src)
            if m is not None:
                self.do(name, k, {0: "", 1: "D", 2: "D2", 3: "D'"}[m])
                return
        done = "U" + "FRBL"[: "FRBL".index(f)]
        self.drop(want, slots, lifts, avoid=done + f)

    def drop(self, want, slots, lifts, avoid):
        """Bring a piece of colour `want` from a side face (not in avoid) down to the bottom:
        hold that face in front and do its lift backwards."""
        for p in slots:
            g = self.face_of(p)
            if g in "FRBL" and g not in avoid and self.colour_of(p) == want:
                k = {"F": 0, "R": 1, "B": 2, "L": 3}[g]
                pf = self.yturn(p, k)
                name = [n for n in lifts if TOOL_CYCLE[n][1] == pf][0]
                self.do(name, k, inverse=True)
                return
        raise AssertionError(("nothing to drop", want, avoid))

    def solve(self):
        self.frame()
        s1 = self.st
        self.wings()
        s2 = self.st
        self.centres("x", "XU", ["XFR", "XFL", "XUR", "XUL"])
        s3 = self.st
        self.centres("t", "TU", ["TFR", "TFL", "TFD"])
        assert solved(self.st)
        return s1, s2, s3


class ReaderSolver(Solver):
    """Step 2 as the page tells it: the sequence is chosen from which way the piece's
    colours face, not from where the model knows the piece belongs."""

    def seen(self, setup, pos, normal):
        """Colour (home face letter) of the sticker at pos, normal after doing setup."""
        return colour_at(run(setup, self.st) if setup else self.st, SIDX[(pos, normal)])

    def wings_top(self, top):
        Y = {0: "", 1: "y", 2: "y2", 3: "y'"}
        for t in top:
            for _ in range(6):
                if self.piece_ok(t):
                    break
                k = self.turn_to(t, (1, 2, 2))
                side = 1
                if k is None:
                    k, side = self.turn_to(t, (-1, 2, 2)), -1
                m_ = "" if side == 1 else "m"
                p = self.yturn(self.loc()[t], k)
                if p[1] == -2:
                    # spin the bottom until the piece is in the bottom front edge
                    m = [m for m in range(4) if rot(p, 1, m)[2] == 2][0]
                    q = rot(p, 1, m)
                    spin = {0: "", 1: "D", 2: "D2", 3: "D'"}[m]
                    down = self.seen(" ".join(x for x in (Y[k], spin) if x), q, (0, -1, 0)) == "U"
                    front = self.seen(" ".join(x for x in (Y[k], spin) if x), q, (0, 0, 1)) == "U"
                    assert down != front
                    tool = ("A" if down else "B") + m_
                    assert TOOL_CYCLE[tool][0] == q, ("page rule", tool, q)
                    self.do(tool, k, spin)
                elif p[1] == -1:
                    m = [m for m in range(4) if rot(p, 1, m) == (2 * side, -1, 2)][0]
                    spin = {0: "", 1: "d", 2: "d2", 3: "d'"}[m]
                    q = (2 * side, -1, 2)
                    assert self.seen(" ".join(x for x in (Y[k], spin) if x), q, (side, 0, 0)) == "U", "C: yellow at the side"
                    self.do("C" + m_, k, spin)
                else:
                    k2 = self.turn_to(p, (1, 2, 2))
                    if k2 is not None:
                        self.do("A", (k + k2) % 4)
                    else:
                        self.do("Am", (k + self.turn_to(p, (-1, 2, 2))) % 4)
            assert self.piece_ok(t), ("top wing", t)

    def wings_bottom(self, bottom):
        Y = {0: "", 1: "y", 2: "y2", 3: "y'"}
        for t in bottom:
            for _ in range(6):
                if self.piece_ok(t):
                    break
                p0 = self.loc()[t]
                if p0[1] == -1:
                    # turn the cube so the piece is low at the front with its white on the left or right face
                    found = []
                    for k in range(4):
                        p = self.yturn(p0, k)
                        for tool, pos, n in (("V", (-2, -1, 2), (-1, 0, 0)), ("Vm", (2, -1, 2), (1, 0, 0))):
                            if p == pos and self.seen(Y[k], pos, n) == "D":
                                found.append((tool, k))
                    assert len(found) == 1, ("one hold only", found)
                    tool, k = found[0]
                    m = self.dspin(self.yturn(t, k), TOOL_CYCLE[tool][1])
                    assert m is not None, "its place comes to that half"
                    self.do(tool, k, {0: "", 1: "D", 2: "D2", 3: "D'"}[m])
                else:
                    for tool in ("V", "Vm"):
                        k = self.turn_to(p0, TOOL_CYCLE[tool][1])
                        if k is not None:
                            self.do(tool, k)
                            break
            assert self.piece_ok(t), ("bottom wing", t)


def scramble(rng, n=120, bars=None):
    """A random mix of turns the bars allow, from solved."""
    bars = BARS if bars is None else bars
    names = [b + s for b in ("U", "D", "R", "L", "F", "B", "u", "d", "r", "l", "f", "b",
                             "Uw", "Dw", "Rw", "Lw", "Fw", "Bw", "M", "E", "S") for s in ("", "'", "2")]
    st = SOLVED
    done = 0
    while done < n:
        mv = rng.choice(names)
        if allowed(st, mv, bars):
            st = apply(st, mv)
            done += 1
    return st


def parity_swap(a=(-2, -1, 2), b=(2, -1, 2)):
    """Solved, but two low edge halves swapped (each turned as a y-turn would carry it)."""
    st = list(SOLVED)
    k = [k for k in range(4) if rot(a, 1, k) == b][0]
    for src, kk in ((a, k), (b, (4 - k) % 4)):
        for i in PIECE_ST[src]:
            p, n = STICKERS[i]
            st[SIDX[(rot(p, 1, kk), rot(n, 1, kk))]] = i
    return tuple(st)



# ---------------------------------------------------------------- the page now (Boaz's plan, 2026-12-20)
# Step 1: the yellow layer of the big 3x3 (the beginner guide's steps 1 and 2, two-layer turns).
# Step 2: the 8 edge-half long tiles up next to yellow (not written yet).
# PAGE ORDER (Boaz, 2026-12-21: "swap step 3 and 4"): the page's step 3 is the long tiles home
# (this file's STEP4, STEP4_DOUBLE, step4_solve, check_step4), done right after step 2 with only
# the yellow layer solved; the page's step 4 is finish the 3x3 (this file's STEP3, check_step3).
# The table names here are the old ones; algs.py labels the cases by the page's step numbers.
# STEP3 (page step 4): finish the 3x3: the beginner guide's steps 3 to 6, every face letter two-layer,
#         the cube held turned over (yellow at the bottom).
# STEP4 (page step 3): each of the 8 edge-half long tiles onto its own face, by swaps.
def step3_seqs():
    """(name, beginner 3x3 sequence) for each sequence step 3 writes out two-layer."""
    bg = _beginner()
    return [("middle layer, edge to the right", bg.EDGE_RIGHT),
            ("middle layer, edge to the left", bg.EDGE_LEFT),
            ("white cross, line", bg.FRU),
            ("white cross, dot or L", bg.FUR),
            ("white cross, swap two edges", bg.SWAP),
            ("white corners, three round", bg.CYCLE),
            ("white corners, three round the other way", bg.CYCLE_BACK),
            ("twist a white corner", bg.TWIST)]


STEP3 = [(name, wide(seq)) for name, seq in step3_seqs()]


def times_twist():
    """{face: how many times to do the twist (step 5) until the white that the top front right corner has on that face is
    on top}. The cube is held turned over, white on top (#285)."""
    seq, slot, out = dict(STEP3)["twist a white corner"], (2, 2, 2), {}
    for n in range(3):
        st = run(" ".join([invert(seq)] * n), run("z2"))         # n times back from the finished corner
        face = next(f for f in "URF" if FACE_OF[STICKERS[st[SIDX[(slot, NORMAL[f])]]][1]] == "D")
        for done in range(n):                                    # and not before
            assert facelet_at(run(" ".join([seq] * done), st), slot, "U") != "D"
        assert facelet_at(run(" ".join([seq] * n), st), slot, "U") == "D"
        out[face] = n
    return out


def facelet_at(st, slot, face):
    """The colour (its home face) that the piece at this place shows on this side."""
    return FACE_OF[STICKERS[st[SIDX[(slot, NORMAL[face])]]][1]]


def check_times():
    """The numbers in the picture times-twist (#285)."""
    assert sorted(times_twist().items()) == [("F", 2), ("R", 1), ("U", 0)], times_twist()
    print("ok  step 5: how often to twist a white corner: white on top 0, on the right 1, in front 2")


def check_cross():
    """Step 5, the last layer's cross: Beginner's one sequence makes a line of a dot, an L of a line, the cross of an L;
    Advanced's second one makes the cross of a line at once. From every pattern, on the 5x5, never blocked (Q-4876)."""
    seqs = dict(STEP3)
    one, line = seqs["white cross, dot or L"], seqs["white cross, line"]
    spots = dict(B=(1, 3), L=(3, 1), R=(3, 5), F=(5, 3))

    def up(st):
        return "".join(k for k, (r, c) in spots.items() if facelet(st, "U", r, c) == "D")     # turned over: white is the D colour

    def hold(st, want):
        return next(s for s in (run(t, st, BARS, check=True) for t in ("", "Uw", "Uw2", "Uw'")) if up(s) == want)
    done, rest = run("z2"), {}
    for t in ("", "Uw", "Uw2", "Uw'"):
        for s in (one, line, f"{one} Uw {line}", f"{one} Uw2 {line}"):
            st = run(f"{s} {t}".strip(), done, BARS, check=True)
            rest[up(st)] = st
    assert sorted(map(len, rest)) == [0, 2, 2, 2, 2, 2, 2, 4], sorted(rest)
    for shown, st in rest.items():
        if shown == "":
            st = run(one, st, BARS, check=True)
            assert up(st) in ("BF", "LR"), up(st)
        if up(st) in ("BF", "LR"):
            assert up(run(line, hold(st, "LR"), BARS, check=True)) == "BLRF"
            st = run(one, hold(st, "LR"), BARS, check=True)
            assert up(st) == "BL", up(st)
        if up(st) != "BLRF":
            st = run(one, hold(st, "BL"), BARS, check=True)
        assert up(st) == "BLRF", up(st)
    print(f"ok  step 5: the cross with one sequence, dot, line, L, cross, from all {len(rest)} patterns; a line also with the second one")


# Step 4. A long tile left of the centre of its face (seen straight on, yellow on top) is
# always left of centre, on whatever face it is; the same for right. Each sequence swaps two
# tiles on one side of centre and keeps the 3x3 solved; small pieces may move.
STEP4 = {
    "left: front and back": "F2 r2 F2",
    "left: front and left face": "F' Uw F' r2 F Uw' F",
    "right: front and back": "F2 l2 F2",
    "right: front and right face": "F Uw' F l2 F' Uw F'",
}
# The two tiles each one swaps, as (face, side) of their places.
STEP4_SWAP = {
    "left: front and back": (("F", "L"), ("B", "L")),
    "left: front and left face": (("F", "L"), ("L", "L")),
    "right: front and back": (("F", "R"), ("B", "R")),
    "right: front and right face": (("F", "R"), ("R", "R")),
}
# Two swaps at once (found by tools/bandaged-5x5/step4_yellow_only_search.py, 2026-12-21): left of centre,
# front <-> right face, and right of centre, back <-> left face. 5 moves for two neighbour swaps (2 x 7).
# With a y turn it covers every pair of neighbour swaps where the right-of-centre pair is on the two
# faces the left-of-centre pair is not on.
STEP4_DOUBLE = {"two swaps: left front and right face, right back and left face": "f2 Uw' f2 Uw f2"}
STEP4_DOUBLE_SWAP = {"two swaps: left front and right face, right back and left face":
                     ((("F", "L"), ("R", "L")), (("B", "R"), ("L", "R")))}
EDGE_TILES = [(p, q) for p, q in BARS if kind(p) == "wing"]   # the 8 edge half + X-centre tiles


def tile_place(wing):
    """(face, side) of the top place of an edge-half tile whose edge half is at `wing`:
    the side face it is on, and left or right of that face's centre seen straight on."""
    x, y, z = wing
    if z == 2:
        return ("F", "L" if x < 0 else "R")
    if z == -2:
        return ("B", "L" if x > 0 else "R")
    if x == 2:
        return ("R", "L" if z > 0 else "R")
    return ("L", "L" if z < 0 else "R")


def tile_places(state):
    """home place of each edge-half tile -> the place it is in now (None if not up)."""
    loc = where(state)
    out = {}
    for p, q in EDGE_TILES:
        w, xq = loc[p], loc[q]
        up = w[1] == 2 and xq[1] == 1 and kind(w) == "wing"
        out[tile_place(p)] = tile_place(w) if up else None
    return out


def _double_fits(state):
    """The whole-cube turn ("", y, y2, y') after which STEP4_DOUBLE puts a tile home in each of its
    two swaps (the page's rule: the tile in one place belongs in the other), or None."""
    (a1, b1), (a2, b2) = list(STEP4_DOUBLE_SWAP.values())[0]
    centre = {f: tuple(2 * c for c in NORMAL[f]) for f in "FRBL"}
    for t in ["", "y", "y2", "y'"]:
        st = run(t, state) if t else state
        loc = where(run(t)) if t else {c: c for c in centre.values()}
        face = {f: FACE_OF[tuple(c // 2 for c in loc[centre[f]])] for f in "FRBL"}   # colour -> face now
        at = {v: (face[k[0]], k[1]) for k, v in tile_places(st).items()}   # place -> where its tile belongs, now
        if (at[a1] == b1 or at[b1] == a1) and (at[a2] == b2 or at[b2] == a2):
            return t
    return None


def step4_solve(state, double=True):
    """Page step 3 (STEP4 here): first, while it fits, the two swaps at once (STEP4_DOUBLE, turned
    with y); then find a tile on the wrong face, turn the whole cube (yellow on top) so its place
    and the place it belongs are front and back, or front and the left face (left of centre) /
    front and the right face (right of centre), and swap them."""
    turns = ["", "y", "y2", "y'"]
    centre = {f: tuple(2 * c for c in NORMAL[f]) for f in "FRBL"}
    moves = []
    for _ in range(12):
        now = tile_places(state)
        wrong = [(home, at) for home, at in now.items() if at != home]
        if not wrong:
            return state, moves
        t = _double_fits(state) if double else None
        if t is not None:
            seq = " ".join(x for x in (t, list(STEP4_DOUBLE.values())[0], invert(t) if t else "") if x)
            state = run(seq, state, BARS, check=True)
            moves.append("double")
            continue
        home, at = wrong[0]
        side = home[1]
        want = {"F", "B"} if {home[0], at[0]} in ({"F", "B"}, {"L", "R"}) else {"F", side}
        name = [k for k, v in STEP4_SWAP.items() if v[0][1] == side and {v[0][0], v[1][0]} == want][0]
        for t in turns:
            loc = where(run(t)) if t else {c: c for c in centre.values()}
            seen = {FACE_OF[tuple(c // 2 for c in loc[centre[f]])] for f in (home[0], at[0])}
            if seen == want:
                break
        seq = " ".join(s for s in (t, STEP4[name], invert(t) if t else "") if s)
        state = run(seq, state, BARS, check=True)
        moves.append(name)
    raise AssertionError("step 4 did not finish")



# Step 2, one tile down (the other 7 up, the yellow layer solved). Hold the empty place in
# front. Turn Dw until the tile is where the case says, then do the case's moves.
# (kind of place, side of the empty place) -> (where the tile must be: (wing, X), moves)
STEP2 = {
    # the tile always on the front (or under it, on white), no back-face moves (Boaz, 2026-12-20:
    # "put the source in front ... you don't need the back view")
    ("standing", "R"): (((-1, -2, 2), (-1, -1, 2)), "r Dw2 r' Dw2 r'"),
    ("lying", "R"): (((2, -1, 2), (1, -1, 2)), "Dw F d' F'"),
    ("flat", "R"): (((1, -2, 2), (1, -2, 1)), "Fw d Fw'"),
    ("standing", "L"): (((1, -2, 2), (1, -1, 2)), "l' Dw2 l Dw2 l"),
    ("lying", "L"): (((-2, -1, 2), (-1, -1, 2)), "Dw' F' d F"),
    ("flat", "L"): (((-1, -2, 2), (-1, -2, 1)), "Fw' d' Fw"),
}


def down_kind(w, xq):
    """standing: in the bottom two rows of a side face; lying: across row 4; flat: on white."""
    if w[1] == -2 and xq[1] == -1:
        return "standing"
    if w[1] == -1:
        return "lying"
    if w[1] == -2 and xq[1] == -2:
        return "flat"
    return None


def step2_one(state):
    """The page's rule for one tile down: returns the state after it and the moves."""
    turns = ["", "y", "y2", "y'"]
    now = tile_places(state)
    empty = [h for h in now if h not in now.values()]
    assert len(empty) == 1
    loc = where(state)
    down = [(p, q) for p, q in EDGE_TILES if now[tile_place(p)] is None][0]
    for t in turns:   # turn the whole cube so the empty place is in front
        st = run(t, state) if t else state
        nw = tile_places(st)
        e = [h for h in nw if h not in nw.values()][0]
        if e[0] == "F":
            break
    loc = where(st)
    w, xq = loc[down[0]], loc[down[1]]
    kind = down_kind(w, xq)
    target, seq = STEP2[(kind, e[1])]
    for a in ("", "Dw", "Dw'", "Dw2"):
        st2 = run(a, st, BARS, check=True) if a else st
        l2 = where(st2)
        if (l2[down[0]], l2[down[1]]) == target:
            break
    else:
        raise AssertionError(("no Dw puts it there", kind, w, xq))
    st3 = run(seq, st2, BARS, check=True)
    if t:
        st3 = run(invert(t), st3)   # hold it as before
    moves = " ".join(s for s in (t, a, seq) if s)
    return st3, moves


# ---------------------------------------------------------------- checks
# The page has no sequences of its own yet: step 1 uses the 3x3 beginner guide's,
# made two-layer (checked by check_step1). The draft's sequences below are kept for the rework.
CHECKS = [(name, TOOLS[name]) for name in TOOLS]
# also on the page: Q backwards, and each centre lift backwards (to drop a piece to the bottom)
BACKWARDS = ["Q", "XFR", "XFL", "XUR", "XUL", "TFR", "TFL", "TFD"]
CHECKS += [(name + "'", invert(TOOLS[name])) for name in BACKWARDS]
CHECKS += [("parity", PARITY), ("parity case", PARITY_CASE)]


def check_bars_rule():
    """Wide turns and middle-layer turns never split a bar of the three kinds seen,
    wherever it is; a bar always lies across exactly one outer cut."""
    slots = all_bar_slots()
    wide_mid = [b + s for b in ("Uw", "Dw", "Rw", "Lw", "Fw", "Bw", "M", "E", "S") for s in ("", "'", "2")]
    seen = set()
    for p, q, ax in slots:
        if (p, q) in seen:
            continue
        seen.add((p, q))
        diff = [i for i in range(3) if p[i] != q[i]]
        assert len(diff) == 1 and {abs(p[diff[0]]), abs(q[diff[0]])} == {1, 2}
        for mv in wide_mid:
            a, layers, k = move_spec(mv)
            assert (p[a] in layers) == (q[a] in layers), (mv, p, q)
    print(f"ok  wide and middle-layer turns are never blocked ({len(seen)} places a bar can be)")


def check_step1(n=200, seed=3):
    """Step 1 on the page: the 3x3 beginner method with two-layer turns solves the
    frame from any scramble the 16 long tiles allow, and no tile blocks a turn.
    Then the tiles joined to corners and edge middles are home."""
    rng = random.Random(seed)
    for _ in range(n):
        s = Solver(scramble(rng, bars=BARS), bars=BARS)
        s.frame()
        loc = where(s.st)
        assert all(loc[q] == q for p, q in BARS if kind(p) in ("corner", "midge"))
    print(f"ok  step 1 (the 3x3 beginner method, two-layer turns) solves the frame of {n} random mixes "
          f"of the puzzle with its 16 long tiles; no turn blocked")


def check_tools():
    """The earlier draft of steps 2 to 4, for the first guess at the tiles (not on the page)."""
    for name, seq in CHECKS:
        if name not in TOOL_CYCLE:
            continue
        s, t, b = TOOL_CYCLE[name]
        assert tool_cycle(seq) == {s: t, t: b, b: s}, name
        assert legal(seq, bars=BARS_GUESS), name
        # the bars come back home, so the frame stays solved
        assert frame_ok(run(seq)), name
    print(f"ok  {len(TOOL_CYCLE)} sequences each move exactly three pieces, and no long tile blocks them")
    for name in BACKWARDS:
        s, t, b = TOOL_CYCLE[name]
        seq = dict(CHECKS)[name + "'"]
        assert tool_cycle(seq) == {t: s, s: b, b: t} and legal(seq, bars=BARS_GUESS), name
    print(f"ok  {len(BACKWARDS)} sequences done backwards send the piece back down, and no long tile blocks them")
    # parity: d turns the four low halves of the upright edges round, and nothing else among the edges
    c = tool_cycle(PARITY)
    assert {p for p in c if kind(p) == "wing"} == {p for p in POSITIONS if kind(p) == "wing" and p[1] == -1}
    assert not any(kind(p) in ("corner", "midge") for p in c) and legal(PARITY, bars=BARS_GUESS)
    print("ok  the parity turn d' moves the four low edge halves round (an odd swap) and no frame piece")
    st = parity_swap()
    st = run(PARITY_CASE, st, BARS_GUESS, check=True)
    assert all(st[i] == i for p in POSITIONS if kind(p) in ("wing", "corner", "midge", "centre") for i in PIECE_ST[p])
    print("ok  the parity case on the page (front low halves swapped) is fixed by d' then Q")
    # the bottom turns D are free in Steps 3 and 4: they never meet a bar
    assert all(legal(m, bars=BARS_GUESS) for m in ("D", "D'", "D2", "d", "d'", "d2"))
    assert not any(kind(p) in ("wing", "x", "t") and p[1] > -2 for p in tool_cycle("D"))
    print("ok  D and d are never blocked when solved; D moves only bottom pieces")


def check_method(n=200, seed=7, solver=None):
    rng = random.Random(seed)
    lengths, parity = [], 0
    for _ in range(n):
        s = (solver or Solver)(scramble(rng, bars=BARS_GUESS))
        s.solve()
        lengths.append(len(s.moves))
        parity += s.used.get("parity", 0) > 0
    print(f"ok  the whole method solves {n} random mixes with no blocked turn "
          f"({min(lengths)}-{max(lengths)} turns; parity in {parity})"
          + (", choosing step 2's sequences by the page's colour rules" if solver else ""))


def check_step2():
    """Step 2, one tile down: for every empty place and every place the tile can be below
    (standing, lying across row 4, flat on white), the page's rule puts it up, never blocked,
    the yellow layer kept and the other 7 tiles still in their places."""
    n = 0
    home = {tile_place(p): tile_place(p) for p, q in EDGE_TILES}
    for t in ["", "y", "y2", "y'"]:
        for (kd, side), (target, seq) in STEP2.items():
            for a in ("", "Dw", "Dw'", "Dw2"):
                pre = " ".join(s for s in (t, a, seq, invert(t) if t else "") if s)
                st0 = run(invert(pre))
                # it really is that case: one tile down, of that kind
                now = tile_places(st0)
                assert sum(v is None for v in now.values()) == 1
                loc = where(st0)
                down = [(p, q) for p, q in EDGE_TILES if now[tile_place(p)] is None][0]
                assert down_kind(loc[down[0]], loc[down[1]]) == kd
                end, moves = step2_one(st0)
                assert tile_places(end) == home, moves
                loc = where(end)
                assert all(loc[p] == p and loc[q] == q for p, q in BARS if kind(p) != "wing"), moves
                assert all(end[i] == i for p in POSITIONS if kind(p) == "centre" for i in PIECE_ST[p])
                n += 1
    print(f"ok  step 2, one tile down: all {n} cases (8 empty places x 3 kinds x 4 places) go up by the page's rule, "
          f"never blocked, the yellow layer kept")


# Step 2, two tiles down: Boaz's cube, 2026-12-21 (photo). Hold: yellow on top, the empty place
# left of centre on the front; one tile standing in the front's bottom two rows right of centre
# (it belongs in that place), the other flat on white across the left edge, next to the front row.
# The flat tile blocks l, so the one-tile case l' Dw2 l Dw2 l can't be done. Dw2 first takes it out
# of l's way (Boaz: "a move that makes one tile not block the other").
STEP2_TWO = "Dw2 l Dw l"

# ---- step 2 on the page (Boaz, 2026-12-22/23): one recipe of four loops (colour, side in front, Dw, source in
# front) and 11 cases in three colours. "green": the tile goes up, nothing comes down; "blue": the tile only turns;
# "grey": the last to try (one up and one down, or the tile only turns). STEP2_LIST: (number, colour, title,
# [(alg id, moves, make)]): make = the picture's cube from solved (None = the moves undone); the second alg is the mirror.
# What must be free, occupied or empty is each alg's check in conditions.py, which is also what the picture draws
# (figures.list_fig). Rows written by tools/bandaged-5x5/step2_to_guide.py from the agreed preview page.
# From every position a real cube can reach, a case fits and no circle is possible (tools/bandaged-5x5/step2_every_way.py).
# The list before it (11 pictures, top to bottom; on main until 2026-12-23) is in git at commit fbce0dd.

# Off the page since 2026-12-23, kept for algs.json: the older list's gaps, closed 2026-12-21
# (tools/bandaged-5x5/step2_list_search.py stuck / make): on real cubes the older list got stuck where Picture 3's or Picture 5's tile had the place behind full. The same
# moves work there: the tile goes up into the front place, the tile behind comes down (clears the
# way). And two tiles flat on yellow in one column, both places of that column empty: l' / r puts
# the one at the back edge up into the back place.
STEP2_GAPS = {"full-standing-R": "Dw2 r2", "full-standing-L": "Dw2 l2",
              "full-flat-R": "r", "full-flat-L": "l'",
              "two-yellow-L": "l'", "two-yellow-R": "r"}
STEP2_LIST = [
    ("1", "green", "Standing, both are free",
     [("s2-p1-standing-R", "Dw2 r2", "r Dw2 r Dw2 r' r"),
      ("s2-p1-standing-L", "Dw2 l2", "l' Dw2 l' Dw2 l l'")]),
    ("2", "green", "Standing, the opposite is free or occupied",
     [("s2-standing-R", "r Dw2 r' Dw2 r'", "r Dw2 r Dw2 r'"),
      ("s2-standing-L", "l' Dw2 l Dw2 l", "l' Dw2 l' Dw2 l")]),
    ("3", "green", "Flat on white, both are free",
     [("s2-p1-flat-R", "r", "r Dw2 r' Dw2 r' y2 l' Dw2 l Dw2 l y2"),
      ("s2-p1-flat-L", "l'", "l' Dw2 l Dw2 l Dw2 l2 Dw2")]),
    ("4", "green", "Flat on white, the opposite is free or occupied",
     [("s2-flat-R", "Fw d Fw'", "r Dw2 r' Dw2 r'"),
      ("s2-flat-L", "Fw' d' Fw", "l' Dw2 l Dw2 l")]),
    ("5", "green", "Flat on white, another back slot is free",
     [("s2-flat-other-R", "Fw2 l Fw2", "r Dw2 r Dw2 r' Dw Fw2 l' Fw2 Dw2"),
      ("s2-flat-other-L", "Fw2 r' Fw2", "l' Dw2 l' Dw2 l Dw y2 Fw' d Fw y2 Dw2")]),
    ("6", "green", "Lying across, the opposite is free or occupied",
     [("s2-unblock-lying-R", "Rw f' Rw'", "Rw f Rw'"),
      ("s2-unblock-lying-L", "Lw' f Lw", "y Fw' d' Fw y'")]),
    ("7", "green", "Lying across, the back slot is free",
     [("s2-unblock-wide-R", "Lw Fw' r' Fw Lw'", "y Rw' Fw l Fw' Rw y'"),
      ("s2-unblock-wide-L", "Rw' Fw l Fw' Rw", "y' Lw Fw' r' Fw Lw' y")]),
    ("8", "green", "Flat on yellow, the opposite is free",
     [("s2-yellow-over-R", "r", "Dw2 r' Dw2"),
      ("s2-yellow-over-L", "l'", "Dw2 l Dw2")]),
    ("9", "blue", "Standing",
     [("s2-turn-standing-R", "Lw2 Dw2 Lw Dw2 Lw2", "Dw2 y2 r Dw2 r Dw2 r' y2 Dw2"),
      ("s2-turn-standing-L", "Rw2 Dw2 Rw' Dw2 Rw2", "l' Dw2 l' Dw2 l")]),
    ("10", "grey", "Flat on yellow, the opposite is occupied",
     [("s2-yellow-swap-R", "r", "l' Dw2 l' Dw2 l r Dw2 r Dw2 r' Dw'"),
      ("s2-yellow-swap-L", "l'", "r Dw2 r Dw2 r' y' Lw' f' Lw y")]),
    ("11", "grey", "Lying across",
     [("s2-turn-lying-R", "Lw2 Dw2 Lw Dw2 Lw2", "Dw' y' Lw' f' Lw y Dw"),
      ("s2-turn-lying-L", "Rw2 Dw2 Rw' Dw2 Rw2", "Dw Fw d Fw' Dw'")]),
]


def step2_list_cube(moves, make):
    """The picture's cube before its moves."""
    return run(make) if make else run(invert(moves))
STEP2_TWO_DOWN = {((1, -2, 2), (1, -1, 2)), ((-2, -2, 1), (-1, -2, 1))}
# The other empty place isn't in the photo. Each of these makes Boaz's state with it on that face
# (found by a search over the step 2 moves; the last two turns only hold it as in the photo).
STEP2_TWO_MAKE = {
    ("B", "R"): "Fw d' Fw' y Rw' Fw' r2 Fw Rw y' y2 Dw",
    ("L", "R"): "Fw d' Fw' Dw' Rw' Fw' r2 Fw Rw y Dw",
    ("R", "R"): "Fw d' Fw' Dw y2 Rw' Fw' r2 Fw Rw y2 y' Dw",
    ("F", "R"): "Fw d' Fw' Dw2 l' Dw' l' Dw l Dw",
}


def check_step2_two():
    """Boaz's two-tiles-down state: the one-tile case is blocked; Dw2 l Dw l puts the standing tile
    in the empty place, keeps the yellow layer, and leaves at most one
    tile down (not always the flat one), which the one-tile rule then puts up."""
    top = [p for p in POSITIONS if kind(p) in ("corner", "midge") and p[1] == 2]
    for other, make in STEP2_TWO_MAKE.items():
        st = run(make, SOLVED, BARS, check=True)
        now, loc = tile_places(st), where(st)
        empty = {h for h in now if h not in now.values()}
        assert empty == {("F", "L"), other}, other
        assert {(loc[p], loc[q]) for p, q in EDGE_TILES if now[tile_place(p)] is None} == STEP2_TWO_DOWN
        assert not legal("l' Dw2 l Dw2 l", st, BARS)
        standing0, flat0 = (next(p for p, q in EDGE_TILES if loc[p] == w) for w in ((1, -2, 2), (-2, -2, 1)))
        # the page's "why it's stuck": the flat tile blocks l, the standing tile blocks D and d
        assert not allowed(st, "l", BARS) and not allowed(st, "D", BARS) and not allowed(st, "d", BARS)
        assert legal("Dw2 l", st, BARS)   # Dw2 unblocks l
        # no single turn only unblocks: each one that moves the flat tile also moves the standing
        # tile or a piece of the top face (or is blocked)
        for base in ("U", "D", "L", "R", "F", "B", "u", "d", "l", "r", "f", "b", "Uw", "Dw", "Lw",
                     "Rw", "Fw", "Bw", "M", "E", "S"):
            for mv in (base, base + "'", base + "2"):
                if not allowed(st, mv, BARS):
                    continue
                l2 = where(run(mv, st))
                if l2[flat0] != loc[flat0]:
                    assert l2[standing0] != loc[standing0] or any(l2[p] != loc[p] for p in POSITIONS if loc[p][1] == 2), mv
        standing, flat = (p for p, q in EDGE_TILES if loc[p] in ((1, -2, 2), (-2, -2, 1)))
        if loc[standing] != (1, -2, 2):
            standing, flat = flat, standing
        ref = where(st)
        st = run(STEP2_TWO, st, BARS, check=True)
        loc = where(st)
        assert all(loc[p] == ref[p] for p in top)
        now2 = tile_places(st)
        assert ("F", "L") in now2.values()
        # both tiles up; if the other empty place wasn't the back's right one, its tile is down,
        # standing on the front left of centre
        assert now2[tile_place(standing)] and now2[tile_place(flat)]
        down2 = [(p, q) for p, q in EDGE_TILES if now2[tile_place(p)] is None]
        assert len(down2) == (0 if other == ("B", "R") else 1)
        for p, q in down2:
            assert (loc[p], loc[q]) == ((-1, -2, 2), (-1, -1, 2))
        if None in now2.values():
            st, moves = step2_one(st)
        assert None not in tile_places(st).values()
    print(f"ok  step 2, two tiles down (Boaz's cube): the one-tile case is blocked; {STEP2_TWO} (Dw2 unblocks l) puts both tiles "
          f"up, then the one-tile rule finishes (all {len(STEP2_TWO_MAKE)} places the other empty place can be)")


# Step 2, phase 1 (Boaz's plan, 2026-12-21; designed on the model, not on the page yet).
# The 8 places make 4 pairs: the two ends of one inner layer (front-left and back-right: l;
# front-right and back-left: r; right face and left face: f and b). Phase 1 fills a place whose
# pair is fully empty, so nothing at the other end needs saving. One tile at a time:
# hold yellow on top with an empty pair front and back (y), turn Dw until the tile is where its
# kind says, then the easy move. Lying tiles don't need the pair empty (only the front place).
# Ends when no pair is fully empty; at least 4 tiles are then up (pigeonhole), and every empty
# place left has its opposite full (phase 2).
STEP2_PAIR = {("F", "L"): ("B", "R"), ("F", "R"): ("B", "L"), ("B", "R"): ("F", "L"),
              ("B", "L"): ("F", "R"), ("R", "L"): ("L", "R"), ("L", "R"): ("R", "L"),
              ("R", "R"): ("L", "L"), ("L", "L"): ("R", "R")}
# (kind, column of the front's empty place) -> (where the tile's edge half must be, moves)
STEP2_EASY = {
    ("standing", "L"): ((-1, -2, 2), "l2"),      # standing right under the front's empty place
    ("standing", "R"): ((1, -2, 2), "r2"),
    ("flat", "L"): ((-1, -2, 2), "l'"),          # flat on white in that column, end at the front edge
    ("flat", "R"): ((1, -2, 2), "r"),
    ("flat-yellow", "L"): ((-1, 2, -2), "l"),    # flat on yellow in that column, end at the back edge
    ("flat-yellow", "R"): ((1, 2, -2), "r'"),
}
STEP2_LYING = {(2, -1, -2): "F d' F'",           # lying on the right face, touching the back edge
               (-2, -1, -2): "F' d F"}           # lying on the left face, touching the back edge
# Unblock when every easy move is blocked: D (or d), or an inner layer, Dw, the layer back;
# if that fails too, a STEP2_WIDE move.
STEP2_UNBLOCK = ([m + s for m in ("D", "d") for s in ("", "'", "2")]
                 + [f"{x} {k} {invert(x)}" for x in ("l", "l'", "r", "r'", "f", "f'", "b", "b'")
                    for k in ("Dw", "Dw'", "Dw2")])
# When every single layer is blocked (as often right after step 1): a two-layer turn, one layer,
# the two-layer turn back (Boaz's kind of move, e.g. Dw Lw' f Lw). Used as a move that puts a tile up.
STEP2_WIDE = [f"{w} {y} {invert(w)}" for w in [a + b for a in ("Rw", "Lw", "Fw", "Bw") for b in ("", "'", "2")]
              for y in [c + d for c in ("l", "r", "f", "b", "d", "D") for d in ("", "'", "2")]]
# Last resort, rare (2 in 2000 real cubes): a two-layer turn around a 3-move core, e.g.
# Rw' Fw l' Fw' Rw or Rw Dw2 l' Dw2 Rw'.
_WIDE_TURNS = [a + b for a in ("Rw", "Lw", "Fw", "Bw") for b in ("", "'", "2")]
_SINGLE = [c + d for c in ("l", "r", "f", "b", "d", "D") for d in ("", "'", "2")]
STEP2_WIDE_CORE = STEP2_WIDE + [f"{k} {y} {invert(k)}" for k in ("Dw", "Dw'", "Dw2") for y in _SINGLE]
STEP2_WIDE2 = [f"{w} {c} {invert(w)}" for w in _WIDE_TURNS for c in STEP2_WIDE_CORE]
_TOP_FRAME = None


def _top_frame():
    global _TOP_FRAME
    if _TOP_FRAME is None:
        _TOP_FRAME = [p for p in POSITIONS if kind(p) in ("corner", "midge") and p[1] == 2]
    return _TOP_FRAME


def step2_down_kind(loc, p, q):
    k = down_kind(loc[p], loc[q])
    if k:
        return k
    if loc[p][1] == 2 and loc[q][1] == 2:
        return "flat-yellow"
    return None


def step2_empties(state):
    tp = tile_places(state)
    return {h for h in tp if h not in tp.values()}


def step2_full_pair(state):
    e = step2_empties(state)
    return any(STEP2_PAIR[h] in e for h in e)


def _step2_keeps(state, after, up):
    tp, loc = tile_places(after), where(after)
    return all(tp[h] for h in up) and all(loc[t] == t for t in _top_frame())


def step2_easy(state):
    """One easy move of phase 1 that puts a tile up. Returns (state, moves) or (None, None)."""
    tp = tile_places(state)
    up = [h for h, v in tp.items() if v is not None]
    for want in ("standing", "flat", "flat-yellow", "lying"):
        for p, q in EDGE_TILES:
            if tp[tile_place(p)] is not None:
                continue
            for hold in ("", "y", "y2", "y'"):
                s = run(hold, state) if hold else state
                e = step2_empties(s)
                for a in ("", "Dw", "Dw'", "Dw2"):
                    s2 = run(a, s) if a else s
                    loc = where(s2)
                    k = step2_down_kind(loc, p, q)
                    if k != want:
                        continue
                    seqs = []
                    if k == "lying":
                        if loc[p] in STEP2_LYING:
                            seqs.append(STEP2_LYING[loc[p]])
                    else:
                        for side in ("L", "R"):
                            spot, m = STEP2_EASY[(k, side)]
                            if loc[p] == spot and ("F", side) in e and STEP2_PAIR[("F", side)] in e:
                                seqs.append(m)
                    for m in seqs:
                        seq = " ".join(x for x in (hold, a, m, invert(hold) if hold else "") if x)
                        if not legal(seq, state, BARS):
                            continue
                        after = run(seq, state)
                        if tile_places(after)[tile_place(p)] and _step2_keeps(state, after, up):
                            return after, seq
    return None, None


def step2_wide(state, up):
    """A STEP2_WIDE move (after a Dw set-up) that puts at least one more tile up and keeps the rest."""
    n0 = len(up)
    for a in ("", "Dw", "Dw'", "Dw2"):
        for w in STEP2_WIDE:
            seq = f"{a} {w}".strip()
            if not legal(seq, state, BARS):
                continue
            after = run(seq, state)
            if sum(v is not None for v in tile_places(after).values()) > n0 and _step2_keeps(state, after, up):
                return after, seq
    return None


def step2_phase1(state, max_unblock=3):
    """Phase 1 of step 2: easy moves while a pair is fully empty; when stuck, one unblock move
    (or two in a row) first. Returns (state, moves, status) with status 'done' or 'stuck'."""
    moves = []
    for _ in range(40):
        if not step2_full_pair(state):
            return state, moves, "done"
        after, seq = step2_easy(state)
        if after is None:
            up = [h for h, v in tile_places(state).items() if v is not None]
            found = None
            for n in range(1, max_unblock + 1):
                for us in itertools.product(STEP2_UNBLOCK, repeat=n):
                    u = " ".join(us)
                    if not legal(u, state, BARS):
                        continue
                    s2 = run(u, state)
                    if _step2_keeps(state, s2, up):
                        a2, sq2 = step2_easy(s2)
                        if a2 is not None:
                            found = (a2, u + " " + sq2)
                            break
                if found:
                    break
            if not found:
                found = step2_wide(state, up)
            if not found:   # a wide move or an unblock move first, then an easy or a wide move
                for u in [f"{a} {w}".strip() for a in ("", "Dw", "Dw'", "Dw2") for w in STEP2_WIDE] + STEP2_UNBLOCK:
                    if not legal(u, state, BARS):
                        continue
                    s2 = run(u, state)
                    if not _step2_keeps(state, s2, up):
                        continue
                    a2, sq2 = step2_easy(s2)
                    if a2 is None:
                        w2 = step2_wide(s2, up)
                        if w2:
                            a2, sq2 = w2
                    if a2 is not None:
                        found = (a2, u + " " + sq2)
                        break
            if not found:
                n0 = len(up)
                for u in STEP2_WIDE2:
                    if not legal(u, state, BARS):
                        continue
                    s2 = run(u, state)
                    if sum(v is not None for v in tile_places(s2).values()) > n0 and _step2_keeps(state, s2, up):
                        found = (s2, u)
                        break
            if not found:
                return state, moves, "stuck"
            after, seq = found
        state = after
        moves.append(seq)
    return state, moves, "stuck"


# Step 2, phase 2 (2026-12-21; on the model, not on the page): the places left after phase 1 each
# have their opposite full, so a move must keep that tile up. Tries, in order: phase 1's easy moves
# (a pair may have become fully empty; lying tiles never need one), the page's one-tile cases (STEP2,
# which keep the opposite), a STEP2_WIDE move; else an unblock or wide move first; else STEP2_WIDE2.
def _step2_ups(state):
    return sum(v is not None for v in tile_places(state).values())


def step2_one_case(state, up):
    """A page one-tile case (STEP2) in any hold (y) and Dw set-up that puts a tile up."""
    n0 = len(up)
    tp = tile_places(state)
    for hold in ("", "y", "y2", "y'"):
        s = run(hold, state) if hold else state
        e = step2_empties(s)
        for side in ("L", "R"):
            if ("F", side) not in e:
                continue
            for a in ("", "Dw", "Dw'", "Dw2"):
                s2 = run(a, s) if a else s
                loc = where(s2)
                for p, q in EDGE_TILES:
                    if tp[tile_place(p)] is not None:
                        continue
                    k = down_kind(loc[p], loc[q])
                    if (k, side) not in STEP2:
                        continue
                    target, m = STEP2[(k, side)]
                    if (loc[p], loc[q]) != target:
                        continue
                    seq = " ".join(x for x in (hold, a, m, invert(hold) if hold else "") if x)
                    if not legal(seq, state, BARS):
                        continue
                    after = run(seq, state)
                    if _step2_ups(after) > n0 and _step2_keeps(state, after, up):
                        return after, seq
    return None


def _step2_direct(state, up):
    after, seq = step2_easy(state)
    if after is not None:
        return after, seq
    return step2_one_case(state, up) or step2_wide(state, up)


def step2_phase2(state):
    """Phase 2 of step 2, on step2_phase1's result: put the remaining tiles up, one at a time.
    Returns (state, moves, status) with status 'done' (all 8 tiles up) or 'stuck'."""
    moves = []
    for _ in range(40):
        tp = tile_places(state)
        up = [h for h, v in tp.items() if v is not None]
        if len(up) == 8:
            return state, moves, "done"
        found = _step2_direct(state, up)
        if not found:
            pre = [f"{a} {w}".strip() for a in ("", "Dw", "Dw'", "Dw2") for w in STEP2_WIDE] + STEP2_UNBLOCK
            for u in pre:
                if not legal(u, state, BARS):
                    continue
                s2 = run(u, state)
                if not _step2_keeps(state, s2, up):
                    continue
                d = _step2_direct(s2, up)
                if d:
                    found = (d[0], u + " " + d[1])
                    break
        if not found:
            for u in STEP2_WIDE2:
                if legal(u, state, BARS):
                    s2 = run(u, state)
                    if _step2_ups(s2) > len(up) and _step2_keeps(state, s2, up):
                        found = (s2, u)
                        break
        if not found:
            return state, moves, "stuck"
        state = found[0]
        moves.append(found[1])
    return state, moves, "stuck"


# Pictures of phase 1's easy moves: (made from solved by, the move, the tile's place after).
# Only the yellow layer and the tile are drawn in colour, so other tiles these make don't matter.
STEP2_FIG_MAKE = {
    "standing": ("r2 Dw2", "Dw2 r2", ("F", "R")),       # standing on the front, left of centre
    "flat": ("l", "l'", ("F", "L")),                     # flat on white, its end at the front edge
    "flat-yellow": ("l'", "l", ("F", "L")),              # flat on yellow, its end at the back edge
    "lying": ("F d F'", "F d' F'", ("F", "R")),          # lying on the right face, touching the back edge
}
# The mirror of each picture (place on the other side of centre), given in the page's captions.
STEP2_FIG_MIRROR = {
    "standing": ("l2 Dw2", "Dw2 l2", ("F", "L")),
    "flat": ("r'", "r", ("F", "R")),
    "flat-yellow": ("r", "r'", ("F", "R")),
    "lying": ("F' d' F", "F' d F", ("F", "L")),
}


def check_step2_list():
    """Every step 2 case on the page: its picture's cube keeps the yellow layer, fits the case's own check (algs.json),
    its moves are free there, keep the yellow layer, and do what the colour says. And its red outlines ("not tile")
    are exactly the spots where another long tile blocks the moves, each spot tried alone (left out: spots the tile
    itself touches, and the corner tiles of step 1)."""
    import solve_test as T          # its conditions reader; imported here (it imports this module)
    top = [p for p in POSITIONS if p[1] == 2 and kind(p) in ("corner", "midge")]
    ok_top = lambda st: all(st[i] == i for p in top for i in PIECE_ST[p])  # noqa: E731
    ups = lambda st: {h for h, v in tile_places(st).items() if v}  # noqa: E731
    at = lambda w: frozenset(grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in w.split()[-2:])  # noqa: E731
    spots = [(w, x) for w in POSITIONS if kind(w) == "wing" for x in POSITIONS
             if kind(x) == "x" and sum(abs(a - b) for a, b in zip(w, x)) == 1]
    n = 0
    page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html"), encoding="utf-8").read()
    for num, colour, _, algs in STEP2_LIST:
        for cid, moves, make in algs:
            # the solver may only use what the reader can see: every move has its own drawing on the page
            assert f'src="img/s2l-{num}-{cid}.svg' in page, f"Case {num}: {cid} has moves but no drawing"
            assert T.BY_ID[cid]["moves"] == moves, cid
            before = step2_list_cube(moves, make)
            assert ok_top(before) and legal(moves, before, BARS), (num, cid)
            after = run(moves, before)
            assert ok_top(after), (num, cid)
            chk = T.BY_ID[cid]["conditions"]["check"]
            assert T.holds(before, chk), (num, cid)
            own, red = at(next(w for w in chk if w.startswith("tile"))), {at(w) for w in chk if w.startswith("not tile")}
            for w, x in spots:
                if not own & {w, x} and not (w[1] == 1 and abs(w[0]) == abs(w[2]) == 2):
                    assert legal(moves, SOLVED, [(w, x)]) == ({w, x} not in red), (num, cid, w, x)
            was, now = ups(before), ups(after)
            if colour == "green":           # one more up, and every tile that was up still is
                assert len(now) == len(was) + 1 and was < now, (num, cid)
            elif any(w.startswith("full") for w in chk):        # grey: one up, one down
                assert colour == "grey" and len(now) == len(was) and len(now - was) == 1, (num, cid)
            else:                           # the tile only turns
                assert was == now, (num, cid)
            n += 1
    print(f"ok  step 2: {len(STEP2_LIST)} cases, {n} sequences: each fits and is free on its picture, yellow kept, "
          "the red outlines are exactly what blocks, green / blue / grey do what they say")


def check_step2_fig():
    for name, (make, seq, place) in list(STEP2_FIG_MAKE.items()) + list(STEP2_FIG_MIRROR.items()):
        b = run(make, SOLVED, BARS, check=True)
        e = step2_empties(b)
        assert place in e and (name == "lying" or STEP2_PAIR[place] in e), name
        a = run(seq, b, BARS, check=True)
        assert a == SOLVED, name
    print("ok  step 2 phase 1 pictures: each easy move takes its example tile up (" + ", ".join(
        v[1] for v in STEP2_FIG_MAKE.values()) + "; mirrors " + ", ".join(v[1] for v in STEP2_FIG_MIRROR.values()) + ")")


# When a turn is blocked (2026-12-21, Boaz: "unblock, then back to a one-tile case"). Each with
# its mirror; the tile is held in front with y and Dw, as in the one-tile cases.
# name: (made from solved by, the move, what the tile is after it, the place it goes to or None)
# - flat on white, its end at the front edge under the empty place: l Dw' l' / r' Dw r make it
#   stand on a side face (then a one-tile move puts it up);
# - lying across row 4 of the front at the left / right edge (it blocks l / r): Lw' f Lw / Rw f' Rw'
#   put it up on the right / left face, next to the front;
# - the same tile when that place is full: Fw2 l2 Fw2 / Fw2 r2 Fw2 turn l2 / r2 with the tile moved
#   out of the way; the tile stays, other tiles move.
STEP2_BLOCKED = {
    "flat-L": ("Fw' d Fw", "l Dw' l'", "standing", None),
    "flat-R": ("Fw d' Fw'", "r' Dw r", "standing", None),
    "lying-L": ("Lw' f' Lw", "Lw' f Lw", "up", ("R", "L")),
    "lying-R": ("Rw f Rw'", "Rw f' Rw'", "up", ("L", "R")),
    "flip-L": ("l' Lw' f' Lw", "Fw2 l2 Fw2", "same", None),
    "flip-R": ("r Rw f Rw'", "Fw2 r2 Fw2", "same", None),
}
STEP2_STAND = {"L": ([(-1, -2, 2), (-1, 2, 2)], "l Dw' l'"), "R": ([(1, -2, 2), (1, 2, 2)], "r' Dw r")}
STEP2_LIFT = {"L": ((-2, -1, 2), (-1, -1, 2), ("Lw' f Lw", "Fw2 l2 Fw2")),
              "R": ((2, -1, 2), (1, -1, 2), ("Rw f' Rw'", "Fw2 r2 Fw2"))}


# More step 2 moves, found on the 200 real scrambles the page's moves left stuck (2026-12-21).
# name: (made from solved by, the move, the tiles down after it: (kind, cells as model.facelet
# names them)). Each keeps the yellow layer and every place that holds a tile.
# - yellow: a tile flat on yellow, its end at the back edge, the front place full, the place behind
#   it empty: phase 1's move all the same; the tile goes up, the front tile drops flat on white.
# - turn: the tile lying at the right edge blocks r; Fw2 r Fw2 turns r with it out of the way
#   (the front-left and back-left places empty: their tiles would go down); any tile may block r.
# - stand: the empty place in front; a tile lying across row 4 of the side face at the back comes up
#   into it (phase 1's F d' F' with Fw: the place behind may be full), and a tile standing right
#   under the place (it blocks d) moves aside: Fw' d Fw / Fw d' Fw' (found on 1000 real scrambles,
#   2026-12-21 evening).
# - wide: the tile lying at the left / right edge when Lw' f Lw / Rw f' Rw' is blocked:
#   Rw' Fw l Fw' Rw / Lw Fw' r' Fw Lw' (the side face's place next to the front empty).
STEP2_MORE = {
    "yellow-L": ("l' Fw2 r2 Fw2", "l", [("flat", "D12 D22")]),
    "yellow-R": ("l Fw2 r2 Fw2", "r'", [("flat", "D14 D24")]),
    "turn-L": ("Lw' f' Lw Fw2 l Fw2", "Fw2 l' Fw2", [("lying", "F41 F42")]),
    "turn-R": ("Rw f Rw' Fw2 r Fw2", "Fw2 r Fw2", [("lying", "F44 F45")]),
    "stand-L": ("Rw f2 Rw' Fw' d' Fw", "Fw' d Fw", [("lying", "R44 R45")]),
    "stand-R": ("Rw' d2 Rw Fw d Fw'", "Fw d' Fw'", [("lying", "L41 L42")]),
    "wide-L": ("Lw' f' Lw Fw2 l Fw2", "Rw' Fw l Fw' Rw", [("flat", "D14 D24")]),
    "wide-R": ("Rw f Rw' Fw2 r Fw2", "Lw Fw' r' Fw Lw'", [("flat", "D12 D22")]),
}
_CELLS = None


def step2_blockers(before, seq, own_tile=None):
    """Where another long tile would block seq from the state before (Boaz 2026-12-21: say it
    before the moves). [(wing position, X-centre position)] of each spot where a tile, lying
    so, blocks a turn of seq. Left out: the tiles down in before itself, tiles upright in a
    place (every step 2 move keeps them), and tiles lying across row 2 (in the top two layers,
    never seen in step 2 on the model: tools/bandaged-5x5/step2_yellow_first.py)."""
    loc = where(before)
    inv = {v: k for k, v in loc.items()}
    tp = tile_places(before)
    own = {loc[x] for p, q in EDGE_TILES if tp[tile_place(p)] is None for x in (p, q)} if own_tile is None \
        else {loc[x] for x in own_tile}     # a real cube: only the tile the picture moves
    out = []
    for w in POSITIONS:
        if kind(w) != "wing":
            continue
        for x in POSITIONS:
            if kind(x) != "x" or sum(abs(a - b) for a, b in zip(w, x)) != 1 or w in own or x in own:
                continue
            if w[1] >= 1 and x[1] >= 1 and not (w[1] == 2 and x[1] == 2):
                continue    # upright in a place, or lying across row 2
            if not legal(seq, before, [(inv[w], inv[x])]):
                out.append((w, x))
    return out


def step2_down_cells(state):
    """[(kind, "F44 F45"), ...] for each edge-half tile that is not up."""
    global _CELLS
    if _CELLS is None:
        _CELLS = {grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}
    loc, tp = where(state), tile_places(state)
    out = []
    for p, q in EDGE_TILES:
        if tp[tile_place(p)] is not None:
            continue
        n = [k for k in range(3) if abs(loc[q][k]) == 2][0]
        normal = tuple((1 if loc[q][n] > 0 else -1) if k == n else 0 for k in range(3))
        out.append((step2_down_kind(loc, p, q), " ".join(sorted(_CELLS[(loc[x], normal)] for x in (p, q)))))
    return sorted(out)


def check_step2_more():
    for name, (make, seq, after) in STEP2_MORE.items():
        b = run(make, SOLVED, BARS, check=True)
        assert all(where(b)[x] == x for x in _top_frame()), name
        full = {v for v in tile_places(b).values() if v}
        a = run(seq, b, BARS, check=True)
        assert all(where(a)[x] == x for x in _top_frame()), name
        assert len({v for v in tile_places(a).values() if v}) >= len(full), name
        assert step2_down_cells(a) == sorted(after), (name, step2_down_cells(a))
    print("ok  step 2 more moves: " + ", ".join(v[1] for v in STEP2_MORE.values())
          + " (keep the yellow layer and every tile that is up)")


def check_step2_blocked():
    for name, (make, seq, after_kind, place) in STEP2_BLOCKED.items():
        side = name[-1]
        b = run(make, SOLVED, BARS, check=True)
        loc, tp = where(b), tile_places(b)
        down = [(p, q) for p, q in EDGE_TILES if tp[tile_place(p)] is None]
        assert (len(down) == 1 or after_kind == "same") and all(loc[x] == x for x in _top_frame()), name
        p, q = [t for t in down if step2_down_kind(loc, *t) == "lying"][0] if after_kind == "same" else down[0]
        k = step2_down_kind(loc, p, q)
        a = run(seq, b, BARS, check=True)
        la = where(a)
        assert all(la[x] == x for x in _top_frame()), name
        if after_kind == "up":
            assert k == "lying" and a == SOLVED and tile_place(p) == place, name
        elif after_kind == "same":
            assert k == "lying" and (la[p], la[q]) == (loc[p], loc[q]) and _step2_ups(a) == _step2_ups(b), name
            assert {loc[p], loc[q]} == set(STEP2_LIFT[side][:2]), name
        else:
            assert k == "flat" and loc[p] in STEP2_STAND[side][0] and ("F", side) in step2_empties(b), name
            assert step2_down_kind(la, p, q) == "standing" and la[p][0] == 2 * (1 if side == "L" else -1), name
            assert _step2_ups(a) == 7, name
    print("ok  step 2 when a turn is blocked: " + ", ".join(v[1] for v in STEP2_BLOCKED.values())
          + " (flat tile stands on a side face; lying tile goes up, or stays while l2/r2 turns round it)")


def _step2_try(state, seq, up, more):
    if not legal(seq, state, BARS):
        return None
    a = run(seq, state)
    if not _step2_keeps(state, a, up) or (more and _step2_ups(a) <= len(up)):
        return None
    return a


def step2_page_move(state):
    """One move of step 2 using only what the page shows, in the page's order: phase 1's easy moves
    (Dw, or D alone, to set up), the one-tile cases, then the moves for a blocked d (lift a lying
    tile, make a flat tile stand). Returns (state, moves, kind) or None."""
    up = [h for h, v in tile_places(state).items() if v is not None]
    a, s = step2_easy(state)
    if a is not None:
        return a, s, "easy"
    for d in ("D", "D'", "D2"):
        if legal(d, state, BARS):
            a, s = step2_easy(run(d, state))
            if a is not None and _step2_keeps(state, a, up):
                return a, d + " " + s, "easy"
    r = step2_one_case(state, up)
    if r:
        return r[0], r[1], "one-tile"
    tp = tile_places(state)
    downs = [(p, q) for p, q in EDGE_TILES if tp[tile_place(p)] is None]
    for p, q in downs:
        for h in ("", "y", "y2", "y'"):
            s = run(h, state) if h else state
            for a0 in ("", "Dw", "Dw'", "Dw2"):
                loc = where(run(a0, s) if a0 else s)
                if step2_down_kind(loc, p, q) != "lying":
                    continue
                for side, (e0, e1, seqs) in STEP2_LIFT.items():
                    if {loc[p], loc[q]} == {e0, e1}:
                        for m in seqs:
                            seq = " ".join(x for x in (h, a0, m, invert(h) if h else "") if x)
                            a = _step2_try(state, seq, up, True)
                            if a is not None:
                                return a, seq, "lift"
    for p, q in downs:
        for h in ("", "y", "y2", "y'"):
            s = run(h, state) if h else state
            e = step2_empties(s)
            for a0 in ("", "Dw", "Dw'", "Dw2", "D", "D'", "D2"):
                loc = where(run(a0, s) if a0 else s)
                if step2_down_kind(loc, p, q) not in ("flat", "flat-yellow"):
                    continue
                for side, (spots, m) in STEP2_STAND.items():
                    if loc[p] in spots and ("F", side) in e:
                        seq = " ".join(x for x in (h, a0, m, invert(h) if h else "") if x)
                        a = _step2_try(state, seq, up, False)
                        if a is not None and step2_down_kind(where(a), p, q) == "standing":
                            return a, seq, "stand"
    return None


def step2_page(state):
    """Step 2 with the page's moves only. Returns (state, moves, status, kinds used)."""
    moves, kinds = [], []
    for _ in range(60):
        if _step2_ups(state) == 8:
            return state, moves, "done", kinds
        r = step2_page_move(state)
        if r is None:
            return state, moves, "stuck", kinds
        state = r[0]
        moves.append(r[1])
        kinds.append(r[2])
    return state, moves, "loop", kinds


def step2_family(seq):
    """Name the parts of one step 2 move (from step2_phase1 / step2_phase2), for counting which
    patterns the page needs: a list such as ['unblock D', 'easy standing']."""
    w = seq.split()
    while w and w[0] in ("y", "y'", "y2"):
        w = w[1:]
    while w and w[-1] in ("y", "y'", "y2"):
        w = w[:-1]
    s = " ".join(w)
    out = []
    for u in STEP2_WIDE2:
        if s.startswith(u):
            return ["wide around 3"] + step2_family(s[len(u):]) if s != u else ["wide around 3"]
    while w and w[0] in ("Dw", "Dw'", "Dw2"):
        w = w[1:]
    s = " ".join(w)
    for (k, side), (_, m) in STEP2.items():   # whole one-tile cases first (they contain Dw2 / F)
        if s == m:
            return out + ["one-tile " + k]
    for name, table in (("unblock D", [m for m in STEP2_UNBLOCK if len(m.split()) == 1]),
                        ("unblock layer Dw back", [m for m in STEP2_UNBLOCK if len(m.split()) == 3]),
                        ("wide", STEP2_WIDE)):
        for u in sorted(table, key=len, reverse=True):
            if s == u:
                return out + [name if name == "wide" else name + " (alone)"]
            if s.startswith(u + " "):
                out.append(name if name == "wide" else name)
                return out + step2_family(s[len(u) + 1:])
    if s in STEP2_LYING.values():
        return out + ["lying"]
    for (k, side), (_, m) in STEP2_EASY.items():
        if s == m:
            return out + ["easy " + k]
    for (k, side), (_, m) in STEP2.items():
        if s == m:
            return out + ["one-tile " + k]
    return out + ["other: " + s]


def check_step2_phase1(n=40, seed=11):
    """Phase 1 of step 2 on random cubes with the yellow layer solved: each easy or unblock move
    keeps yellow and never brings an up tile down (checked inside), and when it ends no pair is
    fully empty. Stuck cubes are counted, not a failure (the design is still open)."""
    gens = [f"{f + k} {s} {invert(f + k)}" for f in "FRBL" for k in ("", "'") for s in ("d", "d'", "d2")]
    gens += [m + s for m in ("Dw", "d", "D", "l", "r", "f", "b", "E") for s in ("", "'", "2")]
    rng = random.Random(seed)
    done = done2 = 0
    for _ in range(n):
        st = SOLVED
        for _ in range(30):
            g = rng.choice(gens)
            if legal(g, st, BARS):
                st = run(g, st, BARS)
        end, moves, status = step2_phase1(st)
        if status == "done":
            assert not step2_full_pair(end)
            assert sum(v is not None for v in tile_places(end).values()) >= 4
            done += 1
            end, moves2, status2 = step2_phase2(end)
            if status2 == "done":
                assert all(tile_places(end).values()) and all(where(end)[t] == t for t in _top_frame())
                done2 += 1
    print(f"ok  step 2 phase 1 (not on the page yet): {done} of {n} random cubes reach its end, "
          f"{n - done} stuck; at least 4 tiles up at the end; phase 2 puts all 8 up on {done2}")


def check_step3():
    """Step 3: each beginner sequence, made two-layer, does to the big 3x3 what it does to a 3x3,
    and no long tile blocks it, whichever way the cube is held. Then from mixed cubes with the 8
    edge-half tiles up (in any order), the beginner method with two-layer turns solves the frame
    and all 8 tiles are still up."""
    bg = _beginner()
    for (name, seq), (_, w) in zip(step3_seqs(), STEP3):
        a, b = to_3x3(run(w), bg), bg.run(seq)
        # centres: only their place counts (a plain centre has no way round)
        assert all(a[k] == b[k] if sum(map(abs, k)) > 1 else a[k][0] == b[k][0] for k in b), name
        for r in WHOLE_TURNS:
            assert legal(r + " " + w), (name, r)
    print(f"ok  finish the 3x3 (page step 4): the {len(STEP3)} beginner sequences, two-layer, do the same to the big 3x3 and are never blocked")
    rng = random.Random(5)
    wide_moves = [f + "w" + s for f in "UDRLFB" for s in ("", "'", "2")] + [m + s for m in "MES" for s in ("", "'", "2")]
    n = 60
    for _ in range(n):
        st = SOLVED
        for _ in range(4):   # mix the tiles among their places
            t = rng.choice(["", "y", "y2", "y'"])
            st = run(" ".join(s for s in (t, rng.choice(list(STEP4.values())), invert(t) if t else "") if s), st, BARS, check=True)
        st = run(" ".join(rng.choice(wide_moves) for _ in range(40)), st, BARS, check=True)
        s = Solver(st, bars=BARS)
        s.frame()
        assert all(v is not None for v in tile_places(s.st).values())
    print(f"ok  finish the 3x3 (page step 4) solves the frame of {n} random mixes and the 8 edge-half tiles stay up")


def check_step4():
    """Step 4: each swap keeps the frame (corners, edge middles, centres and their tiles),
    swaps exactly the two tiles it names, and is never blocked with the tiles up. Every
    order of the 8 tiles comes out solved by the page's rule, in at most 3 swaps per side."""
    home = {tile_place(p): tile_place(p) for p, q in EDGE_TILES}
    for name, seq in STEP4.items():
        st = run(seq, SOLVED, BARS, check=True)
        assert frame_ok(st), name
        loc = where(st)
        assert all(loc[p] == p and loc[q] == q for p, q in BARS if kind(p) != "wing"), name
        now = tile_places(st)
        a, b = STEP4_SWAP[name]
        assert now == {**home, a: b, b: a}, (name, now)
    print("ok  tiles home (page step 3): the 4 swaps keep the 3x3, swap only the two tiles they name, and are never blocked")
    # every order of the tiles: build them all from the swaps, then solve each by the page's rule
    turns = ["", "y", "y2", "y'"]
    gens = [" ".join(s for s in (t, seq, invert(t) if t else "") if s) for t in turns for seq in STEP4.values()]
    seen = {tuple(sorted(home.items())): SOLVED}
    todo = [SOLVED]
    while todo:
        st = todo.pop()
        for g in gens:
            n = run(g, st, BARS, check=True)
            key = tuple(sorted(tile_places(n).items()))
            if key not in seen:
                seen[key] = n
                todo.append(n)
    for name, seq in STEP4_DOUBLE.items():
        st = run(seq, SOLVED, BARS, check=True)
        assert frame_ok(st), name
        loc = where(st)
        assert all(loc[p] == p and loc[q] == q for p, q in BARS if kind(p) != "wing"), name
        (a1, b1), (a2, b2) = STEP4_DOUBLE_SWAP[name]
        assert tile_places(st) == {**home, a1: b1, b1: a1, a2: b2, b2: a2}, (name, tile_places(st))
    print("ok  tiles home (page step 3): the two-swaps-at-once keeps the 3x3, swaps only the four tiles it names, never blocked")
    worst = 0
    turns_n = {True: 0, False: 0}
    for st in seen.values():
        for dbl in (False, True):
            end, moves = step4_solve(st, double=dbl)
            assert tile_places(end) == home and frame_ok(end)
            turns_n[dbl] += sum({"double": 5}.get(mv, len(STEP4.get(mv, "").split())) for mv in moves)
            if not dbl:
                for side in "LR":
                    worst = max(worst, sum(1 for m in moves if m.startswith({"L": "left", "R": "right"}[side])))
    assert len(seen) == 24 * 24 and worst <= 3
    print(f"ok  tiles home (page step 3): all {len(seen)} orders of the 8 tiles solved by the page's rule, at most {worst} swaps per side")
    print(f"    turns per order, mean: {turns_n[False] / len(seen):.1f} with the 4 swaps only, "
          f"{turns_n[True] / len(seen):.1f} with the two-swaps-at-once first")
    assert turns_n[True] < turns_n[False]


def check_step4_first(n=40, seed=9):
    """The page's order (Boaz, 2026-12-21): tiles home (STEP4) right after step 2, before the 3x3 is
    finished. From cubes with the yellow layer solved, the 8 tiles up in any order and the rest of
    the 3x3 mixed: the swaps (and the two at once) are never blocked, keep the yellow layer and do
    not change the rest of the 3x3; then finishing the 3x3 (STEP3's two-layer solver) keeps the tiles home."""
    rng = random.Random(seed)
    bg = _beginner()
    algs = [bg.EDGE_RIGHT, bg.EDGE_LEFT, bg.FRU, bg.FUR, bg.SWAP, bg.CYCLE, bg.CYCLE_BACK]
    home = {tile_place(p): tile_place(p) for p, q in EDGE_TILES}
    frame = [p for p in POSITIONS if kind(p) in ("corner", "midge", "centre")]
    for _ in range(n):
        st = SOLVED
        for _ in range(4):
            t = rng.choice(["", "y", "y2", "y'"])
            st = run(" ".join(x for x in (t, rng.choice(list(STEP4.values()) + list(STEP4_DOUBLE.values())),
                                         invert(t) if t else "") if x), st, BARS, check=True)
        mix = " ".join(rng.choice(algs) + " " + rng.choice(["U", "U2", "U'"]) for _ in range(6))
        st = run("x2 " + wide(mix) + " x2", st, BARS, check=True)      # yellow kept, the rest mixed
        before = {i: st[i] for p in frame for i in PIECE_ST[p]}
        end, moves = step4_solve(st)
        assert tile_places(end) == home, moves
        assert all(end[i] == v for i, v in before.items()), "the swaps changed the 3x3"
        s = Solver(end, bars=BARS)
        s.frame()
        assert frame_ok(s.st) and tile_places(s.st) == home
    print(f"ok  tiles home before the 3x3 is finished ({n} mixes): the swaps keep the yellow layer and the rest "
          f"of the 3x3, and finishing the 3x3 keeps the tiles home")



# Step 5a, the yellow centres (the 8 small pieces inside the yellow face). Hold yellow on top.
# Turn the whole cube so a yellow centre from below is on the front at a case's source spot
# (or on white, nearest the front), turn Uw until the top spot it goes to is not yellow, do the
# moves. At the end one Uw turn lines the sides up again. Each sequence is a 3-cycle of centres
# (the third piece is never on top) and no long tile blocks it, Uw turned or not.
# (name, kind, source, top target, moves)
STEP5A = [
    ("x-row4-R", "x", (1, -1, 2), (1, 2, 1), "D' r D f' D' r' D f"),
    # Boaz (2026-12-20): fewer cases to remember. These three are a turn of the front that brings
    # the piece to a case's spot, that case (its f turned the same way as the front), and the
    # front turned back; the case's last f and that turn join into one Fw (Boaz: "f F is Fw").
    ("x-row4-L", "x", (-1, -1, 2), (1, 2, 1), "F' D' r D f' D' r' D Fw"),
    ("x-white", "x", (-1, -2, 1), (1, 2, 1), "f2 Dw' r Dw f2 Dw' r' Dw"),
    ("t-row4", "t", (0, -1, 2), (0, 2, 1), "D M' D' f D M D' f'"),
    ("t-row3-R", "t", (1, 0, 2), (0, 2, 1), "F D M' D' f D M D' Fw'"),
    ("t-row3-L", "t", (-1, 0, 2), (0, 2, 1), "F' D M' D' f' D M D' Fw"),
    ("t-white", "t", (0, -2, 1), (0, 2, 1), "D2 Lw2 f2 Lw2 D2 Lw2 f2 Lw2"),
]
# The three "elsewhere on the front", apart, as the app plays them step by step: the front turned,
# the case (its f as it is in that case, or the other way), the front turned back.
STEP5A_APART = {
    "x-row4-L": ("F'", "x-row4-R", "D' r D f' D' r' D f", "F"),
    "t-row3-R": ("F", "t-row4", "D M' D' f D M D' f'", "F'"),
    "t-row3-L": ("F'", "t-row4", "D M' D' f' D M D' f", "F"),
}
TOP_CENTRES = [p for p in POSITIONS if p[1] == 2 and kind(p) in ("x", "t")]


def on_top(state, pos):
    """True if the piece now at pos belongs on the top face (is yellow)."""
    return STICKERS[state[PIECE_ST[pos][0]]][0][1] == 2


def step5a_one(state):
    """The page's rule, once: returns the state after one case, or None if yellow is done."""
    if all(on_top(state, p) for p in TOP_CENTRES):
        return None
    for y in ("", "y", "y2", "y'"):
        sy = run(y, state) if y else state
        for name, k, src, tgt, seq in STEP5A:
            if not on_top(sy, src):
                continue
            for uw in ("", "Uw", "Uw2", "Uw'"):
                su = run(uw, sy) if uw else sy
                if on_top(su, tgt):
                    continue
                st = run(seq, su, BARS, check=True)
                return run(invert(y), st) if y else st
    raise AssertionError("no 5a case fits")


def check_step5a(n=60, seed=5):
    """Step 5a: each sequence is a 3-cycle of centres of its kind, one place on top, never
    blocked (with the top two layers turned or not); and the page's rule makes the 8 centres
    inside the yellow face yellow on mixed cubes, after which one Uw turn puts the 3x3 and
    the long tiles home again."""
    for name, k, src, tgt, seq in STEP5A:
        for pre in ("", "Uw", "Uw2", "Uw'"):
            st0 = run(pre) if pre else SOLVED
            st = run(seq, st0, BARS, check=True)
            diff = {p for p in POSITIONS if any(st[i] != st0[i] for i in PIECE_ST[p])}
            assert len(diff) == 3 and all(kind(p) == k for p in diff), (name, pre, diff)
            assert sum(p[1] == 2 for p in diff) == 1, name
        assert where(run(seq))[src] == tgt, name
    for name, (first, base, core, back) in STEP5A_APART.items():
        src, seq = {n: (s, q) for n, _, s, _, q in STEP5A}[name]
        base_src, base_seq = {n: (s, q) for n, _, s, _, q in STEP5A}[base]
        other = " ".join({"f": "f'", "f'": "f"}.get(m, m) for m in core.split())
        assert where(run(first))[src] == base_src and base_seq in (core, other), name
        for pre in ("", "Uw", "Uw2", "Uw'"):
            st0 = run(pre) if pre else SOLVED
            assert run(f"{first} {core} {back}", st0, BARS, check=True) == run(seq, st0), (name, pre)
    # the page: "One quarter turn, never F2": F2 blocks D, and takes a T-centre in row 3 left only to row 3 right
    left, right, row4 = (-1, 0, 2), (1, 0, 2), (0, -1, 2)
    assert where(run("F'"))[left] == row4 and where(run("F2"))[left] == right
    for pre in ("", "Uw ", "Uw2 ", "Uw' "):
        for turn, free in (("F", True), ("F'", True), ("F2", False)):
            for d in ("D", "D'", "D2"):
                try:
                    run(f"{pre}{turn} {d}", SOLVED, BARS, check=True)
                    assert free, (pre, turn, d)
                except Blocked as b:
                    assert not free and str(b) == d, (pre, turn, d)
    rng = random.Random(seed)
    mixes = [seq for *_, seq in STEP5A] + [invert(seq) for *_, seq in STEP5A]
    counts = []
    for _ in range(n):
        st = SOLVED
        for _ in range(30):
            c = rng.choice(["", "y", "y2", "y'", "d", "d'", "Uw", "Uw'"])
            m = rng.choice(mixes)
            st = run(f"{c} {m} {invert(c)}" if c else m, st)
        cases = 0
        while True:
            nxt = step5a_one(st)
            if nxt is None:
                break
            st, cases = nxt, cases + 1
            assert cases < 40
        for uw in ("", "Uw", "Uw2", "Uw'"):
            su = run(uw, st) if uw else st
            loc = where(su)
            if all(loc[p] == p for p in POSITIONS if kind(p) in ("corner", "midge")) and \
                    all(loc[p] == p and loc[q] == q for p, q in BARS):
                break
        else:
            raise AssertionError("5a: the sides don't line up")
        assert all(on_top(su, p) for p in TOP_CENTRES)
        counts.append(cases)
    print(f"ok  step 5a: the 7 sequences each move 3 centres, never blocked; the rule makes yellow's "
          f"8 centres yellow on {n} mixes ({min(counts)}-{max(counts)} cases), then one Uw turn")


def check_step5a_first(n=40, seed=13):
    """Page order since 2026-12-21 (Boaz: "finish the yellow layer before doing 3x3"): the yellow centres
    (STEP5A, page step 4) right after the tiles are home, the 3x3 below not finished; then finishing the
    3x3 (STEP3's two-layer solver, page step 5) keeps the yellow centres and the tiles home."""
    rng = random.Random(seed)
    bg = _beginner()
    algs = [bg.EDGE_RIGHT, bg.EDGE_LEFT, bg.FRU, bg.FUR, bg.SWAP, bg.CYCLE, bg.CYCLE_BACK]
    mixes = [seq for *_, seq in STEP5A] + [invert(seq) for *_, seq in STEP5A]
    home = {tile_place(p): tile_place(p) for p, q in EDGE_TILES}
    for _ in range(n):
        st = SOLVED
        for _ in range(20):                  # yellow centres mixed
            c = rng.choice(["", "y", "y2", "y'", "d", "d'", "Uw", "Uw'"])
            m = rng.choice(mixes)
            st = run(f"{c} {m} {invert(c)}" if c else m, st)
        mix = " ".join(rng.choice(algs) + " " + rng.choice(["U", "U2", "U'"]) for _ in range(6))
        st = run("x2 " + wide(mix) + " x2", st, BARS, check=True)      # the 3x3 below yellow mixed
        while True:
            nxt = step5a_one(st)
            if nxt is None:
                break
            st = nxt
        for uw in ("", "Uw", "Uw2", "Uw'"):
            su = run(uw, st) if uw else st
            if all(su[i] == i for p in POSITIONS if p[1] == 2 and kind(p) in ("corner", "midge") for i in PIECE_ST[p]):
                break
        else:
            raise AssertionError("5a first: the yellow layer doesn't line up")
        s = Solver(su, bars=BARS)
        s.frame()
        assert frame_ok(s.st) and tile_places(s.st) == home
        assert all(on_top(s.st, p) for p in TOP_CENTRES), "finishing the 3x3 moved a yellow centre"
    print(f"ok  yellow centres (page step 4) before the 3x3 is finished ({n} mixes): never blocked, and "
          f"finishing the 3x3 (page step 5) keeps them and the tiles home")


# ---- step 5b: the 4 side edges (Boaz, 2026-12-20: "we are human, put yellow on the bottom";
# "start with the side edges, only four of them and only two cases"). Hold the cube turned over
# (z2 from the yellow-up hold: yellow at the bottom, blue still in front). The free half of each
# side edge is then its upper half; the white layer on top is the store, as in the 3x3
# beginner's middle layer. A top edge half with no white is lined up with its centre (U), the
# cube turned so it is in front; its top colour says right or left.
HOLD5B = "z2"
STEP5B = [
    # (name, the half's spot in the top edge in front, the side edge it goes to, moves)
    ("right", (-1, 2, 2), (2, 1, 2), "U' f U F' U' f' U F"),
    ("left", (1, 2, 2), (-2, 1, 2), "U f' U' F U f U' F'"),
]
SIDE_HALVES = [p for p in POSITIONS if kind(p) == "wing" and p[1] == -1]       # homes (yellow up)


def seen_colour(state, pos, n):
    """The colour (home normal of the sticker) seen at pos, facing n."""
    return STICKERS[state[SIDX[(pos, n)]]][1]


def step5b_one(st):
    """One step of the 5b recipe on a state held turned over; returns the new state, or None if done."""
    S0 = run(HOLD5B)
    def side_ok(s):
        return all(s[i] == S0[i] for p in SIDE_HALVES for i in PIECE_ST[(-p[0], -p[1], p[2])])
    if side_ok(st):
        return None
    for yk in ("", "y", "y2", "y'"):
        for uk in ("", "U", "U2", "U'"):
            s = run(f"{yk} {uk}".strip(), st) if (yk or uk) else st
            f = seen_colour(s, (0, 0, 2), (0, 0, 1))
            for name, src, tgt, seq in STEP5B:
                side = seen_colour(s, (tgt[0], 0, 0), (1 if tgt[0] > 0 else -1, 0, 0))
                if seen_colour(s, src, (0, 0, 1)) == f and seen_colour(s, src, (0, 1, 0)) == side:
                    s = run(seq, s, BARS, check=True)
                    return run(invert(yk), s) if yk else s
    # none on top: a wrong half in a side edge; turn it to the front right and push it out to the top
    for yk in ("", "y", "y2", "y'"):
        s, ref = (run(yk, st), run(yk, S0)) if yk else (st, S0)
        if not all(s[i] == ref[i] for i in PIECE_ST[(2, 1, 2)]):
            s = run(STEP5B[0][3], s, BARS, check=True)
            return run(invert(yk), s) if yk else s
    raise AssertionError("5b: no case")


def check_step5b(n=60, seed=5):
    S0 = run(HOLD5B)
    rng = random.Random(seed)
    def moved(st, base):
        return {p for p in POSITIONS if any(st[i] != base[i] for i in PIECE_ST[p])}
    for name, src, tgt, seq in STEP5B:
        for pre in ("", "U", "U2", "U'"):
            base = run(pre, S0) if pre else S0
            st = run(seq, base, BARS, check=True)
            mv = moved(st, base)
            assert len(mv) == 3 and all(kind(p) == "wing" for p in mv) and tgt in mv and src in mv, (name, pre, mv)
            assert sum(p[1] == 2 for p in mv) == 2, (name, mv)        # the third half goes to the top layer
    # mixes of the 12 free edge halves
    mixers = [seq for _, _, _, seq in STEP5B]
    counts = []
    for _ in range(n):
        st = S0
        for _ in range(30):
            c = rng.choice(["", "y", "y2", "y'", "U", "U'", "u", "u'"])
            m = rng.choice(mixers)
            m = invert(m) if rng.random() < 0.5 else m
            st = run(f"{c} {m} {invert(c)}".strip(), st, BARS, check=True)
        k = 0
        while True:
            nxt = step5b_one(st)
            if nxt is None:
                break
            st, k = nxt, k + 1
            assert k < 40, "5b does not end"
        counts.append(k)
        ok = [u for u in ("", "U", "U2", "U'") if all((run(u, st) if u else st)[i] == S0[i]
              for p in POSITIONS if kind(p) in ("corner", "midge", "centre") or p in {q for b in BARS for q in b}
              for i in PIECE_ST[(-p[0], -p[1], p[2])])]
        assert ok, "5b: the 3x3 or a tile moved"
    print(f"ok  step 5b: the 2 sequences each move 3 edge halves (never blocked, after any U turn); "
          f"the recipe puts the 4 side-edge halves home on {n} mixes ({min(counts)}-{max(counts)} cases), then one U turn")



# ---- step 5c: the white edges (8 halves), held as in 5b (z2: yellow at the bottom, blue in front, white
# on top). Every short sequence that moves only white edge halves is "set up, inner turn, undo" and moves
# 3 halves in 3 different edges. So: part 1 fills the front and back edges from the left and right ones
# (the cube turned round, y2, for the back edge); part 2 turns the cube (y) so the last two edges are in
# front and behind, and brings their halves round with a set-up that reuses part 1's sequences.
# Slot names (held): FR = the front edge's right half, RF = the right edge's front half, and so on.
SLOT5C = {"FR": (1, 2, 2), "FL": (-1, 2, 2), "RF": (2, 2, 1), "RB": (2, 2, -1),
          "BR": (1, 2, -2), "BL": (-1, 2, -2), "LF": (-2, 2, 1), "LB": (-2, 2, -1)}
STEP5C_SEQ = {"A": "R' F R f R' F' R f'", "B": "L F' L' b L F L' b'"}
STEP5C_SEQ["A'"] = mirror(STEP5C_SEQ["A"])     # L F' L' f' L F L' f
STEP5C_SEQ["B'"] = mirror(STEP5C_SEQ["B"])     # R' F R b' R' F' R b
STEP5C = [
    # (name, sequence, way, from, to): way 1 = forwards (white on top), 2 = backwards (white on the side).
    # Each sequence moves 3 halves round a circle; backwards sends them round the other way, the same as
    # doing it twice (checked below), in half the moves.
    ("A", "A", 1, "LF", "FR"), ("A2", "A", 2, "RF", "FR"), ("B", "B", 1, "RB", "FR"), ("B2", "B", 2, "LB", "FR"),
    ("A'", "A'", 1, "RF", "FL"), ("A'2", "A'", 2, "LF", "FL"), ("B'", "B'", 1, "LB", "FL"), ("B'2", "B'", 2, "RB", "FL"),
]
STEP5C_SETUP = {"FR": ("r' U' r", "A"), "FL": ("l U l'", "A'")}   # part 2: the good half at the back right / left
STEP5C_LAST = [
    # (name, set-up, sequence, way, from, to)
    ("S", "r' U' r", "A", 1, "BL", "FR"), ("S2", "r' U' r", "A", 2, "FL", "FR"),
    ("S'", "l U l'", "A'", 1, "BR", "FL"), ("S'2", "l U l'", "A'", 2, "FR", "FL"),
]


def step5c_moves(seq, times, setup=""):
    """times 1: the sequence; times 2: the sequence backwards (= twice, shorter)."""
    body = STEP5C_SEQ[seq] if times == 1 else invert(STEP5C_SEQ[seq])
    return f"{setup} {body} {invert(setup)}" if setup else body


def _slot_cycle(seq, base):
    """Where the half in each top slot goes: {from: to}, from slot names; asserts nothing else moves."""
    st = run(seq, base, BARS, check=True)
    moved = {p for p in POSITIONS if any(st[i] != base[i] for i in PIECE_ST[p])}
    assert moved <= set(SLOT5C.values()), (seq, moved)
    name = {v: k for k, v in SLOT5C.items()}
    lb, ls = where(base), where(st)
    inv = {v: k for k, v in lb.items()}
    return {name[p]: name[ls[inv[p]]] for p in SLOT5C.values() if ls[inv[p]] != p}


def check_step5c(n=60, seed=5):
    S0 = run(HOLD5B)
    white = (0, -1, 0)                  # a white sticker's home normal
    # each sequence moves 3 white edge halves, nothing else, never blocked, after any U turn
    cyc = {}
    for k, sq in STEP5C_SEQ.items():                       # backwards = twice
        assert run(invert(sq), S0) == run(sq + " " + sq, S0), k
    for name, seq, times, src, tgt in STEP5C:
        for pre in ("", "U", "U2", "U'"):
            base = run(pre, S0) if pre else S0
            c = _slot_cycle(step5c_moves(seq, times), base)
            assert len(c) == 3 and c[src] == tgt, (name, pre, c)
        cyc[name] = c
        # the reader's rule: the half that goes in shows white on top -> once, on the side -> twice
        before = run(invert(step5c_moves(seq, times)), S0)
        up = seen_colour(before, SLOT5C[src], (0, 1, 0)) == white
        assert up == (times == 1), (name, up)
        assert not set(c) & {"BR", "BL"}, name            # part 1 never touches the back edge
        assert c[tgt] in ("RF", "RB", "LF", "LB"), name  # and pushes the half it replaces into the left or right edge
    for name, setup, seq, times, src, tgt in STEP5C_LAST:
        for pre in ("", "U", "U2", "U'"):
            base = run(pre, S0) if pre else S0
            c = _slot_cycle(step5c_moves(seq, times, setup), base)
            assert len(c) == 3 and c[src] == tgt and set(c) <= {"FR", "FL", "BR", "BL"}, (name, pre, c)
        cyc[name] = c
        # after the set-up the half is where part 1's rule sees it (white on top -> once)
        mid = run(setup, run(invert(step5c_moves(seq, times, setup)), S0))
        inner = [k for k in STEP5C if k[1] == seq and k[2] == times][0]
        assert (seen_colour(mid, SLOT5C[inner[3]], (0, 1, 0)) == white) == (times == 1), name
        before = run(invert(step5c_moves(seq, times, setup)), S0)
        assert (seen_colour(before, SLOT5C[src], (0, 1, 0)) == white) == (times == 1), name
    MOVES5C = {k[0]: step5c_moves(k[1], k[2]) for k in STEP5C}
    MOVES5C.update({k[0]: step5c_moves(k[2], k[3], k[1]) for k in STEP5C_LAST})
    # the recipe, on every arrangement of the 8 halves (slot model built from the real moves above)
    import itertools
    Y = {}
    lb, ls = where(S0), where(run("y", S0))
    inv = {v: k for k, v in lb.items()}
    nm = {v: k for k, v in SLOT5C.items()}
    for k, p in SLOT5C.items():
        Y[k] = nm[ls[inv[p]]]
    def app(st, c):
        return {c.get(s, s): p for s, p in st.items()}
    def turn(st, k):
        for _ in range(k % 4):
            st = {Y[s]: Y[p] for s, p in st.items()}
        return st
    def at(st, p):
        return next(s for s, q in st.items() if q == p)
    YT = {0: "", 1: "y", 2: "y2", 3: "y'"}
    def act(st, r, name, log):
        s = turn(st, r)
        log.append(" ".join(x for x in (YT[r % 4], MOVES5C[name], YT[-r % 4]) if x))
        return turn(app(s, cyc[name]), -r)
    def solve(st, log):
        steps = 0
        while True:                                 # part 1: the front and back edges
            for r in (0, 2):
                s = turn(st, r)
                hit = [k for k in STEP5C if s[k[4]] != k[4] and at(s, k[4]) == k[3]]
                if hit:
                    st = act(st, r, hit[0][0], log)
                    break
            else:
                for r, t, k in ((0, "FR", "A"), (0, "FL", "A'"), (2, "FR", "A"), (2, "FL", "A'")):
                    if turn(st, r)[t] != t:         # a wrong half in the front or back edge: push it out
                        st = act(st, r, k, log)
                        break
                else:
                    break
            steps += 1
            assert steps < 12, "5c part 1 does not end"
        assert all(st[k] == k for k in ("FR", "FL", "BR", "BL")), "5c part 1"
        st = turn(st, 1)                            # part 2: the last two edges in front and behind
        log.append("y")
        for _ in range(3):
            if sum(st[k] != k for k in SLOT5C) <= 2:     # done, or parity: two halves swapped
                return st, steps
            for r in (0, 2):
                s = turn(st, r)
                good = [k for k in ("BR", "BL") if s[k] == k]
                if good:
                    tgt = "FR" if good[0] == "BR" else "FL"
                    case = [c for c in STEP5C_LAST if c[5] == tgt and at(s, tgt) == c[4]][0]
                    st = act(st, r, case[0], log)
                    break
            else:                                   # all four wrong: any part-2 case first
                st = act(st, 0, "S", log)
            steps += 1
        return st, steps
    names = list(SLOT5C)
    worst, swapped = 0, 0
    for perm in itertools.permutations(range(8)):
        st = {names[i]: names[perm[i]] for i in range(8)}
        odd = sum(1 for i in range(8) for j in range(i) if perm[j] > perm[i]) % 2
        end, steps = solve(st, [])
        wrong = [k for k in names if end[k] != k]
        if odd:
            assert len(wrong) == 2, wrong     # parity: two halves left swapped
            swapped += 1
        else:
            assert not wrong, (st, end)
            worst = max(worst, steps)
    # and the same recipe, replayed on the real model, on mixes
    rng = random.Random(seed)
    for _ in range(n):
        st = S0
        for _ in range(20):
            c = rng.choice(["", "y", "y2", "y'", "U", "U'"])
            m = step5c_moves(rng.choice(["A", "B", "A'", "B'"]), 1)
            st = run(f"{c} {m} {invert(c)}".strip(), st, BARS, check=True)
        lb, ls = where(S0), where(st)
        slots = {nm[ls[hp]]: nm[p] for hp, p in lb.items() if p in nm}
        log = []
        solve(slots, log)
        st = run(" ".join(log), st, BARS, check=True)
        assert st == run("y", S0), "5c on the real model"
    print(f"ok  step 5c: the 8 sequences each move 3 white edge halves (never blocked, after any U turn), "
          f"white on top = forwards, on the side = backwards (= twice); the 4 part-2 sequences stay in the front and back edges; the recipe solves "
          f"all 20160 even arrangements in at most {worst} cases, and leaves two halves swapped on the "
          f"{swapped} odd ones (parity)")



# 5c parity: at the end of 5c two white halves are swapped (an odd arrangement; the 8-move cycles
# can't fix it). The usual big-cube parity sequences start with r2 and are then blocked by a long
# tile (r2 U2 ... fails at U2). u is the one quarter turn of an inner layer that no long tile ever
# blocks in this hold, and it moves no tile, no 3x3 piece and nothing of the yellow face: only the
# 4 side halves (from 5b) and side centres (5d). It turns the side halves round (an odd move), so
# after u the 12 free halves together are even again: redo 5b, then 5c, and nothing is left swapped.
STEP5C_PARITY = "u"


def white_parity(st, S0):
    """Odd (1) or even (0) arrangement of the 8 white edge halves in a state held as in 5c."""
    lb, ls = where(S0), where(st)
    nm = {v: k for k, v in SLOT5C.items()}
    names = list(SLOT5C)
    perm = [names.index(nm[ls[hp]]) for k in names for hp, p in lb.items() if p == SLOT5C[k]]
    return sum(1 for i in range(8) for j in range(i) if perm[j] > perm[i]) % 2


def check_step5c_parity(n=60, seed=11):
    S0 = run(HOLD5B)
    keep = [p for p in POSITIONS if kind(p) in ("corner", "midge") or p in {q for b in BARS for q in b}
            or (kind(p) in ("x", "t") and p[1] == 2)]          # the 3x3, the tiles, the yellow face (home, yellow up)
    keep = [(-p[0], -p[1], p[2]) for p in keep]                # where they are, held turned over
    def solve5b(st):
        k = 0
        while (nxt := step5b_one(st)) is not None:
            st, k = nxt, k + 1
            assert k < 40
        return st, k
    rng = random.Random(seed)
    counts, odd_seen = [], 0
    for _ in range(n):
        st = S0
        for _ in range(12):                                     # mix the white halves (5c moves)
            c = rng.choice(["", "y", "y2", "y'", "U", "U'"])
            m = step5c_moves(rng.choice(["A", "B", "A'", "B'"]), rng.choice([1, 2]))
            st = run(f"{c} {m} {invert(c)}".strip(), st, BARS, check=True)
        st, _ = solve5b(run(STEP5C_PARITY, st, BARS, check=True))   # makes the whites odd: a parity state
        if not white_parity(st, S0):
            continue
        odd_seen += 1
        st = run(STEP5C_PARITY, st, BARS, check=True)               # the fix: u, then 5b again
        st, k = solve5b(st)
        counts.append(k)
        ok = [u for u in ("", "U", "U2", "U'") if all((run(u, st) if u else st)[i] == S0[i]
              for p in keep for i in PIECE_ST[p])]
        assert ok, "5c parity: the 3x3, a tile or the yellow face moved"
        assert white_parity(st, S0) == 0, "5c parity: the whites are still odd"   # 5c's recipe solves every even one
    assert odd_seen >= n // 2
    print(f"ok  step 5c parity: u (never blocked, moves no tile) then 5b again leaves the white halves even "
          f"on {odd_seen} parity states ({min(counts)}-{max(counts)} 5b cases); 5c then solves them (as checked above)")


# ---- step 5d: the last centres (the side faces' 20 and white's 8), held as in 5c (white on top).
# The white top is the store (like the white layer in 5b): fill each side face from the top. Each
# sequence drops the top piece at its source spot into one spot of the front and sends the front's
# piece up; it touches only the front and the top. When the 4 side faces are done, the 8 pieces left on
# top are the white ones. Spots (held, row from the top as seen on that face): F22/F24 the X-centres of
# row 2, F23 the T of row 2, F32/F34 the Ts of row 3; on the top, U42/U44 the X-centres next to the
# front edge (left, right), U43 the T next to it, U32/U34 the left and right Ts.
SPOT5D = {"F22": (-1, 1, 2), "F24": (1, 1, 2), "F23": (0, 1, 2), "F32": (-1, 0, 2), "F34": (1, 0, 2),
          "U42": (-1, 2, 1), "U44": (1, 2, 1), "U43": (0, 2, 1), "U32": (-1, 2, 0), "U34": (1, 2, 0),
          "U22": (-1, 2, -1), "U24": (1, 2, -1), "U23": (0, 2, -1)}
STEP5D = [
    # (name, front spot, top source spot, moves): one shape, U f <layer> f' U' f <layer back> f'
    ("x", "F22", "U42", "U f u' f' U' f u f'"),
    ("x mirror", "F24", "U44", mirror("U f u' f' U' f u f'")),
    ("t row 2", "F23", "U32", "U S u' S' U' S u S'"),
    ("t row 3", "F32", "U43", "U f E f' U' f E' f'"),
    ("t row 3 mirror", "F34", "U43", mirror("U f E f' U' f E' f'")),
]


def check_step5d(n=60, seed=5):
    S0 = run(HOLD5B)
    name = {v: k for k, v in SPOT5D.items()}
    front_spots = [k for k in SPOT5D if k[0] == "F"]
    def moved(st, base):
        return {p for p in POSITIONS if any(st[i] != base[i] for i in PIECE_ST[p])}
    for nm_, tgt, src, seq in STEP5D:
        for pre in ("", "U", "U2", "U'"):
            base = run(pre, S0) if pre else S0
            st = run(seq, base, BARS, check=True)
            mv = moved(st, base)
            assert len(mv) == 3 and SPOT5D[tgt] in mv and all(p[1] == 2 for p in mv - {SPOT5D[tgt]}), (nm_, pre, mv)
        lb, ls = where(S0), where(run(seq, S0))
        inv = {v: k for k, v in lb.items()}
        assert ls[inv[SPOT5D[src]]] == SPOT5D[tgt], nm_          # the source piece drops into the spot
        assert ls[inv[SPOT5D[tgt]]][1] == 2, nm_                  # the front's piece goes up
    def colour(st, pos):
        n = [k for k in range(3) if abs(pos[k]) == 2][0]
        nv = tuple((1 if pos[n] > 0 else -1) if k == n else 0 for k in range(3))
        return seen_colour(st, pos, nv)
    KIND = {k: kind(v) for k, v in SPOT5D.items()}
    def solve(st, log):
        """The page's recipe; st held with white on top. Returns the state; log gets the moves."""
        def do(st, seq):
            log.append(seq)
            return run(seq, st, BARS, check=True)
        for face in range(4):
            if face:
                st = do(st, "y")
            for _ in range(12):
                want = colour(st, (0, 0, 2))                   # the front's centre
                wrong = [k for k in front_spots if colour(st, SPOT5D[k]) != want]
                if not wrong:
                    break
                done = False
                for nm_, tgt, src, seq in STEP5D:
                    if tgt not in wrong:
                        continue
                    for u in ("", "U", "U2", "U'"):           # a piece of the front's colour on top?
                        s = run(u, st) if u else st
                        if colour(s, SPOT5D[src]) == want:
                            if u:
                                st = do(st, u)
                            st = do(st, seq)
                            done = True
                            break
                    if done:
                        break
                if done:
                    continue
                # none on top: lift one from a side face not done yet (turn it to the front, do its spot's case)
                for k in range(1, 4 - face):
                    yk = {1: "y", 2: "y2", 3: "y'"}[k]
                    s = run(yk, st)
                    hit = [c for c in STEP5D if colour(s, SPOT5D[c[1]]) == want and KIND[c[1]] == KIND[wrong[0]]]
                    if hit:
                        st = do(st, yk)
                        st = do(st, hit[0][3])
                        st = do(st, invert(yk))
                        done = True
                        break
                if not done:
                    for k in range(1, 4 - face):              # the other kind first
                        yk = {1: "y", 2: "y2", 3: "y'"}[k]
                        s = run(yk, st)
                        hit = [c for c in STEP5D if colour(s, SPOT5D[c[1]]) == want]
                        if hit:
                            st = do(st, yk)
                            st = do(st, hit[0][3])
                            st = do(st, invert(yk))
                            done = True
                            break
                assert done, "5d: no case"
            else:
                raise AssertionError("5d: a face does not end")
        return do(st, "y")
    rng = random.Random(seed)
    counts = []
    for _ in range(n):
        st = S0
        for _ in range(40):
            c = rng.choice(["", "y", "y2", "y'", "U", "U'", "U2"])
            m = rng.choice(STEP5D)[3]
            m = invert(m) if rng.random() < 0.5 else m
            st = run(f"{c} {m} {invert(c)}".strip(), st, BARS, check=True)
        log = []
        st = solve(st, log)
        look = lambda t: [STICKERS[t[i]][1] for i in range(NS)]     # colours only: same-colour centres look alike
        ok = [u for u in ("", "U", "U2", "U'") if look(run(u, st) if u else st) == look(S0)]
        assert ok, "5d: not solved"
        counts.append(sum(1 for x in log if x not in ("y", "y2", "y'", "U", "U'", "U2")))
    print(f"ok  step 5d: the 5 sequences each drop one top piece into the front and send the front's piece up "
          f"(only front and top, never blocked, after any U turn); the recipe solves the 28 centres on {n} "
          f"mixes ({min(counts)}-{max(counts)} cases), white comes out solved, then one U turn")


if __name__ == "__main__":
    # basic sanity: each move has order 4, Rw = R r, y = U u E' d' D'
    for mv in "U u Uw D d R r L l F f B b M E S x y z".split():
        s = SOLVED
        for _ in range(4):
            s = apply(s, mv)
        assert s == SOLVED, mv
    assert run("Rw") == run("R r")
    assert run("y") == run("U u E' d' D'"), "y"
    assert run("x") == run("R r M' l' L'"), "x"
    assert run("z") == run("F f S b' B'"), "z"
    # U moves the front top row to the left
    s = run("U")
    assert facelet(s, "L", 1, 1) == "F" and facelet(s, "L", 2, 1) == "L"
    # R moves front stickers up
    s = run("R")
    assert facelet(s, "U", 5, 5) == "F"
    print("ok  moves")
    check_bars_rule()
    check_step1()
    check_step2()
    check_step2_two()
    check_step2_phase1()
    check_step2_fig()
    check_step2_list()
    check_step2_blocked()
    check_step2_more()
    check_step3()
    check_times()
    check_cross()
    check_step4()
    check_step4_first()
    check_step5a()
    check_step5a_first()
    check_step5b()
    check_step5c()
    check_step5c_parity()
    check_step5d()
    print("--- the earlier draft of steps 2 to 4, for the first guess (8 tiles); not on the page:")
    check_tools()
    check_method(n=60)
    check_method(n=40, seed=11, solver=ReaderSolver)
    blocked = [k for k, v in TOOLS.items() if not legal(v, bars=BARS)]
    print(f"    with the 16 tiles of the photos, {len(blocked)} of its {len(TOOLS)} sequences are blocked: "
          + " ".join(blocked))
