"""Writes solve.txt: one whole solve, scramble to solved, for the 2x2 videos (make.py's "play" and "show solve_step1").

    python3 solve.py 12           # the solve of scramble number 12
    python3 solve.py --pick       # half a minute: the scrambles whose short solve meets every case of the guide that it can

The moves are the guide's own method (Solver in guides/2x2/model.py, way A), white on top until "over".
One line per step; the end is checked on the model.
"""
import multiprocessing
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "2x2"))
import model as M  # noqa: E402

FIRST = frozenset({"white", "blue", "red"})       # the corner that the reader begins with


def scramble(num):
    r, out = random.Random(num), []
    while len(out) < 11:
        t = r.choice("UDRLFB") + r.choice(["", "2", "'"])
        if not out or out[-1][0] != t[0]:
            out.append(t)
    return " ".join(out)


def tidy(seq):
    """Join turns of the same layer that follow each other (y y -> y2, U U' -> nothing)."""
    out = []
    for t in seq:
        n = M.m3.SUFFIX[t[1:]]
        if out and out[-1][0] == t[0]:
            n = (n + out.pop()[1]) % 4
        if n:
            out.append((t[0], n))
    return [b + ["", "", "2", "'"][n] for b, n in out]


class Watched(M.Solver):
    """Remembers which sequences it plays."""
    def __init__(self, st):
        super().__init__(st)
        self.seen = []

    def play(self, seq):
        super().play(seq)
        if len(seq.split()) > 2:
            self.seen.append(seq)


def held(num):
    """The scramble, then the whole cube turned so that the first corner lies as the guide wants it."""
    s = M.Solver(M.run(scramble(num)))
    s.first_corner(FIRST)
    return " ".join([scramble(num)] + s.moves)


def solve(num):
    """The start (moves from the solved cube), [(step, moves)] and the sequences used in each step."""
    first = held(num)
    s, out, used = Watched(M.run(first)), [], []
    for name, part in (("1", lambda: s.white_layer(FIRST)), ("over", lambda: s.play("x2")), ("2", s.corner_places), ("3", s.corner_twists)):
        a, b = len(s.moves), len(s.seen)
        part()
        out.append((name, tidy(s.moves[a:])))
        used.append(s.seen[b:])
    end = M.run(" ".join([first] + [t for _, q in out for t in q]))
    assert M.solved(end) and end == s.st
    return first, out, used


def pick(job):
    """Step 1: all four cases, white in front first; Step 2: turn the top, then the sequence twice; Step 3: first a corner with
    yellow on the right, then one with yellow in front."""
    share, until, best = job[0], time.time() + job[1], []
    num = share
    while time.time() < until:
        _, steps, (one, _, two, three) = solve(num)
        if {M.TAKE_DOWN, M.WHITE_DOWN, M.WHITE_FRONT, M.WHITE_RIGHT} <= set(one) and two == [M.CYCLE] * 2 \
                and one[0] == M.WHITE_FRONT and steps[2][1][0][0] == "U" and [len(q) for q in three] == [len(M.TWIST), 2 * len(M.TWIST) + 1]:
            best = sorted(best + [(sum(len(q) for _, q in steps), num, [len(q) for _, q in steps], one, three)])[:5]
        num += 4
    return best


if __name__ == "__main__":
    if sys.argv[1:] == ["--pick"]:
        with multiprocessing.Pool(4) as pool:
            for total, num, n, one, three in sorted(sum(pool.map(pick, [(i, 25) for i in range(4)]), []))[:12]:
                print(f"scramble {num}: {total} turns, by step {n}; step 1: {' | '.join(one)}; step 3: {[len(t.split()) for t in three]}")
        sys.exit()
    start, steps, _ = solve(int(sys.argv[1]))
    with open(os.path.join(HERE, "solve.txt"), "w", encoding="utf-8") as f:
        f.write(f"start {start}\n" + "".join(f"{k} {' '.join(q)}\n" for k, q in steps))
    print("wrote solve.txt:", ", ".join(f"{k}: {len(q)} turns" for k, q in steps))
