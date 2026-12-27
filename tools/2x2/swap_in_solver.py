"""The same question as swap_test.py, asked in Boaz's own program (github.com/boaznahum/cubesolve, only read): its cube, its notation, its 2x2 beginner solver.

Two corners of the last layer are swapped (with the Rubik's sequence); then the versions are played, and then its solver.
    PYTHONPATH=CUBESOLVE/src:CUBESOLVE PYTHON_WITH_NUMPY tools/2x2/swap_in_solver.py
"""
from cube.application.AbstractApp import AbstractApp
from cube.domain.algs import Algs
from cube.domain.solver._2x2_beginner.Solver2x2Beginner import Solver2x2Beginner

C, SWAP = "U R U' L' U R' U' L", "R' F R' B2 R F' R' B2 R2 U'"          # SWAP: the two at the top front
SCRAMBLES = [SWAP, f"U' {SWAP} U", f"U {SWAP} U'", f"U2 {SWAP} U2", f"{SWAP} U {SWAP} U' {SWAP}", f"{SWAP} U' {SWAP} U {SWAP}"]      # the six pairs
VERSIONS = {"cycle U2 cycle U'": f"{C} U2 {C} U'", "cycle U' cycle U'": f"{C} U' {C} U'"}


def fresh(seq):
    app = AbstractApp.create_app(cube_size=2)
    for x in seq.split():
        app.op.play(Algs.parse(x))
    return app


def places(app):
    """Which top corners stand over the corner of the lower layer with their two colours: the solver's own test."""
    s = Solver2x2Beginner(app.op, app.slv._logger) if hasattr(app.slv, "_logger") else Solver2x2Beginner(app.op, app.logger)
    from cube.domain.solver._2x2_beginner._l3_utils import find_white_face, find_yellow_color
    w, up, down = s.cmn.white, app.cube.up, app.cube.down
    if find_white_face(app.cube, w) is not down:                      # hold it with white down, as the solver does
        s.cmn.bring_face_down(find_white_face(app.cube, w))
    y = find_yellow_color(app.cube, w)
    pairs = {"FRU": (up.corner_bottom_right, down.corner_top_right), "FLU": (up.corner_bottom_left, down.corner_top_left),
             "BRU": (up.corner_top_right, down.corner_bottom_right), "BLU": (up.corner_top_left, down.corner_bottom_left)}
    return s, {k for k, (a, b) in pairs.items() if s._l3_permute._corner_in_position(a, b, w, y)}


if __name__ == "__main__":
    s, ok = places(fresh(""))
    print("a solved cube:", len(ok), "in place, solved:", s.is_solved)
    for seq in SCRAMBLES:
        s, ok = places(fresh(seq))
        two = sorted({'FRU', 'FLU', 'BRU', 'BLU'} - ok); assert len(two) == 2; name = ' and '.join(two) + (', across' if two in (['BLU', 'FRU'], ['BRU', 'FLU']) else ', side by side')
        out = []
        for v, moves in VERSIONS.items():
            for last in ("", "U", "U2", "U'"):
                if len(places(fresh(f"{seq} {moves} {last}"))[1]) == 4:
                    out.append(f"{v}{' then ' + last if last else ''}")
        print(f"\n{name} stand swapped\n  puts it right: {', '.join(out) or 'neither, as held'}")
        app = fresh(seq); s, _ = places(app); played, real = [], app.op.play
        def play(alg, *a, **k):
            if not app.cube._in_query_mode: played.append(str(alg))
            return real(alg, *a, **k)
        app.op.play = play
        s.solve(debug=False, animation=False)
        print("  the solver plays:", " | ".join(played)[:600], "| solved:", app.cube.solved)
