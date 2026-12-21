"""Which step 2 patterns real cubes use: phase 1 and phase 2 move families (model.step2_family),
on 1000 real scrambles per seed (scramble -> step 1 -> step2_phase1 -> step2_phase2).
Usage: python3 tools/bandaged-5x5/step2_family_counts.py <guides/bandaged-5x5 folder> <seed> [seed ...]
"""
import multiprocessing as mp
import os
import sys
from collections import Counter

DIR = os.path.abspath(sys.argv[1])
sys.path.insert(0, DIR)
os.chdir(DIR)
import model as m  # noqa: E402
import solve_test as T  # noqa: E402


def one(a):
    seed, i = a
    r = T.Run(T.make("full", seed, i))
    T.step1(r)
    e1, mv1, s1 = m.step2_phase1(r.st)
    e2, mv2, s2 = m.step2_phase2(e1) if s1 == "done" else (e1, [], "stuck")
    return i, s1, s2, [m.step2_family(x) for x in mv1], [m.step2_family(x) for x in mv2]


if __name__ == "__main__":
    rows = []
    seeds = [int(s) for s in sys.argv[2:]] or [1]
    with mp.Pool() as p:
        for seed in seeds:
            rows += p.map(one, [(seed, i) for i in range(1000)], chunksize=8)
    n = len(rows)
    print(f"{n} real cubes (seeds {seeds}): phase 1 done {sum(r[1] == 'done' for r in rows)}, "
          f"phase 2 done {sum(r[2] == 'done' for r in rows)}")
    for ph, k in (("phase 1", 3), ("phase 2", 4)):
        parts, combos, cubes, other = Counter(), Counter(), Counter(), Counter()
        for r in rows:
            seen = set()
            for fam in r[k]:
                combos[" + ".join(fam)] += 1
                for x in fam:
                    if x.startswith("other"):
                        other[x] += 1
                        x = "other"
                    parts[x] += 1
                    seen.add(x)
            for x in seen:
                cubes[x] += 1
        moves = sum(len(r[k]) for r in rows)
        print(f"\n== {ph}: {moves} moves")
        print("(1) parts, counted in every move:")
        for x, c in parts.most_common():
            print(f"    {c:6}  {x}")
        print("    full combinations:")
        for x, c in combos.most_common():
            print(f"    {c:6}  {x}")
        print(f"(2) cubes using each at least once (of {n}):")
        for x, c in cubes.most_common():
            print(f"    {c:6}  {x}")
        print("(3) 'other' strings:", dict(other) if other else "none")
    w3 = sum(any("wide around 3" in f for f in r[3] + r[4]) for r in rows)
    print(f"\n(4) cubes that use 'wide around 3' (phase 1 or 2): {w3}; without it at most {n - w3} of {n} finish "
          "(assuming the rest is unchanged)")
