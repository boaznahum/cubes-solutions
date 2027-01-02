"""Solve mixed barrels by the rules of the page alone, with only what a reader sees.

    python3 tools/redi-barrel/solve_by_page.py [SCRAMBLES]      # default 5000; fails when a barrel isn't solved or a case is never met

The reader (class Reader) has no names of pieces and no homes. Of a place they see: the kind of the piece in it (corner, edge, or the
eye-shaped middle edge) and its colour; of a corner also whether its flat side is on top. They don't see any difference between the two
edges of a colour (Boaz, 2 January 2027). Every rule below is a sentence of the page; the names in CASES are its cases.
"Solved" here: every place has the correct kind of piece in the correct colour. How many also have each of the two edges of a colour
in its own one of the two places is printed at the end.
"""
import concurrent.futures, pathlib, random, re, sys
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "guides/redi-barrel"))
import model as M

CASES = [
    "1 corner done already", "1 corner turned", "1 edge in place already", "1 edge in the middle layer, front right", "1 edge in the middle layer, front left",
    "1 edge lower down", "1 edge in a wrong place of this layer",
    "2 corner done already", "2 corner turned", "2 top front to front right", "2 top front to front left", "2 top left to front right, twice",
    "2 top right to front left, twice", "2 front left to front right", "2 front right to front left", "2 opposite: first to the top",
    "3 done already", "3 three wrong, front goes right", "3 three wrong, front goes left", "3 all four wrong", "3 still four wrong, once more", "3 two swapped, neighbours", "3 two swapped, opposite"]
UP = {"FR": "R L' R' L", "FL": "L' R L R'"}                  # first layer
MID = {("UF", "FR"): "L R L' R'", ("UF", "FL"): "R' L' R L", ("FL", "FR"): "R L' R' L", ("FR", "FL"): "L' R L R'"}
RIGHT, LEFT, SWAP = "L R' L' R", "R' L R L'", "D' R L R' L' D"
TOP_EDGES = ["UF", "UL", "UB", "UR"]                        # y brings each one to the place before it
COLUMNS = ["FR", "FL", "BL", "BR"]                          # the same


class Reader:
    def __init__(s, st): s._st, s.turns, s.met, s.log = st, 0, Counter(), []

    # what is seen
    def _piece(s, where): return M.at(s._st, M.place(where))
    def kind(s, where): return M.kind(s._piece(where))
    def colour(s, where): return M.COLOUR[s._piece(where)]
    def corner_done(s, where): return M.flat_end(s._st, s._piece(where)) == M.UP
    def edge(s, where, colour): return s.kind(where) == "end edge" and s.colour(where) == colour
    def middle(s, where, colour): return s.kind(where) == "long edge" and s.colour(where) == colour

    # what is done
    def do(s, seq):
        s._st = M.run(seq, s._st); s.log.append(seq)
        s.turns += sum(m not in ("y", "flip") for m in seq.split())

    def bottom(s, corner, back):
        """A corner at the bottom, which has no letter except the one at the front right."""
        s._st = M.turn(s._st, corner, 2 if back else 1); s.turns += 1


def corners(r, step):
    """Turn each corner of the top until its flat side is on top."""
    for _ in range(4):
        n = 0
        while not r.corner_done("UFR"): r.do("R"); n += 1
        if n == 2: r.turns -= 1                              # two turns this way are one the other way
        r.met[f"{step} corner " + ("turned" if n else "done already")] += 1
        r.do("y")


def bring(r, where):
    """Only corners at the bottom turn, each one that the edge touches, until the edge is in the middle layer at the front."""
    todo, seen = [(M.place(where), [])], {M.place(where)}
    for p, way in todo:
        if M.name(p) in UP: break
        for a in M.CORNERS:
            if a[1] == -1 and M.dot(a, p) == 2:
                for back in (False, True):
                    q = M.app(M.inv(M.third(a)) if back else M.third(a), p)
                    if q not in seen: seen.add(q); todo.append((q, way + [(a, back)]))
    assert len(way) <= 2
    for a, back in way: r.bottom(a, back)


def first_layer(r):
    corners(r, 1)
    for _ in range(4):
        want = r.colour("UFR")                               # the place to fill is at the top front; its colour is that of corner R
        if r.edge("UF", want): r.met["1 edge in place already"] += 1
        tried = 0
        while not r.edge("UF", want):
            tried += 1; assert tried < 5, "goes round in circles"
            here = next((w for w in UP if r.edge(w, want)), None)
            low = [w for w in ("DF", "DR", "DL", "BR", "BL", "DB") if r.edge(w, want)]
            if here:
                r.met[f"1 edge in the middle layer, front {'right' if here == 'FR' else 'left'}"] += 1; r.do(UP[here])
            elif low: r.met["1 edge lower down"] += 1; bring(r, low[0])
            else:
                r.met["1 edge in a wrong place of this layer"] += 1
                n = next(k for k, w in enumerate(TOP_EDGES) if r.edge(w, want))
                r.do("y " * n + UP["FR"] + " y" * (4 - n))
        r.do("y")


def middle_layer(r):
    corners(r, 2)
    done = lambda w: r.middle(w, r.colour("U" + w))
    for _ in range(12):
        if all(done(w) for w in COLUMNS): return
        before = sum(map(done, COLUMNS))
        top = [w for w in TOP_EDGES if r.kind(w) == "long edge"]
        if top:
            c = r.colour(top[0])
            while r.colour("UFR") != c: r.do("y")            # its place at the front right
            if r.middle("UF", c): r.met["2 top front to front right"] += 1; r.do(MID["UF", "FR"])
            elif r.middle("UL", c): r.met["2 top left to front right, twice"] += 1; r.do(MID["UF", "FR"]); r.do(MID["UF", "FR"])
            else:
                while r.colour("UFL") != c: r.do("y")        # its place at the front left
                if r.middle("UF", c): r.met["2 top front to front left"] += 1; r.do(MID["UF", "FL"])
                else:
                    assert r.middle("UR", c); r.met["2 top right to front left, twice"] += 1; r.do(MID["UF", "FL"]); r.do(MID["UF", "FL"])
            assert sum(map(done, COLUMNS)) > before
        else:
            while done("FR"): r.do("y")                      # a wrong one at the front right
            c = r.colour("FR")
            if r.colour("UFL") == c: r.met["2 front right to front left"] += 1; r.do(MID["FR", "FL"])
            elif r.colour("UBR") == c: r.do("y y y"); r.met["2 front left to front right"] += 1; r.do(MID["FL", "FR"])
            else:
                r.met["2 opposite: first to the top"] += 1; r.do(MID["UF", "FR"])
                assert r.middle("UL", c) and sum(map(done, COLUMNS)) == before
    raise AssertionError("the middle layer doesn't end")


def last_layer(r):
    corner = {"UF": "UFR", "UL": "UFL", "UB": "UBL", "UR": "UBR"}                       # each place and the corner on its right, from outside
    good = lambda w: r.colour(w) == r.colour(corner[w])
    wrong = lambda: [w for w in TOP_EDGES if not good(w)]
    if not wrong(): r.met["3 done already"] += 1
    if len(wrong()) == 4:
        r.met["3 all four wrong"] += 1; r.do(RIGHT)
        if len(wrong()) == 4: r.met["3 still four wrong, once more"] += 1; r.do(RIGHT)
        assert len(wrong()) in (2, 3)
    if len(wrong()) == 3:
        while not good("UB"): r.do("y")
        if r.colour("UF") == r.colour(corner["UR"]): r.met["3 three wrong, front goes right"] += 1; r.do(RIGHT)
        else: r.met["3 three wrong, front goes left"] += 1; r.do(LEFT)
    elif len(wrong()) == 2:
        if wrong() in (["UF", "UB"], ["UL", "UR"]):
            r.met["3 two swapped, opposite"] += 1
            while wrong() != ["UL", "UR"]: r.do("y")
            r.do(LEFT); assert wrong() == ["UF", "UL"]
        else:
            r.met["3 two swapped, neighbours"] += 1
            while wrong() != ["UF", "UL"]: r.do("y")
        r.do(SWAP)
    assert not wrong()


def solve(st):
    r = Reader(st)
    first_layer(r); r.do("flip"); middle_layer(r); last_layer(r)
    return r


def looks_solved(r):
    """Every corner straight, and in every place the correct kind of piece in the correct colour, at both ends."""
    for _ in range(2):
        for _ in range(4):
            if not (r.corner_done("UFR") and r.edge("UF", r.colour("UFR")) and r.middle("FR", r.colour("UFR")) and r.colour("DFR") == r.colour("UFR")): return False
            r._st = M.run("y", r._st)
        r._st = M.run("flip", r._st)
    return True


def scramble(rnd, n=40):
    st = M.start()
    for _ in range(n): st = M.turn(st, rnd.choice(M.CORNERS), rnd.choice((1, 2)))
    for _ in range(rnd.randrange(4)): st = M.run("y", st)
    return M.run("flip", st) if rnd.random() < .5 else st


def part(job):
    seed, n = job
    rnd, met, turns, own = random.Random(seed), Counter(), [], 0
    for _ in range(n):
        r = solve(scramble(rnd))
        assert looks_solved(r), r.log
        met += r.met; turns.append(r.turns); own += M.solved(r._st)
    return met, turns, own


if __name__ == "__main__":
    known = {s for _, s, _ in M.CHECKS}
    assert {RIGHT, LEFT, SWAP, *UP.values(), *MID.values()} == known, "a recipe that model.py doesn't check"
    page = (pathlib.Path(M.__file__).parent / "index.html").read_text()
    on_page = {c.replace("\u2019", "'") for c in re.findall(r"<code[^>]*>([^<]+)</code>", page) if " " in c}
    assert on_page == known, ("the recipes of the page are not those of this program", on_page ^ known)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    met, turns, own = Counter(), [], 0
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for m, t, o in pool.map(part, [(seed, N // 10 + (seed < N % 10)) for seed in range(10)]):
            met += m; turns += t; own += o
    for c in CASES: print(f"{met[c]:7}  {c}")
    assert set(met) == set(CASES), set(met) ^ set(CASES)
    print(N, "scrambles, all solved, every case met. Turns: mean", round(sum(turns) / N), "most", max(turns))
    print(f"In {100 * own / N:.0f} % also each of the two edges of a colour is in its own one of the two places (the model sees it; a reader, as Boaz says, doesn't)")
