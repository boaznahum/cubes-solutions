"""Step 2 as ONE ordered list of pictures (Boaz, 2026-12-21: "one list top to bottom").

The reader, yellow on top, goes down the list and plays the FIRST picture that matches the cube
(after turning the whole cube with y and the bottom with Dw, where the picture allows it) and whose
red outlines are clear (no turn blocked: model.legal). Then starts again from the top. Done when all
8 tiles are up. Where a picture matches in more than one way, the reader may pick any: run() picks
at random, so a list only counts as working if it works whatever the reader picks.

This tool finds such a list among the page's step 2 algs (solve_test's allowed algs and their
checks): the fewest pictures that finish every test cube, with no loop.

    python3 tools/bandaged-5x5/step2_list_search.py search [cubes] [seed]   # find a list
    python3 tools/bandaged-5x5/step2_list_search.py test "id id ..." [cubes] [seed]  # try one list

Design tool of the step 2 session (2026-12-21). Small runs only here; 1000+ runs are the watcher's.
"""
import multiprocessing as mp
import os
import random
import re
import sys
from collections import Counter

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
os.chdir(HERE)
sys.path.insert(0, HERE)
ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
import model as m  # noqa: E402
import solve_test as T  # noqa: E402

IDS = [c["id"] for c in T.step_algs("2") if c["id"] not in os.environ.get("EXCLUDE", "").split()]   # EXCLUDE: ids left out of the search


def start(seed, i):
    """The cube at the start of step 2 (a real scramble, step 1 done by the beginner guide)."""
    r = T.Run(T.make("full", seed, i))
    T.step1(r)
    return r.st


def ups(st):
    return 8 - len(T.down(st))


def run(order, st, rng, limit=60):
    """Follow the list. ('solved', plays, ids) or ('stuck' / 'loop' / 'broke', plays, ids)."""
    seen, used = {st}, []
    for _ in range(limit):
        if ups(st) == 8:
            return "solved", len(used), used
        by = {}
        for cid, seq in T.candidates(st, "2"):
            by.setdefault(cid, []).append(seq)
        for cid in order:
            ok = [s for s in by.get(cid, ()) if m.legal(s, st, m.BARS)]
            if ok:
                seq = rng.choice(ok)
                st = m.run(seq, st)
                used.append(cid)
                if not T.yellow_ok(st):
                    return "broke", len(used), used
                if st in seen:
                    return "loop", len(used), used
                seen.add(st)
                break
        else:
            return "stuck", len(used), used
    return "loop", len(used), used


def _one(a):
    order, seed, i, k = a
    return run(order, start(seed, i), random.Random(f"{seed}:{i}:{k}"))[:2]


def score(order, cubes, pool, tries=2):
    """(solved, total plays) over cubes x tries random reader choices."""
    res = pool.map(_one, [(order, s, i, k) for s, i in cubes for k in range(tries)])
    return sum(r[0] == "solved" for r in res), sum(r[1] for r in res if r[0] == "solved"), Counter(r[0] for r in res)


def units(order):
    """The list in mirror pairs (-L and -R make one picture and its mirror): [[id, id], [id], ...]."""
    out, seen = [], set()
    for c in order:
        if c in seen:
            continue
        twin = re.sub(r"-L$", "-R", c) if c.endswith("-L") else re.sub(r"-R$", "-L", c)
        u = [c] + ([twin] if twin != c and twin in order else [])
        seen.update(u)
        out.append(u)
    return out


def flat(us):
    return [c for u in us for c in u]


def search(cubes, pool, tries=1):
    n = len(cubes) * tries
    sc = lambda o: score(o, cubes, pool, tries)
    # start: every alg, the ones that put a tile up first (as the page lists them), unblocks last
    us = units([c for c in IDS if "unblock" not in c] + [c for c in IDS if "unblock" in c])
    best = sc(flat(us))
    print("all algs:", best[0], "/", n, dict(best[2]), flush=True)
    for u in list(us):       # drop every pair the list can do without
        cand = [v for v in us if v != u]
        s = sc(flat(cand))
        if s[0] >= best[0]:
            us, best = cand, s
            print(f"  drop {u}: {s[0]}/{n}, {len(us)} pictures left", flush=True)
    improved = True
    while improved and best[0] < n:   # move each pair to the place where it solves the most
        improved = False
        for u in list(us):
            rest = [v for v in us if v != u]
            for j in range(len(rest) + 1):
                cand = rest[:j] + [u] + rest[j:]
                if cand == us:
                    continue
                s = sc(flat(cand))
                if s[0] > best[0]:
                    us, best, improved = cand, s, True
                    print(f"  move {u} to {j}: {s[0]}/{n}", flush=True)
    print("\nLIST", len(us), "pictures (pairs count once):", best[0], "/", n, dict(best[2]))
    print(" ".join(flat(us)))
    return flat(us)


if __name__ == "__main__":
    mode = ARGS[0] if ARGS else "search"
    if mode == "test":
        order = ARGS[1].split()
        k, seed = int(ARGS[2]) if len(ARGS) > 2 else 200, int(ARGS[3]) if len(ARGS) > 3 else 1
    else:
        k, seed = int(ARGS[1]) if len(ARGS) > 1 else 200, int(ARGS[2]) if len(ARGS) > 2 else 1
    cubes = [(seed, i) for i in range(k)]
    with mp.Pool() as pool:
        if mode == "test":
            s = score(order, cubes, pool)
            print(s[0], "/", 2 * k, dict(s[2]), "plays", s[1])
            res = pool.map(_one, [(order, sd, i, 0) for sd, i in cubes])
            print("not solved:", [(i, r[0]) for (sd, i), r in zip(cubes, res) if r[0] != "solved"][:20])
        else:
            search(cubes, pool)
