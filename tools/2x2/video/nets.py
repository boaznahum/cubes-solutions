"""Writes nets.npz: the shape of a 2x2 piece and of a side that floats, as ../cube3d.py makes them from guides/2x2/look.json.

    python3 nets.py        # after every change of look.json or cube3d.py; needs scikit-image

realistic.py only loads the file, so the computer that draws the videos needs no scikit-image. The net is a little coarser
than the guide's (GRID): a piece is never more than about 200 pixels in a video.
"""
import hashlib
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
FILE = os.path.join(HERE, "nets.npz")
GRID, STEP = 0.014, 40000                  # a point is kept as whole steps of 1/40000 of a piece
PLATE = 0.12                               # as in cube3d.plate


def made_from():
    """What the nets depend on: the numbers of the shape and the code that makes it."""
    code = open(os.path.join(HERE, "..", "cube3d.py"), encoding="utf-8").read()
    code = code[code.index("# ---- one piece"):code.index("def add(")]
    import cube3d as C
    return hashlib.sha1(repr((code, C.R, C.GAP, C.OUT, C.IN, C.CAP, GRID)).encode()).hexdigest()


def load(C):
    """Gives cube3d the saved nets."""
    with np.load(FILE) as f:
        if str(f["made_from"]) != made_from():
            sys.exit("nets.npz is older than look.json or cube3d.py: run nets.py")
        for name, thick in (("piece", None), ("plate", PLATE)):
            v, tri, slot, n = (f[f"{name}_{k}"] for k in ("v", "tri", "slot", "n"))
            C._net[thick] = v / STEP, np.cumsum(tri.astype(np.int64), 0), slot.astype(int), n / 127


if __name__ == "__main__":
    import cube3d as C
    C.GRID, out = GRID, {"made_from": made_from()}
    for name, thick in (("piece", None), ("plate", PLATE)):
        v, tri, slot, n = C.net(thick)
        out.update({f"{name}_v": np.round(v * STEP).astype(np.int32), f"{name}_tri": np.diff(tri.astype(np.int32), axis=0, prepend=0),
                    f"{name}_slot": slot.astype(np.uint8), f"{name}_n": np.round(n * 127).astype(np.int8)})
        print(name, len(v), "points", len(tri), "triangles")
    np.savez_compressed(FILE, **out)
    print("wrote", FILE, os.path.getsize(FILE) // 1024, "KB")
