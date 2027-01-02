"""Two edges of the last layer look swapped. Boaz: does exchanging the two edges of ANY colour, bottom and top, solve it?
Tried with real moves only: recipes of the last layer, the six moves that exchange one colour (leaflet_swap_fix.py), recipes of the last layer.

    python3 tools/redi-barrel/leaflet_any_colour.py
"""
import collections
from leaflet_solve import COLOUR, LAST, P, at, kind, run
from leaflet_swap_fix import FIX, colours, wrong
from leaflet_two_swapped import look, reach, twin, views
from model import COLUMN


def more(states): return [run(q, v) for s in states for v in views(s) for q in LAST]
fits = lambda s: all(f for _, f in look(s, "right")) and all(f for _, f in look(run("flip", s), "right"))
bottom = lambda s: all(c for c, _ in look(run("flip", s), "right"))

if __name__ == "__main__":
    n = collections.Counter(); seen = 0
    for real in COLUMN.values():                                                         # the colour that was really exchanged
        for st in [s for s in reach(twin(real)) if sum(wrong(s)) == 2][::8]:
            seen += 1
            for c in COLUMN.values():                                                    # the colour that the reader exchanges
                before = [st] + more([st])
                ready = [v for s in before for v in views(s) if COLOUR[at(v, P["UFR"])] == c and COLOUR[at(v, P["UL"])] == c]
                after = [r for r in (run(FIX, v) for v in ready) if bottom(r)]; assert after
                end = [s for s in after if colours(s)] or [s for s in more(after) if colours(s)] or [s for s in more(more(after[:1])) if colours(s)]
                n["the same colour" if c == real else "another colour", "colours solved" if end else "NOT solved", "every piece in its own way" if any(map(fits, end)) else "two pairs exchanged"] += 1
    print(seen, "positions with two swapped edges, four colours each")
    for k, v in sorted(n.items()): print(v, *k, sep=" | ")
