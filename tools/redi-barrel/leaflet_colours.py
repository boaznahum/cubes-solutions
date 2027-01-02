"""The maker's leaflet (LEAFLET.md) by colours alone, in every layer: the three edges of a colour all look the same, no flat and no round.

    python3 tools/redi-barrel/leaflet_colours.py [SCRAMBLES]
"""
import collections, concurrent.futures, random, sys
from leaflet_solve import COLOUR, CORNERS, EDGES, LAST, LONG, P, TO_TOP, UP, at, bottom_turns, flat_end, kind, level_top, run, start, turn, where

HOLD = ("", "y", "y y", "y y y")
ok_top = lambda s: COLOUR[at(s, P["UF"])] == COLOUR[at(s, P["UFR"])]
ok_mid = lambda s: COLOUR[at(s, P["FR"])] == COLOUR[at(s, P["UFR"])]
count = lambda s, ok: sum(ok(run(h, s)) for h in HOLD)


def first(st, rnd):
    for _ in range(4):
        corner = at(st, P["UFR"])
        while not ok_top(st):
            done = {at(run(h, st), P["UF"]) for h in HOLD if ok_top(run(h, st))}
            p = rnd.choice([p for p in EDGES if COLOUR[p] == COLOUR[corner] and p not in done])
            if where(st, p)[1] == 1:
                while where(st, p) != P["UF"]: st = run("y", st)
                st = run(TO_TOP["FR"], st)
                while at(st, P["UFR"]) != corner: st = run("y", st)
            for a, n in bottom_turns(where(st, p)): st = turn(st, a, n)
            st = run(TO_TOP["FR" if where(st, p) == P["FR"] else "FL"], st)
        st = run("y", st)
    return st


def better(st, ok, recipes, most=3):
    """The shortest way, from any side, that makes more places correct by colour."""
    now, todo = count(st, ok), [st]
    for _ in range(most):
        todo = [run(q, run(h, s)) for s in todo[:200] for h in HOLD for q in recipes]
        best = max(todo, key=lambda s: count(s, ok))
        if count(best, ok) > now: return best
    return None


def many(seed, n):
    rnd, end = random.Random(seed), collections.Counter()
    for _ in range(n):
        st = start()
        for _ in range(40): st = turn(st, rnd.choice(CORNERS), rnd.choice((1, 2)))
        st = level_top(run("flip", first(level_top(st), rnd)))
        while count(st, ok_mid) < 4: st = better(st, ok_mid, list(LONG.values())); assert st
        while count(st, ok_top) < 4 and (b := better(st, ok_top, LAST, 2)): st = b
        wrong = 4 - count(st, ok_top); assert wrong in (0, 2)
        shape = all(where(st, p)[1] == 0 if kind(p) == "long edge" else where(st, p)[1] and flat_end(st, p) == (0, where(st, p)[1], 0) for p in EDGES)
        end["two edges look swapped" if wrong else "solved" if shape else "all colours correct, but the barrel has bumps"] += 1
    return end


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    with concurrent.futures.ProcessPoolExecutor(4) as pool: end = sum(pool.map(many, range(4), [N // 4] * 4), collections.Counter())
    for k, v in end.most_common(): print(f"{100 * v / sum(end.values()):5.1f} %  {k}")
