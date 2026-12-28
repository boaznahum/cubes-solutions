"""Boaz's GAN 3x3 as a Blender drawing: coloured plastic, no stickers, no black border (#185). All numbers of the look are
in guides/beginner-3x3/look.json, measured on the photos in photos/. The scene, camera, lights and the net of a shape come
from the 2x2's drawing (tools/2x2/cube3d.py), so that both cubes stand in the same light.

    import cube3d as C          # or by its path, when the 2x2's is loaded too
    sc = C.B.scene(32); C.cube(pieces); C.B.guide_view(sc, scale, w, h); C.B.render(sc)

pieces: {piece: {outward direction: colour name}}, piece = (-1..1, -1..1, -1..1) without the middle.
Axes as in guides/beginner-3x3/model.py: right, up, front. pip install bpy pillow numpy scikit-image
"""
import importlib.util
import itertools
import json
import os

import bpy
import numpy as np
from mathutils import Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("base_2x2", os.path.join(HERE, "..", "2x2", "cube3d.py"))
B = importlib.util.module_from_spec(_spec)                      # a copy of our own: its look is changed to the 3x3's
_spec.loader.exec_module(B)
LOOK = json.load(open(os.path.join(HERE, "..", "..", "guides", "beginner-3x3", "look.json")))
B.LOOK = LOOK
HALF = 0.5 - LOOK["gap"] / 2
ROUND, BEVEL = LOOK["corner_round"], LOOK["bevel"]
BOW, END = LOOK["edge_piece"]["bow"], LOOK["edge_piece"]["round"]
CENTRE, DEPTH, RING = LOOK["centre"], LOOK["coloured_depth"], LOOK["ring"]
GRID = 0.01                                                     # the step of the net a piece is made on
PIECES = [p for p in itertools.product((-1, 0, 1), repeat=3) if any(p)]


def material(name):
    if name != "ring":
        return B.material(name)
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = B.linear(RING["colour"])
    b.inputs["Roughness"].default_value = 0.2
    return m


# ---- the three kinds of pieces: how far a point is from the surface (below 0: inside) --------------------------------
def square(a, b):
    p, q = abs(a) - HALF + ROUND, abs(b) - HALF + ROUND
    return np.hypot(np.maximum(p, 0), np.maximum(q, 0)) + np.minimum(np.maximum(p, q), 0) - ROUND


def tongue(u, w):
    """An edge piece's side: w goes out to the edge of the cube. Straight there; towards the centre a bow with two rounds."""
    xc, cy, r = HALF - END, BOW - HALF, BOW - END
    wv = cy - np.sqrt(r * r - xc * xc)                          # the middles of the two rounds: (±xc, wv)
    p, q = abs(u) - xc, w - wv
    d = np.maximum(p, np.hypot(u, w - cy) - r)
    tip = (q <= 0) & (p - q * xc / (wv - cy) >= 0)
    d = np.where(tip, np.hypot(p, q), d) - END
    return np.where(w > 0, square(u, w), d)


def cut_square(a, b):
    return B.joined(square(a, b), np.hypot(a, b) - CENTRE["circle"], 0.01)


def slab(t):
    return abs(t) - HALF


def corner(x, y, z):
    return np.maximum.reduce([B.joined(square(x, y), slab(z), BEVEL), B.joined(square(y, z), slab(x), BEVEL), B.joined(square(x, z), slab(y), BEVEL)])


def edge(x, y, z):                                              # its two sides look up (y) and to the front (z)
    return np.maximum.reduce([B.joined(tongue(x, y), slab(z), BEVEL), B.joined(tongue(x, z), slab(y), BEVEL), B.joined(square(y, z), slab(x), BEVEL)])


def centre(x, y, z):                                            # its side looks to the front (z)
    k = CENTRE["slope"]
    top = (z - HALF + k * (np.hypot(x, y) - CENTRE["flat_top"])) / np.sqrt(1 + k * k)
    return B.joined(cut_square(x, y), B.joined(slab(z), top, 0.015), 0.02)


KINDS = {1: ((0, 0, 1), centre), 2: ((0, 1, 1), edge), 3: ((1, 1, 1), corner)}
SIDES = {1: cut_square, 2: tongue, 3: square}
_net = {}


def net(key, f, slots):
    """(points, triangles, slot of each triangle, normals), made once."""
    if key not in _net:
        from skimage.measure import marching_cubes              # here, so that the videos, with their saved nets, do without it
        t = np.arange(-0.5 - 2 * GRID, 0.5 + 3 * GRID, GRID)
        v, tri, _, _ = marching_cubes(f(*np.meshgrid(t, t, t, indexing="ij")).astype(np.float32), 0, spacing=(GRID,) * 3)
        v = v + t[0]
        e = 2e-3
        n = np.stack([f(*(v + e * k).T) - f(*(v - e * k).T) for k in np.eye(3)], 1)
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        a, b, c = (v[tri[:, k]] for k in range(3))
        if (np.einsum("ij,ij->i", np.cross(b - a, c - a), n[tri[:, 0]]) < 0).mean() > 0.5:
            tri = tri[:, ::-1]
        _net[key] = v, tri, slots((a + b + c) / 3), n
    return _net[key]


def spin(base, p):
    """A turn of the whole cube that brings the piece base to p."""
    for perm in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            m = np.zeros((3, 3))
            for i in range(3):
                m[i, perm[i]] = s[i]
            if np.linalg.det(m) > 0 and tuple(m @ base) == tuple(p):
                return m
    raise ValueError(p)


def piece(p, colours, turn=None):
    kind = sum(map(abs, p))
    base, f = KINDS[kind]
    out = [i for i in range(3) if base[i]]
    deep = DEPTH["centre" if kind == 1 else "piece"]

    def slots(mid):
        m = mid[:, out]
        return np.where(m.max(1) > 0.5 - deep, m.argmax(1), len(out))

    v, tri, slot, n = net(kind, f, slots)
    m = spin(base, p)
    mats = [material(colours[tuple(int(k) for k in m[:, i])]) for i in out] + [material("inside")]
    at = (B.TURN @ (turn or Matrix.Identity(3))).to_4x4()
    B.add("piece", v @ m.T + np.array(p), tri, slot, n @ m.T, mats, at)
    if kind == 3:
        for i in range(3):                                      # the clear ring, on the three inner sides
            c = [k * (1 + RING["out"]) for k in p]
            c[i] = p[i] * (1 - HALF)
            bpy.ops.mesh.primitive_torus_add(major_radius=RING["radius"], minor_radius=RING["thick"], major_segments=48, minor_segments=8)
            o = bpy.context.object
            o.data.materials.append(material("ring"))
            o.matrix_world = at @ Matrix.Translation(c) @ B.frame([-p[i] if k == i else 0 for k in range(3)]).to_4x4()


def cube(pieces, turns=()):
    """turns: ((outward direction of a layer, degrees clockwise), ...): those layers are on their way."""
    for p, colours in pieces.items():
        m = None
        for side, deg in turns:
            i = B.axis_of(side)
            if p[i] == side[i]:
                m = B.layer(side, deg)
        piece(p, colours, m)
    B.solid("uv_sphere", "inside", Matrix.Identity(4), radius=LOOK["core"], segments=96, ring_count=48)


def plate(n, colours, out):
    """A floating face: the nine coloured sides of face n, out from the middle, with the colour towards the cube.
    colours: {piece: colour name}."""
    thick, i = 0.12, B.axis_of(n)
    for p, c in colours.items():
        kind = sum(map(abs, p))
        flat = lambda x, y, z, f=SIDES[kind]: B.joined(f(x, y), abs(z) - thick / 2, BEVEL)
        v, tri, slot, nn = net(("plate", kind), flat, lambda mid: np.zeros(len(mid), int))
        w = [p[k] if k != i else 0 for k in range(3)]           # the net's y goes where the piece points, its z to the cube
        y = np.array(w if kind == 2 else [1 if k == (i + 1) % 3 else 0 for k in range(3)], float)
        z = -np.array(n, float)
        m = np.stack([np.cross(y, z), y, z], 1)
        B.add("plate", v @ m.T + np.array(w) + np.array(n) * (out + thick / 2), tri, slot, nn @ m.T, [material(c)], B.TURN.to_4x4())
    dark = [n[k] * (out + thick + 0.01) for k in range(3)]      # behind it, so that the gaps and the holes are dark
    size = [2.9] * 3
    size[i] = 0.02
    B.solid("cube", "inside", B.TURN.to_4x4() @ Matrix.Translation(dark) @ Matrix.Diagonal((*size, 1)), size=1)
