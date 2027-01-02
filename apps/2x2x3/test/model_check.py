"""The app's solution, checked by the guide's own model: does the whole list of moves end in a solved cube there too?

The other tests turn the app's cube with the app's own code (src/cube.js). Here guides/2x2x3/model.py turns it: a mistake that the app makes
twice, in the drawing of a move and in the solution, is seen only here. Run:  python3 test/model_check.py [HOW MANY, 400]
Each cube is mixed by model.py, both ways are solved by the app, and the sequence of every page must do on model.py's cube what the app says."""
import json, os, random, subprocess, sys  # noqa: E401
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(APP, "../../guides/2x2x3"))
import model  # noqa: E402
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
TURNS = ["U", "U'", "U2", "D", "D'", "D2", "E", "E'", "E2", "R2", "L2", "F2", "B2"]
NODE = """
import fs from 'node:fs'; import { Cube, CELLS, SOLVED } from './src/cube.js'; import { script } from './src/guide.js'; import { readPage } from './src/page.js';
const { cases } = readPage(fs.readFileSync('../../guides/2x2x3/index.html', 'utf8')), mixes = JSON.parse(fs.readFileSync(0, 'utf8'));
const look = c => Object.fromEntries(CELLS.map(id => [id, c.colours[id]])), moves = s => s.turn.join(' ');
console.log(JSON.stringify(mixes.map(m => { const c = new Cube(SOLVED).turn(m); return ['beginner', 'advanced'].map(way => { const s = script(c, cases, way); return { start: look(s[0].after), moves: s.map(moves).filter(Boolean).join(' ') }; }); })));
"""
COLOUR = {"B": "blue", "R": "red", "G": "green", "O": "orange", "Y": "yellow", "W": "white"}


def solved(st):
    return all(len({model.col(st, p, n) for p, m in model.STICKERS if m == n}) == 1 for n in model.NORMAL.values())


random.seed(223)
mixes = [" ".join(random.choice(TURNS) for _ in range(30)) for _ in range(N)]
made = json.loads(subprocess.run(["node", "--input-type=module", "-e", NODE], input=json.dumps(mixes), text=True, capture_output=True, check=True, cwd=APP).stdout)
bad = 0
for mix, ways in zip(mixes, made):
    for way, r in zip(("beginner", "advanced"), ways):
        end = model.run(" ".join(x for x in r["moves"].split()), model.run(mix))
        if not solved(end):
            bad += 1
            if bad < 4:
                print(f"WRONG: {way}, mixed with {mix}: after {r['moves']} the model's cube is not solved")
print(f"{2 * N} solutions of the app, {2 * N - bad} solved on the guide's own cube")
sys.exit(bool(bad))
