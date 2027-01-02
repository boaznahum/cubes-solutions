"""Writes solve.txt: one whole solve, scramble to solved, for the 2x2x3 videos (make.py's "play" and "show solve_step1").

    python3 solve.py 12           # the solve of scramble number 12
    python3 solve.py --pick       # half a minute: the scrambles with a short solve that meets the cases which the story wants

The moves are the page's own method (Solver in guides/2x2x3/model.py). One line per step; the end is checked on the model.
"""
import multiprocessing
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "2x2x3"))
import model as M  # noqa: E402

TURNS = {"": 1, "2": 2, "'": 3}
# two cases in step 1; a pair in 2a; no pair in 2b; in step 3 one piece fits, then two across from each other
WANT = ["1 side/across", "1 three", "2a one pair", "2b no pair", "2b one pair", "3 one", "3 two across"]


def scramble(num):
    r, out = random.Random(num), []
    while len(out) < 12:
        t = r.choice(["U", "U'", "D", "D'", "E", "E'", "R2", "L2", "F2", "B2"])
        if not out or out[-1][0] != t[0]:
            out.append(t)
    return " ".join(out)


def tidy(seq):
    """Join turns of the same layer that follow each other (y y -> y2, E E E E -> nothing)."""
    out = []
    for t in seq:
        n = TURNS[t[1:]]
        if out and out[-1][0] == t[0]:
            n = (n + out.pop()[1]) % 4
        if n:
            out.append((t[0], n))
    return [b + ["", "", "2", "'"][n] for b, n in out]


def solve(num):
    """[(step, moves)] and the cases that came."""
    s, out = M.Solver(M.run(scramble(num))), []
    for name, part in (("1", s.step1), ("2a", lambda: s.step2("2a")), ("over", lambda: s.do("z2")), ("2b", lambda: s.step2("2b")),
                       ("3", s.step3)):
        a = len(s.moves)
        part()
        out.append((name, tidy(" ".join(s.moves[a:]).split())))
    end = M.run(" ".join([scramble(num)] + [t for _, q in out for t in q]))
    assert end == s.st and all(len({c for (_, m), c in zip(M.STICKERS, end) if m == n}) == 1 for n in M.NORMAL.values())
    return out, s.log


def pick(first):
    until, best, num = time.time() + 25, [], first
    while time.time() < until:
        steps, log = solve(num)
        last = steps[-1][1]
        if log == WANT and last[0][0] == "U" and "E" in {m[0] for m in last}:       # 3a and 3b are both seen
            best = sorted(best + [(sum(len(q) for _, q in steps), num, [len(q) for _, q in steps])])[:5]
        num += 4
    return best


if __name__ == "__main__":
    if sys.argv[1:] == ["--pick"]:
        with multiprocessing.Pool(4) as pool:
            for total, num, n in sorted(sum(pool.map(pick, range(4)), []))[:10]:
                print(f"scramble {num}: {total} turns, by step {n}")
        sys.exit()
    steps, log = solve(int(sys.argv[1]))
    with open(os.path.join(HERE, "solve.txt"), "w", encoding="utf-8") as f:
        f.write(f"start {scramble(int(sys.argv[1]))}\n" + "".join(f"{k} {' '.join(q)}\n" for k, q in steps))
    print("wrote solve.txt:", ", ".join(f"{k}: {len(q)} turns" for k, q in steps), "| cases:", "; ".join(log))
