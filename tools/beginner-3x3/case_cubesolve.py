"""What does Boaz's own solver (github.com/boaznahum/cubesolve, the beginner one) do with one cube, step by step?

    python3 case_cubesolve.py CUBESOLVE "MOVES" [white]

CUBESOLVE: a clone of it, its Python packages installed. MOVES: moves that solve the cube (the last line of case_app.mjs);
they are undone on a solved cube, and that is the cube to solve. It prints the cube first: compare it with the photos.
white: start from white, as the guide does; without it cubesolve starts from the layer that is most done.
"""
import sys

sys.path.insert(0, sys.argv[1] + "/src")
from cube.application.AbstractApp import AbstractApp  # noqa: E402
from cube.application.commands.Operator import Operator  # noqa: E402
from cube.domain.algs.Algs import Algs  # noqa: E402
from cube.domain.model.Cube import Cube  # noqa: E402
from cube.domain.solver import Solvers  # noqa: E402
from cube.domain.solver._3x3.beginner.BeginnerSolver3x3 import BeginnerSolver3x3  # noqa: E402
from cube.domain.solver.solver import SolveStep  # noqa: E402

app = AbstractApp.create_app(cube_size=3)
cube, op = app.cube, app.op
op.play(Algs.parse(sys.argv[2]), True)


def show():
    for f in (cube.up, cube.front, cube.right, cube.back, cube.left, cube.down):
        rows = [[f.corner_top_left, f.edge_top, f.corner_top_right], [f.edge_left, f.center, f.edge_right], [f.corner_bottom_left, f.edge_bottom, f.corner_bottom_right]]
        print(f.name.name, " ".join("".join((p.color if p is f.center else p.face_color(f)).name[0] for p in r) for r in rows))


show()
solver = Solvers.beginner(op)
if "white" in sys.argv[3:]:
    BeginnerSolver3x3._select_best_start_color = lambda self, forced=None: setattr(self.cmn, "_start_color", self.cmn.white)
print("solver:", solver.get_code, "| state:", solver.status)
total = 0
for step in (SolveStep.L1x, SolveStep.L1, SolveStep.L2, SolveStep.L3x, SolveStep.ALL):
    n = len(op.history())
    solver.solve(debug=False, animation=False, what=step)
    text = " ".join(str(a) for a in op.history()[n:] if "Heading" not in str(a))
    turns = sum(m[0] not in "XYZ" for m in text.replace("[", "").replace("]", "").split())  # without turns of the whole cube, as case_app.mjs counts
    total += turns
    print(f"{step.name} ({turns}): {text} | {solver.status}")
print("turns:", total, "| solved:", cube.solved)
