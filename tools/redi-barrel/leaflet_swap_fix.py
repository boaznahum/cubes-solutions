"""Two edges of the last layer look swapped: a way out by colours alone (side RIGHT), and what it does to the pieces.

    python3 tools/redi-barrel/leaflet_swap_fix.py
"""
import collections
from leaflet_solve import COLOUR, CORNERS, LAST, P, UP, at, flat_end, kind, place, run, start
from leaflet_two_swapped import TOP, exchange, look, reach, twin, views
from model import COLUMN, EDGES, effect

for s in ("3 1 2 1i 2i 3i", "3i 1 2 1i 2i 3"): print(s, "->", effect(s))
FIX = next(s for s in ("3 1 2 1i 2i 3i", "3i 1 2 1i 2i 3") if set(effect(s).split(">")) == {"UF", "UL", "DR"})
print("the fix:", FIX)


def colours(st):
    """Every place of both layers and of the middle has the correct colour, and the middle has middle edges."""
    top = lambda s: all(c for c, _ in look(s, "right"))
    mid = all(COLOUR[at(s, P["FR"])] == COLOUR[at(s, P["UFR"])] and kind(at(s, P["FR"])) == "long edge" for s in views(st))
    return top(st) and top(run("flip", st)) and mid


def wrong(s): return [not c for c, _ in look(s, "right")]                               # front, left, back, right: y brings the left to the front


if __name__ == "__main__":
    for name, st0 in [("one colour exchanged: " + c, twin(c)) for c in COLUMN.values()] + [("nothing exchanged, aimed at the other side", None)]:
        if st0 is None: continue
        n = collections.Counter()
        for st in reach(st0):
            w = wrong(st)
            if sum(w) != 2: continue
            near = w[0] != w[2]
            todo = [st] if near else [run(q, v) for v in views(st) for q in LAST]
            ways = [r for s in todo for v in views(s) if wrong(v)[:2] == [True, True] and sum(wrong(v)) == 2 for r in [run(FIX, v)] if colours(r)]
            fits = lambda s: all(f for _, f in look(s, "right")) and all(f for _, f in look(run("flip", s), "right"))
            n["neighbours" if near else "opposite", "colours correct: " + str(bool(ways)), "pieces all in their own way: " + str(any(map(fits, ways)))] += 1
        print(name, dict(n))
