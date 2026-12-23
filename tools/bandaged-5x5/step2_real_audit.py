"""Watcher's check of step2_every_way.py's list of REAL cubes (2026-12-23). That tool proves the step 2 page on every way the long
tiles can lie that a real cube can reach, and leaves the rest out as "not real". If its list were too short, failures would hide.
Here every position that real cubes pass through is checked against the list: the cubes of the robot's run (scramble, step 1 by
the beginner guide), followed through step 2 by the robot, every whole-cube turn and every case included.

    python3 tools/bandaged-5x5/step2_real_audit.py ROBOT_DIR PAGE.html SEED N

ROBOT_DIR is the tools/bandaged-5x5 folder of the version to check (a worktree of the step 2 branch). Prints how many positions
were checked and how many are missing from the list (each one missing is a hole in the proof).
"""
import multiprocessing as mp
import os
import random
import sys

ROBOT_DIR, PAGE_FILE, SEED, N = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3], int(sys.argv[4])
sys.argv = [sys.argv[0], PAGE_FILE]
sys.path.insert(0, ROBOT_DIR)
import step2_every_way as W  # noqa: E402
sys.argv = [sys.argv[0], PAGE_FILE, "none"]
import step2_robot as B  # noqa: E402

PAGE = open(PAGE_FILE, encoding="utf-8").read()


class Seen(B.Cube):
    def __init__(self, st):
        super().__init__(st)
        self.states = {self.code()}

    def code(self):
        return sum(W.bit(n) for n in self.look())

    def turn(self, moves):
        ok = super().turn(moves)
        self.states.add(self.code())
        return ok


def one(i):
    run = B.T.Run(B.T.make("full", SEED, i))
    B.T.step1(run)
    c = Seen(run.st)
    end, _, _ = B.Robot(PAGE, random.Random(f"{SEED}:{i}")).solve(c)
    return i, end, c.states


if __name__ == "__main__":
    with mp.Pool() as p:
        seen, _, _ = W.real_cubes(p)
        res = p.map(one, range(1, N + 1), chunksize=8)
    states = sorted(set().union(*(r[2] for r in res)))
    i, j = W.places(states)
    bad = [s for s, k in zip(states, seen[i, j]) if not k]
    print(f"seed {SEED}, {N} cubes: {len(states)} different positions met (start, every turn); {len(bad)} not in the list of real cubes")
    for s in bad[:10]:
        print("  missing:", s, [n for n, b in W.BIT.items() if b & s])
