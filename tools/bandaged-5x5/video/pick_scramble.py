"""Lists the test scrambles that the guide solves in the fewest turns, to choose the one for the video.

    python3 pick_scramble.py 300      # tries full:1:0 ... full:1:299 (about a minute), prints the best 14

Then: python3 solve.py <number>. Uses the page-only solver guides/bandaged-5x5/solve_test.py.
"""
import multiprocessing
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "bandaged-5x5"))
COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 300
sys.argv = sys.argv[:1]
import solve_test as T  # noqa: E402


def one(i):
    """(turns, scramble, turns of each step, does parity come up), or the error."""
    r, steps, parity = T.Run(T.make("full", 1, i)), [], False
    try:
        for name, step in T.STEPS:
            n = r.n
            step(r)
            steps.append(f"{name}:{r.n - n}")
        return r.n, i, " ".join(steps), any("parity" in k for k in r.used)
    except Exception as e:  # noqa: BLE001  (a scramble the list can't solve is only skipped here)
        return 9999, i, f"failed: {e}", False


if __name__ == "__main__":
    with multiprocessing.Pool() as pool:
        for n, i, steps, parity in sorted(pool.map(one, range(COUNT)))[:14]:
            print(f"{i:5}  {n} turns  {steps}{'  parity' if parity else ''}")
