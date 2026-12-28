"""Writes solve-v2.txt: the solve of solve.txt with another white cross, so that the videos of steps 2 to 6 stay as they are.

    python3 solve_v2.py            # writes it and checks it
    python3 solve_v2.py --check    # only checks the file that is there

The scramble is worked out backwards: from the cube of solve.txt after step 1, the new cross undone. Checked: the guide's own
solver (guides/beginner-3x3/model.py) does this cross on that scramble, and the cube is the old one after every step.
"""
import os
import sys

import make as K

M = K.M
CROSS = "y2 F' y' U' R U y' U' R' U y' D F2"      # blue: front right, white on the side; red: white in front; green: at the back; orange: bottom
NEW = os.path.join(K.HERE, "solve-v2.txt")


def write():
    K.SOLVE[0] = "solve.txt"
    first = f"{K.solve_line('start')} {K.solve_line('1')} {M.inverse(CROSS)}"
    with open(os.path.join(K.HERE, "solve.txt"), encoding="utf-8") as f:
        lines = f.read().splitlines()
    with open(NEW, "w", encoding="utf-8") as f:
        for ln in lines:
            f.write({"start": f"start {first}", "1": f"1 {CROSS}"}.get(ln.split(" ")[0], ln) + "\n")


def states(name):
    K.SOLVE[0] = name
    return [K.start("solve")] + [K.start("solve_step" + n) for n in "123456"]


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write()
    old, new = states("solve.txt"), states("solve-v2.txt")
    assert old[0] != new[0] and old[1:] == new[1:] and M.solved(new[-1])
    s = M.Solver(new[0])
    s.cross()
    assert s.st == new[1], "the guide's solver does another cross"
    print("solve-v2.txt ok: another scramble, the same cube after each step")
