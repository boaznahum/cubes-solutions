"""Computer model for the 2x2 guide: the 3x3 beginner method without its edge steps.

The cube, the notation and the colours come from ../beginner-3x3/model.py; here only its 8 corners are used. There are
no centres, so nothing in the solver asks for one: every condition in Solver compares colours that the reader sees on
the corners, in the words of README.md ("The story").

All 3,674,160 positions are covered in two halves. Step 1 looks only at the four white corners: 5,670 ways, times the
4 corners a reader can begin with. Steps 2 and 3 begin with the white layer done: 648 ways for the yellow one.
5,670 x 648 = 3,674,160. Every way of each half is played through.

Run:  python3 model.py        (about 20 seconds, the checks side by side; prints each check, fails loudly if one is wrong)
"""
import concurrent.futures
import contextlib
import importlib.util
import io
import itertools
import pathlib
import random
from collections import Counter

_path = pathlib.Path(__file__).resolve().parent.parent / "beginner-3x3" / "model.py"
_spec = importlib.util.spec_from_file_location("beginner_3x3_model", _path)
m3 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m3)
pos, col, colours, inverse, NORMAL = m3.pos, m3.col, m3.colours, m3.inverse, m3.NORMAL

SOLVED = {p: v for p, v in m3.SOLVED.items() if m3.kind(p) == "corner"}
TOP = ("UFR", "UBR", "UBL", "UFL")

# ---- the sequences: the 3x3 guide's, and one advanced --------------------------------
TAKE_DOWN = m3.CORNER_OUT["UFR"]          # R' D' R
WHITE_DOWN = m3.CORNER_WHITE_DOWN         # R' D2 R D
WHITE_FRONT = m3.CORNER_WHITE_FRONT       # D' R' D R
WHITE_RIGHT = m3.CORNER_WHITE_RIGHT       # D F D' F'
CYCLE = m3.CYCLE                          # U R U' L' U R' U' L
TWIST = m3.TWIST                          # (R' D' R D) x2
# Parity: the same sequence twice, with a turn of the top between
SWAP_LEFT = f"{CYCLE} U2 {CYCLE} U'"      # swaps UFL and UBL; the two at the right stay in their places; the top corners turn
SWAP_ACROSS = f"{CYCLE} U' {CYCLE}"       # across: swaps UFR and UBL, or with U2 after it UFL and UBR; the top corners turn
WAYS = ("beginner", "advanced", "count", "turn")   # of Step 2 (README.md, "Step 2, four ways"); the last two were on the page before
SWAP_FRONT = "R' F R' B2 R F' R' B2 R2 U'"  # advanced, the Rubik's Mini guide: swaps UFL and UFR, nothing else

CHECKS = [
    ("Step 1: a white corner on top, wrong: take it down", TAKE_DOWN),
    ("Step 1: corner below its place, white facing down", WHITE_DOWN),
    ("Step 1: corner below its place, white facing front", WHITE_FRONT),
    ("Step 1: corner below its place, white facing right", WHITE_RIGHT),
    ("Step 2: three corners go round, the front right one stays", CYCLE),
    ("Step 3: turn the front right corner", TWIST),
    ("Step 2: parity: swap the two at the left, the front right one stays", SWAP_LEFT),
    ("Not on the page any more: swap two across from each other, then U until it fits", SWAP_ACROSS),
    ("Advanced: swap the two in front, nothing else changes", SWAP_FRONT),
]


def run(seq, st=None):
    return m3.run(seq, SOLVED if st is None else st)


def times_round(home="UFL"):
    """{place: how many times to do CYCLE until the corner from there is at home}: for the corner that belongs at home."""
    out = {}
    for k in TOP[1:]:
        st, n = {pos(k): SOLVED[pos(k)]}, 0
        while pos(home) not in st:
            st, n = run(CYCLE, st), n + 1
        out[k] = n
    return out


def times_twist():
    """{face: how many times to do TWIST until the yellow that the top front right corner has on that face is on top}."""
    out = {}
    for f in "URF":
        st, n = _yellow_on(f), 0
        while col(st, pos("UFR"), NORMAL["U"]) != "yellow":
            st, n = run(TWIST, st), n + 1
        out[f] = n
    return out


def _yellow_on(f):
    return next(st for st in (run(" ".join([TWIST] * k)) for k in range(3)) if col(st, pos("UFR"), NORMAL[f]) == "yellow")


def solved(st):
    """Every face in one colour, however the cube is held."""
    return all(len({col(st, p, n) for p in SOLVED if sum(a * b for a, b in zip(p, n)) == 1}) == 1 for n in NORMAL.values())


class Solver:
    """Follows the story, and only what it says. way: which way it takes in Step 2, one of WAYS."""

    def __init__(self, st, way="beginner"):
        self.way = way
        self.st, self.moves, self.notes = dict(st), [], Counter()

    def play(self, seq):
        self.st = run(seq, self.st)
        self.moves += seq.split()

    def turn_until(self, cond, mv="y"):
        for _ in range(4):
            if cond():
                return
            self.play(mv)
        raise AssertionError("no turn works")

    def c(self, place, face):
        return col(self.st, pos(place), NORMAL[face])

    def at(self, place):
        """The colours of the corner there; nothing if only the white corners are looked at and none is there."""
        return colours(self.st, pos(place)) if pos(place) in self.st else frozenset()

    # -- Step 1: the white layer, white on top --
    def first_corner(self, which):
        """Take any white corner: white on top, the corner at the top front left."""
        for tilt, spin in itertools.product(("", "x", "x'", "x2", "z", "z'"), ("", "y", "y'", "y2")):
            st = run(f"{tilt} {spin}", self.st)
            if pos("UFL") in st and colours(st, pos("UFL")) == which and col(st, pos("UFL"), NORMAL["U"]) == "white":
                self.play(f"{tilt} {spin}")
                return
        raise AssertionError("the corner can't be held like that")

    def next_corner(self, done):
        """The done corner is at the top front left; the one beside it, at the top front right, comes now."""
        front = self.c("UFL", "F")
        fits = lambda: self.at("UFR") == t and self.c("UFR", "U") == "white" and self.c("UFR", "F") == front
        t = [k for k in (colours(self.st, p) for p in self.st) if {"white", front} <= k and k != self.at("UFL")]
        assert len(t) == 1                          # "the other corner with white and that colour" is only one corner
        t = t[0]
        if not fits():
            if t in [self.at(k) for k in TOP]:
                self.turn_until(lambda: self.at("UFR") == t)
                self.play(TAKE_DOWN)
                self.turn_until(lambda: self.at("UFL") in done and self.at("UFR") not in done)
                assert self.c("UFL", "F") == front  # the same hold as before
            self.turn_until(lambda: self.at("DFR") == t, "D")
            if self.c("DFR", "D") == "white":
                self.play(WHITE_DOWN)
            self.play(WHITE_FRONT if self.c("DFR", "F") == "white" else WHITE_RIGHT)
        assert fits()
        done.add(t)

    def white_layer(self, which):
        self.first_corner(which)
        done = {which}
        for i in range(3):
            self.next_corner(done)
            if i < 2:
                self.play("y")

    # -- Step 2: yellow corners to their places --
    def in_place(self, k):
        """The corner below it has the same two colours, beside its white."""
        return self.at(k) - {"yellow"} == self.at("D" + k[1:]) - {"white"}

    def count(self):
        return sum(self.in_place(k) for k in TOP)

    def corner_places(self):
        """Only this part is different in the four ways."""
        getattr(self, "places_" + self.way)()
        assert self.count() == 4

    def swapped_across(self):
        """Two are in their places: are the other two across from each other?"""
        return self.in_place("UFR") == self.in_place("UBL")

    def places_beginner(self):
        """The page: one corner in its place, held at the top front right; count the other three; do what stands there."""
        turns_needed = [n for n in range(4) if Solver(run(" ".join(["U"] * n), self.st)).count()]
        assert turns_needed                                 # some turn of the top always brings a corner to its place
        n = min(turns_needed, key=lambda n: min(n, 4 - n))
        self.play(("", "U", "U2", "U'")[n]) if n else None
        self.turn_until(lambda: self.in_place("UFR"))
        self.others()

    def others(self):
        """2c to 2e, from a corner in its place at the top front right. The whole cube isn't turned any more."""
        for again in range(2):
            n = self.count() - 1
            assert self.in_place("UFR") and n in (0, 1, 3)  # two can't be
            if n == 1:                                      # parity; then count the three again
                assert not again                            # it comes at most once
                self.play(SWAP_LEFT)
                self.notes["parity"] += 1
                continue
            if n == 0:
                self.play(CYCLE)
                self.notes["cycle"] += 1
                if self.count() != 4:
                    assert self.in_place("UFR")
                    self.play(CYCLE)
                    self.notes["cycle"] += 1
            assert self.count() == 4
            return

    def places_count(self):
        """The page until the evening of 2026-12-27: count all four, and a case of its own for two side by side and two across."""
        self.turn_until(lambda: self.count() > 0, "U")      # none: turn the top, count again
        n = self.count()
        if n == 1:
            self.turn_until(lambda: self.in_place("UFR"))
            self.play(CYCLE)
            if self.count() != 4:
                assert self.in_place("UFR")
                self.play(CYCLE)
                self.notes["one, twice"] += 1
            else:
                self.notes["one, once"] += 1
        elif n == 2 and self.swapped_across():              # from any side, then turn the top until it fits
            self.play(SWAP_ACROSS)
            self.turn_until(lambda: self.count() == 4, "U")
            self.notes["two across"] += 1
        elif n == 2:
            self.turn_until(lambda: self.in_place("UFR") and self.in_place("UBR"))
            self.play(SWAP_LEFT)
            self.notes["two side by side"] += 1

    def places_advanced(self):
        """The page's "Advanced": turn the top until two beside each other are in their places, or all four."""
        for _ in range(3):
            self.turn_until(lambda: self.count() in (2, 4), "U")
            if self.count() == 4:
                return
            if self.swapped_across():                       # the swap from any side, then look again
                self.notes["across"] += 1
            else:
                self.turn_until(lambda: self.in_place("UBR") and self.in_place("UBL"))
            self.play(SWAP_FRONT)
            self.notes["swap"] += 1

    def places_turn(self):
        """The way of the page before 2026-12-27: turn the top until exactly one is in its place."""
        for again in range(2):
            seen = []
            for _ in range(4):
                seen.append(self.count())
                if seen[-1] in (1, 4):
                    break
                self.play("U")
            if seen[-1] in (1, 4):
                break
            assert not again                        # it happens at most once
            assert sorted(seen) == [0, 0, 2, 2]     # two corners across from each other are swapped
            self.notes["none alone"] += 1
            self.play(CYCLE)
        if self.count() == 1:
            self.turn_until(lambda: self.in_place("UFR"))
            while self.count() != 4:
                self.play(CYCLE)
                self.notes["cycle"] += 1

    # -- Step 3: turn the yellow corners --
    def corner_twists(self):
        for _ in range(4):
            if self.c("UFR", "U") != "yellow":
                self.play(TWIST if self.c("UFR", "R") == "yellow" else f"{TWIST} {TWIST}")
            self.play("U'")
        assert all(self.c(k, "U") == "yellow" for k in TOP)
        self.turn_until(lambda: self.c("UFR", "F") == self.c("DFR", "F"), "U")

    def solve(self, which=None):
        self.white_layer(which or next(colours(self.st, p) for p in self.st if "white" in colours(self.st, p)))
        self.play("x2")
        self.corner_places()
        self.corner_twists()
        assert solved(self.st)


def reach(start, seqs):
    """Every state that these sequences make from start."""
    key = lambda st: tuple(sorted(st.items()))
    seen, todo = {key(start): start}, [start]
    while todo:
        st = todo.pop()
        for s in seqs:
            new = run(s, st)
            if key(new) not in seen:
                seen[key(new)] = new
                todo.append(new)
    return list(seen.values())


# ---- checks -------------------------------------------------------------------------------------
def same(st, places):
    return all(st[pos(k)] == SOLVED[pos(k)] for k in places)


def goes(st):
    """Where each top corner went: from -> to, only the ones that moved."""
    name = {pos(k): k for k in TOP}
    return {name[st[pos(k)][0]]: k for k in TOP if st[pos(k)][0] != pos(k)}


BOTTOM = ("DFR", "DBR", "DBL", "DFL")


def check_sequences():
    for seq in (TAKE_DOWN, WHITE_DOWN, WHITE_FRONT, WHITE_RIGHT):
        assert same(run(seq), ("UBR", "UBL", "UFL")), seq
    print("ok  Step 1: the four sequences leave the three other top corners alone")
    st = run(CYCLE)
    assert same(st, BOTTOM) and goes(st) == {"UBR": "UBL", "UBL": "UFL", "UFL": "UBR"}
    print("ok  Step 2: U R U' L' U R' U' L moves three corners anticlockwise; the front right one and the bottom stay")
    st = run(TWIST)
    assert same(st, ("UBR", "UBL", "UFL")) and st[pos("UFR")][0] == pos("UFR") and st != SOLVED
    assert run(" ".join([TWIST] * 3)) == SOLVED
    print("ok  Step 3: (R' D' R D) x2 turns the front right corner of the top; three times: back")
    st = run(SWAP_LEFT)
    assert same(st, BOTTOM) and goes(st) == {"UFL": "UBL", "UBL": "UFL"}
    st = run(SWAP_FRONT)
    assert same(st, BOTTOM) and goes(st) == {"UFL": "UFR", "UFR": "UFL"}
    assert all(col(st, pos(k), NORMAL["U"]) == "yellow" for k in TOP)
    st = run(SWAP_ACROSS)
    assert same(st, BOTTOM) and goes(st) == {"UFR": "UBL", "UBL": "UFR"}
    assert goes(run("U2", st)) == {"UFL": "UBR", "UBR": "UFL"}      # the other pair across: two more turns of the top
    print("ok  Step 2: the sequence twice swaps two at the left (U2 between) or two across (U' between); the advanced one the two in front, nothing else")


def check_step1(first):
    """first: 0 to 3, which of the four white corners the reader begins with."""
    white = {p: v for p, v in run("z2").items() if "white" in colours(run("z2"), p)}
    white = run("z2", white)                        # white at the bottom; R, U and F leave the back left one there
    ways = reach(white, ("R", "U", "F"))
    assert len(ways) == 5670
    lengths = []
    for st in ways:
        s = Solver(st)
        s.white_layer(sorted((colours(st, p) for p in st), key=sorted)[first])
        sides = [("F", "UFL", "UFR"), ("R", "UFR", "UBR"), ("B", "UBR", "UBL"), ("L", "UBL", "UFL")]
        assert all(s.c(a, f) == s.c(b, f) for f, a, b in sides) and all(s.c(k, "U") == "white" for k in TOP)
        lengths.append(turns(s.moves))
    print(f"ok  Step 1: all 5670 ways of the white corners, first corner {first + 1} of 4: {average(lengths)}")


def turns(moves):
    return sum(m[0] not in "xyz" for m in moves)


def yellow_ways():
    ways = reach(SOLVED, ("U", CYCLE, SWAP_FRONT, "R U R' U R U2 R'"))
    assert len(ways) == 648
    return ways


def average(n):
    return f"{sum(n) / len(n):.1f} turns on average, at most {max(n)}"


def check_steps23(way):
    seen, step2, both = Counter(), [], []
    for st in yellow_ways():
        s = Solver(st, way)
        s.corner_places()
        seen[tuple(sorted(s.notes.items()))] += 1
        step2.append(turns(s.moves))
        s.corner_twists()
        assert solved(s.st)
        both.append(turns(s.moves))
    print(f"ok  Way {way}, all 648 ways of the yellow corners: Step 2 {average(step2)}; Steps 2 and 3 {average(both)}")
    for k, n in sorted(seen.items()):
        print(f"      {n:3} of 648: " + (", ".join(f"{a} x{b}" for a, b in k) or "only U"))


def check_advanced():
    """Every sentence of the page's "Advanced: swap two corners", for all 648 ways of the yellow corners."""
    seen = Counter()
    beside = lambda s: s.count() == 2 and s.in_place("UFR") != s.in_place("UBL")
    for st in yellow_ways():
        end = run(SWAP_FRONT, st)
        assert same(end, BOTTOM) and all(end[pos(k)] == st[pos(k)] for k in ("UBR", "UBL"))
        for a, b in (("UFL", "UFR"), ("UFR", "UFL")):       # the two in front change places; yellow on top stays on top
            assert colours(end, pos(b)) == colours(st, pos(a))
            assert (col(end, pos(b), NORMAL["U"]) == "yellow") == (col(st, pos(a), NORMAL["U"]) == "yellow")
        s = Solver(st)
        for again in range(2):
            views = [Solver(run(" ".join(["U"] * n), s.st)) for n in range(4)]
            if any(v.count() == 4 for v in views):
                assert not again and not any(map(beside, views))
                seen["all four"] += 1
                break
            if any(map(beside, views)):
                s.turn_until(lambda: beside(s), "U")
                s.turn_until(lambda: s.in_place("UBR") and s.in_place("UBL"))
                s.play(SWAP_FRONT)
                assert s.count() == 4
                seen["across first" if again else "two beside each other"] += 1
                break
            assert not again and all(v.count() in (0, 2) for v in views)      # two across from each other are swapped
            for v in views:                                 # "once from any side"
                for turn in ("", "y", "y2", "y'"):
                    w = Solver(run(f"{turn} {SWAP_FRONT}", v.st))
                    assert any(beside(Solver(run(" ".join(["U"] * n), w.st))) for n in range(4))
            s.play(SWAP_FRONT)
    print(f"ok  Advanced: the swap, all 648 ways: {dict(seen)}")
    assert solved(run(SWAP_FRONT, run(inverse(SWAP_FRONT))))
    for turn in ("", "y", "y2", "y'"):                      # at the very end: only two beside each other are swapped
        hold = run(turn)
        assert solved(run(SWAP_FRONT, run(inverse(SWAP_FRONT), hold)))


def odd(st, places):
    """Is it an odd exchange of the pieces in these places? (st: place -> where its piece came from)"""
    seen, swaps = set(), 0
    for p in places:
        n = 0
        while p not in seen:
            seen.add(p)
            p, n = st[p][0], n + 1
        swaps += max(0, n - 1)
    return swaps % 2 == 1


def check_parity():
    """"A 3x3 never shows it alone": on a 3x3 corners and edges are always both odd or both even; here two swapped corners are odd."""
    kinds = {k: [p for p in m3.SOLVED if m3.kind(p) == k] for k in ("corner", "edge")}
    assert [len(v) for v in kinds.values()] == [8, 12]
    both = lambda st: [odd(st, v) for v in kinds.values()]
    for f in "RLUDFB":                                      # each turn changes both, so they stay equal for ever
        assert both(m3.run(f, m3.SOLVED)) == [True, True]
    rnd = random.Random(3)
    for _ in range(200):
        a, b = both(m3.run(" ".join(rnd.choice("RLUDFB") for _ in range(rnd.randint(1, 30))), m3.SOLVED))
        assert a == b
    assert all(odd(run(q), SOLVED) for q in (SWAP_LEFT, SWAP_ACROSS, SWAP_FRONT)) and not odd(run(CYCLE), SOLVED)
    print("ok  Parity: on a 3x3 the corners are never odd without the edges; two swapped corners are odd, three going round are not")


def check_beginner():
    """Step 2 as the page says it, for all 648 ways and for every corner that a reader can choose: each turn of the top
    that brings one to its place, and each corner that is in its place then."""
    seen, turned = Counter(), []
    for st in yellow_ways():
        choices = 0
        for n in range(4):
            top = run(" ".join(["U"] * n), st)
            for k, hold in zip(TOP, ("", "y", "y2", "y'")):
                if Solver(top).in_place(k):
                    s = Solver(run(hold, top))
                    others = s.count() - 1
                    s.others()
                    # parity: all four at once if the other one is behind the front right one, else none of the three
                    seen[{0: "none", 1: "one", 3: "all three"}[others] + (", then none" if others == 1 and s.notes["cycle"] else "")] += 1
                    turned.append(turns(s.moves) + min(n, 4 - n, 1))
                    s.corner_twists()
                    assert solved(s.st)
                    choices += 1
        assert choices
        assert any(Solver(run(" ".join(["U"] * n), st)).in_place("UFR") for n in range(4)) == (
            True), "the front right place can always be the one"
    print(f"ok  Step 2: every corner that can be chosen, {sum(seen.values())} choices, of the other three in their places: {dict(seen)}; {average(turned)}")


def check_times():
    """The numbers in the pictures times-round and times-twist (#285), for every cube that can come to these steps: after so many
    times it is done, and not before. Round: for each of the three corners, not only the one of the picture."""
    assert times_round() == {"UFL": 0, "UBL": 1, "UBR": 2} and times_twist() == {"U": 0, "R": 1, "F": 2}
    cycles = twists = 0
    for st in yellow_ways():
        s = Solver(st)
        if s.in_place("UFR") and s.count() == 1:
            for home in TOP[1:]:
                at = next(k for k in TOP if s.at(k) - {"yellow"} == s.at("D" + home[1:]) - {"white"})
                n = times_round(home)[at]
                assert [Solver(run(" ".join([CYCLE] * k), st)).count() == 4 for k in range(1, n + 1)] == [False] * (n - 1) + [True]
            cycles += 1
        n = times_twist()[next(f for f in "URF" if s.c("UFR", f) == "yellow")]
        ends = [run(" ".join([TWIST] * k), st) for k in range(1, n + 1)]
        assert [col(e, pos("UFR"), NORMAL["U"]) == "yellow" for e in ends] == [False] * (n - 1) + [True] * (n > 0)
        assert all(e[pos(k)] == st[pos(k)] for e in ends for k in TOP[1:])
        twists += 1
    assert (cycles, twists) == (54, 648), (cycles, twists)
    print(f"ok  The numbers in the pictures: {cycles} cubes with none of the three in its place, {twists} cubes for the front right corner")


def check_why():
    """The page's "Why it works": the other three in every order, and which moves are an odd number of swaps."""
    swaps = lambda order: sum(a > b for a, b in itertools.combinations(order, 2)) % 2
    seen = {}
    for order in itertools.permutations(range(3)):              # order[place] = the corner that is there
        seen.setdefault(sum(k == c for k, c in enumerate(order)), []).append(order)
    assert {n: len(v) for n, v in seen.items()} == {3: 1, 1: 3, 0: 2}
    assert all(swaps(o) == 1 for o in seen[1]) and all(swaps(o) == 0 for o in seen[0] + seen[3])
    assert (2, 0, 1) in seen[0]                                 # C in A's place, A in B's, B in C's
    assert sum(k == c for k, c in enumerate((1, 0, 3, 2))) == 0  # all four in play: two pairs swapped, none in its place
    assert all(odd(run(q), SOLVED) for q in ("U", "U'", SWAP_LEFT)) and not any(odd(run(q), SOLVED) for q in ("U2", CYCLE, f"{CYCLE} U2 {CYCLE}"))
    print("ok  Why it works: one in its place = one swap, odd; none = a circle, even; only the last U' makes the parity sequence odd")


def check_c_last():
    # the advanced way as the very last thing: yellow up first, then the places
    both = []
    for st in yellow_ways():
        s = Solver(st, "advanced")
        for _ in range(4):
            if s.c("UFR", "U") != "yellow":
                s.play(TWIST if s.c("UFR", "R") == "yellow" else f"{TWIST} {TWIST}")
            s.play("U'")
        s.corner_places()
        assert solved(s.st)
        both.append(turns(s.moves))
    print(f"ok  Way advanced after Step 3 works too: {average(both)}")


def check_whole(way, n=300):
    rnd = random.Random(2)
    for _ in range(n):
        Solver(run(" ".join(rnd.choice("RLUDFB") + rnd.choice(("", "'", "2")) for _ in range(20))), way).solve()
    print(f"ok  the whole story with way {way}, one step after the other: {n} random scrambles solved")


def text_of(check, *args):
    """Run one check and give back what it prints, so that checks side by side don't mix their lines."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        check(*args)
    return out.getvalue()


if __name__ == "__main__":
    parts = [(check_sequences,), *[(check_step1, i) for i in range(4)], *[(check_steps23, w) for w in WAYS], (check_parity,), (check_beginner,), (check_why,), (check_times,), (check_advanced,), (check_c_last,),
             *[(check_whole, w) for w in WAYS]]
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for job in [pool.submit(text_of, *p) for p in parts]:
            print(job.result(), end="", flush=True)     # a check that fails raises here
    print("all checks passed")
