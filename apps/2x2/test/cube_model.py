"""The app's cube (src/cube.js) against the guide's model.py: every move, on random rows of moves: each square shows the same colour.
    python3 test/cube_model.py [N]"""
import importlib.util, json, os, random, subprocess, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("model_2x2", os.path.join(HERE, "..", "..", "..", "guides", "2x2", "model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

LETTER = {"yellow": "Y", "white": "W", "blue": "B", "green": "G", "red": "R", "orange": "O"}
MOVES = [m + s for m in "UDLRFBxyz" for s in ("", "'", "2")]
SPOT = {f"{f}{r}{c}": ({"F": (a, -b, 1), "B": (-a, -b, -1), "R": (1, -b, -a), "L": (-1, -b, a), "U": (a, 1, b), "D": (a, -1, -b)}[f], M.NORMAL[f])
        for f in "FRBLUD" for r, b in ((1, -1), (2, 1)) for c, a in ((1, -1), (2, 1))}


def squares(st):
    """{'F11': 'B', ...}: what the app must show."""
    return {k: LETTER[M.col(st, p, n)] for k, (p, n) in SPOT.items()}


if __name__ == "__main__":
    rng = random.Random(5)
    rows = [[m] for m in MOVES] + [[rng.choice(MOVES) for _ in range(40)] for _ in range(int((sys.argv[1:] or [40])[0]))]
    tests = [{"moves": " ".join(r), "want": squares(M.run(" ".join(r)))} for r in rows]
    js = """import { Cube, SOLVED, CELLS } from '%s/../src/cube.js'; import fs from 'node:fs';
    const t = JSON.parse(fs.readFileSync(0, 'utf8')), bad = t.filter(x => { const c = new Cube(SOLVED).turn(x.moves).colours; return CELLS.length !== 24 || CELLS.some(id => c[id] !== x.want[id]); });
    console.log(t.length + ' rows of moves, ' + bad.length + ' different from the guide'); bad.slice(0, 3).forEach(b => console.log(b.moves)); process.exit(bad.length ? 1 : 0);""" % HERE
    sys.exit(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(tests), text=True).returncode)
