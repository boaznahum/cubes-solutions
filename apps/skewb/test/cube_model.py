"""The app's Skewb (src/cube.js) against the guide's model.py: every move, on random rows of moves: each square shows the same colour.
    python3 test/cube_model.py [N]"""
import json, os, random, subprocess, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "skewb"))
import model as M  # noqa: E402

LETTER = {f: c for f, c in zip((M.U, M.D, M.F, M.B, M.R_, M.L_), "YWBGRO")}
MOVES = ["R", "R'", "L", "L'", "y", "y'", "y2", "side", "side'"]


def squares(st):
    """{'UURF': 'Y', 'U': 'Y', ...}: what the app must show."""
    return {M.FACE_NAME[n] + ("" if p == n else M.cname(p)): LETTER[c] for (p, n), c in st.items()}


if __name__ == "__main__":
    rng = random.Random(5)
    rows = [[m] for m in MOVES] + [[rng.choice(MOVES) for _ in range(40)] for _ in range(int((sys.argv[1:] or [60])[0]))]
    tests = [{"moves": " ".join(r), "want": squares(M.run(" ".join(r)))} for r in rows]
    js = """import { Cube, SOLVED, CELLS } from '%s/../src/cube.js'; import fs from 'node:fs';
    const t = JSON.parse(fs.readFileSync(0, 'utf8')), bad = t.filter(x => { const c = new Cube(SOLVED).turn(x.moves).colours; return CELLS.length !== 30 || CELLS.some(id => c[id] !== x.want[id]); });
    console.log(t.length + ' rows of moves, ' + bad.length + ' different from the guide'); bad.slice(0, 3).forEach(b => console.log(b.moves)); process.exit(bad.length ? 1 : 0);""" % HERE
    sys.exit(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(tests), text=True).returncode)
