"""The app's cube (src/cube.js) against guides/4x4/model.py: every move, and random rows of moves: each square shows the same colour, and the
two agree which pairs are joined, which centres are whole, and which piece of an edge is the first.
    python3 test/cube_model.py [N]"""
import importlib.util, json, os, random, subprocess, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("model_4x4", os.path.join(HERE, "../../../guides/4x4/model.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

COLOUR = dict(zip("FRBLUD", "BRGOYW"))
MOVES = [m + s for m in [*"UDLRFBudlrfbxyz", *(f + "w" for f in "UDLRFB")] for s in ("", "'", "2")]
PLACES, NUMBER = M.big.stickers(4)


def number(f, r, c):
    """The square of row r, column c on face f: its number in the guide's model"""
    a, b = 2 * c - 5, 2 * r - 5
    p = {"F": (a, -b, 3), "B": (-a, -b, -3), "R": (3, -b, -a), "L": (-3, -b, a), "U": (a, 3, b), "D": (a, -3, -b)}[f]
    return NUMBER[p, M.big.FACES[f]]


CELL = {f"{f}{r}{c}": number(f, r, c) for f in "FRBLUD" for r in range(1, 5) for c in range(1, 5)}


def squares(cube):
    """{'F11': 'B', ...}: what the app must show."""
    return {cell: COLOUR[M.big.NAME[PLACES[cube.state[i]][1]]] for cell, i in CELL.items()}


def shown(moves):
    cube = M.cube(moves)
    see = squares(cube)
    return {"moves": moves, "want": see, "open": cube.broken(), "whole": [f for f in "FRBLUD" if len({see[f + x] for x in ("22", "23", "32", "33")}) == 1]}


if __name__ == "__main__":
    assert len(set(CELL.values())) == 96
    rng = random.Random(5)
    rows = [[m] for m in MOVES] + [[rng.choice(MOVES) for _ in range(40)] for _ in range(int((sys.argv[1:] or [200])[0]))]
    rows += [M.flat(q) for _, q, _ in M.CHECKS]                     # here pairs and centres are partly whole
    rows += [[t for _ in range(n) for t in (rng.choice("UDLRFB"), rng.choice("rlud"))] for n in (1, 2) for _ in range(40)]
    tests = {"rows": [shown(" ".join(r)) for r in rows],
             "names": {c: M.big.Cube(4).name(i) for c, i in CELL.items()}}
    js = """import { AT, Cube, EDGES, FACES, SOLVED, CELLS } from '%s/../src/cube.js'; import fs from 'node:fs';
    const { rows, names } = JSON.parse(fs.readFileSync(0, 'utf8')), same = (a, b) => [...a].sort().join() === [...b].sort().join();
    const bad = rows.filter(x => { const c = new Cube(SOLVED).turn(x.moves); return CELLS.some(id => c.colours[id] !== x.want[id]) || !same(c.open(), x.open) || !same([...FACES].filter(f => c.whole(f)), x.whole); });
    const wrong = EDGES.filter(e => AT[e].length !== 2 || AT[e].some((p, n) => Object.values(p).some(id => names[id] !== e + '.' + (n + 2))));
    console.log(rows.length + ' rows of moves, ' + bad.length + ' different from the guide; 12 edges, ' + wrong.length + ' with the pieces in another order');
    bad.slice(0, 3).forEach(b => console.log(b.moves)); process.exit(bad.length || wrong.length || EDGES.length !== 12 ? 1 : 0);""" % HERE
    sys.exit(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(tests), text=True).returncode)
