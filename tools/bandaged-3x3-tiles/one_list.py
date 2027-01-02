"""Step 1 with one list of the six colours for all arms, in place of a list for each arm: is there an order that always ends?

    python3 -B tools/bandaged-3x3-tiles/one_list.py

The rule is the page's: turn a free side, not the one just turned (two: the first in the order of the sides); stop where another side
is free; more than one place: the pattern is right, else the place where the arm of the turning side points at the colour that comes
first in the list. Tries all 720 lists with all 24 orders of the sides, from all 440 shapes; prints the best ones."""
import itertools
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/bandaged-3x3-tiles"))
import model as M  # noqa: E402

_, states, _ = M.shape_graph()
index = {M.shape(st): i for i, st in enumerate(states)}
GOAL = index[M.shape(M.SOLVED)]
FREE = [set(M.free(st)) for st in states]
STOPS = {}                                              # (state, side) -> [(where the arm points, state)]
for i, st in enumerate(states):
    for f in FREE[i]:
        after = [M.move(st, f + s) for s in ("", "2", "'")]
        STOPS[i, f] = [(M.points_at(q, f), index[M.shape(q)]) for q in after if len(M.free(q)) > 1]


def play(sides, arms):
    """Turns from every shape, or None when one never ends. arms: the list, or a dict with one for each side."""
    rank = {f: {g: k for k, g in enumerate(arms[f] if isinstance(arms, dict) else arms)} for f in "UFRB"}
    known = {}
    for i in range(len(states)):
        way, at = [], (i, None)
        while at not in known and at[0] != GOAL:
            if at in way:
                return None
            way.append(at)
            s, just = at
            side = next((f for f in sides if f in FREE[s] and f != just), None)
            if side is None:
                return None
            stops = STOPS[s, side]
            to = s if not stops else GOAL if any(q == GOAL for _, q in stops) else min(stops, key=lambda x: rank[side][x[0]])[1]
            at = (to, side)
        n = known.get(at, 0)
        for back, nxt in zip(reversed(way), reversed(way[1:] + [at])):
            n += nxt[0] != back[0]
            known[back] = n
        known.setdefault((i, None), 0)
    ns = [known[i, None] for i in range(len(states))]
    return sum(ns) / len(ns), max(ns)


if __name__ == "__main__":
    name = lambda x: ", ".join(M.COLOUR.get(f, {"L": "red", "D": "yellow"}.get(f)) for f in x)
    print("the page's four lists:", play(M.SIDE_ORDER, M.ARM_LIST))
    good = sorted((r, s, a) for s in itertools.permutations("UFRB") for a in itertools.permutations("UFRBLD") if (r := play(s, a)))
    print(len(good), "of", 24 * 720, "always end")
    for r, s, a in sorted(good, key=lambda x: x[0][0])[:8] + sorted(good, key=lambda x: x[0][1])[:4]:
        print(f"{r[0]:.1f} turns on average, {r[1]} at most   sides: {name(s)}   arms: {name(a)}")
