"""Step 2 for a person, second try (Boaz, 2026-12-22): five places a tile can be, each with its moves; no numbers to scan,
no red outlines. The reader tries moves on the real cube: a turn that won't go is undone and the next thing tried.
  A  the first moves (S, W, L) put a tile up. Any place, any empty place, any order.
  B  only if no first moves go anywhere: the second moves (S2, W2, L2, U, Y).
Played by a random reader (any fitting thing in the group) on the cube cache of step2_human_list.py.
    python3 tools/bandaged-5x5/step2_five_places.py CACHE.json ["S W L | S2 W2 L2 U Y" ...]     (CUBES=100: fewer)
Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import random
import sys
from collections import Counter

CACHE, REST = os.path.abspath(sys.argv[1]), sys.argv[2:] or ["S W L | S2 W2 L2 U Y"]
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_list_search as S  # noqa: E402
M, T = S.m, S.T
# name: [(what the reader sees, moves)] for the empty place right / left of centre; what is seen is all that is checked
PLACES = {
    "S": [(["empty F R", "tile F42 F52"], "r Dw2 r' Dw2 r'"), (["empty F L", "tile F44 F54"], "l' Dw2 l Dw2 l")],
    "W": [(["empty F R", "tile D14 D24"], "Fw d Fw'"), (["empty F L", "tile D12 D22"], "Fw' d' Fw")],
    "L": [(["empty L R", "tile F44 F45"], "Rw f' Rw'"), (["empty R L", "tile F41 F42"], "Lw' f Lw")],
    "S2": [(["empty F R", "tile F42 F52"], "Dw2 r2"), (["empty F L", "tile F44 F54"], "Dw2 l2")],
    "W2": [(["empty F R", "tile D14 D24"], "r"), (["empty F L", "tile D12 D22"], "l'")],
    "L2": [(["empty L R", "tile F44 F45"], "Lw Fw' r' Fw Lw'"), (["empty R L", "tile F41 F42"], "Rw' Fw l Fw' Rw")],
    "U": [(["empty F R", "tile F44 F54"], "Fw d' Fw'"), (["empty F L", "tile F42 F52"], "Fw' d Fw")],
    "Y": [(["empty B L", "tile U14 U24"], "r'"), (["empty B R", "tile U12 U22"], "l")],
}
HOLDS = [("", ""), ("y", "y'"), ("y2", "y2"), ("y'", "y")]


def options(st, names):
    out = []
    for y, back in HOLDS:
        for d in ("", "Dw", "Dw'", "Dw2"):
            s = M.run(f"{y} {d}".strip(), st) if y or d else st
            for n in names:
                if n == "Y" and d:
                    continue
                for see, mv in PLACES[n]:
                    if T.holds(s, see) and M.legal(mv, s, M.BARS):
                        out.append((n, " ".join(x for x in (y, d, mv, back) if x)))
    return out


def read(st, groups, rng, limit=60):
    used = []
    for _ in range(limit):
        if not T.down(st):
            return "finished", used
        for g in groups:
            ok = options(st, g)
            if ok:
                n, q = rng.choice(ok)
                up = len(T.down(st))
                st = M.run(q, st)
                used.append(n + "+-="[(len(T.down(st)) > up) + 2 * (len(T.down(st)) == up)])
                if not T.yellow_ok(st):
                    return f"yellow broken by {n}", used
                break
        else:
            return "stuck", used
    return "over 60", used


def job(a):
    i, st, specs = a
    return [read(st, g, random.Random(f"{i}:{k}")) for k, g in enumerate(specs)]


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    specs = [[g.split() for g in r.split("|")] for r in REST]
    with mp.Pool() as p:
        res = p.map(job, [(i, s, specs) for i, s in enumerate(cubes)], chunksize=5)
    for k, r in enumerate(REST):
        c = [x[k] for x in res]
        n = [len(u) for w, u in c if w == "finished"]
        print(f"{r:28} {dict(Counter(w for w, _ in c))}  mean {sum(n) / max(1, len(n)):.1f}, worst {max(n or [0])}\n"
              f"      + one more up, = as many, - fewer: {dict(sorted(Counter(p for _, u in c for p in u).items()))}")
