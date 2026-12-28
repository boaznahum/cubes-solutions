"""The app's cube against the guide's model.py after every single move: all 78 coloured surfaces, from the app's own matrices. python3 states.py [HOW_MANY] [SEED]
Mixed cubes as the page mixes them, with turns of the whole cube, corners twisted back to the cube shape and open again, then solved with solver.py: at the end the app's cube is the solved one.
The comparison is the clips' own check() (tools/polaris-cube/video/moves.py), with the app's poses in place of the clip's."""
import json
import os
import random
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "build")]
import from_guide as G  # noqa: E402
import solver  # noqa: E402

CODE = """import('./src/cube.js').then(async ({ solved, step, PIECES }) => {
  const { mix } = await import('./src/live.js'), rows = JSON.parse((await import('fs')).readFileSync(0, 'utf8')), out = [];
  for (const { count, answer, random } of rows) {
    let i = 0; const r = () => random[i++ % random.length];
    let steps = answer ? answer.split(' ').map(what => ({ kind: what[0] < 'a' ? 'turn' : 'twist', what })) : mix(count, r).flatMap(s => (r() < .1 ? [{ kind: 'cube', what: 90 }, s] : r() < .1 ? [{ kind: 'all', what: -60 }, { kind: 'all', what: 60 }, s] : [s]));
    let cube = solved(); const rests = [], add = () => rests.push([cube.moves.join(' '), cube.whole, cube.open, PIECES.map(q => cube.pose[q])]);
    add(); for (const s of [{ kind: 'all', what: 60 }, ...steps, { kind: 'all', what: -60 }]) { cube = step(cube, s).next; add(); }
    out.push(rests);
  }
  process.stdout.write(JSON.stringify({ PIECES, out }));
})"""


def app(rows):
    r = subprocess.run(["node", "-e", CODE], input=json.dumps(rows), cwd=os.path.join(HERE, ".."), check=True, capture_output=True, text=True)
    got, names = json.loads(r.stdout), {G.called(q): q for q in G.P.OUTLINES}
    return [[(m, np.reshape(w, (3, 3)), o, {names[q]: np.reshape(x, (3, 3)) for q, x in zip(got["PIECES"], pose, strict=True)}) for m, w, o, pose in rests] for rests in got["out"]]


def compare(what, rests):
    G.moves.rests = lambda clip: rests
    return G.moves.check(what)


if __name__ == "__main__":
    many, r = int((sys.argv[1:] or [10])[0]), random.Random(int((sys.argv[2:] or [1])[0]))
    mixed = app([{"count": 30, "random": [r.random() for _ in range(997)]} for _ in range(many)])
    n = sum(compare(f"mixed cube {i + 1}", rests) for i, rests in enumerate(mixed))
    print(f"ok  {many} mixed cubes, {n} positions: every surface is where model.py has it")
    seqs = [rests[-1][0] for rests in mixed[:3]]
    solved = app([{"answer": solver.short(f"{m} {solver.solve(solver.run(m))}")} for m in seqs])
    for rests in solved:
        n = compare("solved cube", rests[::10] + rests[-2:])
        for q, m in rests[-1][3].items():                      # each piece as at the start; only a star may be spun where it sits, which nobody can see
            assert np.allclose(m, np.eye(3), atol=1e-6) or q[0] == "star" and np.allclose(m @ q[1], q[1], atol=1e-6) and np.allclose(np.linalg.matrix_power(m, 4), np.eye(3), atol=1e-6), ("not solved", q)
    # the test sees a wrong cube: two pieces with each other's matrices
    moves, whole, open_, pose = mixed[0][-1]
    a, *rest = [q for q in pose if q[0] == "leaf"]
    b = next(q for q in rest if not np.allclose(pose[q], pose[a], atol=1e-3))      # two that moved together have the same matrix: nothing to find
    try:
        compare("wrong", [(moves, whole, open_, {**pose, a: pose[b], b: pose[a]})])
    except AssertionError:
        print(f"ok  {len(solved)} of them solved with solver.py: the app's cube is solved, each piece as at the start; a cube with two leaves changed is found")
    else:
        sys.exit("WRONG: the test doesn't see two leaves in each other's place")
