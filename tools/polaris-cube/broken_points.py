"""Are there points in the pieces of real3d.py that are no numbers (NaN)? The rounding of the grooves' lips makes them where points of a piece
lie on each other. Prints each piece that has some; exit 1 if there are any.

    python3 broken_points.py            # as real3d.py builds them (needs bpy, shapely, numpy)
    python3 broken_points.py 1e-5       # the same after joining the points that are nearer than this: does it help?
"""
import os
import sys

join = float(sys.argv[1]) if len(sys.argv) > 1 else 0
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402   (before bmesh, which comes with it)
import bmesh  # noqa: E402
import numpy as np  # noqa: E402
import real3d  # noqa: E402

pieces = real3d.build()
if join:
    for o in pieces.values():
        b = bmesh.new()
        b.from_mesh(o.data)
        bmesh.ops.remove_doubles(b, verts=b.verts, dist=join)
        b.to_mesh(o.data)
        b.free()
    bpy.context.view_layer.update()
graph, bad = bpy.context.evaluated_depsgraph_get(), 0
for q, top in pieces.items():
    for o in [top, *top.children_recursive]:
        at = np.array([v.co[:] for v in o.evaluated_get(graph).to_mesh().vertices])
        n = int(np.isnan(at).any(1).sum())
        bad += n > 0
        if n:
            print(f"{o.name}: {n} of {len(at)} points are no numbers")
print(f"{bad} pieces with broken points" if bad else "ok: every point is a number")
sys.exit(bad > 0)
