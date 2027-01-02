"""Boaz's 4x4 as a Blender drawing, and a cube of any other size with the same pieces (#338): coloured plastic, no stickers, no
black border, no maker's logo. All numbers of the look are in guides/big-cubes/look.json, measured on his photos. The scene, the
camera, the lights and the net of a shape come from the drawings of the 2x2 and the 3x3, so that all cubes stand in the same light.

    import cube3d as C
    sc = C.scene(32); C.cube(5, pieces); C.B.guide_view(sc, scale, w, h); img = C.B.rim(C.B.render(sc))

pieces: {piece: {outward direction: colour name}}, as pieces(cube) gives them from a model.Cube. A piece is named as in
guides/big-cubes/model.py: right, up, front, each from -(n-1) to n-1 in steps of 2. pip install bpy pillow numpy scikit-image
"""
import importlib.util
import json
import os

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "big-cubes")
_spec = importlib.util.spec_from_file_location("cube3d_3x3", os.path.join(HERE, "..", "beginner-3x3", "cube3d.py"))
T = importlib.util.module_from_spec(_spec)                      # a copy of our own, with its own copy of the 2x2's: the look is changed
_spec.loader.exec_module(T)
from mathutils import Matrix  # noqa: E402  (comes with Blender)

B = T.B
B.LOOK = LOOK = json.load(open(os.path.join(GUIDE, "look.json")))
HALF, BEVEL, DEEP = 0.5 - LOOK["gap"] / 2, LOOK["bevel"], LOOK["coloured_depth"]
INNER, RIM = LOOK["round"]["inner"], LOOK["round"]["rim"]
SIDE = {"U": "yellow", "D": "white", "F": "blue", "B": "green", "R": "red", "L": "orange"}
T.GRID = 0.02                                                   # coarser than the 3x3's: a 7x7 has 218 pieces; the normals are exact all the same
_mesh = {}


def scene(samples):
    _mesh.clear()                                               # a new scene forgets the old meshes
    return B.scene(samples)


# ---- the three kinds of pieces: how far a point is from the surface (below 0: inside) --------------------------------
def side(a, b, rim_a, rim_b):
    """A side seen straight on: a square. rim_a: on its + side in direction a the cube ends, so the corners there are nearly sharp."""
    d = np.maximum(abs(a), abs(b)) - HALF
    for sa in (1, -1):
        for sb in (1, -1):
            r = RIM if (rim_a and sa > 0) or (rim_b and sb > 0) else INNER
            p, q = sa * a - HALF + r, sb * b - HALF + r
            d = np.where((p > 0) & (q > 0), np.hypot(p, q) - r, d)
    return d


def slab(t): return abs(t) - HALF


def corner(x, y, z):
    return np.maximum.reduce([B.joined(side(x, y, 1, 1), slab(z), BEVEL), B.joined(side(y, z, 1, 1), slab(x), BEVEL), B.joined(side(x, z, 1, 1), slab(y), BEVEL)])


def edge(x, y, z):                                              # its two sides look up (y) and to the front (z)
    return np.maximum.reduce([B.joined(side(x, y, 0, 1), slab(z), BEVEL), B.joined(side(x, z, 0, 1), slab(y), BEVEL), slab(x)])


def centre(x, y, z):                                            # its side looks to the front (z)
    return B.joined(side(x, y, 0, 0), slab(z), BEVEL)


KINDS = {1: ((0, 0, 1), centre), 2: ((0, 1, 1), edge), 3: ((1, 1, 1), corner)}


def outward(n, p): return tuple(0 if abs(c) < n - 1 else 1 if c > 0 else -1 for c in p)


def piece(n, p, colours, turn=None):
    o = outward(n, p); kind = sum(map(abs, o)); base, f = KINDS[kind]
    out = [i for i in range(3) if base[i]]

    def slots(mid):
        m = mid[:, out]
        return np.where(m.max(1) > 0.5 - DEEP, m.argmax(1), len(out))

    m = T.spin(base, o)
    names = tuple(colours[tuple(int(k) for k in m[:, i])] for i in out)
    at = (B.TURN @ (turn or Matrix.Identity(3))).to_4x4() @ Matrix.Translation(np.array(p) / 2)
    if (o, names) in _mesh:                                     # the same piece in another place: one mesh for both
        same = bpy.data.objects.new("piece", _mesh[o, names])
        bpy.context.collection.objects.link(same)
        same.matrix_world = at
        return
    v, tri, slot, nn = T.net(("big", kind), f, slots)
    _mesh[o, names] = B.add("piece", v @ m.T, tri, slot, nn @ m.T, [B.material(c) for c in names] + [B.material("inside")], at).data


def cube(n, pieces, turns=()):
    """turns: ((outward direction, number of the layer from that side, degrees clockwise), ...): these layers are on their way."""
    for p, colours in pieces.items():
        m = None
        for way, k, deg in turns:
            i = B.axis_of(way)
            if p[i] * way[i] == n + 1 - 2 * k:
                m = B.layer(way, deg)
        piece(n, p, colours, m)
    B.solid("uv_sphere", "inside", Matrix.Identity(4), radius=n / 2 - LOOK["core_in"], segments=96, ring_count=48)


def pieces(c, grey=lambda home, face: False):
    """The pieces of a model.Cube in the site's colours. grey(place the sticker came from): True = it doesn't matter."""
    out = {}
    for (p, (axis, sign)), colour, j in zip(c.places, c.colours(), c.state):
        way = tuple(sign if k == axis else 0 for k in range(3))
        out.setdefault(p, {})[way] = "grey" if grey(c.places[j], colour) else SIDE[colour]
    return out


def plate(n, colours, way, out):
    """A floating face: the n x n sides that look in the direction way, out from the middle, their colour towards the cube.
    colours: {piece: colour name}."""
    thick, i = 0.12, B.axis_of(way)
    for p, c in colours.items():
        o = outward(n, p); w = [o[k] if k != i else 0 for k in range(3)]; rims = sum(map(abs, w))
        f = lambda x, y, z: B.joined(side(x, y, rims == 2, rims > 0), abs(z) - thick / 2, BEVEL)
        v, tri, slot, nn = T.net(("big plate", rims), f, lambda mid: np.zeros(len(mid), int))
        z = -np.array(way, float)                               # the net's + sides go where the cube ends, its z to the cube
        ys = [np.array([w[k] if k == q else 0 for k in range(3)], float) for q in range(3) if w[q]] or [np.eye(3)[(i + 1) % 3]]
        y = next(y for y in ys if rims < 2 or np.cross(y, z) @ np.array(w) > 0)
        m = np.stack([np.cross(y, z), y, z], 1)
        at = np.array([p[k] / 2 if k != i else 0 for k in range(3)]) + np.array(way) * (out + thick / 2)
        B.add("plate", v @ m.T + at, tri, slot, nn @ m.T, [B.material(c)], B.TURN.to_4x4())
    dark = [way[k] * (out + thick + 0.01) for k in range(3)]    # behind it, so that the gaps and the holes are dark
    size = [n - 0.1] * 3
    size[i] = 0.02
    B.solid("cube", "inside", B.TURN.to_4x4() @ Matrix.Translation(dark) @ Matrix.Diagonal((*size, 1)), size=1)
