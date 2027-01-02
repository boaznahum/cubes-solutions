"""Only two edges of the last layer look swapped, with the maker's leaflet (LEAFLET.md): what can be the cause, and what does the eye see?

Goes through all arrangements of the last layer (corners flat, middle done) after three first layers: a correct one, one with the wrong one
of the two edges of a colour, and a correct one while the reader aims at the other side of the corners in the last layer.

    python3 tools/redi-barrel/leaflet_two_swapped.py
"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leaflet_solve import COLOUR, FITS, LAST, UP, app, at, flat_end, place, run, start, where  # noqa: E402
from model import DOWN, EDGES, third, turn, CORNERS, dot, solved  # noqa: E402

TOP = [place(n) for n in ("UF", "UR", "UB", "UL")]


def views(st): return [run(" ".join("y" * k), st) for k in range(4)]
def look(st, side):
    """For the four places at the top: has it the colour of the corner on that side, and does the edge lie flat?"""
    out = []
    for s in views(st):
        p = at(s, place("UF"))
        out.append((COLOUR[p] == COLOUR[at(s, place("UFR" if side == "right" else "UFL"))], flat_end(s, p) == UP))
    return out


def reach(st):
    """All arrangements that the two recipes of the last layer make, from every side."""
    key = lambda s: tuple(where(s, p) for p in EDGES + CORNERS[:1])
    todo, seen = [st], {key(st)}
    for s in todo:
        for v in views(s):
            for r in [v] + [run(q, v) for q in LAST]:
                if key(r) not in seen: seen.add(key(r)); todo.append(r)
    return todo


def exchange(st, a, b):
    """Two edges of a solved barrel exchanged: each takes the place of the other, and the one way to lie there. One exchange alone is
    impossible on a real barrel (every turn moves three edges round), so always use two."""
    def way(p, q):
        todo = [(p, ((1, 0, 0), (0, 1, 0), (0, 0, 1)))]; seen = {p}
        for x, m in todo:
            if x == q: return m
            for c in CORNERS:
                if dot(c, x) == 2:
                    t = third(c); y = app(t, x)
                    if y not in seen:
                        seen.add(y); todo.append((y, tuple(tuple(sum(t[i][k] * m[k][j] for k in range(3)) for j in range(3)) for i in range(3))))
    out = dict(st); out[a], out[b] = way(a, b), way(b, a)
    return out


def twin(colour):
    """The two end edges of a colour exchanged, and two of the last layer too: possible on a real barrel."""
    a, b = [p for p in EDGES if p[1] and COLOUR[p] == colour]
    c, d = [p for p in TOP if p not in (a, b)][:2]
    return exchange(exchange(start(), a, b), c, d)


def table(title, st, side):
    n = collections.Counter()
    for s in reach(st):
        l = look(s, side); bottom = look(run("flip", s), "right")
        wrong = [k for k in range(4) if not l[k][0]]
        n[(len(wrong), sum(not f for _, f in l), sum(not f for _, f in bottom))] += 1
    print(title)
    for (w, f, b), k in sorted(n.items()): print(f"   {w} of a wrong colour, {f} not flat in the last layer, {b} not flat in the first layer: {k}")


if __name__ == "__main__":
    table("first layer correct", start(), "right")
    for c in ("red", "blue"): table(f"first layer with the wrong {c} edge", twin(c), "right")
    table("first layer correct, but the last layer aimed at the other side of the corners", start(), "left")
