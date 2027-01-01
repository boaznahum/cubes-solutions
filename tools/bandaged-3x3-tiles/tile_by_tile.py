"""Step 1 one tile at a time, the white one first (Boaz: "first the choose the white tile first"). For each order of the visible goals:
how many turns from one goal to the next (at most, average, how many are there already), all goals before it true again at the end.
python3 -B tools/bandaged-3x3-tiles/tile_by_tile.py"""
import contextlib
import io
import itertools
with contextlib.redirect_stdout(io.StringIO()):
    import human_step1 as H
T, HOME = H.table, H.R.HOME
WHITE, BLUE, ORANGE, GREEN = "white arm to red", "blue arm to yellow", "orange arm to green", "green arm to red"
PLACE, CORNER = "corner between white, blue, orange", "corner in its place, colours right"


def legs(order):
    now, out, done = set(T), [], []
    for goal in order:
        done += goal
        want = {s for s in T if all(T[s][n] for n in done)}
        d = H.distance(want)
        out.append((max(d[s] for s in now), round(sum(d[s] for s in now) / len(now), 1), len(now), len(now & want)))
        now = want
        if now == {HOME}:
            break
    return out


if __name__ == "__main__":
    rows = {}
    for n in (2, 3, 4, 5):
        for rest in itertools.permutations([(BLUE,), (ORANGE,), (GREEN,), (PLACE,), (CORNER,), ("three sides move",)], n - 1):
            order = ((WHITE,),) + rest
            l = legs(order)
            if len(l) == n:
                rows[order] = l
    print("orders that end at ready:", len(rows))
    key = lambda r: (max(x[0] for x in r[1]), sum(x[1] for x in r[1]))
    for n in (2, 3, 4, 5):
        print(f"\n{n} goals: legs (at most, average, from how many shapes, already there)")
        for order, l in sorted((r for r in rows.items() if len(r[0]) == n), key=key)[:6]:
            print("  ", " > ".join(g[0] for g in order), l)

    # how a hand does each goal: the fewest sequences that bring every shape there (a greedy choice), "" = there already
    def ways(start, want, longest):
        found = {}
        for s in start:
            line = [(s, ())]
            for t, way in line:
                if t in want:
                    found.setdefault(way, set()).add(s)
                if len(way) < longest:
                    line += [(new, way + (m,)) for m, new in H.near[t] if not way or m[0] != way[-1][0]]
        left, out = set(start) - set(found.get((), ())), []
        while left:
            best = max(found, key=lambda w: (len(found[w] & left), -len(w), w))
            assert found[best] & left
            out.append((" ".join(best), len(found[best] & left)))
            left -= found[best]
        return out
    top = [s for s in T if H.M.block_places(H.shapes[s], "single")[0][1] == 1]
    print("\ncorner in the top layer:", len(top), "of them white can turn:", sum("U" in H.M.free(H.shapes[s]) for s in top))
    now, done = set(T), []
    for goal, longest in ((WHITE, 4), (ORANGE, 6), (BLUE, 5), (CORNER, 6)):
        done.append(goal)
        want = {s for s in T if all(T[s][n] for n in done)}
        print(goal, len(now), "->", len(want), ways(now, want, longest))
        now = want
