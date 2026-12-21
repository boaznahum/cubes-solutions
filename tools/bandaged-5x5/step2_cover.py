"""Fewest extra step 2 moves that free a list of stuck cubes (full:1:i): for each cube the single
moves (tile cells + short conjugate, step2_stuck_fixes.fixes) after which the page's algs finish
step 2, then a greedy cover. Saves the per-cube sets to step2_cover.json in the scratch folder given.
Usage: python3 tools/bandaged-5x5/step2_cover.py <out.json> <i> [i ...]
Design tool of the step 2 session (2026-12-21)."""
import json
import multiprocessing as mp
import os
import sys

OUT, IDS = sys.argv[1], [int(x) for x in sys.argv[2:]]
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_stuck_fixes as S  # noqa: E402

if __name__ == "__main__":
    with mp.Pool() as p:
        res = p.map(S.fixes, IDS)
    sets = {i: sorted(map(list, o)) for i, o, _ in res}
    json.dump(sets, open(OUT, "w"))
    left = {i for i in IDS if sets[i]}
    print("no single fix:", [i for i in IDS if not sets[i]])
    while left:
        cnt = {}
        for i in left:
            for e in sets[i]:
                cnt[tuple(e)] = cnt.get(tuple(e), 0) + 1
        best = max(cnt, key=lambda e: (cnt[e], -len(e[2])))
        cov = [i for i in left if list(best) in sets[i]]
        print(cnt[best], best, cov)
        left -= set(cov)
