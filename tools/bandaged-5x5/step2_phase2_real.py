"""Step 2 phase 1 and 2 on real scrambles: scramble -> step 1 -> step2_phase1 -> step2_phase2 (all 8 tiles up).
Usage: python3 tools/bandaged-5x5/step2_phase1_real.py [folder] [n] [seed]
(folder: a guides/bandaged-5x5 with step2_phase1 in model.py, e.g. another branch's worktree; default this repo's)"""
import multiprocessing as mp
import os
import sys
from collections import Counter

DIR = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..", "guides", "bandaged-5x5"))
sys.path.insert(0, DIR)
os.chdir(DIR)
import model as m  # noqa: E402
import solve_test as T  # noqa: E402


def one(i):
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    st = T.make("full", seed, i)
    r = T.Run(st)
    try:
        T.step1(r)
    except T.Fail as e:
        return i, "FAIL step 1", str(e), 0, -1, ""
    down0 = len(T.down(r.st))
    try:
        end, moves, status = m.step2_phase1(r.st)
        end, moves2, status = m.step2_phase2(end) if status == "done" else (end, [], "stuck in phase 1")
        moves = moves + moves2
    except Exception as e:
        return i, "FAIL", f"{type(e).__name__}: {e}", down0, -1, ""
    turns = sum(len(x.split()) for x in moves)
    left = len(m.step2_empties(end))  # 0 when done
    detail = ""
    if status == "stuck":
        loc = m.where(end)
        kinds = sorted(m.down_kind(loc[p], loc[q]) or ("flat on yellow" if loc[p][1] == 2 and loc[q][1] == 2 else "other")
                       for p, q in m.EDGE_TILES if m.tile_places(end)[m.tile_place(p)] is None)
        detail = ", ".join(kinds)
    return i, status, detail, down0, left, turns


if __name__ == "__main__":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    with mp.Pool() as p:
        rows = p.map(one, range(n), chunksize=8)
    st = Counter(r[1] for r in rows)
    print(f"{n} real scrambles (seed {seed}), step 1 then step2_phase1 + step2_phase2: " + ", ".join(f"{k} {v}" for k, v in st.most_common()))
    print("tiles down after step 1:", dict(sorted(Counter(r[3] for r in rows).items())))
    done = [r for r in rows if r[1] == "done"]
    if done:
        t = [r[5] for r in done]
        print(f"done: turns {min(t)}-{max(t)}, mean {sum(t) // len(t)}; empty places left for phase 2:",
              dict(sorted(Counter(r[4] for r in done).items())))
    stuck = [r for r in rows if r[1] != "done"]
    print("stuck/fail by tiles still down:", Counter(r[2] for r in stuck).most_common(8))
    print("replay numbers (kind full, seed %d):" % seed, [r[0] for r in stuck][:30])
