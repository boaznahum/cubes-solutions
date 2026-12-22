"""Step 2 as an algorithm with no memory (Boaz, 2026-12-22: could a script that has only the document solve it?): one ordered
list; do the first picture that fits (its slots free or occupied as written, no long tile in a red outline), then start again
from the top. Which order, and which free / occupied condition per picture, always finishes, whatever fit the reader takes?
    python3 tools/bandaged-5x5/step2_one_loop.py CACHE.json slots           # which slots each picture fills, empties, moves
    python3 tools/bandaged-5x5/step2_one_loop.py CACHE.json stuck           # cubes where no picture wins a tile: what helps
    python3 tools/bandaged-5x5/step2_one_loop.py CACHE.json safe "S W L ..." ...    # these lists: every choice followed
    python3 tools/bandaged-5x5/step2_one_loop.py CACHE.json ends "S W L ..." ...    # EVERY way one or two tiles can lie, not
                                     # only those met from the start cubes: does a picture always fit, is a circle possible?
    python3 tools/bandaged-5x5/step2_one_loop.py CACHE.json "S2+ W2+ S W L ..." ...   # play these lists
    python3 tools/bandaged-5x5/step2_one_loop.py CACHE.json loops           # all orders of the pictures that win nothing, on
                                     # every cube where no picture wins: can a reader go in a circle, even with bad luck?
A name with + : only where its second slot (SECOND below) is free, so that a tile is won for sure; with - : only where it is
occupied; bare: either. In "safe" and "ends" a name can be a group, A/B/C: any of them, in no order. CUBES=100: fewer cubes, READERS=3: random readers a cube. Design tool; run from anywhere."""
import contextlib
import io
import itertools
import json
import multiprocessing as mp
import os
import random
import sys
from collections import Counter, defaultdict

CACHE, REST = os.path.abspath(sys.argv[1]), sys.argv[2:]
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_reds as R  # noqa: E402
F, M, T = R.F, R.M, R.T
SLOT = {M.tile_place(t[0]): t for t in M.EDGE_TILES}


def effect(n, k):
    """Where the moves take a tile standing in each slot: {slot: slot or None (down)} for those that change."""
    mv = F.PLACES[n][k][1]
    out = {}
    for name, (w, x) in SLOT.items():
        if M.legal(mv, M.SOLVED, [(w, x)]):
            loc = M.where(M.run(mv, M.SOLVED, [(w, x)]))
            to = next((s for s, (a, b) in SLOT.items() if (loc[w], loc[x]) == (a, b)), None)
            if to != name:
                out[name] = to
        else:
            out[name] = "blocks"
    return out


DEST = {(n, k): tuple(see[0].split()[1:]) for n, v in F.PLACES.items() for k, (see, _) in enumerate(v)}
EFFECT = {(n, k): effect(n, k) for n in F.PLACES for k in (0, 1)}
SECOND = {q: [s for s, to in e.items() if to is None and s != DEST[q]] for q, e in EFFECT.items()}     # slots that lose their tile
ACROSS = {"F": "B", "B": "F", "L": "R", "R": "L"}
for _k, _c in enumerate("LR"):                       # 1 and 2 lose nothing: + and - say if the opposite slot is free
    SECOND["S", _k] = SECOND["W", _k] = [("B", _c)]


def fits(st, free=None):
    """[(name with + or -, held cube, moves)] of every picture that fits with its red outlines clear, over all holds."""
    out = []
    for y, _ in F.HOLDS:
        for d in ("", "Dw", "Dw2", "Dw'"):
            s = M.run(f"{y} {d}".strip(), st) if y or d else st
            loc = M.where(s)
            lie = {(loc[p], loc[q]) for p, q in M.EDGE_TILES}
            for n, v in F.PLACES.items():
                for k, (see, mv) in enumerate(v):
                    if not T.holds(s, see) or lie & set(R.RED[n, k]):
                        continue
                    out.append((n + "+-"[any(SLOT[q] in lie for q in SECOND[n, k])], s, mv))
    return out


def ups(st):
    return 8 - len(T.down(st))


def play(st, order, rng, limit=80):
    pics = wasted = 0
    while ups(st) < 8:
        if pics == limit:
            return "circle", pics, wasted
        ok = fits(st)
        for name in order:
            hit = [x for x in ok if x[0] == name or x[0][:-1] == name]
            if hit:
                break
        else:
            return "stuck", pics, wasted
        n0 = ups(st)
        _, s, mv = rng.choice(hit)
        st = M.run(mv, s)
        pics += 1
        wasted += ups(st) <= n0
        assert ups(st) >= n0, name
    return "finished", pics, wasted


def job(a):
    i, st, orders = a
    return [[play(st, o.split(), random.Random(f"{i}:{r}")) for r in range(int(os.environ.get("READERS", 2)))] for o in orders]


def stuck_job(a):
    i, st = a
    rng, c = random.Random(f"z{i}"), Counter()
    for _ in range(40):
        if ups(st) == 8:
            break
        ok = fits(st)
        win = [x for x in ok if x[0] in WIN]
        if not win:
            c["stuck cubes"] += 1
            kinds = defaultdict(list)
            for n, s, mv in ok:
                kinds[n].append(any(x[0] in WIN for x in fits(M.run(mv, s))) or ups(M.run(mv, s)) > ups(st))
            for n, g in kinds.items():
                c[n, "fits"] += 1
                c[n, "all help"] += all(g)
                c[n, "some help"] += any(g)
            c["nothing helps at once"] += not any(any(g) for g in kinds.values())
        _, s, mv = rng.choice(win or ok)
        st = M.run(mv, s)
    return c


def canon(st):
    """The same cube whatever the hold and the bottom two layers' turn."""
    return min(M.run(f"{y} {d}".strip(), st) if y or d else st for y, _ in F.HOLDS for d in ("", "Dw", "Dw2", "Dw'"))


def seeds(a):
    """Cubes with no winning picture met by random readers."""
    i, st0 = a
    out = set()
    for r in range(int(os.environ.get("READERS", 1))):
        st, rng = st0, random.Random(f"s{i}:{r}")
        for _ in range(25):
            if ups(st) == 8:
                break
            ok = fits(st)
            win = [x for x in ok if x[0] in WIN]
            if not win:
                out.add(canon(st))
                if not ok:
                    break
            _, s, mv = rng.choice(win or ok)
            st = M.run(mv, s)
    return out


def expand(st):
    """{picture: next cubes, or None where a picture wins there (or the moves themselves won)}"""
    out = defaultdict(set)
    for n, s, mv in fits(st):
        a = M.run(mv, s)
        out[n].add(None if ups(a) > ups(st) or any(x[0] in WIN for x in fits(a)) else canon(a))
    return st, dict(out)


def loops(pool, cubes):
    """Every order of the pictures that win nothing, followed only where it leads from the cubes with no winning picture."""
    start = set().union(*pool.imap_unordered(seeds, list(enumerate(cubes)), chunksize=5))
    print(len(start), "cubes with no winning picture", flush=True)
    graph, orders = {}, [o for o in itertools.permutations(["L2-", "W2-", "U+", "S2-", "Y-"]) if "Y-" in o[3:]]
    pick = lambda o, st: next((graph[st][k] for k in o if k in graph[st]), set())  # noqa: E731
    reach = {o: set(start) for o in orders}
    edge = {o: set(start) for o in orders}
    for _ in range(12):
        need = set().union(*edge.values()) - set(graph)
        if len(graph) + len(need) > 3500:
            print("stopped: too many cubes", len(graph), len(need))
            break
        graph |= dict(pool.imap_unordered(expand, list(need), chunksize=2))
        for o in orders:
            edge[o] = {n for st in edge[o] for n in pick(o, st) if n} - reach[o]
            reach[o] |= edge[o]
        if not any(edge.values()):
            break
    rows = []
    for o in orders:
        known = {st for st in reach[o] if st in graph}
        def grow(rule):
            good, more = set(), True
            while more:
                new = {st for st in known - good if pick(o, st) and rule(n is None or n in good for n in pick(o, st))}
                good |= new
                more = bool(new)
            return len(known - good)
        rows.append((grow(any), grow(all), len(reach[o]), len(reach[o]) - len(known), " ".join(o)))
    rows.sort()
    print("no way out | a circle is possible | cubes met | not followed | order")
    for x in rows[:10] + rows[-2:]:
        print(*x, sep=" | ")


def follow(a):
    """One list from one cube: random readers; every cube where the list takes a picture that may win nothing."""
    i, st0, order = a
    names, met, pics, looked = order.split(), set(), 0, 0
    st, rng = st0, random.Random(f"f{i}")
    for _ in range(60):
        if ups(st) == 8:
            break
        ok = fits(st)
        at = next((j for j, n in enumerate(names) if any({x[0], x[0][:-1]} & set(n.split("/")) for x in ok)), None)
        if at is None:
            met.add(canon(st))
            break
        hit = [x for x in ok if {x[0], x[0][:-1]} & set(names[at].split("/"))]
        if any(x[0] not in WIN for x in hit):
            met.add(canon(st))
        name, s, mv = rng.choice(hit)
        n0, st = ups(st), M.run(mv, s)
        assert name not in WIN or ups(st) > n0, name
        pics += 1
        looked += at + 1
    return met, pics, looked, ups(st) == 8


def turnout(a):
    """What the list does at one cube: the next cubes that are no better, or [None] / [] (wins / no picture)."""
    st, order = a
    ok = fits(st)
    for n in order.split():
        hit = [x for x in ok if {x[0], x[0][:-1]} & set(n.split("/"))]
        if hit:
            after = [M.run(mv, s) for _, s, mv in hit]
            return st, {canon(x) if ups(x) <= ups(st) else None for x in after}
    return st, set()


def spots(st):
    loc = M.where(st)
    return frozenset((loc[p], loc[q]) for p, q in M.EDGE_TILES)


def shape(st):
    """Where the long tiles lie, the same for every hold and Dw (which tile is which doesn't matter)."""
    return min(tuple(sorted(spots(M.run(f"{y} {d}".strip(), st) if y or d else st))) for y, _ in F.HOLDS for d in ("", "Dw", "Dw2", "Dw'"))


def ends(loose):
    """One cube for every way that so many tiles can lie loose, the others up."""
    import step2_photo_cube as P
    slots = {tuple(t): n for n, t in SLOT.items()}
    free_spots = [s for s in R.SPOTS if s not in slots and not (s[0][1] == 1 and abs(s[0][0]) == abs(s[0][2]) == 2)]
    out = {}
    for low in itertools.combinations(free_spots, loose):
        if len({p for s in low for p in s}) < 2 * loose:
            continue
        for gone in itertools.combinations(slots, loose):
            lie = [s for s in slots if s not in gone] + list(low)
            if len({p for s in lie for p in s}) < 16:
                continue
            key = min(tuple(sorted(tuple(turn(p, k, d) for p in s) for s in lie)) for k in range(4) for d in range(4))
            out.setdefault(key, lie)
    names = ["blue", "blue", "green", "green", "red", "red", "orange", "orange"]
    cubes = []
    with contextlib.redirect_stdout(io.StringIO()):
        for lie in out.values():
            try:
                cubes.append(P.build([f"{R.grid(s)} {c}" for s, c in zip(lie, names)]))
            except ValueError:                       # no tile can lie so: left of centre stays left
                pass
    return cubes


def turn(p, k, d):
    """A position after k quarter turns of the whole cube, and d more of the bottom two layers."""
    for _ in range((k + (d if p[1] < 0 else 0)) % 4):
        p = (-p[2], p[1], p[0])
    return p


def fate(a):
    st, order = a
    return shape(st), {None if n is None else shape(n) for n in turnout((st, order))[1]}


def every_end(pool, order):
    for n in map(int, os.environ.get("LOOSE", "1 2").split()):
        cubes = ends(n)
        graph = dict(pool.map(fate, [(s, order) for s in cubes], chunksize=8))
        good, more = set(), True
        while more:
            new = {s for s, v in graph.items() if s not in good and v and all(x is None or x in good for x in v)}
            good |= new
            more = bool(new)
        none = [s for s, v in graph.items() if not v]
        print(f"{order}: {n} loose: {len(graph)} ways to lie, no picture {len(none)}, circle possible {len(graph) - len(good) - len(none)}", flush=True)
        for s in none[:4]:
            print("   no picture:", sorted(R.grid(x) for x in s if x not in map(tuple, SLOT.values())), "free:",
                  sorted(n for n, t in SLOT.items() if tuple(t) not in s))


def safe(pool, cubes, order):
    res = pool.map(follow, [(i, s, order) for i, s in enumerate(cubes)], chunksize=4)
    graph, todo = {}, set().union(*(x[0] for x in res))
    while todo and len(graph) < 1500:
        graph |= dict(pool.map(turnout, [(s, order) for s in todo], chunksize=2))
        todo = {n for v in graph.values() for n in v if n} - set(graph)
    good, more = set(), True
    while more:
        new = {s for s, v in graph.items() if s not in good and v and all(n is None or n in good for n in v)}
        good |= new
        more = bool(new)
    n = len(res)
    print(f"{order:46} finished {sum(x[3] for x in res)}/{n}, pictures {sum(x[1] for x in res) / n:.2f} (most {max(x[1] for x in res)}), looked through "
          f"{sum(x[2] for x in res) / n:.0f} | cubes checked {len(graph)}, no picture {sum(not v for v in graph.values())}, circle possible "
          f"{len(graph) - len(good)}{', not all followed' if todo else ''}", flush=True)


WIN = {n + "+" for n in F.PLACES if n not in "UT"} | {"S-", "W-", "L-"}          # these always win a tile
if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    if REST[0] == "slots":
        for q in EFFECT:
            print(q[0] + "RL"[q[1]], F.PLACES[q[0]][q[1]][1], "| to", DEST[q], "| loses", SECOND[q], "| all changes", EFFECT[q])
    elif REST[0] == "safe":
        with mp.Pool() as p:
            for o in REST[1:]:
                safe(p, cubes, o)
    elif REST[0] == "ends":
        with mp.Pool() as p:
            for o in REST[1:]:
                every_end(p, o)
    elif REST[0] == "loops":
        with mp.Pool() as p:
            loops(p, cubes)
    elif REST[0] == "stuck":
        with mp.Pool() as p:
            c = sum(p.map(stuck_job, list(enumerate(cubes)), chunksize=5), Counter())
        for k, v in sorted(c.items(), key=str):
            print(k, v)
    else:
        with mp.Pool() as p:
            out = p.map(job, [(i, s, REST) for i, s in enumerate(cubes)], chunksize=5)
        for j, o in enumerate(REST):
            r = [x for c in out for x in c[j]]
            print(f"{o:44} {dict(Counter(x[0] for x in r))} pictures {sum(x[1] for x in r) / len(r):.2f} most {max(x[1] for x in r)}, that win nothing "
                  f"{sum(x[2] for x in r) / len(r):.2f}")
