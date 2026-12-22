"""Step 2: which extra GREEN cases (a tile goes up, none comes down) close the holes that step2_every_way.py finds? Adding a
green case can never make a circle, so the recipe stays as it is. Tries every sequence of up to 4 turns, and the longer shapes
A B X B' A', A B C X C' B' A', A B A' B' A'; keeps those that leave yellow whole; a case is a sequence with one loose tile that
goes up, the slots that must be free (one or two), and the places where another tile would be cut.
    python3 tools/bandaged-5x5/step2_more_greens.py PAGE.html [long] [mix]  # long: the 7-turn shape too; mix: blue cases (a tile
                                                # only turns; nothing goes down) as well as green ones, for the shortest list
    ... mix VISITS.json                         # weighs each way by how often real cubes met it (step2_every_way.py real)
Prints how many bad ways the green cases can close at all, then a shortest list found one after the other (and how many bad ways
are left when each is on the page). Design tool; run from anywhere."""
import itertools
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LONG, MIX = "long" in sys.argv[2:], "mix" in sys.argv[2:]
VISITS = next((os.path.abspath(a) for a in sys.argv[2:] if a.endswith(".json")), None)
sys.argv = sys.argv[:2]
import step2_every_way as W  # noqa: E402
M, T, ALL = W.M, W.R.T, W.ALL
TURNS = [a + b for a in ("r", "l", "f", "b", "d", "Rw", "Lw", "Fw", "Bw", "Dw", "R", "L", "F", "D") for b in ("", "'", "2")]
INV = [TURNS.index(t if t.endswith("2") else t[:-1] if t.endswith("'") else t + "'") for t in TURNS]
FACE = [TURNS[i].rstrip("'2").replace("w", "").upper() for i in range(len(TURNS))]
PERM = np.array([M.perm(t) for t in TURNS], dtype=np.uint8)
S_OF = {p: min(i for i, (q, _) in enumerate(M.STICKERS) if q == p) for p in M.POSITIONS}
POS = np.array([M.POSITIONS.index(p) for p, _ in M.STICKERS], dtype=np.uint8)
MOVED = np.array([[PERM[t][S_OF[p]] != S_OF[p] for p in M.POSITIONS] for t in range(len(TURNS))])      # a layer's centre turns in place
for t_ in range(len(TURNS)):                         # so ask the layer itself: moved by the turn or lying in a turning layer
    axis = {"R": (0, 1), "L": (0, -1), "F": (2, 1), "B": (2, -1), "D": (1, -1)}[FACE[t_]]
    name = TURNS[t_].rstrip("'2")
    deep = (1,) if name.islower() else (2, 1) if "w" in name else (2,)
    MOVED[t_] = [p[axis[0]] * axis[1] in deep for p in M.POSITIONS]
MINE = {tuple(t) for t in M.EDGE_TILES}
OTHER = [tuple(b) for b in M.BARS if tuple(b) not in MINE]
PAIRS = np.array([[S_OF[a], S_OF[b]] for a, b in OTHER + list(ALL)], dtype=np.uint8)              # the yellow layer's tiles, then the 40 spots
YELLOW = np.array([i for p in T.YELLOW_LAYER for i in M.PIECE_ST[p]])
HOMES = np.array([M.run(h, M.SOLVED) for h in ("", "y", "y2", "y'")])
HOMES = np.array([[list(row).index(i) for i in range(M.NS)] for row in HOMES.tolist()], dtype=np.uint8)      # where each sticker goes
CENTRE = np.array([i for i, (p, _) in enumerate(M.STICKERS) if sorted(map(abs, p)) == [0, 0, 2]])
SPOT = np.zeros((256, 256), dtype=np.uint8)
for i_, (a_, b_) in enumerate(ALL):
    SPOT[M.POSITIONS.index(a_), M.POSITIONS.index(b_)] = i_ + 1
UP = np.array([n in W.UPS for n in W.NAME])


def play(seqs):
    """{table: sequence}: for each sequence that keeps yellow, the new spot of each of the 40 (0-39), 255 = cut."""
    at = np.tile(np.arange(M.NS, dtype=np.uint8), (len(seqs), 1))
    cut = np.zeros((len(seqs), len(ALL)), bool)
    for k in range(seqs.shape[1]):
        t = seqs[:, k]
        where = POS[at[:, PAIRS]]                    # n x pairs x 2 positions
        c = MOVED[t[:, None], where[:, :, 0]] != MOVED[t[:, None], where[:, :, 1]]
        go = ~c[:, :len(OTHER)].any(1)
        seqs, at, cut, t = seqs[go], at[go], cut[go] | c[go][:, len(OTHER):], t[go]
        at = PERM[t[:, None], at]
    ok = np.zeros(len(seqs), bool)
    for h in HOMES:
        ok |= (at[:, YELLOW] == h[YELLOW]).all(1) & (at[:, CENTRE] == h[CENTRE]).all(1)
    seqs, at, cut = seqs[ok], at[ok], cut[ok]
    ends = POS[at[:, PAIRS[len(OTHER):]]]
    new = SPOT[ends[:, :, 0], ends[:, :, 1]]
    tab = np.where(cut | (new == 0), 255, new - 1).astype(np.uint8)
    return {r.tobytes(): tuple(q) for r, q in zip(tab, seqs.tolist())}


def shapes():
    n = range(len(TURNS))
    near = lambda *c: all(FACE[a] != FACE[b] for a, b in zip(c, c[1:]))  # noqa: E731
    for k in (1, 2, 3):
        yield [c for c in itertools.product(n, repeat=k) if near(*c)]
    three = [c for c in itertools.product(n, repeat=3) if near(*c)]
    yield [(a, b, x, INV[b], INV[a]) for a, b, x in three]
    yield [(a, b, INV[a], INV[b], INV[a]) for a, b in itertools.product(n, repeat=2) if near(a, b)]
    for i in range(0, len(three), 1500):
        yield [c + (x,) for c in three[i:i + 1500] for x in n if near(c[-1], x)]
    if LONG:
        for i in range(0, len(three), 1500):
            yield [c + (x, INV[c[2]], INV[c[1]], INV[c[0]]) for c in three[i:i + 1500] for x in n if near(c[-1], x)]


def greens(item):
    """[(tile's spot, free slots, needed, empty, moves)] of one table."""
    tab, q = np.frombuffer(item[0], dtype=np.uint8), item[1]
    lose = [i for i in range(40) if UP[i] and (tab[i] == 255 or not UP[tab[i]])]
    if not lose or any(tab[i] == 255 for i in range(40) if UP[i]) and len(lose) > 2 or len(lose) > 2:
        return []
    no = sum(1 << i for i in range(40) if tab[i] == 255) | sum(1 << i for i in lose)
    return [(g, tuple(lose), 1 << g, no, q) for g in range(40) if not UP[g] and tab[g] != 255 and UP[tab[g]]]


def blues(item):
    """The same for a tile that only turns: no tile in a slot may be lost, and the slots that would lose one must be free."""
    tab, q = np.frombuffer(item[0], dtype=np.uint8), item[1]
    lose = [i for i in range(40) if UP[i] and (tab[i] == 255 or not UP[tab[i]])]
    if len(lose) > 1:
        return []
    no = sum(1 << i for i in range(40) if tab[i] == 255) | sum(1 << i for i in lose)
    return [(g, tuple(lose), 1 << g, no, q) for g in range(40) if not UP[g] and tab[g] not in (255, g) and not UP[tab[g]]]


def next_ways(c):
    """{index of a way: its next ways (indices, -1: a green case fits there)} of a blue case, with its mirror; None = never fits."""
    g, lose, need, no, q = c
    out = {}
    tab = W.carry(words(q))
    for flip_it in (False, True):
        ways = FLIPPED if flip_it else HELD
        at = np.nonzero((ways & np.uint64(need) == np.uint64(need)) & (ways & np.uint64(no) == 0))[0]
        if not len(at):
            continue
        new = W.carry_all(ways[at], tab)
        k = np.searchsorted(SORTED, new)
        k[k == len(SORTED)] = 0
        to = np.where(SORTED[k] == new, SORTED_WHO[k], -1)          # the ways are closed under mirror: a mirrored way's index ...
        for a, b in zip(at, to):
            a = int(WHO[a])
            b = int(b)
            if flip_it:                              # ... is turned back here
                b = int(MIRROR_WHO[b]) if b >= 0 else -1
            out.setdefault(a, set()).add(b)
    return out


def hits(c):
    g, lose, need, no, q = c
    ok = (HELD & np.uint64(need) == np.uint64(need)) & (HELD & np.uint64(no) == 0)
    return np.unique(WHO[ok])


def words(q):
    return " ".join(TURNS[i] for i in q)


if __name__ == "__main__":
    t0 = time.time()
    with mp.Pool() as p:
        left = [sum(c) for c in itertools.combinations(W.LEFT, 4)]
        states = np.concatenate(p.map(W.no_green, [left[i::200] for i in range(200)], chunksize=1))
        todo = sorted(set(p.map(W.canon, map(int, states), chunksize=500)))
        graph = {s: n for s, n, _ in p.map(W.after, todo, chunksize=50)}
        table = {}
        for part in p.imap(play, (np.array(s, dtype=np.uint8) for s in shapes()), chunksize=1):
            for k, q in part.items():
                if k not in table or len(q) < len(table[k]):
                    table[k] = q
    print(len(table), f"different sequences keep yellow; {time.time() - t0:.0f} s", flush=True)

    def bad_with(closed):
        """The bad ways when a green case fits in the ways `closed`."""
        good, more = set(closed), True
        while more:
            new = {s for s, n in graph.items() if s not in good and n and all(x in good or x not in graph for x in n)}
            good |= new
            more = bool(new)
        return set(graph) - good

    bad = sorted(bad_with(()))
    HELD = np.array([W.move(s, to) for s in todo for to in W.HOLD.values()], dtype=np.uint64)
    WHO = np.repeat(np.arange(len(todo)), len(W.HOLD))
    cases = [c for item in table.items() for c in greens(item)]
    with mp.Pool() as p:
        fit = p.map(hits, cases, chunksize=100)
    best = {}
    for c, h in zip(cases, fit):
        key = h.tobytes()
        if len(h) and (key not in best or len(c[4]) < len(best[key][0][4])):
            best[key] = (c, frozenset(todo[i] for i in h))
    print(len(cases), "green cases,", len(best), f"different; {time.time() - t0:.0f} s")
    mirror_of = {}
    flip = str.maketrans({"R": "L", "L": "R"})
    name_flip = lambda n: " ".join(x[0].translate(flip) + (x[1] + str(6 - int(x[2]))) for x in n.split())  # noqa: E731
    bits = [W.bit(name_flip(n)) for n in W.NAME]
    for s in todo:
        mirror_of[s] = W.canon(sum(bits[i] for i in range(40) if s >> i & 1))
    pool = [(c, h | {mirror_of[s] for s in h}) for c, h in best.values()]
    can = set().union(*(h for _, h in pool))
    rest = bad_with(can)
    print(f"bad ways {len(bad)}; with every green case there is: {len(rest)} left {[8 - bin(s & W.UP).count('1') for s in sorted(rest)][:20]}")
    if MIX:
        FLIPPED = np.zeros_like(HELD)
        for i in range(40):
            FLIPPED[(HELD >> np.uint64(i)) & np.uint64(1) == 1] |= np.uint64(bits[i])
        order = np.argsort(HELD)
        SORTED, SORTED_WHO = HELD[order], WHO[order]
        num = {s: i for i, s in enumerate(todo)}
        MIRROR_WHO = np.array([num[mirror_of[s]] for s in todo])
        turnable = {}
        for item in table.items():
            for c in blues(item):
                if len(c[4]) <= 5:
                    turnable.setdefault((c[2], c[3]), []).append(c)
        blue = [c for v in turnable.values() for c in v]
        with mp.Pool() as p:
            steps = p.map(next_ways, blue, chunksize=50)
        seen = {}
        for c, n in zip(blue, steps):
            if n:
                key = tuple(sorted((a, tuple(sorted(b))) for a, b in n.items()))
                if key not in seen or len(c[4]) < len(seen[key][0][4]):
                    seen[key] = (c, n)
        print(f"{len(blue)} blue cases, {len(seen)} different; {time.time() - t0:.0f} s", flush=True)
        old_blue, old_grey = {}, {}
        for i, s in enumerate(todo):
            for d, colour in ((old_blue, "blue"), (old_grey, "grey")):
                out = set()
                for name, col, need, no, moves in W.CASES:
                    if col == colour:
                        for to in W.HOLD.values():
                            x = W.move(s, to)
                            if x & need == need and not x & no:
                                out.add(num.get(W.canon(W.move(x, W.CARRY[moves])), -1))
                if out:
                    d[i] = out
        N = len(todo)

        def left_with(shut, more_blue):
            good = {-1} | shut
            nxt = {}
            for i in range(N):
                if i in good:
                    continue
                b = set(old_blue.get(i, ()))
                for d in more_blue:
                    b |= d.get(i, set())
                nxt[i] = b or old_grey.get(i, set())
            again = True
            while again:
                new = {i for i, v in nxt.items() if v and v <= good}
                good |= new
                for i in new:
                    del nxt[i]
                again = bool(new)
            return nxt

        def risk(shut, more_blue):
            bad_ones = left_with(shut, more_blue)
            return sum(SEEN.get(i, 0) for i in bad_ones), len(bad_ones)

        def grade(a):
            shut, more_blue, (kind, i) = a
            return risk(shut | GREENS[i][1], more_blue) if kind == "green" else risk(shut, more_blue + [BLUES[i][1]])

        def tell(c):
            kind, i = c
            c = (GREENS if kind == "green" else BLUES)[i][0]
            return f"{kind}: tile {W.NAME[c[0]]}, free {' and '.join(W.NAME[j] for j in c[1]) or '-'}: {words(c[4])}"

        SEEN = {num[s]: k for s, k in json.load(open(VISITS)) if s in num} if VISITS else {}
        GREENS = [(c, frozenset(num[s] for s in h)) for c, h in pool if len(c[4]) <= 5]
        BLUES = [x for x in seen.values() if len(x[0][4]) <= 5]
        print("bad now (met by real games, ways):", risk(frozenset(), []), "of", sum(SEEN.values()), "|", len(GREENS), "green,", len(BLUES), "blue to choose from")
        globals().update(grade=grade, left_with=left_with, risk=risk)
        beam = [((0, 0), [], frozenset(), [])]
        for step in range(4):
            jobs, who = [], []
            for _, names_, shut, more_blue in beam:
                worst = left_with(shut, more_blue)
                score = lambda h: -sum(SEEN.get(i, 0) + 0.02 for i in h if i in worst)  # noqa: E731
                g = sorted(range(len(GREENS)), key=lambda i: score(GREENS[i][1]))[:120]
                b = sorted(range(len(BLUES)), key=lambda i: score(BLUES[i][1]))[:250]
                for c in [("green", i) for i in g] + [("blue", i) for i in b]:
                    jobs.append((shut, more_blue, c))
                    who.append((names_, c))
            with mp.Pool() as p:
                res = p.map(grade, jobs, chunksize=10)
            rank = sorted(range(len(jobs)), key=lambda k: (res[k][0], res[k][1], sum(len((GREENS if x[0] == "green" else BLUES)[x[1]][0][4]) for x in who[k][0] + [who[k][1]])))
            beam, had = [], set()
            for k in rank:
                key = frozenset(who[k][0] + [who[k][1]])
                if res[k] in had or len(beam) == 8:
                    continue
                had.add(res[k])
                shut, more_blue, (kind, i) = jobs[k]
                beam.append((res[k], who[k][0] + [who[k][1]], shut | GREENS[i][1] if kind == "green" else shut, more_blue + [BLUES[i][1]] if kind == "blue" else more_blue))
            print(f"with {step + 1} more ({time.time() - t0:.0f} s):")
            for x in beam[:4]:
                print("  ", x[0], " + ".join(map(tell, x[1])), flush=True)
        sys.exit()
    closed, now = set(), set(bad)
    for step in range(12):
        if not now - rest:
            break
        order = sorted(pool, key=lambda x: (-len(x[1] & now), len(x[0][4])))[:60]
        tried = [(len(bad_with(closed | h)), len(c[4]), c, h) for c, h in order]
        n, _, c, h = min(tried, key=lambda x: (x[0], x[1]))
        closed |= h
        now = bad_with(closed)
        print(f"  + tile {W.NAME[c[0]]}, free {' and '.join(W.NAME[i] for i in c[1])}: {words(c[4])}  -> bad left {n}  ({time.time() - t0:.0f} s)", flush=True)
