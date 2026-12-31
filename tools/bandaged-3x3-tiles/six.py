#!/usr/bin/env python3
"""The pairs with ONE sequence of six moves to remember, X (#243): which circles of three does it give, with single turns
round it, and are they enough? Then the simplest form of the arm rule, tried on all shapes.

    python3 -B tools/bandaged-3x3-tiles/six.py [rule]
"""
import itertools
import sys

import circles as C
import pair_plan as Q
import rule_search as R

M = C.M
X, XB = "R B U R' F' U'", "U F R U' B' R'"
assert M.inverse(X) == XB


def short(seq):
    """Turns of the same side after each other made one."""
    n, out = {"": 1, "2": 2, "'": 3}, []
    for m in seq.split():
        k = n[m[1:]]
        if out and out[-1][0] == m[0]:
            k = (k + out.pop()[1]) % 4
        if k:
            out.append((m[0], k))
    return " ".join(f + " 2'"[k - 1].strip() for f, k in out)


CIRCLES = {"white-green": f"U' {X} U {XB}", "yellow": f"R {XB} R' {X}", "last": f"{X} F R2 B' R2"}

if __name__ == "__main__":
    if sys.argv[1:] != ["rule"]:
        gens = []
        for n, s in CIRCLES.items():
            s = short(s)
            m = C.exchange(s)
            i = next(i for i in range(7) if m[i] != i)
            print(f"{n}: {s} ({len(s.split())}): " + " -> ".join(C.PLACES[k] for k in (i, m[i], m[m[i]], i)))
            gens.append((n[0].upper(), m, len(s.split())))
        avg, rows = Q.table(gens, 5)
        print(f"{avg:.0f} turns on average, {len(rows)} cases")
        for t, group in itertools.groupby(rows, key=lambda r: r[0]):
            print("   home", C.PLACES[t] + ":", "; ".join(f"at {C.PLACES[x]}: {' '.join(r)}" for _, x, r, _ in group))
    else:
        base = {"U": "BRLF", "R": "BUDF", "F": "LDUR", "B": "LDUR"}
        base = {k: list(v) for k, v in base.items()}
        for sides in itertools.permutations("UFRB"):
            print("sides", "".join(sides), R.score(base, sides))
        used = {}
        for i in range(R.N):                            # which lists' lower places ever decide something?
            for g in R.FREE[i]:
                stops = {R.POINT[j][g] for j in R.Z.room(i, g)[1:] if len(R.FREE[j]) > 1}
                if len(stops) > 1:
                    used.setdefault(g, {}).setdefault("".join(sorted(stops)), 0)
                    used[g]["".join(sorted(stops))] += 1
        print("choices that come up:", used)
        for f in M.TURNS:                               # change one list: is the rule still good?
            for p in itertools.permutations(R.DIRS[f]):
                s = R.score({**base, f: list(p)}, "FRBU")
                if s[0] == 0:
                    print(f, "".join(p).lower(), "%.1f %d" % s[1:])
        for i in range(R.N):
            if R.POINT[i] == R.POINT[0]:
                print("arms as at home: shape", i, "free", R.FREE[i])
