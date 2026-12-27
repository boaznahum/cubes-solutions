"""The app's cube against model.py by clip_state_check.compare(), which doesn't use the clips' or the app's own bookkeeping.

    python3 app_state_check.py APP_FOLDER [HOW_MANY] [SEED]        # needs node and numpy; APP_FOLDER: apps/polaris-cube

Mixed cubes of 40 random turns and twists, tapped at the same moment into Live (src/live.js), then all undone; every rest is
compared. At the end it changes two leaves and wants to be told so."""
import json
import os
import subprocess
import sys

import numpy as np
from clip_state_check import compare
from model import corner, AXIS

CODE = """import(process.argv[1] + '/src/live.js').then(async ({ Live }) => {
  let s = +process.argv[3]; const r = () => (s = (s * 48271) % 2147483647) / 2147483647, out = [];
  const C = ['URF','URB','ULF','ULB','DRF','DRB','DLF','DLB'];
  for (let n = 0; n < +process.argv[2]; n++) {
    const l = new Live({ ms: () => 0, show() {} }), asked = [], rests = [];
    l.changed = () => { if (rests.at(-1)?.done !== l.done.length) rests.push({ done: l.done.length, ...l.state() }); };
    l.do({ kind: 'all', what: 60 });
    for (let i = 0; i < 40; i++) { const c = C[Math.floor(r() * 8)], t = r() < .5, what = (t ? c.toLowerCase() : c) + (r() < .5 ? "'" : ''); asked.push(what); l.do({ kind: t ? 'twist' : 'turn', what }); }
    for (let i = 0; i < 41; i++) l.undo();
    await l.idle; out.push({ asked, rests });
  }
  process.stdout.write(JSON.stringify(out));
})"""


def key(name):
    """'leaf:URF.R' -> the piece as real3d.py calls it"""
    kind, at = name.split(":")
    if kind == "star":
        return kind, AXIS[at]
    c, _, f = at.partition(".")
    return (kind, corner(c), AXIS[f]) if f else (kind, corner(c))


if __name__ == "__main__":
    app, many, seed = os.path.abspath(sys.argv[1]), *(sys.argv[2:4] + ["10", "7"][len(sys.argv) - 2:])
    got = json.loads(subprocess.run(["node", "-e", CODE, app, many, seed], check=True, capture_output=True, text=True).stdout)
    n = 0
    for cube in got:
        rests = cube["rests"]
        assert len(rests) == 83, f"{len(rests)} rests for 82 taps and the start"
        back = [m[:-1] if m.endswith("'") else m + "'" for m in reversed(cube["asked"])]
        for i, r in enumerate(rests):
            moves = " ".join((cube["asked"] + back)[:max(0, min(i, 81) - 1)])      # rest 1: open; rest 82: closed again
            pose = {key(q): np.reshape(m, (3, 3)) for q, m in r["pose"].items()}
            compare(moves, pose, twist=60 if r["open"] else 0)
            n += 1
        assert not rests[-1]["open"] and all(np.allclose(np.reshape(m, 9), np.eye(3).ravel(), atol=1e-6) for m in rests[-1]["pose"].values())
        half = {key(q): np.reshape(m, (3, 3)) for q, m in rests[41]["pose"].items()}
        a, *rest = [q for q in half if q[0] == "leaf"]
        b = next(q for q in rest if not np.allclose(half[q], half[a]))      # two that moved together: no difference to find
        try:
            compare(" ".join(cube["asked"]), {**half, a: half[b], b: half[a]}, twist=60)
        except AssertionError:
            continue
        raise SystemExit("two exchanged leaves weren't found")
    print(f"ok  {len(got)} mixed cubes of 40 moves and back, {n} rests")
