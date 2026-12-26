"""The app's cube (src/cube.js) against the guide's model.py: every move, on random rows of moves: each square shows the same colour.
    python3 test/cube_model.py [N]"""
import json, os, random, subprocess, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "beginner-3x3"))
import model as M  # noqa: E402

LETTER = {"yellow": "Y", "white": "W", "blue": "B", "green": "G", "red": "R", "orange": "O"}
MOVES = [m + s for m in "UDLRFBExyz" for s in ("", "'", "2")]


def squares(st):
    """{'F11': 'B', ...}: what the app must show."""
    out = {}
    for f in "FRBLUD":
        for r in (1, 2, 3):
            for c in (1, 2, 3):
                a, b = c - 2, r - 2
                p = {"F": (a, -b, 1), "B": (-a, -b, -1), "R": (1, -b, -a), "L": (-1, -b, a), "U": (a, 1, b), "D": (a, -1, -b)}[f]
                out[f"{f}{r}{c}"] = LETTER[M.col(st, p, M.NORMAL[f])]
    return out


if __name__ == "__main__":
    rng = random.Random(5)
    rows = [[m] for m in MOVES] + [[rng.choice(MOVES) for _ in range(40)] for _ in range(int((sys.argv[1:] or [40])[0]))]
    tests = [{"moves": " ".join(r), "want": squares(M.run(" ".join(r)))} for r in rows]
    js = """import { Cube, SOLVED, CELLS } from '%s/../src/cube.js'; import fs from 'node:fs';
    const t = JSON.parse(fs.readFileSync(0, 'utf8')), bad = t.filter(x => { const c = new Cube(SOLVED).turn(x.moves).colours; return CELLS.some(id => c[id] !== x.want[id]); });
    console.log(t.length + ' rows of moves, ' + bad.length + ' different from the guide'); bad.slice(0, 3).forEach(b => console.log(b.moves)); process.exit(bad.length ? 1 : 0);""" % HERE
    sys.exit(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(tests), text=True).returncode)
