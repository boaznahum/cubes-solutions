"""Boaz's bandaged 3x3 with 2x1 tiles as a Blender drawing: black pieces, raised coloured tiles (#242). All numbers of the
look are in guides/bandaged-3x3-tiles/look.json, from the photos in photos/. The scene, camera and lights come from the
2x2's drawing (tools/2x2/cube3d.py), so that all cubes stand in the same light.

    import cube3d as C
    sc = C.B.scene(32); C.cube(model.tiles(state)); C.B.guide_view(sc, scale, w, h); C.B.rim(C.B.render(sc))

tiles: [(colour name, outward direction, (place,) or (place, place))], places (-1..1, -1..1, -1..1).
Axes as in guides/bandaged-3x3-tiles/model.py: right, up, front. pip install bpy pillow numpy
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
B = importlib.util.module_from_spec(_spec)                      # a copy of our own: its look is changed to this cube's
_spec.loader.exec_module(B)
LOOK = json.load(open(os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles", "look.json")))
B.LOOK = LOOK
TILE, BODY, ROUGH = LOOK["tile"], LOOK["body"], LOOK["rough"]
PLACES = [p for p in itertools.product((-1, 0, 1), repeat=3) if any(p)]


def black():
    m = B.material("inside")
    next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Roughness"].default_value = LOOK["inside_roughness"]
    return m


def tile_material(name):
    """The coloured plastic with its raised pattern."""
    m = bpy.data.materials.get("tile " + name)
    if m:
        return m
    m = B.material(name).copy()
    m.name = "tile " + name
    t = m.node_tree
    b = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
    at, noise, bump = (t.nodes.new(k) for k in ("ShaderNodeTexCoord", "ShaderNodeTexNoise", "ShaderNodeBump"))
    noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = ROUGH["scale"], 1
    bump.inputs["Strength"].default_value, bump.inputs["Distance"].default_value = ROUGH["strength"], 0.05
    t.links.new(at.outputs["Object"], noise.inputs["Vector"])
    t.links.new(noise.outputs[0], bump.inputs["Height"])
    t.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def tile_net(long, steps=8):
    """(points, triangles, normals) of a tile that lies on z = 0, its long side along x: upright sides, a round upper edge."""
    w, c, e, h = TILE["width"] / 2, TILE["corner"], TILE["edge"], TILE["height"]
    mid = [(sx * (w - c + (0.5 if long else 0)), sy * (w - c)) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    way = [(m, k * np.pi / 2 + a) for k, m in enumerate(mid) for a in np.linspace(0, np.pi / 2, steps + 1)]
    v, nn = [], []
    for z, s in [(0, 0)] + [(h - e + e * np.sin(s), s) for s in np.linspace(0, np.pi / 2, steps + 1)]:
        for (x, y), a in way:
            r = c - e * (1 - np.cos(s))
            v.append((x + r * np.cos(a), y + r * np.sin(a), z))
            nn.append((np.cos(s) * np.cos(a), np.cos(s) * np.sin(a), np.sin(s)))
    n, rows = len(way), len(v) // len(way)
    tri = [t for r in range(rows - 1) for i in range(n) for j in [(i + 1) % n]
           for t in ((r * n + i, r * n + j, r * n + n + j), (r * n + i, r * n + n + j, r * n + n + i))]
    v.append((0, 0, h))
    nn.append((0, 0, 1))
    tri += [((rows - 1) * n + i, (rows - 1) * n + (i + 1) % n, len(v) - 1) for i in range(n)]
    return np.array(v), np.array(tri), np.array(nn)


NET = {long: tile_net(long) for long in (False, True)}


def tile(colour, n, places, turn=None, out=1.5 - (1 - BODY["width"]) / 2, back=False):
    """One tile on side n; out: how far from the middle of the cube it lies. back: it looks towards the cube (a floating side)."""
    v, tri, nn = NET[len(places) == 2]
    z = np.array(n, float) * (-1 if back else 1)
    x = np.subtract(*places[::-1]).astype(float) if len(places) == 2 else np.roll(np.abs(z), 1)
    m = np.stack([x, np.cross(z, x), z], 1)
    at = np.mean(places, 0) * (1 - np.abs(n)) + np.array(n) * out
    B.add("tile", v @ m.T + at, tri, np.zeros(len(tri), int), nn @ m.T, [tile_material(colour)], (B.TURN @ (turn or Matrix.Identity(3))).to_4x4())


def box(at, size, edge, turn=None):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.data.transform(Matrix.Diagonal((*size, 1)))
    o.data.materials.append(black())
    for f in o.data.polygons:
        f.use_smooth = True
    b = o.modifiers.new("round", "BEVEL")
    b.width, b.segments, b.harden_normals = edge, 4, True
    o.matrix_world = (B.TURN @ (turn or Matrix.Identity(3))).to_4x4() @ Matrix.Translation(at)


def cube(tiles, turns=()):
    """turns: ((outward direction of a layer, degrees clockwise), ...): those layers are on their way."""
    def turn(p):
        for side, deg in turns:
            i = B.axis_of(side)
            if p[i] == side[i]:
                return B.layer(side, deg)
        return None

    for p in PLACES:
        box(p, [BODY["width"]] * 3, BODY["edge"], turn(p))
    for a, b in {tuple(sorted(ps)) for _, _, ps in tiles if len(ps) == 2}:           # what holds two joined pieces together
        assert not turns or turn(a) == turn(b), "a long tile would be torn"
        box(np.mean((a, b), 0), [BODY["joint"]] * 3, BODY["edge"], turn(a))
    for colour, n, ps in tiles:
        tile(colour, n, ps, turn(ps[0]))
    B.solid("uv_sphere", "inside", Matrix.Identity(4), radius=LOOK["core"], segments=96, ring_count=48)


def plate(tiles, n, out):
    """A floating side: the tiles of side n, out from the middle, with the colour towards the cube, on a thin black board."""
    i, thick = B.axis_of(n), 0.12
    for colour, m, ps in tiles:
        if tuple(m) == tuple(n):
            tile(colour, n, ps, out=out + TILE["height"], back=True)
    size = [2 + BODY["width"]] * 3
    size[i] = thick
    box([k * (out + TILE["height"] + thick / 2) for k in n], size, BODY["edge"])
