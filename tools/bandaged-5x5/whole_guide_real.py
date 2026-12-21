"""The whole bandaged 5x5 guide, end to end, on real scrambles: step 1 -> step 2 -> 3 -> 4 -> 5a -> 5b
-> 5c (with parity) -> 5d -> solved, every turn checked against the long tiles.
Step 2 is model.step2_phase1 + step2_phase2 when the folder's model.py has them (the step 2
design), else the page's step 2 cases (solve_test.step2). The other steps are solve_test.py's.
Usage: python3 tools/bandaged-5x5/whole_guide_real.py [folder] [n] [seed ...]
"""
import multiprocessing as mp
import os
import sys
from collections import Counter

DIR = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..", "guides", "bandaged-5x5"))
sys.path.insert(0, DIR)
os.chdir(DIR)
import model as m  # noqa: E402
import solve_test as T  # noqa: E402

DESIGN = hasattr(m, "step2_phase2")


def step2(r):
    if not DESIGN:
        return T.step2(r)
    e1, mv1, s1 = m.step2_phase1(r.st)
    if s1 != "done":
        return "phase 1 stuck"
    e2, mv2, s2 = m.step2_phase2(e1)
    if s2 != "done":
        return "phase 2 stuck"
    r.play(" ".join(mv1 + mv2), "2")       # replayed: every turn checked
    if r.st != e2 or T.down(r.st) or not T.yellow_ok(r.st):
        raise T.Fail("step 2: not all tiles up, or yellow broken")


def one(a):
    seed, i = a
    r = T.Run(T.make("full", seed, i))
    steps = {}
    try:
        for name, f in (("1", T.step1), ("2", step2), ("3", T.step3), ("4", T.step4), ("5a", T.step5a)):
            n0 = r.n
            gap = f(r)
            if gap:
                return i, "stuck", f"step {name}: {gap}", steps
            steps[name] = r.n - n0
        r.st = m.run(m.HOLD5B, r.st)
        for name, f in (("5b", T.step5b), ("5c", T.step5c), ("5d", T.step5d)):
            n0 = r.n
            f(r)
            steps[name] = r.n - n0
        return i, "solved", "", steps
    except T.Fail as e:
        return i, "FAIL", str(e), steps
    except Exception as e:
        return i, "FAIL", f"{type(e).__name__}: {e}", steps


if __name__ == "__main__":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    seeds = [int(s) for s in sys.argv[3:]] or [1]
    print(f"step 2: {'step2_phase1 + step2_phase2 (design)' if DESIGN else 'the page cases'}; folder {DIR}")
    with mp.Pool() as p:
        for seed in seeds:
            rows = p.map(one, [(seed, i) for i in range(n)], chunksize=4)
            c = Counter(r[1] for r in rows)
            print(f"seed {seed}: {n} real scrambles: " + ", ".join(f"{k} {v}" for k, v in c.most_common()))
            ok = [r[3] for r in rows if r[1] == "solved"]
            if ok:
                tot = [sum(s.values()) for s in ok]
                print(f"   turns {min(tot)}-{max(tot)}, mean {sum(tot) // len(tot)}; mean per step: "
                      + ", ".join(f"{k} {sum(s[k] for s in ok) // len(ok)}" for k in ok[0]))
            for i, res, why, _ in rows:
                if res != "solved":
                    print(f"   {res} full:{seed}:{i}  {why}")
            sys.stdout.flush()
