"""For the app of all steps (apps/bandaged-5x5-step2/PLAN-ALL-STEPS.md): two numbers.

1. How many turns does each step of the guide need, from a full scramble? (solve_test.py's solver, the page's algs only; whole-cube turns are not counted. Its steps: 4 = finish the 3x3, 5a = the yellow centres, 5b to 5d = the page's 6a to 6c.)
2. Six photos of a FULL scramble, each face any way round: is there only one cube that they can show? (faces_any_way_round.py asks it after step 1.)
    python3 tools/bandaged-5x5/whole_app_numbers.py [N]        # 100 cubes: about half a minute
Perfect reading of the photos is assumed. Run from anywhere."""
import multiprocessing as mp
import os
import sys
from collections import Counter

N = int((sys.argv[1:] or [100])[0])
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faces_any_way_round as A  # noqa: E402

M, T = A.M, A.T


def job(i):
    start = T.make("full", "whole app", i)
    w = A.ways(*A.read(start))
    assert any(ks == (0,) * 6 and fits for ks, fits, _ in w), "the true way was not found"
    run, turns = T.Run(start), {}
    for name, step in T.STEPS:
        was = run.n
        step(run)
        turns[name] = run.n - was
    return len(w), sum(x[1] for x in w), turns


if __name__ == "__main__":
    with mp.Pool() as p:
        res = p.map(job, range(N), chunksize=2)
    print(N, "full scrambles; ways to put six photos together, by colours alone:", dict(Counter(r[0] for r in res)), "| with the long tiles:", dict(Counter(r[1] for r in res)))
    for name, _ in T.STEPS:
        t = sorted(r[2][name] for r in res)
        print(f"step {name:12} mean {sum(t) / N:5.0f} turns, {t[0]} to {t[-1]}")
    t = sorted(sum(r[2].values()) for r in res)
    print(f"all steps    mean {sum(t) / N:5.0f} turns, {t[0]} to {t[-1]} (whole-cube turns not counted)")
