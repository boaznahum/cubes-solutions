"""Finds a real scrambled cube for each case of the guide's step 4, for part5-step4.txt.

    python3 step4_cubes.py 400        # tries the scrambles full:1:0 ... ; writes step4_cubes.txt

Each cube is a test scramble after steps 1 to 3 (and, if needed, some cases), its sides lined up, held as in the
guide's picture, where the case works at once. "full" = the piece is as in x-row4-R, but its place on top is yellow
already: after a Uw turn it isn't. Chosen: the fewest yellow pieces missing, but at least 2.
A line of step4_cubes.txt: the case, pieces missing before it, the scramble, all the moves up to that moment.
"""
import multiprocessing
import os
import sys

COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 400
sys.argv = sys.argv[:1]
import solve as V  # noqa: E402
from solve import HERE, T, YS, m  # noqa: E402

CASES = {name: (src, tgt, seq) for name, _, src, tgt, seq in m.STEP5A}


def missing(st):
    return sum(not m.on_top(st, p) for p in m.TOP_CENTRES)


def fits(st, name):
    src, tgt, _ = CASES[name]
    return m.on_top(st, src) and not m.on_top(st, tgt)


def one(i):
    r = V.Rec(T.make("full", 1, i))
    T.hold_by_centres(r)
    V.beginner(r, ["cross", "corners"], T.yellow_ok)
    T.step2(r)
    T.step3(r)
    met = []
    while missing(r.st):
        n, best = missing(r.st), None
        for y in YS:
            s1 = m.run(y, r.st)
            log = V.tidy(T.join(r.log, y))
            src, tgt, _ = CASES["x-row4-R"]
            if m.on_top(s1, src) and m.on_top(s1, tgt) and fits(m.run("Uw", s1), "x-row4-R"):
                met.append(("full", n, i, log))
            for name, (_, _, seq) in CASES.items():
                if fits(s1, name):
                    s2 = m.run(seq, s1, m.BARS, check=True)
                    assert missing(s2) == n - 1, name
                    met.append((name, n, i, log))
                    best = best or T.join(y, seq)
        if best is None:                   # only after a Uw turn: not for these examples
            break
        r.st = m.run(best, r.st, m.BARS, check=True)
        r.log = T.join(r.log, best)
    return met


if __name__ == "__main__":
    best = {}
    with multiprocessing.Pool() as pool:
        for met in pool.imap_unordered(one, range(COUNT), chunksize=5):
            for x in met:
                key = (x[1] < 2, x[1], len(x[3]), x[2])
                if x[0] not in best or key < best[x[0]][0]:
                    best[x[0]] = key, x
    with open(os.path.join(HERE, "step4_cubes.txt"), "w") as f:
        for name in [*CASES, "full"]:
            _, n, i, seq = best[name][1]
            print(name, f"{n} missing, scramble {i}")
            f.write(f"{name} {n} full:1:{i} {seq}\n")
