"""The story of the 2x2x3 (tools/2x2x3/PLAN.md), checked before anything is built.

Run: python3 tools/2x2x3/story_check.py
It prints what each sequence of the sources does, then solves every one of the
241,920 positions with the rules of the story alone, comparing only colours that
the reader sees, and prints how often each case comes and the longest solve.

Coordinates: x right, y up, z to the reader. White on top. The colours here
are only letters: U (white) D (yellow) F B R L. The guide's own model.py replaces this file's model.
"""
from collections import Counter
from itertools import permutations
import sys

POS = [(x, y, z) for y in (1, 0, -1) for x in (-1, 1) for z in (-1, 1)]
FACE = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}
NAME = {v: k for k, v in FACE.items()}


def ry(v, n):                       # n quarter turns like U (clockwise from above)
    x, y, z = v
    for _ in range(n % 4):
        x, z = -z, x
    return x, y, z


def rx2(v): return v[0], -v[1], -v[2]
def rz2(v): return -v[0], -v[1], v[2]


STICKERS = [(p, f) for p in POS for f in FACE.values()
            if sum(a * b for a, b in zip(p, f)) == 1]
IDX = {s: i for i, s in enumerate(STICKERS)}
SOLVED = tuple(NAME[f] for _, f in STICKERS)


def table(inside, rot):
    t = list(range(len(STICKERS)))
    for (p, f), i in IDX.items():
        if inside(p):
            t[IDX[rot(p), rot(f)]] = i
    return tuple(t)


def then(a, b): return tuple(a[i] for i in b)


M = {}
for name, y, d in (("U", 1, 1), ("D", -1, -1), ("E", 0, -1)):
    for suffix, n in (("", 1), ("2", 2), ("'", 3)):
        M[name + suffix] = table(lambda p: p[1] == y, lambda v: ry(v, d * n))
for suffix, n in (("", 1), ("2", 2), ("'", 3)):
    M["y" + suffix] = table(lambda p: True, lambda v: ry(v, n))
M["R2"] = table(lambda p: p[0] == 1, rx2)
M["L2"] = table(lambda p: p[0] == -1, rx2)
M["F2"] = table(lambda p: p[2] == 1, rz2)
M["B2"] = table(lambda p: p[2] == -1, rz2)
M["x2"] = table(lambda p: True, rx2)
M["z2"] = table(lambda p: True, rz2)


def do(st, seq):
    for m in seq.split():
        st = then(st, M[m])
    return st


def at(st, pos, face): return st[IDX[pos, FACE[face]]]


def what(seq):
    """Which place gets which piece (only the changes)."""
    st = do(SOLVED, seq)
    out = []
    for p in POS:
        name = "".join(NAME[f] for q, f in STICKERS if q == p)
        now = "".join(at(st, p, c) for c in name)
        if now != name:
            out.append(f"{name}<-{now}")
    return " ".join(out) or "nothing"


WHITE3 = "R2 D R2"                                  # Jaap Scherphuis: the last white corner up
SWAP = "R2 U R2 U' R2 F2 U' F2 U F2"                # Ruwix: two corners of the top layer
MIDDLE = "R2 U2 R2 U2 R2 U2"                        # Speedsolving wiki, Ruwix: two middle pieces

ACROSS = "R2 U2 F2 U R2 U2 F2 U' R2 U2 F2"            # Jaap: two corners across from each other (advanced)
T = {}


def seq(name):
    """One table for a whole sequence, so that all positions go quickly."""
    if name not in T:
        T[name] = do(tuple(range(len(STICKERS))), name)
    return T[name]


class Reader:
    """Follows the story. Every condition compares colours that the reader sees."""

    def __init__(self, st): self.st, self.log, self.turns = st, [], 0

    def do(self, s, case=None):
        self.st = then(self.st, seq(s))
        self.turns += sum(m[0] not in "xyz" for m in s.split())
        if case:
            self.log.append(case)

    def c(self, x, y, z, f): return at(self.st, (x, y, z), f)
    def up(self, x, z): return self.c(x, 1, z, "U") == "U"
    def down(self, x, z): return self.c(x, -1, z, "D") == "U"

    def turn_until(self, ok, move):
        for _ in range(4):
            if ok():
                return True
            self.do(move)
        return False

    def step1(self):
        """All four whites on top."""
        four = [(x, z) for x in (-1, 1) for z in (-1, 1)]
        if sum(self.up(*q) for q in four) < 2:
            self.do("z2", "1: turn it over")
        for _ in range(4):
            n = sum(self.up(*q) for q in four)
            if n == 4:
                return
            if n == 3:                                  # yellow at the front right, its white below at the front left
                assert self.turn_until(lambda: not self.up(1, 1), "y")
                assert self.turn_until(lambda: self.down(-1, 1), "D")
                self.do(WHITE3, "1: three whites")
                continue
            # two whites on top: side by side (hold them on the left), or across (any hold)
            side = self.turn_until(lambda: not self.up(1, 1) and not self.up(1, -1), "y")
            both = self.turn_until(lambda: self.down(1, 1) and self.down(1, -1), "D")
            if not side and not both:                   # across on both faces: each white below a white
                assert self.turn_until(lambda: all(self.up(*q) == self.down(*q) for q in four), "D")
            self.do("R2", f"1: two whites {'side by side' if side else 'across'}, below {'side by side' if both else 'across'}")
        raise AssertionError("step 1 doesn't end")

    def pair(self, f):
        (a, b) = {"L": ((-1, 1), (-1, -1)), "R": ((1, 1), (1, -1)), "F": ((-1, 1), (1, 1)), "B": ((-1, -1), (1, -1))}[f]
        return self.c(a[0], 1, a[1], f) == self.c(b[0], 1, b[1], f)

    def step2(self, name):
        """The top layer's corners in the right order round it."""
        for _ in range(3):
            n = sum(map(self.pair, "LRFB"))
            if n == 4:
                return
            assert n in (0, 1)
            if n:
                self.turn_until(lambda: self.pair("L"), "y")
            self.do(SWAP, f"{name}: {'one pair' if n else 'no pair'}")
        raise AssertionError("step 2 doesn't end")

    def whole(self, f, rows=(1, 0, -1)):
        return len({self.c(*p, f) for p, v in STICKERS if v == FACE[f] and p[1] in rows}) == 1

    def fits(self, x, z):
        """A middle piece whose two colours are those of the corners above and below it."""
        return all(self.c(x, 0, z, f) == self.c(x, 1, z, f) for f in ("R" if x > 0 else "L", "F" if z > 0 else "B"))

    def step3(self):
        ring = [(-1, 1), (-1, -1), (1, -1), (1, 1)]                  # FL BL BR FR
        assert self.turn_until(lambda: self.whole("F", (1, -1)), "U")
        assert all(self.whole(f, (1, -1)) for f in "FBLR")
        for _ in range(5):
            # turn the middle layer until as many pieces as possible fit
            count = []
            for _ in range(4):
                count.append(sum(self.fits(*q) for q in ring))
                self.do("E")
            best = max(count)
            self.turn_until(lambda: sum(self.fits(*q) for q in ring) == best, "E")
            if best == 4:
                return
            fl, bl, br, fr = (lambda q=q: self.fits(*q) for q in ring)
            if best == 2:
                if self.turn_until(lambda: fl() and bl(), "y"):
                    self.do(MIDDLE, "3: two fit, side by side")
                else:
                    assert self.turn_until(lambda: bl() and fr(), "y")
                    self.do(f"F2 {MIDDLE} F2", "3: two fit, across")
            elif best == 1:
                assert self.turn_until(bl, "y")
                self.do(MIDDLE, "3: one fits")
            else:
                assert best == 0
                self.do(MIDDLE, "3: none fits")
        raise AssertionError("step 3 doesn't end")

    def solve(self):
        self.step1()
        self.step2("2a")
        self.do("z2")
        self.step2("2b")
        self.step3()
        assert all(map(self.whole, "FBLRUD"))
        return self


def positions():
    """All 8! x 3! = 241,920: the middle piece at the front left is the fixed one.
    A middle piece shows its two colours the other way round when it is an odd number of places away."""
    corners = [p for p in POS if p[1]]
    ring = [(-1, 0, 1), (-1, 0, -1), (1, 0, -1), (1, 0, 1)]
    places = {p: [f for q, f in STICKERS if q == p] for p in POS}
    # a corner goes to its new place by a turn, and a middle piece by a turn of the ring and a flip if odd
    def moved(p, q):
        for k in range(4):
            for flip in (lambda v: v, rx2):
                if ry(flip(p), k) == q and (flip is rx2) == (p[1] != q[1] if p[1] else (ring.index(p) - ring.index(q)) % 2 == 1):
                    return {IDX[q, ry(flip(f), k)]: IDX[p, f] for f in places[p]}
        raise AssertionError((p, q))
    way = {(p, q): moved(p, q) for g in (corners, ring) for p in g for q in g}
    for mid in permutations(ring[1:]):
        m = {}
        for p, q in zip([ring[0], *mid], ring):
            m.update(way[p, q])
        for c in permutations(corners):
            s = dict(m)
            for p, q in zip(c, corners):
                s.update(way[p, q])
            yield tuple(SOLVED[s[i]] for i in range(len(STICKERS)))


if __name__ == "__main__":
    for n, s in [("Jaap R2 D R2", WHITE3), ("Ruwix", SWAP), ("Fandom", "R2 U R2 U' R2 y' R2 U' R2 U R2"),
                 ("Speedsolving", "R2 U R2 U' R2 U' D R2 U' R2 U R2 D'"), ("middle", MIDDLE),
                 ("middle twice", MIDDLE + " y2 " + MIDDLE), ("SWAP + U'", SWAP + " U'"), ("Jaap across", ACROSS),
                 ("Jaap 3 middle", "R2 U D' F2 U' D"), ("middle across", f"F2 {MIDDLE} F2"), ("Jaap adjacent", "F2 U' F2 U F2 R2 U R2 U' R2")]:
        print(f"{n:14} {s}\n    {what(s)}")
    cases, turns, per, seen = Counter(), Counter(), Counter(), set()
    for st in positions():
        seen.add(st)
        r = Reader(st).solve()
        cases.update(set(r.log))
        per[tuple(sum(c.startswith(k) for c in r.log) for k in ("1", "2a", "2b", "3"))] += 1
        turns[r.turns] += 1
    n = sum(turns.values())
    assert n == len(seen) == 241920
    print(f"\nsolved by the story: {n} of {n} positions; layer turns: average "
          f"{sum(k * v for k, v in turns.items()) / n:.1f}, longest {max(turns)}")
    print("most rounds in a step (1, 2a, 2b, 3):", [max(k[i] for k in per) for i in range(4)])
    for c, v in sorted(cases.items()):
        print(f"  {v:7} {100 * v / n:5.1f}%  {c}")
