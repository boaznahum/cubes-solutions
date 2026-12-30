"""Are all points of the finished pieces of real3d.py numbers? And how different is a still from the one of another version?
Run: python3 lip_check.py OUT.png [OTHER_REAL3D.py]     prints the broken points for each piece that has some, and draws one still."""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "real3d.py")
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "polaris-cube")]
spec = importlib.util.spec_from_file_location("look", path)
R = importlib.util.module_from_spec(spec)
R.__dict__["__file__"] = os.path.join(HERE, "real3d.py")
spec.loader.exec_module(R)
import bpy  # noqa: E402

R.build()
deps, broken = bpy.context.evaluated_depsgraph_get(), 0
for q, o in R.build.pieces.items():
    n = sum(any(math.isnan(x) for x in v.co) for v in o.evaluated_get(deps).data.vertices)
    broken += n
    if n:
        print(q, "broken points:", n)
print("broken points in all:", broken)
R.render(sys.argv[1], yaw=-25, pitch=22, px=900, samples=16)
