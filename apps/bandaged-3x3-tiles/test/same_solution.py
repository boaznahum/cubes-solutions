#!/usr/bin/env python3
"""The app's solution against the guide's Solver in model.py: from the same cubes, the same turns, one by one.
    python3 test/same_solution.py [N]"""
import importlib.util, json, os, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("model", os.path.join(HERE, "../../../guides/bandaged-3x3-tiles/model.py")); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
rnd, jobs = random.Random(12), []
for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 400):
    st = M.run(" ".join(rnd.choice(list(M.CIRCLES.values())) for _ in range(rnd.randrange(12)))); played = []
    if i % 2:                                           # every second one has the shape already: more cases of steps 2 to 4
        for _ in range(40): st = M.move(st, rnd.choice([m for m in M.MOVES if m[0] in M.free(st)]))
    side = {tuple(n): f for f, n in M.NORMAL.items()}; tiles = [(c, [M.square(p, side[tuple(n)]) for p in ps]) for c, n, ps in M.tiles(st)]
    s = M.Solver(st); s.solve(); jobs.append({"colours": {q: c[0].upper() for c, l in tiles for q in l}, "tiles": [l for _, l in tiles if len(l) == 2], "moves": s.moves})
js = """import { SOLVED } from './_solved.mjs'; import { Cube } from '../src/cube.js'; import { CIRCLES, engine } from '../src/engine.js'; let text = ''; for await (const p of process.stdin) text += p;
const { circles, jobs } = JSON.parse(text), E = engine(SOLVED()), cases = new Set(); if (JSON.stringify(Object.entries(CIRCLES).sort()) !== JSON.stringify(Object.entries(circles).sort())) { console.log('BAD other circles'); process.exit(1); }
for (const j of jobs) { const parts = E.solve(new Cube(j.colours, j.tiles)), moves = parts.flatMap(p => p.moves), last = parts[parts.length - 1].before; for (const p of parts) cases.add([p.stage, p.kind, p.from || p.at || '', p.nr || ''].join(' '));
  if (moves.join(' ') !== j.moves.join(' ') || !last.solved()) { console.log('BAD\\n' + moves.join(' ') + '\\n' + j.moves.join(' ')); process.exit(1); } }
console.log(cases.size);"""
out = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps({"circles": M.CIRCLES, "jobs": jobs}), text=True, capture_output=True, cwd=HERE)
if out.returncode: sys.exit(out.stdout + out.stderr)
print(f"ok  {len(jobs)} cubes, the same turns as the guide's method and solved at the end; {out.stdout.strip()} different situations")
