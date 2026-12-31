"""Computer model for the bandaged 3x3 with 2x1 tiles: a 3x3 on which 20 long tiles join the 26 pieces into 13 blocks.

The cube and the turns come from ../beginner-3x3/model.py, with other colours: white on top, blue in front, orange on the
right, red left, green at the back, yellow at the bottom. Here: which pieces are joined, which turns are blocked, the
names of the blocks (words.json), and the count of all positions.

A state is the 3x3 model's: place -> (home place, orientation). A block is named by its home; BLOCKS[name] = its pieces.
Two states with the same key() look the same: only the turn of a centre in its place is left out, which nobody sees.

Run:  python3 model.py        (some seconds; prints each check, fails loudly if one is wrong)
      python3 model.py --write    writes cube.json, the solved cube for the app, and then checks everything
"""
import importlib.util
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("beginner_3x3_model", os.path.join(HERE, "..", "beginner-3x3", "model.py"))
m3 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m3)
PIECES, SOLVED, NORMAL, FACE_OF = m3.PIECES, m3.SOLVED, m3.NORMAL, m3.FACE_OF
kind, normals, inverse, sticker = m3.kind, m3.normals, m3.inverse, m3.sticker

COLOUR = {"U": "white", "D": "yellow", "F": "blue", "B": "green", "R": "orange", "L": "red"}
TURNS = "UFRB"                                          # the sides that ever turn; the fixed block holds L and D
MOVES = [f + s for f in TURNS for s in ("", "'", "2")]

# The long tiles when solved, read from the photos of the real cube: side -> pairs of places (right, up, front).
LONG = {
    "U": [((-1, 1, z), (0, 1, z)) for z in (-1, 0, 1)] + [((1, 1, -1), (1, 1, 0))],
    "F": [((-1, 1, 1), (0, 1, 1))] + [((x, 0, 1), (x, -1, 1)) for x in (-1, 0, 1)],
    "D": [((-1, -1, 0), (0, -1, 0)), ((-1, -1, -1), (0, -1, -1)), ((1, -1, 0), (1, -1, -1))],
    "B": [((-1, y, -1), (0, y, -1)) for y in (-1, 0, 1)],
    "L": [((-1, -1, 1), (-1, 0, 1)), ((-1, -1, 0), (-1, 0, 0))],
    "R": [((1, y, -1), (1, y, 0)) for y in (-1, 0, 1)] + [((1, -1, 1), (1, 0, 1))],
}


def col(st, p, n):
    """The colour seen at place p on the side with outward direction n."""
    return COLOUR[FACE_OF[sticker(st, p, n)]]


def home_colours(p):
    return [COLOUR[FACE_OF[n]] for n in sorted(normals(p), key=lambda n: "UDFBRL".index(FACE_OF[n]))]


def _blocks():
    group = {p: {p} for p in PIECES}
    for a, b in (t for ts in LONG.values() for t in ts):
        both = group[a] | group[b]
        for p in both:
            group[p] = both
    out = {}
    for g in {frozenset(g) for g in group.values()}:
        ps = tuple(sorted(g, key=lambda p: ("corner centre edge".split().index(kind(p)), p)))     # a pair: corner first; an arm: centre first
        kinds = [kind(p) for p in ps]
        if kinds == ["corner"]:
            name = "single"
        elif kinds == ["corner", "edge"]:
            name = "-".join(home_colours(ps[0]))
        elif kinds == ["centre", "edge"]:
            name = "arm-" + home_colours(ps[0])[0]
        else:
            assert kinds == ["centre", "centre", "edge"], kinds
            name = "fixed"
        out[name] = ps
    return dict(sorted(out.items()))


BLOCKS = _blocks()
PAIRS = [b for b in BLOCKS if b.count("-") == 2]
ARMS = {f: "arm-" + COLOUR[f] for f in TURNS}
BLOCK_OF = {p: b for b, ps in BLOCKS.items() for p in ps}
SINGLE = BLOCKS["single"][0]


def name_of(block, lang="en"):
    """The block's name for a reader: "the white-blue-red pair"."""
    return WORDS["blocks"][block][lang]


WORDS = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))


# Every tile of the solved cube, 20 long and 14 square ones: (side, the places it covers).
TILES = [(f, t) for f, ts in LONG.items() for t in ts]
TILES += [(f, (p,)) for f, n in NORMAL.items() for p in PIECES if n in normals(p) and not any(f == g and p in t for g, t in TILES)]


def tiles(st):
    """The tiles as they lie now: [(colour, outward direction, places)]."""
    at, out = places(st), []
    for f, homes in TILES:
        p = at[homes[0]]
        out.append((COLOUR[f], m3.app(st[p][1], NORMAL[f]), tuple(at[h] for h in homes)))
    return out


def square(p, f):
    """The name of a square of side f, as in the 3x3 app: side, row, column, as you look at that side. On U the last row
    is at the front, on D the first one; the four others with white up."""
    x, y, z = p
    row, column = {"U": (z, x), "D": (-z, x), "F": (-y, x), "B": (-y, -x), "R": (-y, -z), "L": (-y, z)}[f]
    return f"{f}{row + 2}{column + 2}"


def cube_file():
    """cube.json: the solved cube, for the app: the colour of each square, and the two squares of each long tile."""
    colours = {square(p, f): COLOUR[f][0].upper() for f in NORMAL for p in PIECES if NORMAL[f] in normals(p)}
    long = [sorted(square(p, f) for p in t) for f, ts in LONG.items() for t in ts]
    return {"colours": dict(sorted(colours.items())), "tiles": sorted(long)}


# ---- turns ------------------------------------------------------------------------------------------------------------
class Blocked(Exception):
    pass


def places(st):
    """home place -> place now."""
    return {h: p for p, (h, _) in st.items()}


def block_places(st, block):
    at = places(st)
    return tuple(at[h] for h in BLOCKS[block])


def in_side(p, f):
    ax, s = m3.FACES[f]
    return p[ax] == s


def blockers(st, f):
    """The blocks that lie half in side f, so that it can't turn."""
    at = places(st)
    return [b for b, ps in BLOCKS.items() if len({in_side(at[h], f) for h in ps}) == 2]


def free(st):
    """The sides that can turn now."""
    return [f for f in "UDFBRL" if not blockers(st, f)]


def points_at(st, f):
    """The side that the arm of side f points at. That side can't turn."""
    centre, edge = block_places(st, ARMS[f])
    assert centre == NORMAL[f]
    return FACE_OF[tuple(e - c for e, c in zip(edge, centre))]


def move(st, mv):
    b = blockers(st, mv[0])
    if b:
        raise Blocked(f"{mv}: {', '.join(name_of(x) for x in b)}")
    return m3.move(st, mv)


def run(seq, st=None):
    """Play a sequence; Blocked is raised at a turn that the real cube refuses."""
    st = dict(SOLVED) if st is None else st
    for mv in seq.split():
        st = move(st, mv)
    return st


def possible(seq, st=None):
    try:
        run(seq, st)
    except Blocked:
        return False
    return True


# ---- what is the same position ----------------------------------------------------------------------------------------
def key(st):
    """All that can be seen: where each block lies, and how the single corner is turned."""
    at = places(st)
    return tuple(tuple(at[h] for h in ps) for ps in BLOCKS.values()) + (st[at[SINGLE]][1],)


def shape(st):
    """How the blocks lie, whichever pair is where: the places of the pairs, the arms, the single corner and its turn."""
    at = places(st)
    pair = lambda b: tuple(at[h] for h in BLOCKS[b])
    return tuple(sorted(pair(b) for b in PAIRS)), tuple(pair(b) for b in BLOCKS if b not in PAIRS), st[at[SINGLE]][1]


def order(st):
    """Which pair lies at each pair place, the places in the order of shape()."""
    return tuple(sorted(PAIRS, key=lambda b: block_places(st, b)))


def solved(st):
    return key(st) == key(SOLVED)


def shape_graph():
    """All shapes from the solved one: ({shape: number}, a state of each, {(number, move): (number, how the pairs go)}).
    how the pairs go: m[i] = the pair place in the new shape of the pair that was at place i."""
    num, states, edges = {shape(SOLVED): 0}, [dict(SOLVED)], {}
    for i, st in enumerate(states):                     # the list grows while it is read
        ps = order(st)
        for mv in MOVES:
            if blockers(st, mv[0]):
                continue
            new = m3.move(st, mv)
            k = shape(new)
            if k not in num:
                num[k] = len(num)
                states.append(new)
            now = order(new)
            edges[i, mv] = num[k], tuple(now.index(b) for b in ps)
    return num, states, edges


def count(states, edges):
    """All positions: the shapes, times the exchanges of the pairs that come back to the solved shape."""
    then = lambda a, b: tuple(b[i] for i in a)          # first a, then b
    here = tuple(range(len(PAIRS)))
    way, todo = {0: here}, [0]
    for i in todo:
        for mv in MOVES:
            j, m = edges.get((i, mv), (None, None))
            if j is not None and j not in way:
                way[j] = then(way[i], m)
                todo.append(j)
    back = lambda m: tuple(m.index(i) for i in here)
    loops = {then(then(way[i], m), back(way[j])) for (i, _), (j, m) in edges.items()} - {here}
    seen, new = {here}, [here]
    for a in new:
        for g in loops:
            b = then(a, g)
            if b not in seen:
                seen.add(b)
                new.append(b)
    return len(states), len(seen)


# ---- the sequences of the page ----------------------------------------------------------------------------------------
# (what it does, the sequence, the pairs that go round: each to the place of the next)
CHECKS = []


# ---- checks -----------------------------------------------------------------------------------------------------------
def check_blocks():
    assert sum(len(t) for t in LONG.values()) == 20 and len(BLOCKS) == 13 and len(PAIRS) == 7 and set(BLOCK_OF) == set(PIECES)
    assert sorted(b for b in BLOCKS if b not in PAIRS) == sorted(["fixed", "single", *ARMS.values()])
    assert home_colours(SINGLE) == ["white", "blue", "orange"]
    assert {COLOUR[FACE_OF[p]] for p in BLOCKS["fixed"] if kind(p) == "centre"} == {"red", "yellow"}
    for b in PAIRS:                                     # a pair has two long tiles, on the two sides that both pieces share
        c, e = BLOCKS[b]
        assert sum(set(t) == {c, e} for ts in LONG.values() for t in ts) == 2 and set(home_colours(e)) < set(home_colours(c))
    assert len(TILES) == 34 and sum(len(t) for _, t in TILES) == 54
    print(f"ok  20 long tiles, 13 blocks: 7 pairs ({', '.join(PAIRS)}), 4 arms, the fixed block, the single corner")


def check_words():
    assert set(WORDS["blocks"]) == set(BLOCKS) and all(name_of(b) == f"the {b} pair" for b in PAIRS)
    assert set(WORDS["moves"]) == set(MOVES) and all(v["side"] == COLOUR[m[0]] for m, v in WORDS["moves"].items())
    both = [v for part in ("terms", "blocks", "moves", "steps") for v in WORDS[part].values()]
    assert all(v["en"] and v["he"] for v in both + [WORDS["hold"]]) and len({v["en"] for v in WORDS["blocks"].values()}) == len(WORDS["blocks"])
    print(f"ok  words.json: all {len(BLOCKS)} blocks and all {len(MOVES)} moves have a name, English and Hebrew")


def check_cube_file():
    want, path = cube_file(), os.path.join(HERE, "cube.json")
    assert len(want["colours"]) == 54 and len({s for t in want["tiles"] for s in t}) == 40
    assert all(a[0] == b[0] and abs(int(a[1]) - int(b[1])) + abs(int(a[2]) - int(b[2])) == 1 for a, b in want["tiles"])
    if "--write" in sys.argv:
        with open(path, "w") as f:
            f.write("{\n" + ",\n".join(f'"{k}": {json.dumps(v)}' for k, v in want.items()) + "\n}\n")
    assert json.load(open(path)) == want, "cube.json says something else: python3 model.py --write"
    print("ok  cube.json: 54 squares, 20 long tiles, as in the model")


def check_blocked(states):
    """A turn is refused exactly when it would tear a long tile, seen on the tiles and not on the blocks."""
    free_, torn, arm = 0, 0, 0
    for st in states:
        at = places(st)
        long = [(at[a], at[b]) for ts in LONG.values() for a, b in ts]
        for c, n, ps in tiles(st):                      # a tile lies flat on one side, on two squares next to each other
            assert all(n in normals(p) and col(st, p, n) == c for p in ps) and (len(ps) == 1 or sum(abs(a - b) for a, b in zip(*ps)) == 1)
        for f in "UDFBRL":
            tears = any(in_side(a, f) != in_side(b, f) for a, b in long)
            assert possible(f, st) is not tears
            free_, torn = free_ + (not tears), torn + tears
        assert "D" not in free(st) and "L" not in free(st)
        for f in TURNS:
            assert points_at(st, f) not in free(st)
            arm += 1
    print(f"ok  in all {len(states)} shapes: {free_} turns possible, {torn} refused, each because of a tile; red and yellow never turn; "
          f"a side that an arm points at never turns ({arm} arms)")


def check_count(states, edges):
    shapes, exchanges = count(states, edges)
    assert (shapes, exchanges) == (440, math.factorial(7) // 2) and shapes * exchanges == 1_108_800
    print(f"ok  {shapes} shapes x {exchanges} exchanges = {shapes * exchanges:,} positions")


def check_random(n=300):
    rnd, seen = random.Random(3), set()
    for _ in range(n):
        st, played = dict(SOLVED), []
        for _ in range(30):
            mv = rnd.choice([m for m in MOVES if m[0] in free(st)])
            st = move(st, mv)
            played.append(mv)
        seen.add(key(st))
        assert solved(run(inverse(" ".join(played)), st))
    print(f"ok  {n} random scrambles of 30 turns, each played back to solved")


def check_sequences():
    for what, seq, circle in CHECKS:
        st = run(seq)
        assert shape(st) == shape(SOLVED), what
        now = {b: BLOCK_OF[block_places(st, b)[0]] for b in PAIRS}
        assert {b: c for b, c in now.items() if b != c} == {b: circle[(i + 1) % len(circle)] for i, b in enumerate(circle)}, (what, now)
        print(f"ok  {what}: {seq}")


if __name__ == "__main__":
    check_blocks()
    check_words()
    check_cube_file()
    _, STATES, EDGES = shape_graph()
    check_count(STATES, EDGES)
    check_blocked(STATES)
    check_random()
    check_sequences()
    print("all checks passed")
