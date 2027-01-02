"""Solve scrambles by the maker's leaflet alone (LEAFLET.md), nothing from our guide, and count where the leaflet says nothing.

    python3 tools/redi-barrel/leaflet_solve.py [SCRAMBLES]

pattern "right": the end edge at the front has the colour of the corner on its right (the barrel of the photos); "left": the leaflet's A.
order "round": the reader fills the places of step 2 one after the other; "best": takes any place that the leaflet can fill.
"""
import collections, concurrent.futures, os, random, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "redi-barrel"))
from model import COLOUR, CORNERS, EDGES, UP, app, at, dot, flat_end, kind, place, run, start, third, turn  # noqa: E402

P = {n: place(n) for n in "UF UR UB UL DF FR FL BR BL UFR UFL DFR DFL".split()}
FRONT = (0, 0, 1)
TO_TOP = {"FR": "1 2i 1i 2", "FL": "2i 1 2 1i"}                                          # step 2, conditions 1 and 2
LONG = {("UF", "FR"): "2 1 2i 1i", ("UF", "FL"): "1i 2i 1 2", ("FL", "FR"): "1 2i 1i 2", ("FR", "FL"): "2i 1 2 1i"}      # step 4
LAST = ("1i 2 1 2i", "2 1i 2i 1")                                                        # step 5, conditions 1 and 2


def orbit(p, f):
    seen = {(p, f)}; todo = [(p, f)]
    while todo:
        p, f = todo.pop()
        for a in CORNERS:
            if dot(a, p) == 2:
                q = (app(third(a), p), app(third(a), f))
                if q not in seen: seen.add(q); todo.append(q)
    return seen


FITS = orbit(P["UF"], UP)                                                                # (place, flat side) of an edge that can lie flat at the top front


def where(st, p): return app(st[p], p)
def level_top(st):
    for a in CORNERS:
        if a[1] == 1:
            while flat_end(st, at(st, a)) != UP: st = turn(st, a)
    return st


def needed(st, side):
    """The end edge for the top front."""
    c = COLOUR[at(st, P["UFR" if side == "right" else "UFL"])]
    hit = [p for p in EDGES if kind(p) == "end edge" and COLOUR[p] == c and (where(st, p), flat_end(st, p)) in FITS]
    assert len(hit) == 1
    return hit[0]


def bottom_turns(p):
    """The fewest turns of bottom corners that bring an edge from place p to the middle right or left: [(corner, times)]."""
    todo, seen = [(p, [])], {p}
    for q, way in todo:
        if q in (P["FR"], P["FL"]): return way
        for a in CORNERS:
            if a[1] == -1 and dot(a, q) == 2:
                for n in (1, 2):
                    r = app(third(a), q) if n == 1 else app(third(a), app(third(a), q))
                    if r not in seen: seen.add(r); todo.append((r, way + [(a, n)]))


def first_end(st, side, order, saw):
    while True:
        open_, st0 = [], st
        for k in range(4):
            p = needed(st0, side)
            if where(st0, p) != P["UF"]: open_.append((st0, p))
            st0 = run("y", st0)
        if not open_: return st
        good = [x for x in open_ if where(x[0], x[1])[1] != 1]
        st, p = (good or open_)[0] if order == "best" else open_[0]
        if where(st, p)[1] == 1:                                                         # no instruction: the edge is at the top already, in a wrong place
            saw["step 2: the edge is at the top, in a wrong place: NOT COVERED"] += 1
            while where(st, p) != P["UF"]: st = run("y", st)
            st = run(TO_TOP["FR"], st); continue                                         # a way out with the leaflet's own recipe
        here = where(st, p)
        if here not in (P["FR"], P["FL"]):
            saw["step 2: at the bottom in front (condition 3)" if here == P["DF"] else "step 2: far away, at the back or the sides: only 'turn a bottom corner'"] += 1
            for a, n in bottom_turns(here): st = turn(st, a, n)
        side_ = "FR" if where(st, p) == P["FR"] else "FL"
        assert flat_end(st, p) == FRONT                                                  # the leaflet's rule: the flat side looks at you
        saw["step 2: conditions 1 and 2"] += 1
        st = run(TO_TOP[side_], st); assert where(st, p) == P["UF"]


def long_right(st, n): return COLOUR[at(st, P[n])] == COLOUR[at(st, P["U" + n])] and kind(at(st, P[n])) == "long edge"
def done(st): return sum(long_right(run(" ".join("y" * k), st), "FR") for k in range(4))
def direct(st):
    for k in range(4):
        for (a, b), seq in LONG.items():
            p = at(st, P[a])
            if kind(p) == "long edge" and COLOUR[p] == COLOUR[at(st, P["U" + b])]: return st, seq
        st = run("y", st)


def middle(st, saw):
    while done(st) < 4:
        d = direct(st)
        if d:
            n = done(st); st = run(d[1], d[0]); assert done(st) > n; saw["step 4: one of the four pictures"] += 1; continue
        saw["step 4: none of the pictures, the note below them"] += 1
        tries = [run(seq, run(" ".join("y" * k), st)) for k in range(4) for seq in LONG.values()]
        tries = [t for t in tries if done(t) >= done(st) and direct(t)]
        assert tries, "step 4: no way out"
        st = tries[0]
    return st


def right_now(st, side): return [where(s, needed(s, side)) == P["UF"] for s in (run(" ".join("y" * k), st) for k in range(4))]


def last(st, side, saw):
    for _ in range(3):
        good = right_now(st, side)
        if all(good): return st
        if sum(good) == 1:                                                               # conditions 1 and 2: the correct one at the back
            saw["step 5: conditions 1 and 2"] += 1
            while right_now(st, side) != [False, False, True, False]: st = run("y", st)
            ways = [run(s, st) for s in LAST]; ways = [w for w in ways if all(right_now(w, side))]
            assert len(ways) == 1; st = ways[0]
        else:
            assert sum(good) == 0, good                                                  # conditions 3 and 4
            saw["step 5: conditions 3 and 4"] += 1; st = run(LAST[0], st); assert sum(right_now(st, side)) == 1
    return st


def many(side, order, n):
    rnd, scrambles = random.Random(7), collections.Counter()
    for _ in range(n):
        st, saw = start(), collections.Counter()
        for _ in range(40): st = turn(st, rnd.choice(CORNERS), rnd.choice((1, 2)))
        st = first_end(level_top(st), side, order, saw)
        st = last(middle(level_top(run("flip", st)), saw), side, saw)
        for s in (st, run("flip", st)):
            assert all(right_now(s, side)) and done(s) == 4 and all(flat_end(s, at(s, a)) == UP for a in CORNERS if a[1] == 1)
        scrambles.update(set(saw))
    return side, order, n, scrambles


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for job in [pool.submit(many, s, o, N) for s in ("right", "left") for o in ("round", "best")]:
            side, order, n, saw = job.result()
            print(f"\npattern {side}, order {order}: {n} scrambles, all solved; in how many of them each thing was met:")
            for k, v in sorted(saw.items()): print(f"  {100 * v / n:5.1f} %  {k}")
