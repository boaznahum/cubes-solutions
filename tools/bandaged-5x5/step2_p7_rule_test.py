"""Try rules for step 2's Picture 7 (s2-unblock-stand-L/R) against the loop the watcher found (2026-12-22,
cube full:2:3771 of solve_test.py: Picture 7 played again and again, back to an earlier cube).

Picture 7's moves (Fw d' Fw' for the place right of centre) take four tile spots round: the tile standing under
the empty place, one flat on yellow above it from the front edge, one across row 4 of the back at that side, one
across row 4 of the other side face at the back. With a tile in all four, the moves only swap colours.

Each rule leaves Picture 7 out where its extra test holds. Every cube is run through the step 2 list three ways:
always the first hold that matches, always the last, and a random one.

    python3 tools/bandaged-5x5/step2_p7_rule_test.py [cubes per seed] [seeds...]    # default 1000, seeds 2 11
"""
import os
import random
import sys
from collections import Counter
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "bandaged-5x5")]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
SEEDS = [int(x) for x in sys.argv[2:]] or [2, 11]
sys.argv = sys.argv[:1]
import model as m  # noqa: E402
import solve_test as T  # noqa: E402
import step2_list_search as S  # noqa: E402

ORDER = S.page_order()
ORIG = T.candidates
RULES = {
    "now": None,
    "yellow tile": {"R": [["tile U44 U54"]], "L": [["tile U42 U52"]]},
    "all four": {"R": [["tile U44 U54", "tile B41 B42", "tile L41 L42"]],
                 "L": [["tile U42 U52", "tile B44 B45", "tile R44 R45"]]},
}


def split(seq):
    """The hold and set-up turns before an alg's own moves."""
    t = seq.split()
    return " ".join(t[:len(t) - (4 if t[-1].startswith("y") else 3)])


def with_rule(rule):
    def cand(st, step):
        out = []
        for cid, seq in ORIG(st, step):
            if rule and cid.startswith("s2-unblock-stand"):
                pre = split(seq)
                if T.holds(m.run(pre, st) if pre else st, rule[cid[-1]]):
                    continue
            out.append((cid, seq))
        return out
    return cand


class First:
    def choice(self, x):
        return x[0]


class Last:
    def choice(self, x):
        return x[-1]


def one(job):
    seed, i = job
    r = T.Run(T.make("full", seed, i))
    T.step1(r)
    out = []
    for name, rule in RULES.items():
        T.candidates = with_rule(rule)
        for how, rng in (("first", First()), ("last", Last()), ("random", random.Random(i))):
            out.append((name, how, S.run(ORDER, r.st, rng)[0], f"full:{seed}:{i}"))
    T.candidates = ORIG
    return out


if __name__ == "__main__":
    jobs = [(2, 3771)] + [(s, i) for s in SEEDS for i in range(N)]
    with Pool() as p:
        res = [x for rs in p.map(one, jobs, chunksize=8) for x in rs]
    print("cube full:2:3771:", [(n, h, r) for n, h, r, c in res if c == "full:2:3771"])
    count = Counter((n, h, r) for n, h, r, _ in res)
    for name in RULES:
        for how in ("first", "last", "random"):
            bad = [c for n, h, r, c in res if n == name and h == how and r != "solved"]
            print(f"{name:12} {how:7}", {k: count[(name, how, k)] for k in ("solved", "stuck", "loop", "broke")
                                          if count[(name, how, k)]}, bad[:4])
