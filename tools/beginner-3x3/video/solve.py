"""Writes solve.txt: one whole solve, scramble to solved, for the 3x3 videos (make.py's "play").

    python3 solve.py 12           # the solve of scramble number 12
    python3 solve.py --pick       # half a minute: the scrambles with a short solve in which every step has work to do

The moves are the guide's own method (Solver in guides/beginner-3x3/model.py), held with white on top until "over".
One line per step; the end is checked on the model.
"""
import multiprocessing
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "beginner-3x3"))
import model as M  # noqa: E402

STEPS = [("1", ["cross"]), ("2", ["corners"]), ("over", []), ("3", ["middle"]), ("4", ["yellow_cross", "cross_sides"]),
         ("5", ["corner_places"]), ("6", ["corner_twists"])]


def scramble(num):
    r, out = random.Random(num), []
    while len(out) < 20:
        t = r.choice("UDRLFB") + r.choice(["", "2", "'"])
        if not out or out[-1][0] != t[0]:
            out.append(t)
    return " ".join(out)


def tidy(seq):
    """Join turns of the same layer that follow each other (y y -> y2, U U' -> nothing)."""
    out = []
    for t in seq:
        n = M.SUFFIX[t[1:]]
        if out and out[-1][0] == t[0]:
            n = (n + out.pop()[1]) % 4
        if n:
            out.append((t[0], n))
    return [b + ["", "", "2", "'"][n] for b, n in out]


def solve(num):
    """The start (moves from the solved cube) and [(step, moves)]."""
    first = scramble(num) + " x2"
    s, out = M.Solver(M.run(first)), []
    for name, parts in STEPS:
        a = len(s.moves)
        if name == "over":
            s.play("x2")
        for p in parts:
            getattr(s, p)()
        out.append((name, tidy(s.moves[a:])))
    end = M.run(" ".join([first] + [t for _, q in out for t in q]))
    assert M.solved(end) and end == s.st
    return first, out


def pick(job):
    share, until, best = job[0], time.time() + job[1], []
    num = share
    while time.time() < until:
        n = [len(q) for _, q in solve(num)[1]]
        if min(n[0], n[1], n[3], n[4], n[5]) >= 6 and n[6] >= 10:
            best = sorted(best + [(sum(n), num, n)])[:5]
        num += 4
    return best


if __name__ == "__main__":
    if sys.argv[1:] == ["--pick"]:
        with multiprocessing.Pool(4) as pool:
            for total, num, n in sorted(sum(pool.map(pick, [(i, 25) for i in range(4)]), []))[:8]:
                print(f"scramble {num}: {total} turns, by step {n}")
        sys.exit()
    start, steps = solve(int(sys.argv[1]))
    with open(os.path.join(HERE, "solve.txt"), "w", encoding="utf-8") as f:
        f.write(f"start {start}\n" + "".join(f"{k} {' '.join(q)}\n" for k, q in steps))
    print("wrote solve.txt:", ", ".join(f"{k}: {len(q)} turns" for k, q in steps))
