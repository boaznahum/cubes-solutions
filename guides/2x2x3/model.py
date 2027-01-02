"""Computer model for the 2x2x3 guide: the tower cube, every sequence of the page, and a solver that follows only the page.

The puzzle: two columns by two, three layers high. 8 corners, 4 middle pieces, no centres. The three layers (U, E, D) turn by
quarter turns; the sides (R2, L2, F2, B2) only by half turns.
A state is a tuple of colours, one for each sticker in STICKERS. Places: x right, y up, z to the reader; y = 1, 0, -1 is the
layer. SOLVED has yellow on top, blue in front and red on the right, as in the 2x2 and 3x3 guide.

Run:  python3 model.py        (about 15 seconds on 4 cores; prints each check and fails loudly if one is wrong)
It solves every one of the 241,920 positions (8! orders of the corners x 3! of the middle pieces) with the words of the page;
every condition in Solver compares colours that the reader sees.
"""
import concurrent.futures
from collections import Counter
from itertools import permutations

PLACES = [(x, y, z) for y in (1, 0, -1) for x in (-1, 1) for z in (-1, 1)]
NORMAL = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}
LETTER = {n: f for f, n in NORMAL.items()}
COLOURS = {"U": "yellow", "D": "white", "F": "blue", "B": "green", "R": "red", "L": "orange"}
STICKERS = [(p, n) for p in PLACES for n in NORMAL.values() if sum(a * b for a, b in zip(p, n)) == 1]
IDX = {s: i for i, s in enumerate(STICKERS)}
SOLVED = tuple(COLOURS[LETTER[n]] for _, n in STICKERS)
RING = [(-1, 0, 1), (-1, 0, -1), (1, 0, -1), (1, 0, 1)]            # the middle places: front left, back left, back right, front right
COLUMNS = [(x, z) for x, _, z in RING]


def turn_up(v, n):
    """v after n quarter turns like U (clockwise, seen from above)."""
    x, y, z = v
    for _ in range(n % 4):
        x, z = -z, x
    return x, y, z


def over_x(v): return v[0], -v[1], -v[2]
def over_z(v): return -v[0], -v[1], v[2]


def table(inside, rot):
    t = list(range(len(STICKERS)))
    for (p, n), i in IDX.items():
        if inside(p):
            t[IDX[rot(p), rot(n)]] = i
    return tuple(t)


MOVES = {}
for _name, _y, _d in (("U", 1, 1), ("D", -1, -1), ("E", 0, -1), ("y", None, 1)):           # E turns like D
    for _suffix, _n in (("", 1), ("2", 2), ("'", 3)):
        MOVES[_name + _suffix] = table(lambda p: _y is None or p[1] == _y, lambda v: turn_up(v, _d * _n))
MOVES["R2"] = table(lambda p: p[0] == 1, over_x)
MOVES["L2"] = table(lambda p: p[0] == -1, over_x)
MOVES["F2"] = table(lambda p: p[2] == 1, over_z)
MOVES["B2"] = table(lambda p: p[2] == -1, over_z)
MOVES["z2"] = table(lambda p: True, over_z)                                                  # the cube over, sideways: the front stays in front
WHOLE = {"y", "y2", "y'", "z2"}
_made = {}


def made(seq):
    """One table for a whole sequence."""
    if seq not in _made:
        t = tuple(range(len(STICKERS)))
        for m in seq.split():
            t = tuple(t[i] for i in MOVES[m])
        _made[seq] = t
    return _made[seq]


def run(seq, st=SOLVED): return tuple(st[i] for i in made(seq))
def inverse(seq): return " ".join(m if m.endswith("2") else m[0] if m.endswith("'") else m + "'" for m in reversed(seq.split()))
def col(st, p, n): return st[IDX[p, n]]
def faces(p): return [n for n in NORMAL.values() if (p, n) in IDX]
def colours(st, p): return frozenset(col(st, p, n) for n in faces(p))
def name(p): return "UED"[1 - p[1]] .replace("E", "") + ("F" if p[2] > 0 else "B") + ("R" if p[0] > 0 else "L")
def place(nm): return next(p for p in PLACES if name(p) == nm)


def effect(seq):
    """What a sequence does to the solved cube: 'FR<-BR' = the place front right now has the piece of the back right.
    A piece in its own place but with its colours turned would show as 'FR<-FR'."""
    st = run(seq)
    home = {colours(SOLVED, p): p for p in PLACES}
    return {name(p): name(home[colours(st, p)]) for p in PLACES if home[colours(st, p)] != p or any(col(st, p, n) != col(SOLVED, p, n) for n in faces(p))}


# ---- the sequences of the page ------------------------------------------------------------------
WHITE_LAST = "R2 D R2"                              # Jaap Scherphuis: the last white corner goes up
SWAP = "R2 U R2 U' R2 F2 U' F2 U F2"                # Ruwix: two corners of the top layer
MIDDLE = "R2 U2 R2 U2 R2 U2"                        # (R2 U2) x3: two middle pieces
MIDDLE_ACROSS = f"F2 {MIDDLE} F2"
SWAP_ACROSS = "R2 U2 F2 U R2 U2 F2 U' R2 U2 F2"     # advanced, Jaap: two corners across from each other
CIRCLE = "R2 U D' F2 U' D"                          # advanced, Jaap: three middle pieces in a circle

# sequence, what it does to the solved cube, in words
CHECKS = [
    ("U", {"UFL": "UFR", "UBL": "UFL", "UBR": "UBL", "UFR": "UBR"}, "Notation: U, the front goes to the left"),
    ("E", {"FR": "FL", "BR": "FR", "BL": "BR", "FL": "BL"}, "Notation: E turns like D, the front goes to the right"),
    ("y U' E D", {}, "Notation: y turns the whole cube like U"),
    (WHITE_LAST, {"UBR": "DFL", "UFR": "UBR", "DBL": "UFR", "DFL": "DBL"},
     "Step 1: the corner at the bottom front left goes up, the one at the top front right goes down"),
    (SWAP + " U'", {"UFR": "UBR", "UBR": "UFR", "FL": "BR", "BR": "FR", "FR": "FL"},
     "Step 2, with the top turned back: the two top corners on the right change places, the bottom layer stays, the middle pieces move"),
    (SWAP, {"UBL": "UFL", "UFL": "UBR", "UBR": "UBL", "FL": "BR", "BR": "FR", "FR": "FL"},
     "Step 2: the same, and the top ends a quarter turn further: the pair from the left is at the back"),
    (MIDDLE, {"FR": "BR", "BR": "FR"}, "Step 3: the two middle pieces on the right change places, nothing else"),
    (MIDDLE_ACROSS, {"FL": "BR", "BR": "FL"}, "Step 3: the middle pieces at the front left and back right change places, nothing else"),
    (SWAP_ACROSS, {"UBL": "UFL", "UFL": "UBL", "UBR": "UFR", "UFR": "UBR"},
     "Advanced: the corners change places in two pairs, which is one swap across and a quarter turn; the middle stays"),
    (CIRCLE, {"FL": "BR", "BR": "FR", "FR": "FL"}, "Advanced: three middle pieces in a circle, the one at the back left stays, nothing else"),
    (f"{CIRCLE} {CIRCLE} {CIRCLE}", {}, "Advanced: three times is nothing, so twice is the other way round"),
]


class Solver:
    """Follows the page. log: the cases that came; turns: the turns of a layer or a side;
    story: how many more if the reader looks at all four positions of the middle layer each time, as story_check.py counts."""

    def __init__(self, st): self.st, self.log, self.turns, self.moves, self.story = st, [], 0, [], 0

    def do(self, seq, case=None):
        self.st = run(seq, self.st)
        self.moves.append(seq)
        self.turns += sum(m not in WHOLE for m in seq.split())
        if case:
            self.log.append(case)

    def turn_until(self, ok, move):
        for _ in range(4):
            if ok():
                return True
            self.do(move)
        return False

    # what the reader sees
    def white_up(self, x, z): return col(self.st, (x, 1, z), NORMAL["U"]) == "white"
    def white_down(self, x, z): return col(self.st, (x, -1, z), NORMAL["D"]) == "white"

    def pair(self, side):
        """Two stickers beside each other in the top row of a side, in one colour."""
        n = NORMAL[side]
        a, b = (col(self.st, p, n) for p in PLACES if p[1] == 1 and (p, n) in IDX)
        return a == b

    def pairs(self): return [f for f in "LFRB" if self.pair(f)]

    def fits(self, x, z):
        """A middle piece with both its colours the same as the corners above and below it."""
        return all(col(self.st, (x, 0, z), n) == col(self.st, (x, 1, z), n) == col(self.st, (x, -1, z), n) for n in faces((x, 0, z)))

    def fitting(self): return [q for q in COLUMNS if self.fits(*q)]

    def sides_match(self):
        """The corners of the top row have the colours of the corners below them, on every side."""
        return all(col(self.st, (x, 1, z), n) == col(self.st, (x, -1, z), n) for x, z in COLUMNS for n in faces((x, 0, z)))

    # the steps
    def step1(self):
        if sum(self.white_up(*q) for q in COLUMNS) < 2:
            self.do("z2", "1 over")
        for _ in range(3):
            n = sum(self.white_up(*q) for q in COLUMNS)
            if n == 4:
                return
            if n == 3:                                      # the corner without white on top: front right; a white below the front left
                self.turn_until(lambda: not self.white_up(1, 1), "y")
                assert self.turn_until(lambda: self.white_down(-1, 1), "D")
                self.do(WHITE_LAST, "1 three")
                continue
            side = self.turn_until(lambda: self.white_up(-1, 1) and self.white_up(-1, -1), "y")
            below = self.turn_until(lambda: self.white_down(1, 1) and self.white_down(1, -1), "D")
            if not side and not below:
                assert self.turn_until(lambda: all(self.white_up(*q) == self.white_down(*q) for q in COLUMNS), "D")
            self.do("R2", f"1 {'side' if side else 'across'}/{'side' if below else 'across'}")
        raise AssertionError("step 1 doesn't end")

    def step2(self, part):
        for _ in range(3):
            n = len(self.pairs())
            if n == 4:
                return
            assert n in (0, 1)
            if n:
                self.turn_until(lambda: self.pair("L"), "y")
            self.do(SWAP, f"{part} {'one pair' if n else 'no pair'}")
        raise AssertionError("step 2 doesn't end")

    def until_fit(self):
        """Turn the middle layer until a piece fits; how many fit then. The first position where one fits has the most: no
        other has more. A round without any: none fits."""
        counts = []
        for _ in range(4):
            counts.append(len(self.fitting()))
            self.do("E")
        self.turns -= 4                                     # the whole round was only to look; the reader stops at the first one
        n = next((c for c in counts if c), 0)
        assert n == max(counts)
        if n:
            self.story += 4
            self.turn_until(lambda: self.fitting(), "E")
        else:
            self.turns += 4
        return n

    def step3(self):
        assert self.turn_until(self.sides_match, "U")
        for _ in range(4):
            n = self.until_fit()
            if n == 4:
                return
            assert n != 3
            if n == 2:
                if self.turn_until(lambda: self.fits(-1, 1) and self.fits(-1, -1), "y"):
                    self.do(MIDDLE, "3 two side")
                else:
                    assert self.turn_until(lambda: self.fits(-1, -1) and self.fits(1, 1), "y")
                    self.do(MIDDLE_ACROSS, "3 two across")
            else:
                if n:
                    assert self.turn_until(lambda: self.fits(-1, -1), "y")
                self.do(MIDDLE, "3 one" if n else "3 none")
        raise AssertionError("step 3 doesn't end")

    def solve(self):
        self.step1()
        self.step2("2a")
        self.do("z2")
        self.step2("2b")
        self.step3()
        assert all(len({col(self.st, p, n) for p, m in STICKERS if m == n}) == 1 for n in NORMAL.values())
        return self


# ---- all positions -------------------------------------------------------------------------------
CORNERS = [p for p in PLACES if p[1]]


def _way(p, q):
    """The stickers of the piece of p when it is at q. A corner keeps white or yellow on top or at the bottom; a middle piece
    shows its colours the other way round when it is an odd number of places away from home."""
    for k in range(4):
        for flip in (lambda v: v, over_x):
            other = p[1] != q[1] if p[1] else (RING.index(p) - RING.index(q)) % 2 == 1
            if turn_up(flip(p), k) == q and (flip is over_x) == other:
                return [(IDX[q, turn_up(flip(n), k)], IDX[p, n]) for n in faces(p)]
    raise AssertionError((p, q))


def positions(mid, first):
    """The 5,040 positions with these middle pieces (the one at the front left is the fixed one) and this first corner."""
    start = run("z2")                                       # the same positions whichever face is up
    way = {(p, q): _way(p, q) for g in (CORNERS, RING) for p in g for q in g}
    for rest in permutations([c for c in CORNERS if c != first]):
        s = [0] * len(STICKERS)
        for p, q in zip([RING[0], *mid, first, *rest], RING + CORNERS):
            for to, frm in way[p, q]:
                s[to] = frm
        yield tuple(start[i] for i in s)


def part(job):
    cases, turns, story, rounds, seen = Counter(), Counter(), Counter(), Counter(), set()
    for st in positions(*job):
        seen.add("".join(c[0] for c in st))
        r = Solver(st).solve()
        cases.update(set(r.log))
        turns[r.turns] += 1
        story[r.turns + r.story] += 1
        for k in ("1", "2a", "2b", "3"):
            rounds[k] = max(rounds[k], sum(c.split()[0] == k and c != "1 over" for c in r.log))
    return cases, turns, story, rounds, seen


# in how many of the 241,920 positions each case comes: the same numbers as tools/2x2x3/story_check.py
HOW_OFTEN = {"1 over": 58752, "1 side/side": 69120, "1 side/across": 27648, "1 across/side": 27648, "1 across/across": 13824,
             "1 three": 165888, "2a one pair": 201600, "2a no pair": 40320, "2b one pair": 201600, "2b no pair": 40320,
             "3 two side": 150816, "3 two across": 70688, "3 one": 100544, "3 none": 39808}


def check():
    for seq, want, words in CHECKS:
        got = effect(seq)
        assert got == want, (seq, got, want)
        print(f"ok  {seq or '-':32} {words}")
    jobs = [(m, c) for m in permutations(RING[1:]) for c in CORNERS]
    cases, turns, story, rounds, seen = Counter(), Counter(), Counter(), Counter(), set()
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for c, t, full, r, s in pool.map(part, jobs):
            cases += c
            turns += t
            story += full
            rounds |= r
            seen |= s
    n = sum(turns.values())
    assert n == len(seen) == 241920, (n, len(seen))
    assert dict(cases) == HOW_OFTEN, cases
    mean = lambda c: round(sum(k * v for k, v in c.items()) / n, 1)
    assert (mean(story), max(story)) == (46.9, 89), (mean(story), max(story))
    print(f"ok  all {n} positions solved; turns: average {mean(turns)}, longest {max(turns)} (46.9 and 89 when all four positions of the "
          f"middle layer are looked at each time); most rounds in a step: {dict(rounds)}")


if __name__ == "__main__":
    check()
