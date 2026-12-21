"""Step 4 search: swaps of two long tiles on the FRONT and the RIGHT face (both seen in the
front-right view), no back-face moves, the 3x3 kept. Looks for "set-up, inner half turn, undo"
(X s2 X'), as the page's swaps are. Run from the repository root:
    python3 tools/bandaged-5x5/step4_front_right_swaps.py [max set-up length, default 3]
"""
import sys, itertools, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "guides", "bandaged-5x5"))
from model import *

home = {tile_place(p): tile_place(p) for p, q in EDGE_TILES}
FACES = ["U", "Uw", "F", "Fw", "R", "Rw", "L", "Lw", "D", "Dw", "M", "E", "S"]
MOVES = [f + s for f in FACES for s in ("", "'", "2")]
SLICES = ["r2", "l2", "f2", "u2", "d2", "M2", "E2", "S2"]
want = {("L",): ((("F", "L"), ("R", "L"))), ("R",): ((("F", "R"), ("R", "R")))}
maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 3
found = {}
def axis(m): return move_spec(m)[0]
for n in range(1, maxlen + 1):
    for xs in itertools.product(MOVES, repeat=n):
        if any(axis(a) == axis(b) and a.rstrip("'2") == b.rstrip("'2") for a, b in zip(xs, xs[1:])):
            continue
        X = " ".join(xs)
        for s in SLICES:
            seq = f"{X} {s} {invert(X)}"
            if not legal(seq, SOLVED, BARS):
                continue
            st = run(seq)
            if not frame_ok(st):
                continue
            loc = where(st)
            if not all(loc[p] == p and loc[q] == q for p, q in BARS if kind(p) != "wing"):
                continue
            now = tile_places(st)
            for side in "LR":
                a, b = ("F", side), ("R", side)
                if now == {**home, a: b, b: a}:
                    found.setdefault(side, []).append(seq)
    print(f"set-up length {n}:", {k: len(v) for k, v in found.items()}, flush=True)
for side, seqs in found.items():
    seqs.sort(key=lambda q: (len(q.split()), q))
    print(side, "of centre, front <-> right:", seqs[:15])
