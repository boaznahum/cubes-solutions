"""The app's cube (src/cube.js) against the guide's model.py: every move, on random rows of moves: each square shows the same colour.
    python3 test/cube_model.py [N]"""
import importlib.util, json, os, random, subprocess, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("model_2x2x3", os.path.join(HERE, "..", "..", "..", "guides", "2x2x3", "model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

LETTER = {"yellow": "Y", "white": "W", "blue": "B", "green": "G", "red": "R", "orange": "O"}
MOVES = [m + s for m in "UDEy" for s in ("", "'", "2")] + ["R2", "L2", "F2", "B2", "z2"]
SPOT = {f"{f}{r}{c}": ({"F": (a, 2 - r, 1), "B": (-a, 2 - r, -1), "R": (1, 2 - r, -a), "L": (-1, 2 - r, a), "U": (a, 1, 2 * r - 3), "D": (a, -1, 3 - 2 * r)}[f], M.NORMAL[f])
        for f in "FRBLUD" for r in ((1, 2) if f in "UD" else (1, 2, 3)) for c, a in ((1, -1), (2, 1))}


def squares(st):
    """{'F11': 'B', ...}: what the app must show."""
    return {k: LETTER[M.col(st, p, n)] for k, (p, n) in SPOT.items()}


if __name__ == "__main__":
    rng = random.Random(5)
    rows = [[m] for m in MOVES] + [[rng.choice(MOVES) for _ in range(40)] for _ in range(int((sys.argv[1:] or [40])[0]))]
    tests = [{"moves": " ".join(r), "want": squares(M.run(" ".join(r)))} for r in rows]
    js = """import { Cube, SOLVED, CELLS } from '%s/../src/cube.js'; import fs from 'node:fs';
    const t = JSON.parse(fs.readFileSync(0, 'utf8')), bad = t.filter(x => { const c = new Cube(SOLVED).turn(x.moves).colours; return CELLS.length !== 32 || CELLS.some(id => c[id] !== x.want[id]); });
    console.log(t.length + ' rows of moves, ' + bad.length + ' different from the guide'); bad.slice(0, 3).forEach(b => console.log(b.moves)); process.exit(bad.length ? 1 : 0);""" % HERE
    sys.exit(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(tests), text=True).returncode)
