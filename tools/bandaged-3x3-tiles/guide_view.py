"""One cube as the guide will show it: the guide's view, the back and the bottom as floating sides, or without them.

    python3 -B tools/bandaged-3x3-tiles/guide_view.py OUT.png ["MOVES"] [--shadow back,left,bottom] [--samples N]
"""
import argparse
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cube3d as C  # noqa: E402
_spec = importlib.util.spec_from_file_location("model", os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles", "model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

opt = argparse.ArgumentParser()
opt.add_argument("out")
opt.add_argument("moves", nargs="?", default="")
opt.add_argument("--shadow", default="")
opt.add_argument("--samples", type=int, default=32)
opt = opt.parse_args()
sc = C.B.scene(opt.samples)
now = M.tiles(M.run(opt.moves))
C.cube(now)
for name in filter(None, opt.shadow.split(",")):
    C.plate(now, {"left": (-1, 0, 0), "back": (0, 0, -1), "bottom": (0, -1, 0)}[name], 4.75)
C.B.guide_view(sc, 11.5 if opt.shadow else 5.4, 900, 900)
C.B.rim(C.B.render(sc)).save(opt.out)
