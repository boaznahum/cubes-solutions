"""Computer model for the bandaged 3x3 with 2x1 tiles: a 3x3 on which 20 long tiles join the 26 pieces into 13 blocks.

The cube and the turns come from ../beginner-3x3/model.py, with other colours: white on top, blue in front, orange on the
right, red left, green at the back, yellow at the bottom. Here: which pieces are joined, which turns are blocked, the
names of the blocks (words.json), and the count of all positions.

A state is the 3x3 model's: place -> (home place, orientation). A block is named by its home; BLOCKS[name] = its pieces.
Two states with the same key() look the same: only the turn of a centre in its place is left out, which nobody sees.

Run:  python3 model.py        (half a minute, the checks side by side; prints each check, fails loudly if one is wrong)
      python3 model.py --write    writes cube.json, the solved cube for the app, and then checks everything
"""
import concurrent.futures
import contextlib
import importlib.util
import io
import itertools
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


# ---- the method: the sequences ----------------------------------------------------------------------------------------
SIX, SIX_BACK = "R B U R' F' U'", "U F R U' B' R'"         # the one sequence to remember, forwards and backwards


def joined(seq):
    """Two turns of the same side after each other become one: U' U is nothing, U U is U2."""
    out = []
    for mv in seq.split():
        n = m3.SUFFIX[mv[1:]]
        if out and out[-1][0] == mv[0]:
            n = (n + out.pop()[1]) % 4
        if n:
            out.append((mv[0], n))
    return " ".join(f + ("", "2", "'")[n - 1] for f, n in out)


# Each sends three pairs round and leaves all else where it was. "back" is the same backwards, the other way round.
CIRCLES = {
    "white-green": joined(f"U' {SIX} U {SIX_BACK}"),        # a turn, the six, the turn back, the six backwards
    "yellow": joined(f"R {SIX_BACK} R' {SIX}"),
    "last": f"{SIX} F R2 B' R2",
}
CIRCLES.update({k + " back": inverse(v) for k, v in list(CIRCLES.items())})
WGR, WGO, YGR, YGO, YBR, YBO, WBR = (f"{x}" for x in ("white-green-red", "white-green-orange", "yellow-green-red", "yellow-green-orange",
                                                      "yellow-blue-red", "yellow-blue-orange", "white-blue-red"))
# The layer method, steps 2 and 3 of the page since 31 December 2026 (Boaz sent http://www.multiwingspan.co.uk/puzzle.php?solution=bandaged:
# "It's much, much simpler. Can you use it?"). The reader holds orange on top, white in front, blue on the right, green on the left:
# HAND says which side of ours a letter of that hold turns. First the bottom layer, the four pairs with red, then the top layer.
HAND = {"U": "R", "F": "U", "R": "F", "L": "B"}
from_hand = lambda seq: " ".join(HAND[m[0]] + m[1:] for m in seq.split())
to_hand = lambda seq: " ".join(next(h for h, f in HAND.items() if f == m[0]) + m[1:] for m in seq.split())
LAYER = {                                               # in the letters of that hold; all from that page, "back" is ours
    "loop": "F R U F R' F2 U'",
    "back": "U2 L U' F' L' U' F",
    "front": "U F R U F' U2 R'",
    "top": "R U R' F2 L F L' U' F",
    "swap": "U L F2 R' F L' F2 R F' U'",
    "turned": "R U F R U' R2 F'",                       # the loop, with the cube held as in step 1 (white on top): it also moves the corner that the loop leaves (Boaz, 31 December)
    "straight": "F' U L F U L' U2",                     # "back" backwards: from bottom front right, where the loop doesn't come, straight home (Boaz, 1 January: "A so you need to say jump to 2.2")
}
LAYER_ORDER = (YGR, WBR, YBR, WGR)                      # the bottom layer in the order of the page; then WGO, YGO, YBO on top
# (what it does, the sequence, the places it goes round: the pair at each goes to the next; a list: several rounds at once)
CHECKS = [
    ("Layer method: the loop", from_hand(LAYER["loop"]), (WGR, WGO, YBR, YBO, YGO)),
    ("Layer method: home at the back", from_hand(LAYER["back"]), (WGR, WGO, YGR, WBR, YBO)),
    ("Layer method: home in front", from_hand(LAYER["front"]), (WGR, WBR, YBR, YGO, YBO)),
    ("Layer method: the top loop", from_hand(LAYER["top"]), (WGO, YBO, YGO)),
    ("Layer method: the last one of the bottom layer", from_hand(LAYER["swap"]), [(WGR, YGO), (WGO, YBO)]),
    ("Layer method: the loop with white on top", from_hand(LAYER["turned"]), (WBR, YGO, WGO, WGR, YBR)),
    ("Layer method: from bottom front right straight home", from_hand(LAYER["straight"]), (YBO, WBR, YGR, WGO, WGR)),
    ("Step 2: the circle of the white-green pairs", CIRCLES["white-green"], (YGR, WGO, WGR)),
    ("Step 2: the same backwards", CIRCLES["white-green back"], (YGR, WGR, WGO)),
    ("Step 3: the circle of the yellow pairs", CIRCLES["yellow"], (YBR, YGO, YBO)),
    ("Step 3: the same backwards", CIRCLES["yellow back"], (YBR, YBO, YGO)),
    ("Step 4: the last circle", CIRCLES["last"], (YGR, YBO, WBR)),
    ("Step 4: the same backwards", CIRCLES["last back"], (YGR, WBR, YBO)),
]

# The advanced way: Jaap Scherphuis's first solution (https://www.jaapsch.net/puzzles/bandage.htm), one pair at a time; his letters
# U F R L are our R U F B. The pair that goes home: {where it lies: the sequence}. A pair that is home stays there.
JAAP = {
    YGR: {WGO: "R2 B R' U' B' R' U", YGO: "R B U2 F' U' F R U' B' R2", YBO: "U' R B U F R2 B' R F'", WBR: "U' R B U R B' R2",
          WGR: "F R U' B U2 R U' B' R2 F'", YBR: "F R U' R B U R B' R F'"},
    YBR: {WGO: "U F R U F' U2 R'", YGO: "F R2 U R' F' U' R'", YBO: "R U2 F U' R' F' U'", WBR: "R U F R U' R2 F'", WGR: "F R U F R' F2 U'"},
    WGR: {WGO: "U' R B U2 F R' F' R U' B' R'", YGO: "R B U2 F' U B' U2 F U' R'", YBO: "R2 B U' B2 R' B U R'", WBR: "R U' B' R B2 U B' R2"},
    WBR: {WGO: "F R U F R' F' R U' B' R B R2 F'", YGO: "F R2 B' R' B U R' F R F' U' R' F'"},
    YGO: {WGO: "U' R B U' B' U2 F R' F'", YBO: "F R F' U2 B U B' R' U"},
}
JAAP_FIRST = {(WBR, YBO): JAAP[YGO][YBO]}                 # no sequence for this one: this brings it to yellow-green-orange first

# Step 1, the shape. Turn a free side, not the one just turned; stop where another side is free. If there is a choice, the
# arm of the turning side points at the first of its list; if two sides can be turned, the first in SIDE_ORDER.
ARM_LIST = {"U": "BRLF", "R": "BUDF", "F": "LDRU", "B": "LDRU"}
SIDE_ORDER = "FRBU"
# The page's loop since Boaz's "Yes" (31 December, late): no lists. The first free side of FIRST that isn't the one of the round before,
# quarter by quarter its own way round, until another side is free; four quarters without one: the other side. The app has the lists.
FIRST, ROUND_WAY = "FBUR", {"F": "", "B": "", "U": "", "R": "'"}
# Boaz tries another one ("it's not human. This algorithm", "like the 3 on 3 cube that start from the white"): the long white tile left, the blue
# one down, the orange one to the back; then ten shapes are left. A picture for each that isn't ready, and for each where blue or orange can't
# get there by turning the sides that spoil nothing. All these go straight to ready. Their shape is the sequence run backwards from the solved cube.
PARTS = {
    "blue": ["U F R U' R'", "U2 F U2 B' R'", "U2 B U2 R B' R F'", "U2 F' U' R U' B' R'"],
    "orange": ["F R' F'", "F R U F' U'", "U' B' R' B' R' U", "F' U F U2 B2 R' U", "F2 R' F' R2 B R2 F'", "F U' R B' R' U R' F'", "U' R B' R' B U B' R2", "F U2 B' U R B' R' U R' F'", "F2 R2 B R2 F' R U F' U'"],
    "last": ["R2 B' R2", "R B R'", "U R U' B' R'", "F R2 B R2 F'", "U' R B' R' U", "R2 B U R' U' R'", "R F' U F U' R'", "F U' R U R' F'", "U R' F R F' U'"],
}


def part_start(seq):
    """The cube on which this sequence of PARTS begins."""
    return run(" ".join(x if x.endswith("2") else x[0] if x.endswith("'") else x + "'" for x in reversed(seq.split())))


def check_parts(states):
    """From all shapes: white, then blue, then orange by turning only what spoils nothing, or one of the pictures; every sequence ends at ready."""
    arm = lambda st, f: points_at(st, f) == points_at(SOLVED, f)
    home = shape(SOLVED)

    def reach(st, sides):
        out, line = {shape(st): st}, [st]
        for x in line:
            for f in free(x):
                if f in sides:
                    new = move(x, f)
                    if shape(new) not in out:
                        out[shape(new)] = new
                        line.append(new)
        return out
    pictures = {k: {shape(part_start(q)) for q in v} for k, v in PARTS.items()}
    for v in PARTS.values():
        for q in v:
            assert shape(run(q, part_start(q))) == home, q
    every = [st for st in states.values()] if isinstance(states, dict) else list(states)
    white = [st for st in every if arm(st, "U")]
    both = [st for st in white if arm(st, "F")]
    for st in white:
        r = reach(st, "FRB")
        assert any(arm(x, "F") for x in r.values()) or r.keys() & pictures["blue"], "blue: no way and no picture"
    for st in both:
        r = reach(st, "RB")
        assert any(arm(x, "R") for x in r.values()) or r.keys() & pictures["orange"], "orange: no way and no picture"
    last = {shape(st) for st in both if arm(st, "R")}
    assert last == pictures["last"] | {home} and len(last) == 10
    print(f"ok  step 1 by parts: {len(every)} shapes, white {len(white)}, blue {len(both)}, orange {len(last)}; {sum(map(len, PARTS.values()))} pictures")

# Steps 2 and 3: two pairs go home together. The first one waits at the place of the second, the second one goes to the
# gate, then the circle takes both home. (first pair, second pair, gate, circle)
TOGETHER = {"white-green": (WGR, WGO, YGR, "white-green"), "yellow": (YGO, YBR, YBO, "yellow")}
# Where the wanted pair is: the circles that bring it on, one after the other.
TO_WAIT = {
    "white-green": {YGR: ["white-green"], WGR: ["white-green back"], YBO: ["last back", "white-green"], WBR: ["last", "white-green"],
                    YBR: ["yellow back", "last back", "white-green"], YGO: ["yellow", "last back", "white-green"]},
    "yellow": {YBO: ["yellow"], YGO: ["yellow back"], YGR: ["last", "yellow"], WBR: ["last back", "yellow"]},
}
TO_GATE = {
    "white-green": {YBO: ["last back"], WBR: ["last"], YBR: ["yellow back", "last back"], YGO: ["yellow", "last back"],
                    WGR: ["white-green", "last", "white-green back", "last back"]},     # it stands in the way of the first one
    "yellow": {YGR: ["last"], WBR: ["last back"], YGO: ["yellow", "last back", "yellow back", "last"]},
}


class Solver:
    """Follows the page, and only what it says: it asks where arms point, which sides are free, and where a pair lies."""

    def __init__(self, st):
        self.st, self.moves, self.used = dict(st), [], []

    def play(self, seq):
        self.st = run(seq, self.st)
        self.moves += seq.split()

    def home_shape(self):
        """What the reader sees: white, blue and orange are free, and all four arms point as on the solved cube."""
        return set("UFR") <= set(free(self.st)) and all(points_at(self.st, f) == points_at(SOLVED, f) for f in TURNS)

    def shape(self, begin=None):
        came = None
        for _ in range(60):
            if self.home_shape():
                return
            can = [f for f in SIDE_ORDER if f in free(self.st) and f != came] or [came]
            f, begin = begin or can[0], None
            stops = {}
            for mv in (f, f + "2", f + "'"):
                st = move(self.st, mv)
                if len(free(st)) > 1:
                    stops[points_at(st, f)] = mv
                    if Solver(st).home_shape():
                        stops = {"": mv}
                        break
            if stops:                                   # none: a dead end, back to the side that was turned before
                self.play(min(stops.items(), key=lambda s: ARM_LIST[f].find(s[0]))[1])
                self.used.append(f)
            came = f
        raise AssertionError("the shape never comes")

    def at(self, pair):
        return BLOCK_OF[block_places(self.st, pair)[0]]

    def circles(self, names):
        for n in names:
            self.play(CIRCLES[n])
            self.used.append(n)

    def together(self, step):
        first, second, gate, circle = TOGETHER[step]
        if self.at(first) == first and self.at(second) == second:
            return
        if self.at(first) != second:
            self.circles(TO_WAIT[step][self.at(first)])
        if self.at(second) != gate:
            self.circles(TO_GATE[step][self.at(second)])
        assert self.at(first) == second and self.at(second) == gate
        self.circles([circle])

    def last(self):
        if self.at(YGR) == YBO:
            self.circles(["last back"])
        elif self.at(YGR) == WBR:
            self.circles(["last"])

    def solve(self):
        self.shape()
        self.together("white-green")
        self.together("yellow")
        self.last()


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
    assert list(WORDS["steps"]) == ["shape", "white-green", "yellow", "last"] and set(CIRCLES) == {f"{c}{b}" for c in list(WORDS["steps"])[1:] for b in ("", " back")}
    assert SIX in WORDS["terms"]["the six"]["means"] and SIX_BACK in WORDS["terms"]["the six backwards"]["means"]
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
        rounds = circle if isinstance(circle, list) else [circle]
        assert {b: c for b, c in now.items() if b != c} == {b: c[(i + 1) % len(c)] for c in rounds for i, b in enumerate(c)}, (what, now)
        print(f"ok  {what}: {seq}")


def spread(ns):
    return f"{sum(ns) / len(ns):.1f} turns on average, {max(ns)} at most"


def check_shape(states):
    """Step 1 from every shape, begun with each side that is free."""
    ns, homes = [], [st for st in states if Solver(st).home_shape()]
    assert [shape(st) for st in homes] == [shape(SOLVED)], "another shape looks like the solved one"
    for st in states:
        for f in free(st):
            s = Solver(st)
            s.shape(f)
            assert shape(s.st) == shape(SOLVED)
            ns.append(len(s.moves))
    print(f"ok  Step 1: every one of {len(states)} shapes, begun with each free side: {spread(ns)}")


def check_pairs():
    """Steps 2 to 4 from every exchange of the pairs; what a step has finished stays."""
    mixed, new = {order(SOLVED): dict(SOLVED)}, [dict(SOLVED)]
    for st in new:
        for c in ("white-green", "yellow", "last"):
            st2 = run(CIRCLES[c], st)
            if order(st2) not in mixed:
                mixed[order(st2)] = st2
                new.append(st2)
    assert len(mixed) == math.factorial(7) // 2
    ns, used, per = [], [], {"Step 2": [], "Step 3": [], "Step 4": []}
    for st in new:
        s, before = Solver(st), 0
        for name, do, done in (("Step 2", lambda: s.together("white-green"), (WGR, WGO)), ("Step 3", lambda: s.together("yellow"), (WGR, WGO, YGO, YBR)),
                               ("Step 4", s.last, PAIRS)):
            do()
            assert all(s.at(p) == p for p in done), name
            per[name].append(len(s.moves) - before)
            before = len(s.moves)
        assert solved(s.st)
        ns.append(before)
        used.append(len(s.used))
    for name, n in per.items():
        print(f"ok  {name}: {spread(n)}")
    print(f"ok  Steps 2 to 4: all {len(new)} exchanges: {spread(ns)}; {sum(used) / len(used):.1f} circles on average, {max(used)} at most")


def check_whole(n=200):
    rnd, ns = random.Random(5), []
    for _ in range(n):
        st = run(" ".join(rnd.choice(list(CIRCLES.values())) for _ in range(20)))     # mixes the pairs, the turns after it the shape
        for _ in range(40):
            st = move(st, rnd.choice([m for m in MOVES if m[0] in free(st)]))
        s = Solver(st)
        s.solve()
        assert solved(s.st)
        ns.append(len(s.moves))
    print(f"ok  the whole method, one step after the other: {n} random scrambles: {spread(ns)}")


def check_jaap():
    """The advanced way: each sequence brings its pair home, keeps the shape and the pairs that are home; all exchanges are solved."""
    after, home, n = {}, [], 0
    for pair, rows in JAAP.items():
        assert set(rows) | {b for p, b in JAAP_FIRST if p == pair} == set(PAIRS) - set(home) - {pair}, pair
        for at, seq in rows.items():
            st = run(seq)
            to = {b: BLOCK_OF[block_places(st, b)[0]] for b in PAIRS}
            assert shape(st) == shape(SOLVED) and to[at] == pair and all(to[b] == b for b in home), (pair, at)
            after[seq], n = to, n + 1
        home.append(pair)
    turns = []
    for perm in itertools.permutations(PAIRS):
        if sum(a > b for a, b in itertools.combinations(perm, 2)) % 2:
            continue
        lies, k = dict(zip(PAIRS, perm)), 0
        for pair in JAAP:
            while lies[pair] != pair:
                seq = JAAP[pair].get(lies[pair]) or JAAP_FIRST[pair, lies[pair]]
                lies, k = {b: after[seq][p] for b, p in lies.items()}, k + len(seq.split())
        assert all(b == p for b, p in lies.items())
        turns.append(k)
    print(f"ok  The advanced way: {n} sequences, all {len(turns)} exchanges: {spread(turns)}")


def layer_way(lies):
    """The layer method: {pair: place} -> the names of the sequences to do, in order. A pair that is home is left alone."""
    goes = {n: dict(p for c in (c if isinstance(c, list) else [c]) for p in zip(c, c[1:] + c[:1])) for n, (_, _, c) in zip(LAYER, CHECKS)}
    lies, out = dict(lies), []

    def do(n):
        out.append(n)
        for b in lies:
            lies[b] = goes[n].get(lies[b], lies[b])
    if lies[YGR] != YGR:
        if lies[YGR] == WBR:                            # the loop doesn't reach this place
            do("straight")
        else:
            while lies[YGR] != WGO:
                do("loop")
            do("back")
    if lies[WBR] != WBR:
        while lies[WBR] != WGR:
            do("loop")
        do("front")
    while lies[YBR] != YBR:
        do("loop")
    if lies[WGR] != WGR:
        while lies[WGR] != YGO:
            do("top")
        do("swap")
    while lies[WGO] != WGO:
        do("top")
    assert all(a == b for a, b in lies.items()), lies
    return out


def check_layer():
    turns = []
    for perm in itertools.permutations(PAIRS):
        if sum(a > b for a, b in itertools.combinations(perm, 2)) % 2 == 0:
            turns.append(sum(len(LAYER[n].split()) for n in layer_way(dict(zip(PAIRS, perm)))))
    print(f"ok  The layer method: {len(LAYER)} sequences, all {len(turns)} exchanges: {spread(turns)}")


def text_of(check, *args):
    """Run one check and give back what it prints, so that checks side by side don't mix their lines."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        check(*args)
    return out.getvalue()


if __name__ == "__main__":
    check_blocks()
    check_words()
    check_cube_file()
    _, STATES, EDGES = shape_graph()
    parts = [(check_count, STATES, EDGES), (check_blocked, STATES), (check_random,), (check_sequences,), (check_shape, STATES), (check_parts, STATES), (check_pairs,),
             (check_whole,), (check_jaap,), (check_layer,)]
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for job in [pool.submit(text_of, *part) for part in parts]:
            print(job.result(), end="", flush=True)     # a check that fails raises here
    print("all checks passed")
