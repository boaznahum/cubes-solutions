"""Writes solve.txt: one whole solve, scramble to solved, for the Skewb videos (make.py's "play" and "show solve_step1").

    python3 solve.py 12           # the solve of scramble number 12
    python3 solve.py --pick       # half a minute: the scrambles with a short solve that meets the cases which the videos want

The moves are the page's own method (step1 to step4 in guides/skewb/model.py, here with every move written down). One line per step;
each step's end is compared with the model's, and the last is solved.
"""
import multiprocessing
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "skewb"))
import model as M  # noqa: E402

SIDES = (M.F, M.R_, M.B, M.L_)


def scramble(num):
    """A few turns from solved, as on the page: only the two top corners of the front, and the whole puzzle. White is at the bottom at the end."""
    r, out = random.Random(num), []
    while len(out) < 14:
        t = r.choice(["R", "R'", "L", "L'", "y", "side"])
        if not out or out[-1][0] != t[0]:
            out.append(t)
    st = M.run(" ".join(out))
    for more in ("", "side", "side side", "side'", "y side", "y' side"):
        if M.run(more, st)[(M.D, M.D)] == M.D:
            return " ".join(out + more.split())
    raise AssertionError("white never at the bottom")


class Solver:
    def __init__(self, st):
        self.st, self.moves, self.log = st, [], []

    def do(self, seq):
        self.st = M.run(seq, self.st)
        self.moves += seq.split()

    def hold(self, fits):
        """Turn the whole puzzle, top on top, until it fits: the first of none, left, half round, right."""
        h = next(h for h in M.TURNS if fits(M.held(self.st, h)))
        self.do(h)
        return h

    def step1(self):
        whites = [c for c in M.CORNERS if M.D in M.colours_of(self.st, c)]
        low = any(c in M.BOTTOM for c in whites)
        slot = M.DRF if low else M.ULF
        self.hold(lambda t: M.D in M.colours_of(t, slot))
        cols = M.colours_of(self.st, slot)
        for k in range(4):
            if k:
                self.do("y")
                cols = M.needed(self.st)
            c = M.piece_at(self.st, cols)
            case = M.cname(c)
            if c == M.DLB:
                self.do(M.FROM_BACK)
                c = M.piece_at(self.st, cols)
            if c != M.DRF:
                self.do(M.BRING[M.cname(c)])
            w = M.facing(self.st, M.DRF, M.D)
            if w != M.D:
                self.do(M.TWIST[w])
            self.log.append(f"1.{k + 1} {case} {M.FACE_NAME[w]}")

    def step2(self):
        while M.yellow_up(self.st) < 4:
            n = M.yellow_up(self.st)
            h = self.hold(lambda t: (M.facing(t, M.URF, M.U) == M.R_ == M.facing(t, M.URB, M.U)) if n == 0
                          else M.facing(t, M.URF, M.U) == M.F)
            self.do(M.SLEDGE)
            self.log.append(f"2 {n} up{' ' + h if h else ''}")

    def step3(self):
        if self.st[(M.U, M.U)] != M.U:
            h = self.hold(lambda t: t[(M.B, M.B)] == M.U)
            self.do(M.STAR)
            self.log.append(f"3{' ' + h if h else ''}")

    def matches(self):
        return [f for f in SIDES if self.st[(f, f)] == M.f_colour(self.st, f)]

    def step4(self):
        if not self.matches():
            self.do(f"side {M.STAR} side")                     # the second one stands it up, white at the bottom
            self.log.append("4 none")
        if len(self.matches()) == 1:
            h = self.hold(lambda t: t[(M.R_, M.R_)] == M.f_colour(t, M.R_))
            self.do("side")
            half = self.st[(M.U, M.U)] != M.f_colour(self.st, M.F)
            self.do("y2" if half else "")
            self.do(M.STAR)
            self.log.append(f"4 one{' half' if half else ''}{' ' + h if h else ''}")


def solve(num):
    """[(step, moves)] and the cases that came."""
    first = M.run(scramble(num))
    s, out = Solver(first), []
    assert first[(M.D, M.D)] == M.D
    ends = (M.step1(first),)
    ends += (M.step2(ends[0]),)
    ends += (M.step3(ends[1]),)
    for name, part in (("1", s.step1), ("2", s.step2), ("3", s.step3), ("4", s.step4)):
        a = len(s.moves)
        part()
        out.append((name, s.moves[a:]))
        assert name == "4" or s.st == ends[int(name) - 1], f"step {name} isn't the model's"
    assert M.is_solved(s.st) and M.run(" ".join(t for _, q in out for t in q), first) == s.st
    return out, s.log


def wanted(log):
    """All of the page in one solve: a corner from each place on top and from the back, both twists, two up and none up, a turn before
    step 3, none matches and then one."""
    ones = [x.split() for x in log if x[0] == "1"]
    at, faces = {x[1] for x in ones}, [x[2] for x in ones]
    return ({"ULF", "URB", "DLB"} <= at and {"F", "R"} <= set(faces) and "4 none" in log and any(x.startswith("2 2") for x in log)
            and any(x.startswith("3 ") for x in log))


def pick(first):
    until, best, num = time.time() + 25, [], first
    while time.time() < until:
        steps, log = solve(num)
        if wanted(log):
            best = sorted(best + [(sum(len(q) for _, q in steps), num, log)])[:5]
        num += 4
    return best


if __name__ == "__main__":
    if sys.argv[1:] == ["--pick"]:
        with multiprocessing.Pool(4) as pool:
            for total, num, log in sorted(sum(pool.map(pick, range(4)), []))[:12]:
                print(f"scramble {num}: {total} turns; {'; '.join(log)}")
        sys.exit()
    steps, log = solve(int(sys.argv[1]))
    with open(os.path.join(HERE, "solve.txt"), "w", encoding="utf-8") as f:
        f.write(f"start {scramble(int(sys.argv[1]))}\n" + "".join(f"{k} {' '.join(q)}\n" for k, q in steps))
    print("wrote solve.txt:", ", ".join(f"{k}: {len(q)} turns" for k, q in steps), "| cases:", "; ".join(log))
