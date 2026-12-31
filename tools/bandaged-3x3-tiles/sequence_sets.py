#!/usr/bin/env python3
"""Which two or three sequences are enough for all pairs, and how good are they (#243)? The sequences come from
data/exchanges.json (three_cycles.py), the judge is pair_plan.py.

    python3 tools/bandaged-3x3-tiles/sequence_sets.py HOWMANY LONGEST SECONDS PART PARTS
"""
import itertools
import json
import os
import random
import sys
import time

import pair_plan as Q

k, longest, seconds, part, parts = (int(a) for a in sys.argv[1:6])
rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "exchanges.json")))["rows"]
use, seen = [], set()
for r in rows:
    m = Q.back(tuple(r["perm"]))                       # the file says which pair lies where; here: where each pair goes
    if r["turns"] <= longest and m not in seen:
        seen |= {m, Q.back(m)}
        use.append((r["seq"], m, r["turns"]))
sets = [c for i, c in enumerate(itertools.combinations(use, k)) if i % parts == part]
random.Random(part).shuffle(sets)
end, out, n = time.time() + seconds, [], 0
for c in sets:
    if time.time() > end:
        break
    n += 1
    best = Q.plan(c, 3)[0][0][0]
    if best < 1e6:
        out.append((best, c))
out.sort(key=lambda x: x[0])
print(f"{len(use)} sequences, {n} of {len(sets)} sets tried, {len(out)} are enough")
for b, c in out[:5]:
    print(f"{b:.1f}: " + " | ".join(f"{s} {m}" for s, m, _ in c))
