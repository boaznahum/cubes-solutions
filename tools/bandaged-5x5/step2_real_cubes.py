"""Step 2: which ways the 8 long tiles can lie are REAL cubes, that is, can be reached from the solved cube (Boaz, 2026-12-22: "if
the cube is not a result of a scramble then it is not a failure, agree?")? Starts at the solved cube and spreads with sequences
that keep yellow, until nothing new comes (all ways: 4845 x 4845 places of the 4 left and the 4 right tiles). Then: which of the
bad positions of step2_every_way.py are among them, and for each one that isn't, do any of the 214,000 sequences of
step2_more_greens.py lead from its whole group to a real cube?
    python3 tools/bandaged-5x5/step2_real_cubes.py PAGE.html OUT.json [STARTS.json]
STARTS.json (from step2_every_way.py ... starts): cubes scrambled with random turns and brought through step 1; each must be
among the reached ones, or the spreading misses real cubes; with it the 214,000 sequences are skipped. Design tool; about a minute; run from anywhere."""
import itertools
import json
import multiprocessing as mp
import os
import sys
import time
from collections import Counter

import numpy as np

STARTS = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
OUT = os.path.abspath(sys.argv[2])
sys.argv = [sys.argv[0], sys.argv[1], "long"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_more_greens as S  # noqa: E402
W, M, T = S.W, S.M, S.T
SIDE = [[i for i in range(40) if W.KIND[1 << i] == k] for k in ("left", "right")]
SETS = list(itertools.combinations(range(20), 4))
RANK = {c: i for i, c in enumerate(SETS)}
ARR = np.array(SETS)
KEY = np.full(1 << 20, -1, dtype=np.int16)
KEY[(1 << ARR).sum(1)] = np.arange(len(SETS))
NEAR = ["y", "Dw", "D", "r", "l", "f", "b", "d"] + [f"{a} {b} {c}" for a, c in (("Fw", "Fw'"), ("Fw'", "Fw"), ("Fw2", "Fw2"), ("Rw", "Rw'"), ("Rw'", "Rw"),
        ("Rw2", "Rw2"), ("F", "F'"), ("F'", "F"), ("F2", "F2")) for b in ("r", "r'", "l", "l'", "f", "f'", "b", "b'", "d", "d'", "D", "D'", "Dw", "Dw'", "r2", "d2", "f2")]


def tables(tab):
    """For the 4845 places of 4 left tiles and of 4 right tiles: the place after the sequence, -1 = blocked."""
    out = []
    for side in SIDE:
        back = {b: k for k, b in enumerate(side)}
        to = np.array([back.get(int(tab[b]), 63) for b in side])
        t = to[ARR]
        ok = (t < 63).all(1)
        new = np.full(len(SETS), -1, dtype=np.int16)
        new[ok] = KEY[(1 << t[ok]).sum(1)]
        out.append(new)
    return out


def row(moves):
    """The new spot of each of the 40 (0-39, 255 = cut), or None if the sequence is blocked or breaks yellow on every cube."""
    if not M.legal(moves, M.SOLVED, S.OTHER) or not any(T.yellow_ok(M.run(f"{moves} {h}".strip(), M.SOLVED)) for h in ("", "y", "y2", "y'")):
        return None
    return [255 if b is None else b.bit_length() - 1 for b in W.carry(moves)]


def pair(state):
    return tuple(int(KEY[sum(1 << k for k, b in enumerate(side) if state >> b & 1)]) for side in SIDE)


def state_of(i, j):
    return sum(1 << side[k] for side, c in zip(SIDE, (SETS[i], SETS[j])) for k in c)


def spread(starts, gens, seen):
    """Everything reached from the starts, marked in seen; returns the pairs found."""
    new = np.array(starts, dtype=np.int64).reshape(-1, 2)
    seen[new[:, 0], new[:, 1]] = True
    found = [new]
    while len(new):
        more = []
        for a, b in gens:
            i, j = a[new[:, 0]], b[new[:, 1]]
            k = (i >= 0) & (j >= 0)
            i, j = i[k], j[k]
            k = ~seen[i, j]
            i, j = i[k], j[k]
            if len(i):
                u = np.unique(i.astype(np.int64) * len(SETS) + j)
                u = np.stack([u // len(SETS), u % len(SETS)], 1)
                seen[u[:, 0], u[:, 1]] = True
                more.append(u)
        new = np.concatenate(more) if more else np.zeros((0, 2), dtype=np.int64)
        found.append(new)
    return np.concatenate(found)


def leaves(item):
    """Does this sequence take one of the group's places to a real cube? The first such place."""
    a, b = tables(np.frombuffer(item[0], dtype=np.uint8))
    i, j = a[GROUP[:, 0]], b[GROUP[:, 1]]
    k = np.nonzero((i >= 0) & (j >= 0))[0]
    hit = k[REAL[i[k], j[k]]]
    return (S.words(item[1]), int(hit[0])) if len(hit) else None


if __name__ == "__main__":
    t0 = time.time()
    with mp.Pool() as p:
        gens = [tables(r) for r in p.map(row, NEAR + sorted({c[4] for c in W.CASES})) if r]
        left = [sum(c) for c in itertools.combinations(W.LEFT, 4)]
        states = np.concatenate(p.map(W.no_green, [left[i::200] for i in range(200)], chunksize=1))
        todo = sorted(set(p.map(W.canon, map(int, states), chunksize=500)))
        graph = {s: n for s, n, _ in p.map(W.after, todo, chunksize=50)}
    good, more = set(), True
    while more:
        new = {s for s, n in graph.items() if s not in good and n and all(x in good or x not in graph for x in n)}
        good |= new
        more = bool(new)
    bad = sorted(set(graph) - good)
    print(f"{len(gens)} sequences to spread with; {len(bad)} bad positions; {time.time() - t0:.0f} s", flush=True)
    REAL = np.zeros((len(SETS), len(SETS)), dtype=bool)
    real = spread([pair(W.UP)], gens, REAL)
    parts = [[set(W.NAME[b].split()) for b in side] for side in SIDE]
    clash = np.array([[bool(a & b) for b in parts[1]] for a in parts[0]])
    any_way = sum(int((~clash[list(c)].any(0))[ARR].all(1).sum()) for c in SETS)
    print(f"real cubes: {len(real)} of the {any_way} ways that fit on a cube; {time.time() - t0:.0f} s", flush=True)
    yes = [s for s in bad if REAL[pair(s)]]
    no = [s for s in bad if not REAL[pair(s)]]
    print(f"bad positions that are real cubes: {len(yes)}; not reached from a solved cube: {len(no)}", flush=True)
    down8 = {W.canon(state_of(int(i), int(j))) for i, j in real[[not (state_of(int(i), int(j)) & W.UP) for i, j in real]]} if STARTS else ()
    if STARTS:
        got = STARTS                                 # each: the 8 places as one number, as in step2_every_way.py
        print(f"scrambled cubes after step 1: {len(got)}, among the reached ones: {sum(bool(REAL[pair(s)]) for s in got)}, different positions: "
              f"{len(set(map(W.canon, got)))}; all 8 down: {sum(not s & W.UP for s in got)}; real positions with 8 down: {len(down8)}", flush=True)
        for s in yes:
            print("   bad and real:", W.show(s), "| met by the scrambled cubes:", sum(W.canon(g) == s for g in got))
        sys.exit()
    seen, groups = REAL.copy(), []
    for s in no:
        if not seen[pair(s)]:
            groups.append(spread([pair(s)], gens, seen))
    print("groups of the ones not reached (size: how many):", dict(sorted(Counter(len(g) for g in groups).items())), f"; {time.time() - t0:.0f} s", flush=True)
    json.dump({"real": [W.show(s) for s in yes], "not real": [W.show(s) for s in no]}, open(OUT, "w"), indent=0)
    if groups:
        GROUP = np.concatenate(groups)
        print("their places together:", len(GROUP), flush=True)
        table = {}
        with mp.Pool() as p:
            for part in p.imap(S.play, (np.array(s, dtype=np.uint8) for s in S.shapes()), chunksize=1):
                for k, q in part.items():
                    if k not in table or len(q) < len(table[k]):
                        table[k] = q
        if len(GROUP) < 400000:
            with mp.Pool() as p:
                hits = [h for h in p.imap_unordered(leaves, table.items(), chunksize=500) if h]
            print(f"{len(table)} sequences tried on every one of them: {len(hits)} lead to a real cube", hits[:3])
    print(f"{time.time() - t0:.0f} s")
