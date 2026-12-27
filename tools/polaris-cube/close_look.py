"""Looks closely at one spot of the drawn cube: to find what a strange line or edge is.

X Y are pixels of a gap_look.py picture (900 wide); the view is its yaw 20, pitch 22, unless given.

    python3 close_look.py zoom OUT.png TWIST TURN X Y [HALF_WIDTH]   # that spot, 10 times as large
    python3 close_look.py what TWIST TURN X Y                        # the names of the objects round that spot
    python3 close_look.py light PICTURE.png TWIST [YAW PITCH]        # through which hairlines the background is seen
    python3 close_look.py compare OLD_DIR NEW_DIR OUT.png NAME X Y HALF_WIDTH    # old and new side by side
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real3d as P  # noqa: E402
from render import camera  # noqa: E402

PX, WIDE = 900, 4.2


def pose(twist, turn):
    P.build()
    P.pose(twist, ("URF", turn) if turn else None)


def zoom(out, twist, turn, x, y, half=35.0):
    pose(twist, turn)
    import bpy
    r = bpy.context.scene.render
    r.use_border = r.use_crop_to_border = True
    r.border_min_x, r.border_max_x = (x - half) / PX, (x + half) / PX
    r.border_min_y, r.border_max_y = 1 - (y + half) / PX, 1 - (y - half) / PX
    P.render(out, yaw=20, pitch=22, px=10 * PX, samples=8)


def what(twist, turn, x, y):
    pose(twist, turn)
    import bpy
    from mathutils import Vector
    bpy.context.view_layer.update()
    R = camera("F", "U", 20, 22) @ np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float)
    dg = bpy.context.evaluated_depsgraph_get()
    for dy in range(-9, 10, 3):
        row = []
        for dx in range(-9, 10, 3):
            at = ((x + dx) / PX - .5) * WIDE * R[0] + (.5 - (y + dy) / PX) * WIDE * R[1] + R[2] * 8
            hit = bpy.context.scene.ray_cast(dg, Vector(at), Vector(-R[2]))
            row.append(hit[4].name if hit[0] else "-")
        print(y + dy, row)


def light(path, twist, yaw=20.0, pitch=22.0):
    from gap_look import holes
    h = holes(Image.open(path).convert("RGBA"))
    ys, xs = np.nonzero(h)
    R, ms = camera("F", "U", yaw, pitch), P.matrices(twist)
    for i in range(0, len(xs), max(1, len(xs) // 12)):
        x, y = ((xs[i] + .5) / h.shape[1] - .5) * WIDE, (.5 - (ys[i] + .5) / h.shape[0]) * WIDE
        pts, found = x * R[0] + y * R[1] + np.linspace(-2.5, 2.5, 20001)[:, None] * R[2], []
        for p in P.CORNERS:
            q = pts @ ms[("corner", p)]
            for f in P.faces_of(p):
                g = P.rot(p, f)
                F, G = P.vec(*f), P.vec(*g)
                t = next(P.vec(*k) for k in P.faces_of(p) if k not in (f, g))
                k = (np.max(np.abs(q), 1) < 1) & (np.abs(q @ t - .2 * (q @ (F + G))) < P.GAP * (q @ (F + G))) \
                    & (np.minimum(q @ F, q @ G) > .2)
                if k.any():
                    found.append(f"{P.cname(p)}.{P.FACE[f]}, {1 - np.abs(q[k]).max(1).min():.3f} deep")
        print(xs[i], ys[i], found or "no hairline: an opening between pieces")


def compare(old, new, out, name, x, y, half):
    ims = [Image.open(os.path.join(d, name + "-pink.png")).convert("RGB") for d in (old, new)]
    d = np.abs(np.asarray(ims[0]).astype(int) - np.asarray(ims[1])).max(2)
    print(f"{name}: {(d > 30).sum()} pixels differ by more than 30 of 255, the most is {d.max()}")
    sheet = Image.new("RGB", (1600, 800))
    for i, im in enumerate(ims):
        sheet.paste(im.crop([int(v) for v in (x - half, y - half, x + half, y + half)]).resize((800, 800)), (i * 800, 0))
    sheet.save(out)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("zoom", "what", "light", "compare"):
        sys.exit(__doc__)
    args = [float(a) if a.replace(".", "").replace("-", "").isdigit() else a for a in sys.argv[2:]]
    globals()[sys.argv[1]](*args)
