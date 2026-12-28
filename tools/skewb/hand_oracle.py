"""Reads the cases of hand-oracle.mjs and asks the group of the turns whether each can be reached."""
import collections, json, sys
from sympy.combinatorics import Permutation, PermutationGroup
d = json.load(open(sys.argv[1])); g = PermutationGroup([Permutation(p) for p in d["gens"]]); print("states, with 24 holds:", g.order(), g.order() // 24)
seen = collections.Counter(); wrong = []
for c in d["cases"]:
    can = g.contains(Permutation(c["p"])); seen[can, c["ok"]] += 1
    if can != c["ok"] or (not c["ok"] and not c["n"]): wrong.append(c)
print({f"can be: {a}, app says yes: {b}": n for (a, b), n in seen.items()}); print("WRONG" if wrong or g.order() != 3149280 * 24 else "ok", len(wrong), wrong[:2]); sys.exit(bool(wrong))
