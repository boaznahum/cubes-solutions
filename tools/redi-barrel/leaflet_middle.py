"""The middle layer of the leaflet's method (LEAFLET.md) as a human sees it: can a middle edge be confused with another edge?

    python3 tools/redi-barrel/leaflet_middle.py [SCRAMBLES]
"""
import collections, random, sys
from leaflet_human import first_layer
from leaflet_solve import COLOUR, CORNERS, EDGES, P, at, kind, level_top, orbit, run, start, turn


N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
for c in ("red", "blue", "yellow", "green"):
    print(c, collections.Counter(kind(p) for p in EDGES if COLOUR[p] == c))
# A middle edge seen in its place: can it come back turned another way? The side that looks out (between front and right) is followed through all places.
e = P["FR"]; print("ways a middle edge can lie in its own place:", len({f for q, f in orbit(e, (0, 1, 0)) if q == e}))
rnd, seen = random.Random(5), collections.Counter()
for _ in range(N):
    st = start()
    for _ in range(40): st = turn(st, rnd.choice(CORNERS), rnd.choice((1, 2)))
    st = level_top(run("flip", first_layer(level_top(st), True, rnd, collections.Counter())))
    false = 0
    for k in range(4):
        p = at(st, P["FR"]); false += COLOUR[p] == COLOUR[at(st, P["UFR"])] and kind(p) == "end edge"; st = run("y", st)
    seen[false] += 1
print(f"{N} scrambles, first layer done: middle places with the correct colour but the wrong kind of edge:", {k: f"{100 * v / N:.1f} %" for k, v in sorted(seen.items())})
