"""The maker's leaflet (LEAFLET.md) solved by a reader who sees what a human sees: the two edges of a colour look identical.
(leaflet_solve.py knows from the start which of the two belongs to a place.) Side RIGHT, as on the barrel of the photos.

    python3 tools/redi-barrel/leaflet_human.py [SCRAMBLES]

reader "looks at flat": takes any edge of the colour; sees only beside the place whether its flat side looks at the reader, and if not, takes the other.
reader "only colours": puts in the first edge of the colour that is found. What does the last layer look like then?
"""
import collections, concurrent.futures, random, sys
from leaflet_solve import COLOUR, CORNERS, EDGES, FRONT, LAST, P, TO_TOP, UP, at, bottom_turns, flat_end, kind, level_top, middle, run, start, turn, where
from leaflet_two_swapped import look, views

TAKE_OUT = TO_TOP["FR"]


def to_front(st, p):
    while where(st, p) != P["UF"]: st = run("y", st)
    return st


def first_layer(st, looks, rnd, saw):
    """Fills the four places one after the other; the barrel is turned so that the place to fill is at the top front."""
    for _ in range(4):
        corner = at(st, P["UFR"]); colour = COLOUR[corner]; tried = set()
        while True:
            here = at(st, P["UF"])
            if kind(here) == "end edge" and COLOUR[here] == colour and (not looks or flat_end(st, here) == UP): break
            pair = [p for p in EDGES if kind(p) == "end edge" and COLOUR[p] == colour and p not in tried]
            p = rnd.choice(pair)                                                         # they look the same: any of them
            if where(st, p) == P["UF"]:                                                  # correct colour, not flat
                saw["in its place, correct colour, but NOT FLAT: take it out"] += 1
                st = run(TAKE_OUT, st); tried.add(p); continue
            if where(st, p)[1] == 1:
                saw["in the first layer, in a wrong place: take it out"] += 1
                st = run(TAKE_OUT, to_front(st, p))
                while at(st, P["UFR"]) != corner: st = run("y", st)
            for a, n in bottom_turns(where(st, p)): st = turn(st, a, n)
            if looks and flat_end(st, p) != FRONT:
                saw["beside the place, its flat side NOT to you: take the other edge"] += 1
                tried.add(p); continue
            st = run(TO_TOP["FR" if where(st, p) == P["FR"] else "FL"], st)
        st = run("y", st)
    return st


def last_layer(st):
    """By colours alone. How many are wrong when nothing better can be reached."""
    wrong = lambda s: sum(not c for c, _ in look(s, "right"))
    for _ in range(2):
        st = min([st] + [run(q, v) for v in views(st) for q in LAST], key=wrong)
    return wrong(st), st


def many(looks, n):
    rnd, saw, end = random.Random(11), collections.Counter(), collections.Counter()
    for _ in range(n):
        st, one = start(), collections.Counter()
        for _ in range(40): st = turn(st, rnd.choice(CORNERS), rnd.choice((1, 2)))
        st = first_layer(level_top(st), looks, rnd, one)
        bad = sum(not f for _, f in look(st, "right")); assert all(c for c, _ in look(st, "right"))
        wrong, st = last_layer(middle(level_top(run("flip", st)), collections.Counter()))
        saw.update(set(one))
        end["solved" if not wrong and not bad else "two edges look swapped" if wrong == 2 else "all colours correct, but some edges not flat" if not wrong else f"{wrong} wrong"] += 1
        if looks: assert not wrong and not bad
        assert (wrong == 2) == (bad % 2 == 1)                                            # swapped: an odd number of wrong edges in the first layer
    return looks, saw, end


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for job in [pool.submit(many, k, N) for k in (True, False)]:
            looks, saw, end = job.result()
            print(f"\nreader {'looks at flat' if looks else 'only colours'}, {N} scrambles")
            for k, v in sorted(saw.items()) : print(f"  {100 * v / N:5.1f} %  first layer: {k}")
            for k, v in end.most_common(): print(f"  {100 * v / N:5.1f} %  END: {k}")
