#!/usr/bin/env python3
"""Of the rules of rule_search.py, those with a reason a reader can keep: an arm that points at red (L) or yellow (D) blocks
nothing, because these two never turn; so every arm points there first if it can. All of them, tried on every shape.

    python3 tools/bandaged-3x3-tiles/rule_natural.py PART PARTS      (PART from 0; parts side by side)
"""
import itertools
import sys

import rule_search as R

part, parts = int(sys.argv[1]), int(sys.argv[2])
first = {"U": "L", "R": "D", "F": "LD", "B": "LD"}
kinds = {f: [p for p in itertools.permutations(R.DIRS[f]) if set(p[:len(first[f])]) == set(first[f])] for f in R.M.TURNS}
out = []
for n, (u, f, r, b) in enumerate(itertools.product(*(kinds[x] for x in "UFRB"))):
    if n % parts != part:
        continue
    lists = {"U": list(u), "F": list(f), "R": list(r), "B": list(b)}
    for sides in itertools.permutations("UFRB"):
        s = R.score(lists, sides)
        if s[0] == 0:
            out.append((s[1], s[2], {k: "".join(v).lower() for k, v in lists.items()}, "".join(sides)))
out.sort(key=lambda x: x[:2])
print(len(out), "rules always get home; the best:")
for o in out[:8]:
    print("%.1f on average, %d at most, %s, sides %s" % o)
