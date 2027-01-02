"""The answers of the guide's own solver, for test/solve.mjs to compare: python3 test/python_solutions.py FIRST HOWMANY > FILE (one JSON a line).

Each: the barrel before, all that a reader sees of it, and what tools/redi-barrel/solve_by_page.py does, in its order: ["case", name] or
["do", turns]; a corner at the bottom without a letter by the name of its place. Also a row of random turns and the barrel after them, for the model itself."""
import json, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "tools/redi-barrel"))
import solve_by_page as S
M = S.M
LOOKS = {(0, 1, 0): "up", (0, -1, 0): "down", (-1, 0, 0): "left", (1, 0, 0): "right", (0, 0, 1): "front", (0, 0, -1): "back"}
SEEN = ["UFR", "UFL", "UBR", "UBL", "DFR", "DFL", "DBR", "DBL", "UF", "UR", "UB", "UL", "DF", "DR", "DB", "DL", "FR", "FL", "BR", "BL"]


def name(v):                                                 # the app's names of the places: UD, FB, RL
    return "".join("" if not v[i] else p if v[i] > 0 else m for i, p, m in ((1, "U", "D"), (2, "F", "B"), (0, "R", "L")))


def bring(r, where, real=S.bring):
    """Of several ways that are as short, the one that begins with corner D, the only one at the bottom with a letter."""
    was, M.CORNERS = M.CORNERS, [(1, -1, 1), (1, -1, -1), (-1, -1, 1), (-1, -1, -1)]
    try: real(r, where)
    finally: M.CORNERS = was


def bottom(r, corner, back, real=S.Reader.bottom):
    r.log.append(["do", name(corner) + "'" * back]); real(r, corner, back)


S.bring, S.Reader.bottom = bring, bottom


class Met:                                                   # r.met[case] += 1 comes into the one list, between the turns
    def __init__(s, log): s.log = log
    def __getitem__(s, k): return 0
    def __setitem__(s, k, v): s.log.append(["case", k])


class Log(list):
    def append(s, x): super().append(x if isinstance(x, list) else ["do", x])


def how(st): return {name(p): [list(row) for row in r] for p, r in st.items()}


def look(r):
    kind = {"corner": "corner", "end edge": "edge", "long edge": "middle edge"}                    # model.py's names, and the app's
    flat = lambda w: LOOKS[M.flat_end(r._st, r._piece(w))] if r.kind(w) == "corner" else None
    return {w: [kind[r.kind(w)], r.colour(w), flat(w)] for w in SEEN}


if __name__ == "__main__":
    for seed in range(int(sys.argv[1]), int(sys.argv[1]) + int(sys.argv[2])):
        rnd = random.Random(f"app {seed}")
        st = S.scramble(rnd)
        r = S.Reader(st); r.log = Log(); r.met = Met(r.log)
        out = {"seed": seed, "start": how(st), "look": look(r)}
        S.first_layer(r); r.do("flip"); S.middle_layer(r); S.last_layer(r)
        assert S.looks_solved(r)
        row = " ".join(rnd.choice(["R", "L", "D", "R'", "L'", "D'", "y", "flip"]) for _ in range(25))
        print(json.dumps({**out, "log": r.log, "turns": r.turns, "row": row, "after": how(M.run(row, st))}))
