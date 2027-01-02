"""Solve mixed barrels by the rules of the page alone, with only what a reader sees.

    python3 tools/redi-barrel/solve_by_page.py [SCRAMBLES]      # default 5000; fails when a barrel isn't solved or a case is never met

The reader (class Reader) has no names of pieces and no homes. Of a place they see: the shape of the piece in it (corner, long edge,
end edge), its colour, and where its flat end looks. They turn corners 1 to 4, turn the barrel, and turn it over. Every rule below
is a sentence of the page; the names in CASES are its cases.
"""
import concurrent.futures, pathlib, random, re, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "guides/redi-barrel"))
import model as M

LOOKS = {(0, 1, 0): "up", (0, -1, 0): "down", (-1, 0, 0): "left", (1, 0, 0): "right", (0, 0, 1): "front", (0, 0, -1): "back"}
CASES = [
    "1 corner lies flat already", "1 corner turned", "1 edge in place already", "1 edge in the long place under it", "1 edge elsewhere, below",
    "1 edge in a wrong place of this end", "1 the other one of this colour was needed",
    "2 corner lies flat already", "2 corner turned", "2 goal front left, edge top right", "2 goal front left, edge top front",
    "2 goal front right, edge top left", "2 goal front right, edge top front", "2 no long edge at the top, one is wrong",
    "3 done already", "3 three wrong", "3 three wrong, the other way", "3 all four wrong"]
LIFT = "4i 2i 4 2"                                          # step 1
STEP2 = {("FL", "UR"): "2i 1i 2 1", ("FL", "UF"): "1i 2i 1 2", ("FR", "UL"): "1 2 1i 2i", ("FR", "UF"): "2 1 2i 1i"}
STEP3, STEP3_BACK = "2 1i 2i 1", "1i 2 1 2i"
TOP_EDGES = ["UF", "UL", "UB", "UR"]
BELOW = ["FL", "DF", "DL", "FR", "BL", "DR", "DB", "BR"]    # all edge places that aren't at the top, the nearest to the goal first


class Reader:
    def __init__(s, st): s._st, s.turns, s.met, s.log = st, 0, Counter(), []

    # what is seen
    def _piece(s, where): return M.at(s._st, M.place(where))
    def shape(s, where): return M.kind(s._piece(where))
    def colour(s, where): return M.COLOUR[s._piece(where)]
    def flat_end_looks(s, where): return LOOKS[M.flat_end(s._st, s._piece(where))]

    # what is done
    def do(s, seq):
        s._st = M.run(seq, s._st); s.log.append(seq)
        s.turns += sum(m not in ("y", "flip") for m in seq.split())


def flat_corners(r, step):
    """Turn each corner of the top until its flat end looks up."""
    for _ in range(4):
        n = 0
        while r.flat_end_looks("UFR") != "up":
            r.do("1"); n += 1
        if n == 2: r.turns -= 1                              # two turns this way are one the other way
        r.met[f"{step} corner " + ("turned" if n else "lies flat already")] += 1
        r.do("y")


def bring_to_gate(r, where):
    """Only corners of the bottom turn: the edge comes to the long place at the front left. A corner of the bottom has three places
    round it; turn one that the edge touches until the edge touches corner 4, then corner 4 until it is there."""
    colour = r.colour(where)
    rings = {"4": ("FL", "DF", "DL"), "3": ("FR", "DR", "DF"), "back right": ("BR", "DB", "DR"), "back left": ("BL", "DL", "DB")}
    hold = {"4": "", "3": "", "back right": "y y y", "back left": "y"}            # so that this corner is number 3 or 4
    number = {"4": "4", "3": "3", "back right": "3", "back left": "4"}
    path = {"FL": [], "DF": ["4"], "DL": ["4"], "FR": ["3", "4"], "DR": ["3", "4"], "BL": ["back left", "4"], "DB": ["back left", "4"],
            "BR": ["back right", "back left", "4"]}[where]
    for k, corner in enumerate(path):
        goal = ["FL"] if corner == "4" else rings[path[k + 1]]
        ring = rings[corner]; best = None
        for i in ("", "i"):                                  # the shorter way, seen before turning
            to = M.name(M.app(M.third(CORNER[corner]) if not i else M.inv(M.third(CORNER[corner])), M.place(where)))
            assert to in ring
            if to in goal and best is None: best = (i, to)
        i, where = best
        back = {"": "", "y": "y y y", "y y y": "y"}[hold[corner]]
        r.do(f"{hold[corner]} {number[corner]}{i} {back}")
        assert r.colour(where) == colour and r.shape(where) == "end edge"


CORNER = {"4": (-1, -1, 1), "3": (1, -1, 1), "back right": (1, -1, -1), "back left": (-1, -1, -1)}


def first_end(r):
    flat_corners(r, 1)
    for _ in range(4):
        # the place to fill is at the top left; its colour is that of corner 2, the next one before it, clockwise
        want = r.colour("UFL")
        in_place = lambda: r.shape("UL") == "end edge" and r.colour("UL") == want and r.flat_end_looks("UL") == "up"
        if in_place():
            r.met["1 edge in place already"] += 1
        tried = 0
        while not in_place():
            below = [w for w in BELOW if r.shape(w) == "end edge" and r.colour(w) == want]
            top = [w for w in TOP_EDGES if r.shape(w) == "end edge" and r.colour(w) == want]
            if r.shape("FL") == "end edge" and r.colour("FL") == want:
                if r.flat_end_looks("FL") == "left":
                    r.met["1 edge in the long place under it"] += 1
                    r.do(LIFT); continue
                r.met["1 the other one of this colour was needed"] += 1              # the flat end looks to the front: the other one
                below.remove("FL")
            if below:
                r.met["1 edge elsewhere, below"] += 1
                bring_to_gate(r, below[0])
            else:                                            # it is in a wrong place of this end: the same four turns take it out
                r.met["1 edge in a wrong place of this end"] += 1
                k = TOP_EDGES.index(top[0])                  # y brings the left to the front, so the place comes to the top left
                n = (TOP_EDGES.index("UL") - k) % 4
                r.do("y y y " * n + LIFT + " y" * n)
            tried += 1
            assert tried < 9, "goes round in circles"
        r.do("y")


def long_edges(r):
    flat_corners(r, 2)
    column = lambda c: next(w for w in ("FL", "FR", "BR", "BL") if r.colour("U" + w) == c)
    for _ in range(12):
        top = [w for w in TOP_EDGES if r.shape(w) == "long edge"]
        if top:
            c = r.colour(top[0])                             # hold the two corners of its colour at the front left, or at the front right
            for _ in range(4):
                here = [(g, e) for g, e in STEP2 if column(c) == g and r.shape(e) == "long edge" and r.colour(e) == c]
                if here: break
                r.do("y")
            g, e = here[0]
            side = {"FL": "left", "FR": "right"}[g]; at = {"UF": "front", "UR": "right", "UL": "left"}[e]
            r.met[f"2 goal front {side}, edge top {at}"] += 1
            r.do(STEP2[g, e])
            assert r.colour(g) == c and r.shape(g) == "long edge"
        else:
            for _ in range(4):
                if r.colour("FL") != r.colour("UFL"): break
                r.do("y")
            else: return
            r.met["2 no long edge at the top, one is wrong"] += 1
            r.do(STEP2["FL", "UR"])
    raise AssertionError("step 2 doesn't end")


def last_end(r):
    before = {"UL": "UFL", "UF": "UFR", "UR": "UBR", "UB": "UBL"}                  # each place and its corner
    right = lambda w: r.colour(w) == r.colour(before[w])
    # the colour is enough here: each colour is there once. A wrong edge may lie flat or not, a right one always does
    assert all(r.flat_end_looks(w) == "up" for w in TOP_EDGES if right(w))
    wrong = sum(not right(w) for w in TOP_EDGES)
    assert wrong in (0, 3, 4), wrong
    if wrong == 0: r.met["3 done already"] += 1
    if wrong == 4:
        r.met["3 all four wrong"] += 1; r.do(STEP3)
        assert sum(not right(w) for w in TOP_EDGES) == 3
    if wrong:
        while not right("UB"): r.do("y")
        if r.colour("UF") == r.colour(before["UR"]): r.met["3 three wrong"] += 1; r.do(STEP3)
        else: r.met["3 three wrong, the other way"] += 1; r.do(STEP3_BACK)


def solve(st):
    r = Reader(st)
    first_end(r); r.do("flip"); long_edges(r); last_end(r)
    return r


def scramble(rnd, n=40):
    st = M.start()
    for _ in range(n): st = M.turn(st, rnd.choice(M.CORNERS), rnd.choice((1, 2)))
    for _ in range(rnd.randrange(4)): st = M.run("y", st)
    return M.run("flip", st) if rnd.random() < .5 else st


def part(job):
    seed, n = job
    rnd, met, turns = random.Random(seed), Counter(), []
    for _ in range(n):
        r = solve(scramble(rnd))
        assert M.solved(r._st), r.log
        met += r.met; turns.append(r.turns)
    return met, turns


if __name__ == "__main__":
    known = {s for _, s, _ in M.CHECKS}
    assert {LIFT, STEP3, STEP3_BACK, *STEP2.values()} == known, "a recipe that model.py doesn't check"
    page = (pathlib.Path(M.__file__).parent / "index.html").read_text()
    on_page = {c for c in re.findall(r"<code[^>]*>([^<]+)</code>", page) if " " in c}
    assert on_page == known, ("the recipes of the page are not those of this program", on_page ^ known)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    met, turns = Counter(), []
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for m, t in pool.map(part, [(seed, N // 10 + (seed < N % 10)) for seed in range(10)]):
            met += m; turns += t
    for c in CASES: print(f"{met[c]:7}  {c}")
    assert set(met) == set(CASES), set(met) ^ set(CASES)
    print(N, "scrambles, all solved, every case met. Turns: mean", round(sum(turns) / N), "most", max(turns))
