"""Step 2: is there a way out, with ANY moves, of the positions that step2_every_way.py calls bad (Boaz, 2026-12-22: "can you
find solution for them?")? Tries every sequence of step2_more_greens.py (up to 4 turns, and the longer there-and-back shapes)
in every hold; a way out is one after which the page's own cases finish (200 games each). Then the proof that the position is real (his
argument: every turn can be undone): the whole solution, way out and page cases, is played backwards from the SOLVED cube, no
turn blocked, and must land in that position with yellow whole.
    python3 tools/bandaged-5x5/step2_way_out.py PAGE.html OUT.json
OUT.json.cubes: those real cubes, to play the page on (step2_robot.py PAGE.html OUT.json.cubes) or to draw (step2_show_cube.py).
OUT.json: [position, tiles down, "no way out" or "depends", way out, page cases after it]. Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import random
import sys
import time
from collections import Counter

import numpy as np

OUT = os.path.abspath(sys.argv[2])
sys.argv = [sys.argv[0], sys.argv[1], "long"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_more_greens as S  # noqa: E402
W, M, T = S.W, S.M, S.T
SHIFT = np.uint64(1) << np.arange(40, dtype=np.uint64)


def in_hold(mask, to):
    """The same places before the hold's turns."""
    return sum(1 << i for i in range(40) if to[i] & mask)


FITS = {c: ([(h, mv) for _, k, _, _, mv in W.CASES if k == c for h in W.HOLD],
            *(np.array([in_hold(x[n], to) for x in W.CASES if x[1] == c for to in W.HOLD.values()], dtype=np.uint64) for n in (2, 3)))
        for c in ("green", "blue", "grey")}
GAMES, KNOWN = 200, {}


def fits(s):
    """[(hold, moves)] of the first colour that fits."""
    if s not in KNOWN:
        x = np.uint64(s)
        for names, need, no in FITS.values():
            k = np.nonzero(((need & x) == need) & ((no & x) == 0))[0]
            if len(k):
                break
        KNOWN[s] = [names[i] for i in k]
    return KNOWN[s]


def as_held(s, h, mv):
    """The next state in the reader's hold (step: the same, in one standard hold, so that it can be remembered)."""
    return W.move(W.move(s, W.HOLD[h]), W.CARRY[mv])


NEXT = {}


def step(s, h, mv):
    k = (s, h, mv)
    if k not in NEXT:
        NEXT[k] = W.canon(as_held(s, h, mv))
    return NEXT[k]


def finish(s, rng, turn=step):
    """The page's cases from here to all tiles up: [(hold, moves)], or None (nothing fits, or 40 cases played: a circle)."""
    out = []
    while s & W.UP != W.UP:
        ok = fits(s) if len(out) < 40 else []
        if not ok:
            return None
        h, mv = rng.choice(ok)
        s = turn(s, h, mv)
        out.append((h, mv))
    return out


def ways(state):
    """For one position: (state, (number of turns, tiles up after it, hold, sequence number, result), games finished): the shortest
    way out after which all GAMES games with the page finish (each picks at random among the cases that fit), else the best of 40."""
    found = []
    for hold, to in W.HOLD.items():
        s = W.move(state, to)
        t = TABLE[:, [i for i in range(40) if s >> i & 1]]
        ok = np.nonzero((t != 255).all(1))[0]
        new = SHIFT[t[ok]].sum(1, dtype=np.uint64)
        good = ~np.isin(new, BAD_ALL)
        ok, new = ok[good], new[good]
        found += [(int(LENGTH[k]), -bin(int(n) & W.UP).count("1"), len(hold), hold, int(k), int(n)) for k, n in zip(ok, new)]
    found.sort()
    best, tried, good = (0, None), set(), 0
    for f in found:
        c = W.canon(f[5])
        if c in tried:
            continue
        tried.add(c)
        if all(finish(c, random.Random(g)) is None for g in range(3)):     # mostly: the page undoes these moves
            continue
        good, n, lost = good + 1, 0, 0
        for g in range(GAMES):
            ok = finish(c, random.Random(g)) is not None
            n, lost = n + ok, lost + (not ok)
            if lost > GAMES - max(best[0], GAMES // 2):  # already worse than the best one
                break
        if n > best[0]:
            best = (n, f)
        if n == GAMES or good == 40:
            break
    return state, best[1], best[0]


def proof(a):
    """The real cube, yellow on top, that undoing the whole solution from the solved cube gives, if it lies in the position and
    no turn was blocked; else None."""
    state, steps = a
    q = " ".join(x for h, mv in steps for x in (h, mv) if x)
    back = M.invert(q)
    if not M.legal(back, M.SOLVED, M.BARS):
        return None
    st = M.run(back, M.SOLVED)
    loc = M.where(st)
    got = sum(W.bit(W.R.grid((loc[p], loc[q2]))) for p, q2 in M.EDGE_TILES)
    up = [x for h, _ in W.R.F.HOLDS for x in [M.run(h, st) if h else st] if T.yellow_ok(x)]
    return up[0] if W.canon(got) == state and up else None


if __name__ == "__main__":
    t0 = time.time()
    with mp.Pool() as p:
        todo, _ = W.hard_ways(p)                     # real cubes only
        graph = {s: n for s, n, _ in p.map(W.after, todo, chunksize=50)}
        table = {}
        for part in p.imap(S.play, (np.array(s, dtype=np.uint8) for s in S.shapes()), chunksize=1):
            for k, q in part.items():
                if k not in table or len(q) < len(table[k]):
                    table[k] = q
    good, more = set(), True
    while more:
        new = {s for s, n in graph.items() if s not in good and n and all(x in good or x not in graph for x in n)}
        good |= new
        more = bool(new)
    bad = sorted(set(graph) - good)
    some, more = set(good), True
    while more:
        new = {s for s in bad if s not in some and any(x in some or x not in graph for x in graph[s])}
        some |= new
        more = bool(new)
    kind = {s: "depends" if s in some else "no way out" for s in bad}
    print(len(bad), "bad positions:", dict(Counter(kind.values())), f"| {len(table)} sequences; {time.time() - t0:.0f} s", flush=True)
    TABLE = np.frombuffer(b"".join(table), dtype=np.uint8).reshape(-1, 40)
    WORDS = [S.words(q) for q in table.values()]
    LENGTH = np.array([len(q) for q in table.values()])
    BAD_ALL = np.unique(np.array([W.move(s, to) for s in bad for to in W.HOLD.values()], dtype=np.uint64))
    with mp.Pool() as p:
        played = p.map(ways, bad, chunksize=1)
    res = {s: f for s, f, _ in played}
    print("games finished with the page after the way out, of", GAMES, ":", dict(sorted(Counter(n for _, _, n in played).items())))
    print(f"way out for {sum(f is not None for f in res.values())} of {len(bad)}; {time.time() - t0:.0f} s", flush=True)
    done = {s: ([(f[3], WORDS[f[4]])], f[5]) for s, f in res.items() if f}
    full = {s: path + next(q for g in range(GAMES) for q in [finish(n, random.Random(g), as_held)] if q is not None) for s, (path, n) in done.items()}
    with mp.Pool() as p:
        real = dict(zip(full, p.map(proof, list(full.items()), chunksize=2)))
    for k in ("no way out", "depends"):
        mine = [s for s in bad if kind[s] == k]
        print(f"{k}: {len(mine)} positions, solved {sum(s in full for s in mine)}, proved real from a solved cube {sum(real.get(s) is not None for s in mine)}")
    n_turns = Counter(sum(len(mv.split()) for _, mv in done[s][0]) for s in done if kind[s] == "no way out")
    print("turns in the way out of the 'no way out' ones:", dict(sorted(n_turns.items())))
    print("most used ways out:", Counter(" | ".join(mv for _, mv in done[s][0] if mv) for s in done if kind[s] == "no way out").most_common(12))
    for s in [s for s in bad if s not in full][:20]:
        print("   NOT SOLVED:", W.show(s))
    json.dump([[W.show(s), 8 - bin(s & W.UP).count("1"), kind[s], done[s][0] if s in done else None, full.get(s, [])[len(done[s][0]):] if s in done else None]
               for s in bad], open(OUT, "w"), indent=0)
    json.dump([list(map(int, real[s])) for s in bad if real.get(s) is not None], open(OUT + ".cubes", "w"))
    print(f"{time.time() - t0:.0f} s")
