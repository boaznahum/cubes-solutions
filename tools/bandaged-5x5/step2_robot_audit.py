"""Watcher's audit of tools/bandaged-5x5/step2_robot.py (2026-12-22): does the robot ever meet a refused whole-layer turn while it
looks for a case? Its search turns Dw (and y) to look at each position, but doesn't check whether the turn went; a person would find
a blocked Dw and the page doesn't say what to do then.

    python3 tools/bandaged-5x5/step2_robot_audit.py ROBOT_DIR PAGE.html SEED N

ROBOT_DIR is the tools/bandaged-5x5 folder that holds the robot to audit (e.g. a worktree of the step 2 branch). Same cubes as the
robot's "new SEED N" run (cube 0 = Boaz's stuck cube). Prints how many cubes met a refused turn in the search, and which ones.
"""
import multiprocessing as mp
import os
import random
import sys
from collections import Counter

ROBOT_DIR, PAGE_FILE, SEED, N = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
sys.argv = [sys.argv[0], PAGE_FILE, "none"]
sys.path.insert(0, ROBOT_DIR)
import step2_robot as B  # noqa: E402

PAGE = open(PAGE_FILE, encoding="utf-8").read()


class Watched(B.Cube):
    def __init__(self, st):
        super().__init__(st)
        self.refused = Counter()

    def turn(self, moves):
        ok = super().turn(moves)
        if not ok and moves in ("Dw", "y"):
            self.refused[moves] += 1
        return ok


def one(i):
    if i == 0:
        import step2_photo_cube as P
        st = P.build(B.MINE)
    else:
        run = B.T.Run(B.T.make("full", SEED, i))
        B.T.step1(run)
        st = run.st
    c = Watched(st)
    end, used, _ = B.Robot(PAGE, random.Random(f"{SEED}:{i}")).solve(c)
    return i, end, dict(c.refused)


if __name__ == "__main__":
    with mp.Pool() as p:
        res = p.map(one, range(N + 1), chunksize=4)
    hit = [r for r in res if r[2]]
    print(f"{N + 1} cubes (seed {SEED}, cube 0 = Boaz's): {len(hit)} met a refused turn in the search;",
          dict(sum((Counter(r[2]) for r in hit), Counter())))
    for i, end, ref in hit[:20]:
        print(f"  cube {SEED}:{i}: {ref}, ended {end}")
