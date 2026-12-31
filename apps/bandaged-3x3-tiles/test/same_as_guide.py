#!/usr/bin/env python3
"""The app's cube against the guide's model.py: in random walks through all shapes, the same squares, the same long tiles, the same turns refused.
    python3 test/same_as_guide.py [WALKS]"""
import importlib.util, json, os, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("model", os.path.join(HERE, "../../../guides/bandaged-3x3-tiles/model.py")); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
rnd, shapes, walks = random.Random(5), set(), []
for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 60):
    st, steps = dict(M.SOLVED), []
    for _ in range(50):
        side = {tuple(n): f for f, n in M.NORMAL.items()}; tiles = [(c, [M.square(p, side[tuple(n)]) for p in ps]) for c, n, ps in M.tiles(st)]; shapes.add(M.shape(st))
        mv = rnd.choice([m for m in M.MOVES if m[0] in M.free(st)])
        steps.append({"colours": {q: c[0].upper() for c, l in tiles for q in l}, "long": sorted("-".join(sorted(l)) for _, l in tiles if len(l) == 2), "free": sorted(M.free(st)), "move": mv}); st = M.move(st, mv)
    walks.append(steps)
js = """import { SOLVED } from './_solved.mjs'; import { CELLS } from '../src/cube.js'; let text = ''; for await (const p of process.stdin) text += p; let n = 0;
for (const walk of JSON.parse(text)) { const c = SOLVED(); for (const s of walk) { n++;
  const free = [...'UDFBRL'].filter(f => !c.blocked(f)).sort().join(), long = c.tiles.map(t => [...t].sort().join('-')).sort().join();
  if (free !== s.free.join() || long !== s.long.join() || CELLS.some(id => c.colours[id] !== s.colours[id])) { console.log('BAD at', n, s.move, free, s.free.join()); process.exit(1); } c.turn(s.move); } }
console.log(n);"""
out = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(walks), text=True, capture_output=True, cwd=HERE)
if out.returncode: sys.exit(out.stdout + out.stderr)
print(f"ok  {out.stdout.strip()} positions, {len(shapes)} of the 440 shapes: the app's cube is the guide's")
