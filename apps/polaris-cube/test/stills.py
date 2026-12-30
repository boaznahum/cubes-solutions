"""Pictures of the guide's realistic Polaris, drawn by Blender, to put the app's live cube beside: python3 stills.py OUT_DIR [--px N] [NAME ...]
Needs bpy, shapely 2.2.0, numpy. For look.cjs, which has the same names, holds and moves. One NAME for each program, side by side, is quicker."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "build"))
import from_guide as G  # noqa: E402

D = {"yaw": -25, "pitch": 22}                                    # the app's view
SHOTS = {"solved": (0, None, D), "open": (60, None, D), "turn": (60, ("URF", 60), D), "begun": (60, ("URF", 22), D), "after": (60, ("URF", 120), D), "left": (0, None, {"yaw": 28, "pitch": 24}),
         "below": (0, None, {"yaw": -28, "pitch": -24})}      # twist of all corners, a half turned (corner, degrees), the camera

if __name__ == "__main__":
    args = sys.argv[1:]
    px = int(args.pop(args.index("--px") + 1)) if "--px" in args else 500
    args = [a for a in args if a != "--px"]
    out, names = args[0], args[1:] or list(SHOTS)
    G.P.build()
    for name in names:
        twist, turn, view = SHOTS[name]
        G.P.pose(twist, turn)
        G.P.render(os.path.join(out, name + ".png"), px=px, samples=48, **view)
