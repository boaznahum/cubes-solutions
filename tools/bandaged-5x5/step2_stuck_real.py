"""Step 2 phase 1 on real cubes (bandaged 5x5): collect the cubes that get stuck after a real scramble
and the step 1 solver (guides/bandaged-5x5/solve_test.py), and search what frees them.

    python3 tools/bandaged-5x5/step2_stuck_real.py 1000          # count stuck, seed 1
    python3 tools/bandaged-5x5/step2_stuck_real.py 300 --search  # also search a freeing move (slow)
"""
import collections
import itertools
import os
import pickle
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "..", "..", "guides", "bandaged-5x5")
sys.path.insert(0, G)
os.chdir(G)
import model as M  # noqa: E402
import solve_test as T  # noqa: E402


def after_step1(seed, i):
    r = T.Run(T.make("full", seed, i))
    T.step1(r)
    return r.st


SEARCH = [m + s for m in ("D", "d", "Dw", "l", "r", "f", "b", "F", "E") for s in ("", "'", "2")]


def search_free(st, depth=4):
    up = [h for h, v in M.tile_places(st).items() if v is not None]
    frontier, seen = [("", st)], {st}
    for _ in range(depth):
        new = []
        for seq, s in frontier:
            for m in SEARCH:
                if seq and m.rstrip("'2") == seq.split()[-1].rstrip("'2"):
                    continue
                if not M.allowed(s, m, M.BARS):
                    continue
                e = M.apply(s, m)
                if e in seen:
                    continue
                seen.add(e)
                sq = (seq + " " + m).strip()
                new.append((sq, e))
                if M._step2_keeps(st, e, up) and M.step2_easy(e)[0] is not None:
                    return sq
        frontier = new
    return None


def main():
    args = sys.argv[1:]
    n = int(args[0]) if args else 1000
    stuck = []
    for i in range(n):
        st = after_step1(1, i)
        end, moves, s = M.step2_phase1(st)
        if s == "stuck":
            stuck.append((i, end))
    print(f"{n} real cubes: {len(stuck)} stuck in phase 1")
    pickle.dump(stuck, open(os.path.join(os.environ.get("TMPDIR", "/tmp"), "step2_stuck.pkl"), "wb"))
    if "--search" in args:
        c = collections.Counter()
        for i, st in stuck:
            f = search_free(st)
            c[f] += 1
            print(f"  cube {i}: frees with {f}", flush=True)
        print(c.most_common(20))


if __name__ == "__main__":
    main()
