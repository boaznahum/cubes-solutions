"""Writes nets.npz: the shapes of the 3x3's pieces and of the sides that float, as ../cube3d.py makes them from look.json.

    python3 nets.py        # after every change of look.json or cube3d.py; needs scikit-image

realistic.py only loads the file, so the computer that draws the videos needs no scikit-image. The net is coarser than the
guide's (GRID): a piece is never more than about 130 pixels in a video. After tools/2x2/video/nets.py.
"""
import hashlib
import itertools
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
FILE = os.path.join(HERE, "nets.npz")
GRID, STEP = 0.016, 40000                  # a point is kept as whole steps of 1/40000 of a piece
NAMES = {f"{what}{k}": k if what == "piece" else ("plate", k) for what, k in itertools.product(("piece", "plate"), (1, 2, 3))}


def made_from(C):
    """What the nets depend on: the numbers of the shape and the code that makes it."""
    code = open(C.__file__, encoding="utf-8").read()
    code = code[code.index("# ---- the three kinds"):code.index("def spin(")] + code[code.index("def piece("):code.index("def cube(")] + code[code.index("def plate("):]
    shape = {k: v for k, v in C.LOOK.items() if k in ("gap", "corner_round", "bevel", "edge_piece", "centre", "coloured_depth")}
    return hashlib.sha1(repr((code, shape, GRID)).encode()).hexdigest()


def load(C):
    """Gives cube3d the saved nets."""
    with np.load(FILE) as f:
        if str(f["made_from"]) != made_from(C):
            sys.exit("nets.npz is older than look.json or cube3d.py: run nets.py")
        for name, key in NAMES.items():
            v, tri, slot, n = (f[f"{name}_{k}"] for k in ("v", "tri", "slot", "n"))
            C._net[key] = v / STEP, np.cumsum(tri.astype(np.int64), 0), slot.astype(int), n / 127


if __name__ == "__main__":
    import cube3d as C
    C.B.scene(1)
    C.GRID, out = GRID, {"made_from": made_from(C)}
    for p in ((0, 0, 1), (0, 1, 1), (1, 1, 1)):        # one piece of each kind, and one part of a floating side
        C.piece(p, {tuple(p[i] if i == k else 0 for i in range(3)): "grey" for k in range(3) if p[k]})
        C.plate((0, 0, 1), {p: "grey"}, 1.5)
    for name, key in NAMES.items():
        v, tri, slot, n = C._net[key]
        out.update({f"{name}_v": np.round(v * STEP).astype(np.int32), f"{name}_tri": np.diff(tri.astype(np.int32), axis=0, prepend=0),
                    f"{name}_slot": slot.astype(np.uint8), f"{name}_n": np.round(n * 127).astype(np.int8)})
        print(name, len(v), "points", len(tri), "triangles")
    np.savez_compressed(FILE, **out)
    print("wrote", FILE, os.path.getsize(FILE) // 1024, "KB")
