"""The app's cube (src/cube.js) against the guide's model.py: every move the page can use, on scrambled cubes: the same squares go to the
same places, the same turns are blocked, the long tiles lie in the same places.   python3 test/cube_model.py [N]"""
import json, os, random, subprocess, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
N, sys.argv = int((sys.argv[1:] or [20])[0]), [sys.argv[0], "none"]
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "bandaged-5x5"))
import model as M  # noqa: E402
CELLS = [f + str(r) + str(c) for f in "FRBLUD" for r in range(1, 6) for c in range(1, 6)]
AT = {}
for name in CELLS:                                       # the guide's names: on U row 5, on D row 1 is at the front
    AT[M.STICKERS.index(M.grid_sticker(name[0], int(name[1]), int(name[2])))] = name
MOVES = [m + s for m in "U D F B R L u d f b r l Uw Dw Fw Bw Rw Lw M E S y".split() for s in ("", "'", "2")]
PLACE = {}
for i, name in AT.items():
    PLACE.setdefault(M.STICKERS[i][0], []).append(name)


def pairs(st):
    """The long tiles as the app names them: two squares on one face."""
    loc, out = M.where(st), set()
    for a, b in M.BARS:
        for x in PLACE[loc[a]]:
            out |= {" ".join(sorted((x, y))) for y in PLACE[loc[b]] if y[0] == x[0]}
    return sorted(out)


if __name__ == "__main__":
    rng, tests = random.Random(5), []
    start = tuple(range(len(M.STICKERS)))
    for _ in range(N):
        st, line = start, []
        for _ in range(60):
            m = rng.choice(MOVES)
            ok = M.legal(m, st, M.BARS)
            st = M.run(m, st) if ok else st
            line.append([m, ok])
        tests.append({"moves": line, "squares": {AT[i]: AT[st[i]] for i in AT}, "tiles": pairs(st)})
    JS = """
import { Cube, CELLS, pieceOf } from '%s/../src/cube.js';
import fs from 'node:fs';
    const { solved, tests } = JSON.parse(fs.readFileSync(0, 'utf8'));
    let bad = 0;
    for (const t of tests) {
      const c = new Cube(Object.fromEntries(CELLS.map(id => [id, id])), solved.map(p => p.split(' ')));
      for (const [m, ok] of t.moves) { if (c.blocked(m) === ok) { bad++; break; } if (ok) c.turn(m); }
      if (CELLS.some(id => c.colours[id] !== t.squares[id]) || c.tiles.map(p => p.slice().sort().join(' ')).sort().join() !== t.tiles.slice().sort().join()) bad++;
    }
    console.log(tests.length + ' scrambles, ' + bad + ' different from the guide');
    process.exit(bad ? 1 : 0);
    """ % HERE
    r = subprocess.run(["node", "--input-type=module", "-e", JS], input=json.dumps({"solved": pairs(start), "tests": tests}), text=True)
    sys.exit(r.returncode)
