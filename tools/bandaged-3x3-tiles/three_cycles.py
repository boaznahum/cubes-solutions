#!/usr/bin/env python3
"""All exchanges of the pairs that come back to the solved shape, with their shortest sequences: for the second part of the
method (#243).

    python3 tools/bandaged-3x3-tiles/three_cycles.py OUT.json       about a minute
"""
import json
import sys

import shapes as S

homes = [(int(S.dist[0, j]), j) for j in range(5040) if S.dist[0, j] > 0]
rows = [{"turns": d, "cycles": S.cyc(S.perms[j]), "perm": S.perms[j], "seq": S.moves(0, j)} for d, j in sorted(homes) if d <= 14 or S.cyc(S.perms[j]) == (3,)]
names = [S.E.name(S.corner_first(S.E.BL[i])[0]) for i in S.pairs]
places = [S.E.name(b[0]) for b in S.k0[0]]
json.dump({"places": places, "pairs": names, "rows": rows}, open(sys.argv[1], "w"))
print(places, names)
for r in rows:
    if r["cycles"] == (3,) or r["turns"] <= 11:
        print(r["turns"], r["cycles"], r["perm"], r["seq"])
