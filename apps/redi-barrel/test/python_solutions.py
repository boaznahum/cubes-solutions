"""The answers of the guide's own solver, for test/solve.mjs to compare: python3 test/python_solutions.py FIRST HOWMANY > FILE (one JSON a line).

Each: the barrel before, all that a reader sees of it, and what tools/redi-barrel/solve_by_page.py does, in its order: ["case", name] or
["do", turns]. Also a row of random turns and the barrel after them, for the model itself."""
import json, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "tools/redi-barrel"))
import solve_by_page as S
M = S.M
SEEN = ["UFR", "UFL", "UBR", "UBL", "DFR", "DFL", "DBR", "DBL", "UF", "UR", "UB", "UL", "DF", "DR", "DB", "DL", "FR", "FL", "BR", "BL"]


def name(v):                                                 # the app's names of the places: UD, FB, RL
    return "".join("" if not v[i] else p if v[i] > 0 else m for i, p, m in ((1, "U", "D"), (2, "F", "B"), (0, "R", "L")))


class Met:                                                   # r.met[case] += 1 comes into the one list, between the turns
    def __init__(s, log): s.log = log
    def __getitem__(s, k): return 0
    def __setitem__(s, k, v): s.log.append(["case", k])


class Log(list):
    def append(s, x): super().append(x if isinstance(x, list) else ["do", x])


def how(st): return {name(p): [list(row) for row in r] for p, r in st.items()}


def look(r):
    flat = lambda w: None if r.shape(w) == "long edge" else r.flat_end_looks(w)
    return {w: [r.shape(w), r.colour(w), flat(w)] for w in SEEN}


if __name__ == "__main__":
    for seed in range(int(sys.argv[1]), int(sys.argv[1]) + int(sys.argv[2])):
        rnd = random.Random(f"app {seed}")
        st = S.scramble(rnd)
        r = S.Reader(st); r.log = Log(); r.met = Met(r.log)
        out = {"seed": seed, "start": how(st), "look": look(r)}
        S.first_end(r); r.do("flip"); S.long_edges(r); S.last_end(r)
        assert M.solved(r._st)
        row = " ".join(rnd.choice(["1", "2", "3", "4", "1i", "2i", "3i", "4i", "y", "flip"]) for _ in range(25))
        print(json.dumps({**out, "log": r.log, "turns": r.turns, "row": row, "after": how(M.run(row, st))}))
