"""Step 2, phase 1 (bandaged 5x5): run model.py's step2_phase1 on random cubes and report.

    python3 tools/bandaged-5x5/step2_phase1_test.py            # 400 cubes
    python3 tools/bandaged-5x5/step2_phase1_test.py 1000 --seed 3
    python3 tools/bandaged-5x5/step2_phase1_test.py 2500 --search   # also search unblocks for stuck cubes

The cubes: random turns from solved that keep the yellow layer's corners and edge middles
(two-layer D turns, inner layers, and F d F' style turns), so tiles end up standing, lying,
flat on white or flat on yellow. They are not real step 1 results; the watcher's
guides/bandaged-5x5/solve_test.py uses real scrambles and the step 1 solver.

Phase 1 (Boaz, 2026-12-21): the 8 places are 4 pairs (the two ends of one inner layer); fill a
place whose pair is fully empty with an easy move; when every easy move is blocked, unblock
first (D, d, or an inner layer + Dw + the layer back). Design in model.py: STEP2_PAIR,
STEP2_EASY, STEP2_LYING, STEP2_UNBLOCK, step2_easy, step2_phase1.
"""
import collections
import itertools
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "bandaged-5x5"))
import model as M  # noqa: E402

GENS = [f"{f + k} {s} {M.invert(f + k)}" for f in "FRBL" for k in ("", "'") for s in ("d", "d'", "d2")]
GENS += [m + s for m in ("Dw", "d", "D", "l", "r", "f", "b", "E") for s in ("", "'", "2")]


def random_cube(rng, n=30):
    st = M.SOLVED
    for _ in range(n):
        g = rng.choice(GENS)
        if M.legal(g, st, M.BARS):
            st = M.run(g, st, M.BARS)
    return st


def search_unblock(st, depth=4):
    """Shortest run of unblock moves (up to `depth`) after which an easy move exists."""
    up = [h for h, v in M.tile_places(st).items() if v is not None]
    for n in range(1, depth + 1):
        for us in itertools.product(M.STEP2_UNBLOCK, repeat=n):
            u = " ".join(us)
            if not M.legal(u, st, M.BARS):
                continue
            s2 = M.run(u, st)
            if M._step2_keeps(st, s2, up) and M.step2_easy(s2)[0] is not None:
                return u
    return None


def main():
    args = sys.argv[1:]
    seed = int(args[args.index("--seed") + 1]) if "--seed" in args else 2026
    nums = [int(a) for i, a in enumerate(args) if a.isdigit() and (i == 0 or args[i - 1] != "--seed")]
    n = nums[0] if nums else 400
    rng = random.Random(seed)
    status, left, moves_n, stuck = collections.Counter(), collections.Counter(), [], []
    for _ in range(n):
        st = random_cube(rng)
        end, moves, s = M.step2_phase1(st)
        status[s] += 1
        moves_n.append(len(" ".join(moves).split()))
        if s == "done":
            left[len(M.step2_empties(end))] += 1
        else:
            stuck.append(end)
    print(f"{n} cubes: {status['done']} reach the end of phase 1, {status['stuck']} stuck")
    print(f"turns in phase 1: {min(moves_n)}-{max(moves_n)}, average {sum(moves_n) / n:.1f}")
    print("empty places left for phase 2:", dict(sorted(left.items())))
    if "--search" in args:
        for i, st in enumerate(stuck):
            print(f"  stuck {i}: unblock within 4 moves:", search_unblock(st))


if __name__ == "__main__":
    main()
