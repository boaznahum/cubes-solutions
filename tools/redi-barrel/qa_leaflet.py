"""The method of the maker's leaflet ("the new", #325), its claims on the QA's own engine.   python3 tools/redi-barrel/qa_leaflet.py"""
import collections, itertools
import numpy as np
import qa_engine as qa
RIGHT, LEFT = "corner right of the edge", "corner left of the edge"                     # as you look at that layer while it is up, from outside
Y = np.array([[0,0,1],[0,1,0],[-1,0,0]]); FLIP = np.diag([-1,-1,1])
top = [p for p in qa.EDGES if p[1] == 1]
colour_at = lambda x, z: qa.COLUMN[(x, z)]
def whole(b, m): b.m = {p: m @ r for p, r in b.m.items()}
def sides(place):
    """The colours of the two corners beside an end place of a barrel held as at home: (left one, right one), for who looks at the edge with that end up."""
    x, y, z = place; c = [(a, d) for a, d in qa.COLUMN if a * x + d * z == 1]
    left = next(k for k in c if np.cross((x, 0, z), (k[0], 0, k[1]))[1] * y < 0); right = next(k for k in c if k != left)
    return colour_at(*left), colour_at(*right)
def last(b, want):
    """The four edges at the top: how many have a wrong colour for this side, and how many don't lie flat."""
    wrong = notflat = 0
    for p in b.m:
        if 0 in p and p[1] and b.at(p)[1] == 1:
            l, r = sides(b.at(p)); wrong += qa.home_colour(p) != (r if want == RIGHT else l); notflat += (b.m[p] @ (0, p[1], 0))[1] != 1
    return wrong, notflat
b = qa.Barrel(); home = {w: last(b, w) for w in (RIGHT, LEFT)}; print("the solved barrel of the photos:", home)
solved_is = RIGHT if home[RIGHT] == (0, 0) else LEFT; other = LEFT if solved_is == RIGHT else RIGHT

# 1. the recipes
for name, s, n in [("first layer, from the right", "1 2i 1i 2", 3), ("first layer, from the left", "2i 1 2 1i", 3), ("middle 1", "2 1 2i 1i", 3), ("middle 2", "1i 2i 1 2", 3), ("last 1", "1i 2 1 2i", 3), ("last 2", "2 1i 2i 1", 3), ("one corner", "1 2i 1i 2i 1 2i 1i 2i", 0)]:
    b = qa.Barrel().do(s); mv = b.moved(); assert len(mv) == n, s; assert n == 0 or not b.turned()
    print(f"ok  {name:28} {s:26}", {str(k): str(v) for k, v in mv.items()} if n else f"turns only {b.turned()}")

# 2. where an end edge can lie flat: every place that it can come to
def places(p):
    seen = {p: 1}; b0 = [(p, np.eye(3, dtype=int))]; out = set(); done = set()
    while b0:
        at, m = b0.pop(); key = (at, m.tobytes())
        if key in done: continue
        done.add(key)
        if at[1] and (m @ (0, p[1], 0))[1] == at[1]: out.add(at)
        for c in qa.CORNER.values():
            if np.dot(at, c) >= 2: r = qa.cw(c); b0.append((tuple(int(i) for i in r @ np.array(at)), r @ m))
    return out, len({k[0] for k in done}), len(done)
ok = collections.defaultdict(set)
for p in qa.EDGES:
    if p[1]:
        out, n, states = places(p); assert n == states == 12
        for q in out: ok[q].add(p)
print("ok  each end edge has one way to lie in each of the 12 places; flat in", sorted({len(places(p)[0]) for p in qa.EDGES if p[1]}), "end places")
for w in (RIGHT, LEFT):                                                                # which edge fits flat in each place, for a barrel made wholly to this side
    fit = {}
    for q in (e for e in qa.EDGES if e[1]):
        l, r = sides(q); fit[q] = [p for p in ok[q] if qa.home_colour(p) == (r if w == RIGHT else l)]
    assert all(len(v) == 1 for v in fit.values()) and len({v[0] for v in fit.values()}) == 8, (w, fit)
    perm = {p[0]: q for q, p in fit.items()}; seen = set(); odd = 0
    for s in perm:
        n = 0
        while s not in seen: seen.add(s); s = perm[s]; n += 1
        odd += max(n - 1, 0)
    print(f"ok  all edges to the side '{w}': every place has exactly one edge that fits flat; {'can' if odd % 2 == 0 else 'CAN NOT'} be reached (an {'even' if odd % 2 == 0 else 'odd'} exchange)")

# 3. the last layer: all 12 arrangements that the two recipes can make, for a correct first layer and for one with the two edges of a colour exchanged
def all_last(make):
    todo, seen = [make], {}
    while todo:
        b = todo.pop(); k = tuple(sorted((p, b.at(p)) for p in b.m if p[1] and 0 in p))
        if k in seen: continue
        seen[k] = b
        for t in range(4):
            n = qa.Barrel(); n.m = dict(b.m)
            for _ in range(t): whole(n, Y)
            n.do("1i 2 1 2i")
            for _ in range(-t % 4): whole(n, Y)
            todo.append(n)
    return list(seen.values())
def exchanged():
    b = qa.Barrel()
    for w in "2 1i 2i 1 1i flip 2i 4i 2 4 4 flip".split(): whole(b, FLIP) if w == "flip" else b.do(w)           # as tools/redi-barrel/video/cases.txt, two-wrong
    return b
for name, make in (("first layer correct", qa.Barrel()), ("first layer: two edges of one colour exchanged", exchanged())):
    l = all_last(make)
    for want, text in ((solved_is, "aimed at the side of the first layer"), (other, "aimed at the OTHER side")):
        c = collections.Counter(last(b, want) for b in l); print(f"{name}; {text}: {len(l)} arrangements;", ", ".join(f"{w} wrong and {f} not flat: {n}" for (w, f), n in sorted(c.items())))
