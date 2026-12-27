"""Solves every Polaris, from the guide's model.py. Only for tests: nothing on the page shows these moves, they are not the guide's method.

    python3 solver.py              # proves that it solves every position (the parts are few enough to try them all), and solves random ones
    python3 solver.py "URF ulb'"   # the moves that solve the puzzle after these

How: 1. corners and stars to their places, the shortest way, from a list of all 51840 ways they can lie; 2. each corner twisted right;
3. the leaves, one place after the other, with sequences that move only three leaves; they are found from the elevator and the round of model.py."""
import os
import random
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../guides/polaris-cube"))
from model import AXIS, CORNERS, FACE, LEAF_PLACES, OPP, ROUND, START, cname, faces_of, in_hold, leaf_sets, run  # noqa: E402

TURNS = [cname(c) + d for c in CORNERS for d in ("", "'")]
back = lambda seq: " ".join(m[:-1] if m.endswith("'") else m + "'" for m in reversed(seq.split()))  # noqa: E731
HOME = {name: place for place, name in START.items()}


def frame(s):
    """Where the corners and stars lie, however the corners are turned: for each place the piece in it."""
    return tuple(s[(c, faces_of(c)[0])].split()[1].split(".")[0] for c in CORNERS) + tuple(s[(f, f)].split()[1] for f in AXIS.values())


def frames():
    """{how corners and stars lie: the turn that brings them one step nearer to home}, for all that turns can reach."""
    first = frame(START)
    go = []                                                    # a turn as numbers: place i gets the piece of place order[i]
    for t in TURNS:
        order = [first.index(x) for x in frame(run(t))]
        go.append((TURNS[TURNS.index(t) ^ 1], order))
    way, todo = {first: None}, deque([first])
    while todo:
        x = todo.popleft()
        for undo, order in go:
            y = tuple([x[i] for i in order])
            if y not in way:
                way[y] = undo
                todo.append(y)
    return way


def threes():
    """{(three leaf places a, b, c): the shortest sequence that brings the leaf of a to b, of b to c, of c to a, and moves nothing else}"""
    out = {}
    holds = [(t, b) for t in AXIS for b in AXIS if b not in (t, OPP[t])]
    for top, bk in holds:
        for up in ("URF", "URF'"):
            for twist in ("ulb", "ulb'"):
                middle = f"{up} {twist} {back(up)} {back(twist)}"             # four leaves move, and no corner
                ring = [ROUND.replace("ulb", t) for t in ("ulb", "ulb'")]
                for seq in [*ring, *(f"{middle} {r}" for r in ring)]:
                    seq = in_hold(short(seq), top, bk)
                    s = run(seq)
                    moved = [p for p in START if s[p] != START[p]]
                    if len(moved) != 3 or any(p[0] != "leaf" for p in moved):
                        continue
                    to = {HOME[s[p]]: p for p in moved}
                    a, b, c = moved[0], to[moved[0]], to[to[moved[0]]]
                    for key, q in (((a, b, c), seq), ((c, b, a), back(seq))):
                        for k in (key, key[1:] + key[:1], key[2:] + key[:2]):
                            if k not in out or len(q.split()) < len(out[k].split()):
                                out[k] = q
    rounds = [(k, q) for k, q in out.items() if len({p[1] for p in k}) == 1]
    for _ in range(2):                                         # with the round of a corner before and after, the same three
        for key, q in list(out.items()):                       # moves work for its other places too
            for (a, b, c), r in rounds:
                if a[1] in {p[1] for p in key}:
                    to = {a: b, b: c, c: a}
                    k, new = tuple(to.get(p, p) for p in key), short(f"{back(r)} {q} {r}")
                    if k not in out or len(new.split()) < len(out[k].split()):
                        out[k] = new
    return out


def short(seq):
    """Two moves of the same corner after each other become one, or none."""
    out = []
    for m in seq.split():
        n = m.rstrip("'")
        if out and out[-1].rstrip("'") == n:
            k = (sum(2 if x.endswith("'") else 1 for x in (out.pop(), m))) % 3
            out += [n + "'"] if k == 2 else [n] if k else []
        else:
            out.append(m)
    return " ".join(out)


WAY, THREES = frames(), threes()
ORDER = [sorted(group, key=lambda p: (p[1], p[2])) for group in leaf_sets()[0]]      # the places are filled in this order, corner by corner


def ways():
    """{(place, where its leaf is now): the sequence that brings it there and moves no leaf that is at home already}: for every
    place in ORDER and every place that isn't filled yet. The last two places of a set need none: a change of its leaves is always even."""
    out = {}
    for group in ORDER:
        for i, place in enumerate(group[:-2]):
            free = set(group[i:])
            moves = [(k, q) for k, q in THREES.items() if free.issuperset(k)]
            seen, todo = {place: ""}, deque([place])
            while todo:
                x = todo.popleft()
                for (a, b, _), q in moves:
                    if b == x and a not in seen:
                        seen[a] = f"{q} {seen[x]}"
                        todo.append(a)
            assert set(seen) == free, (place, free - set(seen))
            out.update({(place, a): q for a, q in seen.items()})
    return out


WAYS = ways()


def solve(s):
    """The moves that take the state s to START."""
    out = []

    def do(seq):
        nonlocal s
        s = run(seq, s)
        out.append(seq)
    while WAY[frame(s)]:
        do(WAY[frame(s)])
    for c in CORNERS:
        while s[(c, faces_of(c)[0])] != START[(c, faces_of(c)[0])]:
            do(cname(c).lower())
    for group in ORDER:
        for place in group[:-2]:
            at = next(p for p in group if s[p] == START[place])
            if at != place:
                do(WAYS[place, at])
    assert s == START
    return short(" ".join(out))


def proof():
    """Every position that turns and twists can reach is solved: each part has been tried with all it can be."""
    assert len(WAY) == 12 * 12 * 360                           # step 1: from each of them the way leads home (each step was found from home)
    for t in TURNS:
        assert back(back(t)) == t and run(t + " " + back(t)) == START
    for (a, b, c), q in THREES.items():                        # step 3: they move these three leaves and nothing else
        s = run(q)
        assert {p: s[p] for p in START if s[p] != START[p]} == {b: START[a], c: START[b], a: START[c]}
    assert all(run(t.lower())[p] == START[p] for t in TURNS for p in START if p[0] != "leaf" and FACE.get(p[0]))      # step 2 moves no star
    return len(WAYS)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(solve(run(sys.argv[1])))
        sys.exit()
    n = proof()
    print(f"ok  all {len(WAY)} ways corners and stars can lie; all {n} ways a leaf can be away from its place; {len(THREES) // 3} sequences that move three leaves")
    r = random.Random(4)
    longest = 0
    for _ in range(60):
        mix = " ".join(r.choice(TURNS) if r.random() < .6 else r.choice(TURNS).lower() for _ in range(40))
        answer = solve(run(mix))
        assert run(f"{mix} {answer}") == START
        longest = max(longest, len(answer.split()))
    print(f"ok  60 random ones solved, the longest with {longest} moves")
