"""Looks for facts that the page can use, and for good examples of step 1.   python3 -B tools/bandaged-3x3-tiles/facts.py

1. Which sides can be free: only those that the single corner touches?
2. Step 1 played from every shape: how often each kind of moment comes up (a choice of side, a choice of stop, a dead end), and
   short scrambles that show them all."""
import collections
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/bandaged-3x3-tiles"))
import model as m  # noqa: E402

_, STATES, _ = m.shape_graph()
most = collections.Counter()
for st in STATES:
    at = m.places(st)[m.SINGLE]
    touch = {m.FACE_OF[n] for n in m.normals(at)} & set(m.TURNS)
    assert set(m.free(st)) <= touch
    most[len(touch), len(m.free(st))] += 1
print("a free side always holds the single corner; (sides at the corner that can ever turn, free now): shapes", dict(most))


def play(st):
    """Step 1 as [(kinds of moment, side, move)], move "" for a side that is left as it was."""
    out, came = [], None
    while not m.Solver(st).home_shape():
        can = [f for f in m.SIDE_ORDER if f in m.free(st) and f != came] or [came]
        f, kinds, stops, home = can[0], set(), {}, None
        if len(can) > 1:
            kinds.add("two sides")
        if can == [came]:
            kinds.add("only the same side")
        for mv in (f, f + "2", f + "'"):
            new = m.move(st, mv)
            if len(m.free(new)) > 1:
                stops[m.points_at(new, f)] = mv
                if m.Solver(new).home_shape():
                    home = mv
        if not stops:
            kinds.add("dead end")
        elif home:
            kinds.add("home" if home == stops[min(stops, key=m.ARM_LIST[f].find)] else "home, not first in the list")
        elif len(stops) > 1:
            kinds.add("two stops")
        mv = home or (stops[min(stops, key=m.ARM_LIST[f].find)] if stops else "")
        out.append((kinds, f, mv, m.free(st)))
        if mv:
            st = m.move(st, mv)
        came = f
    return out


total = collections.Counter()
for st in STATES:
    way = play(st)
    total.update({k for ks, *_ in way for k in ks})
    for a, b in zip(way, way[1:]):
        if "dead end" in a[0]:
            total["after a dead end: " + ("the side before" if len(b[3]) == 2 else f"{len(b[3])} free")] += 1
print("shapes in which it comes up:", dict(total))
seen = []                                               # a shape is a scramble too: the way the count of shapes came to it
way_to, todo = {m.shape(m.SOLVED): []}, [(dict(m.SOLVED), [])]
for st, seq in todo:
    way = play(st)
    seen.append((len(way), len({k for ks, *_ in way for k in ks}), " ".join(seq), way))
    for mv in m.MOVES:
        if mv[0] in m.free(st) and m.shape(new := m.move(st, mv)) not in way_to:
            way_to[m.shape(new)] = seq + [mv]
            todo.append((new, seq + [mv]))
for want in ({"dead end"}, {"two stops", "two sides"}, {"home, not first in the list"}, {"dead end", "two stops", "two sides"}):
    fit = sorted((s for s in seen if want <= {k for ks, *_ in s[3] for k in ks}), key=lambda s: (s[0], len(s[2])))
    for s in fit[:3]:
        print(want, "|", s[2], "|", [("/".join(ks), f, mv, "".join(fr)) for ks, f, mv, fr in s[3]])
