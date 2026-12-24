"""A shorter step 2 for a person (Boaz, 2026-12-22: "can you create a page that human can follow?"): hold an empty place in
front, try ANY picture that puts a tile up (no order, no red outlines: a turn that won't go is undone); only if none
works, a picture that clears the way. Which few pictures are enough? The reader is played at random: any fitting
picture, any hold. Start cubes are kept in a cache file so that every list is tried on the same ones.
    python3 tools/bandaged-5x5/step2_human_list.py CACHE.json make 45                # seconds
    python3 tools/bandaged-5x5/step2_human_list.py CACHE.json try "1 4 6 | 3 5 | 7 | 2" ... # groups, first to last
Picture numbers are model.STEP2_LIST's. CUBES=100 tries fewer cubes. Prints: finished / stuck / over 40 pictures, the mean and the worst count.
Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import random
import sys
import time
from collections import Counter

CACHE, CMD, REST = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3:]
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_list_search as S  # noqa: E402
M, T = S.m, S.T
IDS = {num: [a[0] for a in algs] for num, _, _, algs in M.STEP2_LIST}


def read(st, groups, rng, limit=40):
    """One reader. groups: lists of picture numbers; inside a group any order."""
    used = []
    for _ in range(limit):
        if not T.down(st):
            return "finished", used
        by = {}
        for cid, seq in T.candidates(st, "2"):
            by.setdefault(cid, []).append(seq)
        for g in groups:
            ok = [(n, q) for n in g for c in IDS[n] for q in by.get(c, ()) if M.legal(q, st, M.BARS)]
            if ok:
                n, q = rng.choice(ok)
                st = M.run(q, st)
                used.append(n)
                break
        else:
            return "stuck", used
    return "over 40", used


def job(a):
    i, st, specs = a
    return [read(st, g, random.Random(f"{i}:{k}")) for k, g in enumerate(specs)]


if __name__ == "__main__":
    if CMD == "make":
        t0, out = time.time(), []
        with mp.Pool() as p:
            for st in p.starmap(S.start, [(4242, i) for i in range(400)], chunksize=5):
                out.append(st)
        json.dump(out, open(CACHE, "w"))
        print(len(out), "cubes", round(time.time() - t0), "s; tiles down:", dict(sorted(Counter(len(T.down(s)) for s in out).items())))
    else:
        cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
        specs = []
        for r in REST:
            specs.append([g.split() for g in r.split("|")])      # inside a group: any order
        with mp.Pool() as p:
            res = p.map(job, [(i, s, specs) for i, s in enumerate(cubes)], chunksize=5)
        for k, r in enumerate(REST):
            c = [x[k] for x in res]
            n = [len(u) for w, u in c if w == "finished"]
            print(f"{r:28} {dict(Counter(w for w, _ in c))}  mean {sum(n) / max(1, len(n)):.1f}, worst {max(n or [0])}, "
                  f"used {dict(sorted(Counter(p for _, u in c for p in u).items(), key=lambda x: int(x[0])))}")
