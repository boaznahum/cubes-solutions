"""Jaap Scherphuis's first solution of this cube (https://www.jaapsch.net/puzzles/bandage.htm) on our model: is it the same cube, and do his sequences for the pairs work?   python3 tools/bandaged-3x3-tiles/jaap.py

He holds the block that never turns at the back and bottom, we at the left and bottom: his U F R L are our R U F B.
Then all 2,520 orders of the pairs in the solved shape: how many turns his phases 2 to 6 need, on average and at most."""
import os
import sys
from itertools import permutations
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/bandaged-3x3-tiles"))
import model as m  # noqa: E402

HOLD = dict(U="R", F="U", R="F", L="B", D="L", B="D")
PHASES = {"LBD": """UFL U2 L U' F' L' U' F|UBL U L F2 R' F' R U F' L' U2|URB F' U L F R U2 L' U R'|FRD F' U L F U L' U2|FLD R U F' L F2 U F' L' U2 R'|BRD R U F' U L F U L' U R'""",
          "RDB": """UFL F R U F R' F2 U'|UBL R U2 F U' R' F' U'|URB U F2 R F' U' R' F'|RFD U F R U F' U2 R'|LFD R U F R U' R2 F'""",
          "LFD": """UFL F' U L F2 R U' R' U F' L' U'|UBL U L F2 R' F L' F2 R F' U'|URB U2 L F' L2 U' L F U'|RFD U F' L' U L2 F L' U2""",
          "RFD": """UFL R U F R U' R' U F' L' U L U2 R'|UBL R U2 L' U' L F U' R U R' F' U' R'""",
          "UBL": """UFL F' U L F' L' F2 R U' R'|URB R U R' F2 L F L' U' F"""}
OURS = lambda text: "".join(HOLD.get(c, c) for c in text)  # noqa: E731


def place(name):
    v = [m.NORMAL[c] for c in OURS(name)]
    return tuple(sum(x) for x in zip(*v))


# one case: which place each place's piece comes from, and the number of turns
CASES, wrong, home = {}, [], []
for to, rows in PHASES.items():
    for row in rows.split("|"):
        name, seq = row.split(" ", 1)
        try:
            end = m.run(OURS(seq))
        except m.Blocked as e:
            wrong.append(f"{name} to {to}: {e}")
            continue
        if m.shape(end) != m.shape(m.SOLVED) or end[place(to)][0] != place(name) or any(end[p][0] != p for p in home):
            wrong.append(f"{name} to {to}: the shape, the pair or a finished one is not right")
        CASES[to, place(name)] = ({p: end[p][0] for p in (place(x) for x in ("LBD", "RDB", "LFD", "RFD", "UBL", "UFL", "URB"))}, len(seq.split()))
    home.append(place(to))
print("\n".join("WRONG " + w for w in wrong) or f"all {len(CASES)} sequences do what he says, on our cube")
if wrong:
    sys.exit(1)
P, turns = [place(x) for x in ("LBD", "RDB", "LFD", "RFD", "UBL", "UFL", "URB")], []
for order in permutations(P):
    if sum(P.index(a) > P.index(b) for i, a in enumerate(order) for b in order[i + 1:]) % 2:
        continue
    at, n = dict(zip(P, order)), 0
    for to in PHASES:
        t = place(to)
        for _ in range(3):
            if at[t] == t:
                break
            now = next(p for p in P if at[p] == t)
            if (to, now) not in CASES:      # phase 5: the pair lies at URB: first turn the top round
                now = place("URB"); to_ = "UBL"
            else:
                to_ = to
            come, k = CASES[to_, now]
            at, n = {p: at[come[p]] for p in P}, n + k
    assert all(at[p] == p for p in P), order
    turns.append(n)
print(f"{len(turns)} orders of the pairs, all solved: {sum(turns) / len(turns):.1f} turns on average, {max(turns)} at most")
