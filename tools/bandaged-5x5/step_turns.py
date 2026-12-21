"""Mean turns per step of the bandaged 5x5 guide, following the page as solve_test.py does.

    python3 tools/bandaged-5x5/step_turns.py [cubes] [seed] [kind]     # default 1000 1 full

Prints, for the cubes solve_test solves, the mean and the share of each step's turns, and how
many cubes used each alg of steps 3 and 4. Watcher tool (2026-12-21).
"""
import multiprocessing as mp
import os
import sys
from collections import Counter

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
os.chdir(HERE)
sys.path.insert(0, HERE)
ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
import solve_test as T  # noqa: E402


def one(a):
    kind, seed, i = a
    r = T.Run(T.make(kind, seed, i))
    per, ids = {}, {}
    try:
        for name, f in T.STEPS:
            n0, u0 = r.n, Counter(r.used)
            f(r)
            per[name] = r.n - n0
            ids[name] = sorted(set((r.used - u0).keys()))
    except (T.Fail, T.Stuck):
        return None
    return per, ids


if __name__ == "__main__":
    n = int(ARGS[0]) if ARGS else 1000
    seed = int(ARGS[1]) if len(ARGS) > 1 else 1
    kind = ARGS[2] if len(ARGS) > 2 else "full"
    with mp.Pool() as pool:
        res = [x for x in pool.map(one, [(kind, seed, i) for i in range(n)], chunksize=4) if x]
    print(f"{kind} {n} seed {seed}: {len(res)} solved")
    tot = Counter()
    for per, _ in res:
        tot.update(per)
    all_ = sum(tot.values())
    for name, _ in T.STEPS:
        if name in tot and tot[name]:
            print(f"  step {name:4} mean {tot[name] / len(res):6.1f} turns  {100 * tot[name] / all_:4.0f}%")
    print(f"  total mean {all_ / len(res):.1f}")
    for step in ("3", "4"):
        c = Counter(i for _, ids in res for i in ids.get(step, []))
        print(f"  step {step} ids (cubes): " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())))
