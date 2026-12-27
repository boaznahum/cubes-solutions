"""Pictures to see what shows through the gaps while a corner twists and turns, and a count of the holes.

    python3 gap_look.py OUT_DIR [--px 900] [--samples 8] [--part 1/2]     # --part: to share the work between programs

Draws rest, twist 30 (three sides), twist 45, turn 30, 45 and 60. A hole = background seen inside the puzzle's outline:
pixels that are see-through but not joined to the outside. Prints their number for each picture and paints them pink.
Then, at turn 45, a leaf alone and a corner alone, square on to the side where its partner was: that side must have one
colour, no line or band.
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import label

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import real3d as P  # noqa: E402

SHOTS = [("rest", 0, 0, 20, 22), ("twist-30", 30, 0, 20, 22), ("twist-30-left", 30, 0, -28, 24),
         ("twist-30-below", 30, 0, 20, -30), ("twist-24", 24, 0, 20, 22), ("twist-45", 45, 0, 20, 22),
         ("rest-60", 60, 0, 20, 22), ("turn-30", 60, 30, 20, 22), ("turn-45", 60, 45, 20, 22),
         ("turn-60", 60, 60, 20, 22), ("turn-60-left", 60, 60, -28, 24)]
# A leaf alone and a corner alone, whose partner has gone away with the turn or stayed behind
ALONE = [("alone-leaf", "leaf"), ("alone-corner", "corner")]


def holes(im, least=0.35):
    """The see-through pixels inside the outline: alpha under 1 - `least`, not joined to the outside."""
    clear = np.array(im)[..., 3] < 255 * (1 - least)
    parts, _ = label(clear)
    rim = np.unique(np.r_[parts[0], parts[-1], parts[:, 0], parts[:, -1]])
    return clear & ~np.isin(parts, rim)


def main():
    out, opt = sys.argv[1], dict(zip(sys.argv[2::2], sys.argv[3::2]))
    os.makedirs(out, exist_ok=True)
    P.build()
    print("built", flush=True)
    k, n = map(int, opt.get("--part", "1/1").split("/"))
    for name, twist, turn, yaw, pitch in SHOTS[k - 1::n]:
        P.pose(twist, ("URF", turn) if turn else None)
        path = os.path.join(out, name + ".png")
        P.render(path, yaw=yaw, pitch=pitch, px=int(opt.get("--px", 900)), samples=int(opt.get("--samples", 8)))
        im = Image.open(path).convert("RGBA")
        h = holes(im)
        ys, xs = np.nonzero(h)
        print(f"{name}: {h.sum()} hole pixels", (int(xs.mean()), int(ys.mean())) if len(xs) else "", flush=True)
        back = Image.new("RGBA", im.size, (255, 0, 160, 255))
        back.alpha_composite(im)
        back.convert("RGB").save(os.path.join(out, name + "-pink.png"))
    if k == n:
        alone(out, int(opt.get("--samples", 8)))


def alone(out, samples):
    """The open sides of a leaf and of a corner that the turn has parted."""
    import math
    import bpy
    from mathutils import Matrix
    scene = bpy.context.scene
    P.pose(60, ("URF", 45))
    ms = P.matrices(60, ("URF", 45))
    q = next(q for q in ms if q[0] == "leaf" and not np.allclose(ms[q], ms[("corner", q[1])]))
    p, f = q[1:]
    g = P.rot(p, f)
    third = next(P.vec(*h) for h in P.faces_of(p) if h not in (f, g))
    side = third - 0.2 * (P.vec(*f) + P.vec(*g))                # square to the cut between them, towards the corner
    side /= np.linalg.norm(side)
    keep = {name: P.build.pieces[q if kind == "leaf" else ("corner", p)] for name, kind in ALONE}
    to = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    hidden = {o: o.hide_render for o in scene.objects}
    for name, o in keep.items():
        mine = {o, *o.children}
        for x in scene.objects:
            if x.type == "MESH":
                x.hide_render = hidden[x] or x not in mine
        eye = side if name == "alone-leaf" else -side           # turn the piece so that its open side looks at the eye
        want = np.array([math.sin(math.radians(20)), 0.35, 0.87])
        want /= np.linalg.norm(want)
        ax = np.cross(eye, want)
        if np.linalg.norm(ax) < 1e-6:
            R = np.eye(3)
        else:
            R = P.spin(ax, math.degrees(math.acos(np.clip(eye @ want, -1, 1))))
        o.matrix_world = Matrix((to @ R @ to.T).tolist()).to_4x4()
        P.render(os.path.join(out, name + ".png"), yaw=20, pitch=22, px=700, samples=samples, scale=3)
        print(name, flush=True)


if __name__ == "__main__":
    main()
