"""The app's matrices against the clips' moves.py, after each step of the two sequences: python3 rests.py
It says that the app does what the clips do, not that the clips do what the real puzzle does."""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "build"))
import from_guide as G  # noqa: E402

code = "import('./src/cube.js').then(m => console.log(JSON.stringify(Object.fromEntries(Object.keys(m.CLIPS).map(n => [n, m.rests(n)])))))"
app = json.loads(subprocess.run(["node", "-e", code], cwd=os.path.join(HERE, ".."), check=True, capture_output=True, text=True).stdout)
for clip, mine in app.items():
    theirs = [r for i, r in enumerate(G.moves.rests(clip))][:len(mine)]      # the clip ends with a tour round the cube, the app doesn't have it
    for a, (moves, whole, open_, pose) in zip(mine, theirs, strict=True):
        assert (a["moves"], a["open"]) == (moves, open_) and np.allclose(np.reshape(a["whole"], (3, 3)), whole, atol=1e-6), (clip, moves)
        assert len(a["pose"]) == len(pose) == 38
        for q, m in pose.items():
            assert np.allclose(np.reshape(a["pose"][G.called(q)], (3, 3)), m, atol=1e-6), (clip, moves, q)
    print(f"{clip}: ok, {len(mine)} rests as in moves.py")
