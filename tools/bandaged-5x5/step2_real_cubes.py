"""Step 2: is the list of REAL cubes that step2_every_way.py uses complete? (Boaz, 2026-12-23: "if the cube is not a result of a
scramble then it is not a failure"; "stop create fake cubes".) That list starts at the solved cube and spreads with the
sequences in its SPREAD. Two tests here:
1. every one of the 214,000 sequences of step2_more_greens.py that keep yellow is played from every real cube: does one lead out
   of the list? Then the list was too short; the sequence is added, spread again, and printed, to be put in SPREAD.
2. STARTS.json (from "step2_every_way.py ... starts"): cubes scrambled with random turns and brought through step 1: all in it?
    python3 tools/bandaged-5x5/step2_real_cubes.py PAGE.html STARTS.json
Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

STARTS = json.load(open(sys.argv[2]))
sys.argv = [sys.argv[0], sys.argv[1], "long"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_more_greens as S  # noqa: E402
W = S.W
N = len(W.SETS)
HOLDS = [W.tables([b.bit_length() - 1 for b in to]) for to in W.HOLD.values()]


def one_hold(at):
    """Of the 16 holds of each cube one, so that there is less to play."""
    code = at[:, 0] * N + at[:, 1]
    keep = np.ones(len(at), bool)
    for a, b in HOLDS:
        keep &= code <= a[at[:, 0]].astype(np.int64) * N + b[at[:, 1]]
    return at[keep]


def leads_out(q):
    """(sequence, how many real cubes it takes out of the list)"""
    a, b = W.tables(np.frombuffer(q[0], dtype=np.uint8))
    ok = (a[LEFTS] >= 0)
    k = np.nonzero(ok[AT_LEFT])[0]
    i, j = a[ONE[k, 0]], b[ONE[k, 1]]
    k = j >= 0
    return S.words(q[1]), int((~REAL[i[k], j[k]]).sum())


if __name__ == "__main__":
    t0 = time.time()
    table = {}
    turned = [np.array([b.bit_length() - 1 for b in to] + [255] * 216, dtype=np.uint8) for to in W.HOLD.values()]
    with mp.Pool() as p:
        REAL, at, gens = W.real_cubes(p)
        for part in p.imap(S.play, (np.array(s, dtype=np.uint8) for s in S.shapes()), chunksize=1):
            for k, q in part.items():
                k = np.frombuffer(k, dtype=np.uint8)
                k = min(h[k].tobytes() for h in turned)                  # the hold afterwards doesn't matter
                if k not in table or len(q) < len(table[k]):
                    table[k] = q
    todo = sorted(table.items(), key=lambda x: (len(x[1]), x[1]))
    print(f"real cubes: {len(at)}; {len(todo)} sequences to play from each; {time.time() - t0:.0f} s", flush=True)
    while True:
        ONE = one_hold(at)
        LEFTS, AT_LEFT = np.unique(ONE[:, 0], return_inverse=True)
        with mp.Pool() as p:
            out = []
            for k in range(0, len(todo), 400):       # the short ones first; stop at the first that lead out
                out = [x for x in p.map(leads_out, todo[k:k + 400], chunksize=10) if x[1]]
                if out:
                    break
        if not out:
            break
        q = max(out, key=lambda x: x[1])
        gens.append(W.tables(W.row(q[0])))
        before = len(at)
        REAL[:] = False
        at = W.spread([[int(x[0]) for x in W.places([W.UP])]], gens, REAL)
        print(f"NOT complete: {q[0]} leads out; with it {len(at)} real cubes ({len(at) - before} more); {time.time() - t0:.0f} s", flush=True)
    print(f"complete: none of the {len(todo)} sequences leads from a real cube ({len(at)}, {len(ONE)} without the holds) out of the list; {time.time() - t0:.0f} s")
    i, j = W.places(STARTS)
    print(f"scrambled cubes after step 1: {len(STARTS)}, in the list: {int(REAL[i, j].sum())}")
