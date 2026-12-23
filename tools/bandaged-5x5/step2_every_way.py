"""Step 2: does the page always finish, for EVERY way the 8 long tiles can lie on a REAL cube, not only on random cubes? (After the
watcher's cube w500:227 went in a circle, 2026-12-22.) Real = the solved cube can reach it (Boaz, 2026-12-23: "stop create fake
cubes"; a way that no scramble gives is no failure); step2_real_cubes.py tests that list itself. Reads the cases from the page's own data, as step2_robot.py does. A loose tile
can stand low, lie flat on white, lie across (row 4) or lie flat on yellow; which tile is which doesn't matter; four tiles are
always left of a centre and four right. A green case puts a tile up and takes none down, so only the ways with no green case
can go wrong: there every case of the first colour that fits is followed, whatever the reader takes.
    python3 tools/bandaged-5x5/step2_every_way.py PAGE.html               # ways with no case, ways where a circle is possible
    python3 tools/bandaged-5x5/step2_every_way.py PAGE.html what "Rw2 f Rw2"      # what a sequence does to a tile in each spot
    python3 tools/bandaged-5x5/step2_every_way.py PAGE.html starts SEED N OUT.json     # only makes N real start cubes (scramble, step 1)
    python3 tools/bandaged-5x5/step2_every_way.py PAGE.html real STARTS.json [GAMES] [VISITS.json]    # and how often real cubes end
                                     # in a bad way; VISITS: how often each way with no green case was met
    python3 tools/bandaged-5x5/step2_every_way.py PAGE.html risk VISITS.json     # how often real cubes were in a bad way (a circle possible)
    python3 tools/bandaged-5x5/step2_every_way.py PAGE.html search [N]    # and short moves (N turns, 3) that help in the bad ways
Extra cases to try, before the mode: "blue: F12 F22 <- F42 F52: Fw' d Fw" (colour: free slot <- tile: moves; then optionally
"; occupied B12 B22", "; alsofree B12 B22", "; not F42 F52"); red outlines are worked out. "drop 10" takes a case (and its mirror) out;
"10 not F44 F54 / F42 F52" adds a red outline to a case / its mirror.
Design tool; run from anywhere."""
import html
import itertools
import multiprocessing as mp
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

import numpy as np

PAGE, REST = os.path.abspath(sys.argv[1]), sys.argv[2:]
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_reds as R  # noqa: E402
M = R.M
ALL = [s for s in R.SPOTS if not (s[0][1] == 1 and abs(s[0][0]) == abs(s[0][2]) == 2)]     # row 2 of a corner column: never
NAME = [R.grid(s) for s in ALL]
BIT = {frozenset(n.split()): 1 << i for i, n in enumerate(NAME)}
UPS = {f"{f}1{c} {f}2{c}" for f in "FRBL" for c in "24"}


def bit(name):
    return BIT.get(frozenset(name.split()), 0)


UP = sum(bit(n) for n in UPS)


def carry(moves):
    """Where the moves take a tile from each spot: [bit of the new spot, or None if a turn would cut it]."""
    out = []
    for s in ALL:
        if moves and not M.legal(moves, M.SOLVED, [s]):
            out.append(None)
            continue
        loc = M.where(M.run(moves, M.SOLVED, [s])) if moves else {p: p for p in s}
        out.append(BIT.get(frozenset(R.grid((loc[s[0]], loc[s[1]])).split())))
    return out


def move(state, to):
    """The state after a carry table, or None if a tile is cut (or leaves the 40 spots)."""
    new = 0
    for i, t in enumerate(to):
        if state >> i & 1:
            if t is None:
                return None
            new |= t
    return new


HOLD = {f"{y} {d}".strip(): carry(f"{y} {d}".strip()) for y in ("", "y", "y2", "y'") for d in ("", "Dw", "Dw2", "Dw'")}
KIND = {}                                            # left or right of the centre: a tile never changes
for side, seed in (("left", "F12 F22"), ("right", "F14 F24")):
    todo = [bit(seed)]
    steps = [carry(m) for m in ("y", "Dw", "D", "r", "l", "Fw", "f", "d", "Rw", "Lw", "F")]
    while todo:
        b = todo.pop()
        if b and b not in KIND:
            KIND[b] = side
            todo += [t[b.bit_length() - 1] for t in steps if t[b.bit_length() - 1]]


def cases():
    """[(name, colour, must be there, must be empty, moves)] from the page and the command line."""
    page, out = open(PAGE, encoding="utf-8").read(), []
    for num, colour, part in re.findall(r'<h[34] id="(?:step2-)?p(\d+)" data-colour="(\w+)">(.*?)</section>', page, re.S):
        for k, tag in enumerate(re.findall(r"<img[^>]*data-[^>]*>", part)):
            d = {a: html.unescape(v) for a, v in re.findall(r'data-(\w+)="([^"]*)"', tag)}
            need = bit(d["tile"]) | bit(d.get("occupied", d["tile"]))
            no = bit(d.get("free", "")) | (bit(d["alsofree"]) if "alsofree" in d else 0) | sum(map(bit, d["red"].split(", ")))
            out.append([num + "m" * k, colour, need, no, d["moves"]])
    for a in REST:
        if a.startswith("drop "):
            out = [c for c in out if c[0].rstrip("m") not in a.split()[1:]]
        elif " not " in a and ":" not in a:
            num, spots = a.split(" not ")
            for c in out:
                if c[0].rstrip("m") == num:
                    c[3] |= bit(spots.split(" / ")[c[0].endswith("m")])
        elif "<-" in a:
            head, *more = a.split("; ")
            colour, lay, moves = head.split(": ")
            free, tile = lay.split(" <- ")
            to = carry(moves)
            need, no = bit(tile), bit(free) | sum(1 << i for i, t in enumerate(to) if t is None and 1 << i != bit(tile))
            assert bit(tile) and to[bit(tile).bit_length() - 1], a
            for m in more:
                what, spot = m.split(" ", 1)
                need, no = (need | bit(spot), no) if what == "occupied" else (need, no | bit(spot))
            out.append([a, colour, need, no, moves])
    return out


def in_all_holds(case):
    """The same case for a cube held any way: {(needed, empty)}."""
    out = set()
    for to in HOLD.values():
        back = {t: 1 << i for i, t in enumerate(to)}
        turn = lambda m: sum(back[1 << i] for i in range(len(ALL)) if m >> i & 1)  # noqa: E731
        out.add((turn(case[2]), turn(case[3])))
    return out


def no_green(chunk):
    """Every state with one of these choices of left tiles that no green case fits."""
    out = []
    for a in chunk:
        st = RIGHT[(CLASH[1] & np.uint64(a)) == 0] | np.uint64(a)
        st = st[(st & np.uint64(UP)) != np.uint64(UP)]
        for need, no in GREEN:
            st = st[((st & np.uint64(need)) != np.uint64(need)) | ((st & np.uint64(no)) != 0)]
        out.append(st)
    return np.concatenate(out)


def canon(state):
    return min(move(state, to) for to in HOLD.values())


def after(state):
    """(state, {next states, None = a green case fits there or all are up}, cases used) for the first colour that fits."""
    for colour in ("green", "blue", "grey", "black"):
        out, used = set(), set()
        for name, c, need, no, moves in CASES:
            if c != colour:
                continue
            for to in HOLD.values():
                s = move(state, to)
                if s & need == need and not s & no:
                    n = move(s, CARRY[moves])
                    assert n is not None and bin(n & UP).count("1") >= bin(s & UP).count("1"), (name, "blocked or a tile lost")
                    out.add(canon(n))
                    used.add(name)
        if out:
            return state, out, used
    return state, set(), set()


def show(state):
    return "loose: " + ", ".join(NAME[i] for i in range(len(ALL)) if state >> i & 1 and NAME[i] not in UPS) + " | free: " + ", ".join(
        n for n in sorted(UPS) if not state & bit(n))


CASES = cases()
CARRY = {c[4]: carry(c[4]) for c in CASES}
GREEN = sorted({x for c in CASES if c[1] == "green" for x in in_all_holds(c)})
LEFT, RIGHT_BITS = ([b for b, k in KIND.items() if k == side] for side in ("left", "right"))
PARTS = {1 << i: set(s) for i, s in enumerate(ALL)}
RIGHT = np.array([sum(c) for c in itertools.combinations(RIGHT_BITS, 4)], dtype=np.uint64)
CLASH = (None, np.array([sum(b for b in LEFT if any(PARTS[b] & PARTS[x] for x in c)) for c in itertools.combinations(RIGHT_BITS, 4)], dtype=np.uint64))


# ---------------------------------------------------------------- real cubes: what the solved cube can reach
OTHERS = [b for b in M.BARS if tuple(b) not in {tuple(t) for t in M.EDGE_TILES}]
SIDE = [[i for i in range(40) if KIND[1 << i] == k] for k in ("left", "right")]
SETS = list(itertools.combinations(range(20), 4))    # the places of the 4 left tiles, and of the 4 right ones
ARR = np.array(SETS)
KEY = np.full(1 << 20, -1, dtype=np.int16)
KEY[(1 << ARR).sum(1)] = np.arange(len(SETS))
SPREAD = ["y", "Dw", "D", "r", "l", "f", "b", "d"] + [f"{a} {b} {c}" for a, c in (("Fw", "Fw'"), ("Fw'", "Fw"), ("Fw2", "Fw2"), ("Rw", "Rw'"), ("Rw'", "Rw"),
          ("Rw2", "Rw2"), ("F", "F'"), ("F'", "F"), ("F2", "F2")) for b in ("r", "r'", "l", "l'", "f", "f'", "b", "b'", "d", "d'", "D", "D'", "Dw", "Dw'", "r2", "d2", "f2")] + [
    "Lw Bw' d' Bw Lw'", "Lw Dw b' Dw' Lw'", "Lw Bw r Bw' Lw'", "Lw2 Dw2 Lw Dw2 Lw2"]         # found missing by step2_real_cubes.py


def tables(tab):
    """For the 4845 places of 4 left tiles and of 4 right tiles: the place after the sequence, -1 = blocked."""
    out = []
    for side in SIDE:
        back = {b: k for k, b in enumerate(side)}
        t = np.array([back.get(int(tab[b]), 63) for b in side])[ARR]
        ok = (t < 63).all(1)
        new = np.full(len(SETS), -1, dtype=np.int16)
        new[ok] = KEY[(1 << t[ok]).sum(1)]
        out.append(new)
    return out


def row(moves):
    """The new spot of each of the 40 (0-39, 255 = cut), or None if the sequence is blocked or breaks yellow on every cube."""
    return [255 if not b else b.bit_length() - 1 for b in carry(moves)] if keeps_yellow(moves) else None


def places(states):
    """(place of the left tiles, place of the right tiles) of many states."""
    states = np.asarray(states, dtype=np.uint64)
    return [KEY[sum(((states >> np.uint64(b)) & np.uint64(1)).astype(np.int64) << k for k, b in enumerate(side))] for side in SIDE]


def state_of(i, j):
    return sum(1 << side[k] for side, c in zip(SIDE, (SETS[i], SETS[j])) for k in c)


def spread(starts, gens, seen):
    """Everything reached from the starts, marked in seen; returns the places found."""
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


def real_cubes(p):
    """(table: can the solved cube reach these places?, the places reached, the sequences used)."""
    gens = [tables(r) for r in p.map(row, SPREAD) if r]
    seen = np.zeros((len(SETS), len(SETS)), dtype=bool)
    at = spread([[int(x[0]) for x in places([UP])]], gens, seen)
    return seen, at, gens


def hard_ways(p):
    """(the ways that real cubes can have and no green case fits, one for all holds; how many real ways there are)."""
    seen, at, _ = real_cubes(p)
    left = [sum(c) for c in itertools.combinations(LEFT, 4)]
    states = np.concatenate(p.map(no_green, [left[i::200] for i in range(200)], chunksize=1))
    i, j = places(states)
    return sorted(set(p.map(canon, map(int, states[seen[i, j]]), chunksize=500))), len(at)


def start(a):
    seed, i = a
    run = R.T.Run(R.T.make("full", seed, i))
    R.T.step1(run)
    loc = M.where(run.st)
    return sum(bit(R.grid((loc[p], loc[q]))) for p, q in M.EDGE_TILES)


def real(a):
    """Random readers from one start: [(tiles down, the way) where no case fits, or None], cases played by colour."""
    s0, seed, games = a
    rng, ends, colours, met = random.Random(seed), [], Counter(), Counter()
    for _ in range(games):
        s, end = s0, None
        for _ in range(60):
            if s & UP == UP:
                break
            for colour in ("green", "blue", "grey"):
                ok = [(n, moves) for n, c, need, no, moves in CASES if c == colour for to in HOLD.values() for n in [move(s, to)]
                      if n & need == need and not n & no]
                if colour == "green" and not ok:
                    met[canon(s)] += 1
                if ok:
                    s, mv = rng.choice(ok)
                    s = move(s, CARRY[mv])
                    colours[colour] += 1
                    break
            else:
                end = ("no case", canon(s))
                break
        else:
            end = ("circle", canon(s))
        ends.append(end)
    return ends, colours, met


def carry_all(states, to):
    """move() for many states at once; 0 where a tile is cut."""
    new, cut = np.zeros_like(states), np.zeros(len(states), bool)
    for i, t in enumerate(to):
        has = (states >> np.uint64(i)) & np.uint64(1) == 1
        if t is None:
            cut |= has
        else:
            new[has] |= np.uint64(t)
    new[cut] = 0
    return new


def count_up(states):
    return sum(((states >> np.uint64(i)) & np.uint64(1)).astype(int) for i in range(len(ALL)) if UP >> i & 1)


def keeps_yellow(q):
    return bool(M.legal(q, M.SOLVED, OTHERS)) and any(R.T.yellow_ok(M.run(f"{q} {h}".strip(), M.SOLVED)) for h, _ in R.F.HOLDS)


def reach(a):
    """For one sequence: [(index of the bad way, index of the way it becomes or -1 for a good one, tiles won)]."""
    mv, to = a
    n = carry_all(HELD, to)
    ok = n != 0
    won = np.where(ok, count_up(n) - HELD_UP, -9)
    at = np.searchsorted(BAD_HELD, n)
    at[at == len(BAD_HELD)] = 0
    same = BAD_HELD[at] == n
    out = set()
    for i in np.nonzero(ok & (won >= 0))[0]:
        a, b = int(WHO[i]), int(BAD_WHO[at[i]]) if same[i] else -1
        if a != b:
            out.add((a, b, int(won[i])))
    return mv, out


def mirror(moves):
    swap = {"r": "l", "l": "r", "R": "L", "L": "R"}
    return " ".join("".join(swap.get(x, x) for x in t.rstrip("'2")) + {"": "'", "'": "", "2": "2"}[t.lstrip("RLFDUBrlfdubw")] for t in moves.split())


if __name__ == "__main__":
    if "what" in REST:
        for q in REST[REST.index("what") + 1:]:
            to = carry(q)
            print(q, "| blocked by:", ", ".join(n for n, t in zip(NAME, to) if t is None))
            print("   ", "; ".join(f"{n}{'*' * (n in UPS)} -> {NAME[t.bit_length() - 1]}{'*' * (NAME[t.bit_length() - 1] in UPS)}" for i, (n, t) in enumerate(zip(NAME, to))
                                   if t is not None and t != 1 << i and t), "| leaves the 40 spots:", ", ".join(n for n, t in zip(NAME, to) if t == 0))
        sys.exit()
    if "starts" in REST:
        seed, n, out = REST[REST.index("starts") + 1:][:3]
        with mp.Pool() as p:
            json.dump(p.map(start, [(seed, i) for i in range(int(n))], chunksize=5), open(out, "w"))
        sys.exit()
    if "real" in REST:
        more = REST[REST.index("real") + 1:]
        starts = json.load(open(more[0]))
        games = int(more[1]) if len(more) > 1 else 5
        starts = starts[:int(os.environ.get("CUBES", len(starts)))]
        with mp.Pool() as p:
            res = p.map(real, [(s, i, games) for i, s in enumerate(starts)], chunksize=20)
        ends = [e for r in res for e in r[0]]
        lost = [e for e in ends if e]
        print(f"{len(starts)} real start cubes, {games} games each: {len(lost)} of {len(ends)} not finished {dict(Counter(e[0] for e in lost))}; cases a game "
              f"{sum(sum(r[1].values()) for r in res) / len(ends):.2f}, {dict(sum((r[1] for r in res), Counter()))}")
        if len(more) > 2:
            json.dump(list(sum((r[2] for r in res), Counter()).items()), open(more[2], "w"))
        for (why, s), k in Counter(lost).most_common(6):
            print(f"   {k} times {why}:", show(s))
        sys.exit()
    print(len(ALL), "spots;", len(LEFT), "left,", len(RIGHT_BITS), "right;", len(CASES), "cases")
    with mp.Pool() as p:
        todo, n = hard_ways(p)
        print(f"real cubes: {n} ways the tiles can lie; no green case fits in {len(todo)} of them (the hold and Dw don't count)", flush=True)
        graph = {s: (n, u) for s, n, u in p.map(after, todo, chunksize=50)}
    good, more = set(), True
    while more:                                      # good: whatever the reader takes, it comes to a green case
        new = {s for s, (n, _) in graph.items() if s not in good and n and all(x in good or x not in graph for x in n)}
        good |= new
        more = bool(new)
    none = [s for s, (n, _) in graph.items() if not n]
    bad = [s for s in graph if s not in good and graph[s][0]]
    down = lambda s: 8 - bin(s & UP).count("1")  # noqa: E731
    print("no case at all:", len(none), dict(sorted(Counter(map(down, none)).items())), "(by tiles down)")
    print("a circle or a dead end is possible:", len(bad), dict(sorted(Counter(map(down, bad)).items())))
    BAD = set(none) | set(bad)
    stuck = set(none)                                # and those from which no choice at all gets out
    out, more = set(good), True
    while more:
        new = {s for s in bad if s not in out and any(x in out or x not in graph for x in graph[s][0])}
        out |= new
        more = bool(new)
    print("of these, no way out whatever is chosen:", len([s for s in BAD if s not in out]))
    for s in (sorted(none, key=down)[:3] + sorted(bad, key=down)[:3]):
        print("  ", down(s), "down |", show(s), "| cases:", sorted(graph[s][1]))
    if "risk" in REST:
        met = json.load(open(REST[REST.index("risk") + 1]))
        print("real games met", sum(k for _, k in met), "ways with no green case; of these bad:", sum(k for s, k in met if s in BAD))
    if "search" in REST:
        import time
        t0 = time.time()
        turns = [a + b for a in ("r", "l", "f", "d", "Rw", "Lw", "Fw", "Dw", "R", "L", "F", "D") for b in ("", "'", "2")]
        n = int(REST[REST.index("search") + 1]) if REST[-1] != "search" else 3
        one, SEQ = {t: carry(t) for t in turns}, {}
        layer = lambda t: t.rstrip("'2").replace("w", "")  # noqa: E731
        inv = lambda t: t if t.endswith("2") else t[:-1] if t.endswith("'") else t + "'"  # noqa: E731
        there_and_back = ((a, b, x, inv(b), inv(a)) for a, b, x in itertools.product(turns, repeat=3)) if "5" in REST else ()
        for k in [*range(1, min(n, 3) + 1)] + ["5"] * ("5" in REST):
            for c in itertools.product(turns, repeat=k) if k != "5" else there_and_back:
                if any(layer(a).lower() == layer(b).lower() for a, b in zip(c, c[1:])):
                    continue
                to = [1 << i for i in range(len(ALL))]
                for t in c:
                    to = [x and one[t][x.bit_length() - 1] for x in to]
                if any(to):
                    SEQ[" ".join(c)] = to
        with mp.Pool() as p:
            keep = p.map(keeps_yellow, list(SEQ), chunksize=200)
        SEQ = {q: t for (q, t), k in zip(SEQ.items(), keep) if k}
        print(len(SEQ), f"sequences of up to {n} turns keep yellow; {time.time() - t0:.0f} s", flush=True)
        names = sorted(BAD)
        HELD = np.array([move(s, to) for s in names for to in HOLD.values()], dtype=np.uint64)
        WHO, HELD_UP = np.repeat(np.arange(len(names)), len(HOLD)), count_up(HELD)
        order = np.argsort(HELD)
        BAD_HELD, BAD_WHO = HELD[order], WHO[order]
        with mp.Pool() as p:
            res = p.map(reach, list(SEQ.items()), chunksize=20)
        direct = defaultdict(set)
        for mv, hits in res:
            for a, b, won in hits:
                if b == -1:
                    direct[min(mv, mirror(mv))].add(a)
        left = set(range(len(names)))
        print("helped at once by some sequence:", len(set().union(*direct.values())), "of", len(names), f"; {time.time() - t0:.0f} s")
        while left and direct:
            mv, hit = max(direct.items(), key=lambda x: (len(x[1] & left), -len(x[0].split()), x[0]))
            if not hit & left:
                break
            left -= hit
            print(f"  one after the other: {mv} / {mirror(mv)}: helps in {len(hit)}, still bad {len(left)}")
        edges = defaultdict(set)
        for _, hits in res:
            for a, b, _ in hits:
                edges[a].add(b)
        free, rounds = {-1}, 0
        while True:
            new = {a for a, v in edges.items() if a not in free and v & free}
            if not new:
                break
            free |= new
            rounds += 1
            print(f"  round {rounds}: {len(new)} more get out with these sequences")
        locked = [names[i] for i in range(len(names)) if i not in free]
        print("locked for all of them:", len(locked), dict(sorted(Counter(map(down, locked)).items())), "(by tiles down)")
        for s in sorted(locked, key=down)[:6]:
            print("  ", down(s), "down |", show(s))
