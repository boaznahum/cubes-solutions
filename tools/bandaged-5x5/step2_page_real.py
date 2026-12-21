"""Step 2 with the page's moves only (model.step2_page), on real scrambles: scramble -> step 1 ->
step2_page. Every move is replayed with the blocked-turn check. Counts cubes done / stuck and which
kinds of moves they use (easy, one-tile, lift, stand).
Usage: python3 tools/bandaged-5x5/step2_page_real.py <guides/bandaged-5x5 folder> <cubes> <seed> [seed ...]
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
    st = r.st
    end, moves, status, kinds = m.step2_page(st)
    for mv in moves:      # replay: every turn allowed, yellow layer kept
        st = m.run(mv, st, m.BARS, check=True)
    assert st == end and all(m.where(st)[x] == x for x in m._top_frame())
    return seed, i, status, kinds, sum(len(x.split()) for x in moves)


if __name__ == "__main__":
    n = int(sys.argv[2])
    seeds = [int(s) for s in sys.argv[3:]] or [1]
    with mp.Pool() as p:
        rows = p.map(one, [(s, i) for s in seeds for i in range(n)], chunksize=4)
    st = Counter(r[2] for r in rows)
    print(f"{len(rows)} real cubes (seeds {seeds}), page moves only: done {st['done']}, stuck {st['stuck']}, loop {st['loop']}")
    print("cubes using each kind:", dict(Counter(k for r in rows for k in set(r[3])).most_common()))
    done = [r[4] for r in rows if r[2] == "done"]
    if done:
        print(f"turns when done: mean {sum(done) / len(done):.1f}, max {max(done)}")
    print("stuck:", [(r[0], r[1]) for r in rows if r[2] != "done"][:40])
