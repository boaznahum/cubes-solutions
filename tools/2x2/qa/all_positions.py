"""The app's solution on every 2x2 (all_positions.mjs), and before it: does the app's cube turn as the guide's model does? 2000 turns, compared after each.
Run from the repository root:  python3 tools/2x2/qa/all_positions.py [APP_ROOT]"""
import importlib.util
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve()
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
spec = importlib.util.spec_from_file_location("m2", root / "guides/2x2/model.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
JS = ["node", str(HERE.with_suffix(".mjs")), str(root)]
st = M.SOLVED
steps = json.loads(subprocess.run([*JS, "walk"], capture_output=True, text=True, check=True).stdout)
for n, (mv, seen) in enumerate(steps):
    st = M.run(mv, st)
    own = " ".join("".join(M.col(st, M.pos(p), M.NORMAL[f])[0].upper() for f in p) for p in ("UFR", "UFL", "UBL", "UBR", "DFR", "DFL", "DBL", "DBR"))
    assert own == seen, f"turn {n}, {mv}: the app's cube {seen}, the model {own}"
print(f"the app's cube turns as the model does: {len(steps)} turns")
sys.exit(subprocess.run(JS).returncode)
