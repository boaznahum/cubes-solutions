"""Does any piece pass through another one while the cube moves? Measured on the drawn meshes, bevels and skirts included.

    python3 through.py [STEP]                # degrees between two positions (default 5): the twist 0..60, then the turn 0..120
    python3 through.py 5 --part 1/4          # only every fourth position, to share the work between programs
    python3 through.py 1 --only twist 20 30  # only this stretch

At every position: points all over the surface of each moving body (closer than 0.02 together; half an edge of the cube
= 1). A point inside another body counts with its depth, the way to that body's nearest surface. Bodies: each star,
each leaf, each corner, with the skirts under it (a turn's cut goes between a corner and a leaf, so they are apart there); two
bodies that don't move against each other since the solved cube are left out. The dark ball inside is left out: it only closes the view through the gaps.
The dark bands of a hairline that real3d.py hides at a position are left out there too.
Prints for each position the deepest point, the pair, and how many points are deeper than 0.002 (about 0.06 mm).
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import real3d as P  # noqa: E402

DEEP, CLOSE = 0.002, 0.02
TO = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)


def triangles(o, dg):
    e = o.evaluated_get(dg)
    m = e.to_mesh()
    m.calc_loop_triangles()
    v = np.array([x.co[:] for x in m.vertices])
    t = np.array([x.vertices[:] for x in m.loop_triangles])
    e.to_mesh_clear()
    return v @ TO, t                       # back to the model's axes; the piece's own place in the solved cube


def points(v, t):
    out = [v]
    for a, b, c in v[t]:
        n = int(np.ceil(max(np.linalg.norm(a - b), np.linalg.norm(b - c), np.linalg.norm(c - a)) / CLOSE))
        if n > 1:
            i, j = np.meshgrid(range(n + 1), range(n + 1))
            i, j = i[i + j <= n] / n, j[i + j <= n] / n
            out.append(a + np.outer(i, b - a) + np.outer(j, c - a))
    p = np.concatenate(out)                # every corner of the mesh, and one point in each cell of 0.01: long thin
    _, first = np.unique(np.round(p[len(v):] / 0.01), axis=0, return_index=True)       # triangles give millions
    return np.unique(np.round(np.concatenate([v, p[len(v):][first]]), 5), axis=0)


def inside(tree, p):
    """The depth of p in the closed mesh of `tree`, 0 if it is outside. Three rays must agree."""
    from mathutils import Vector
    hits = 0
    for d in ((0.31, 0.52, 0.79), (-0.71, 0.23, 0.41), (0.12, -0.87, 0.33)):
        d, at, n = Vector(d).normalized(), Vector(p), 0
        while True:
            h = tree.ray_cast(at, d)
            if h[0] is None:
                break
            n, at = n + 1, h[0] + d * 1e-5
        hits += n % 2
    return tree.find_nearest(Vector(p))[3] if hits == 3 else 0


def main():
    import bpy
    from mathutils.bvhtree import BVHTree
    step = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
    P.build()
    dg = bpy.context.evaluated_depsgraph_get()
    bodies = {}                            # body: [(points, tree, is it a skirt?)], one for each closed mesh
    for q, o in P.build.pieces.items():
        for ob in [o] + list(o.children):
            v, t = triangles(ob, dg)
            bodies.setdefault(q, []).append((points(v, t), BVHTree.FromPolygons(v.tolist(), t.tolist()), ob.name))
    r = max(np.linalg.norm(x[0], axis=1).max() for b in bodies.values() for x in b)
    print(len(bodies), "bodies,", sum(len(x[0]) for b in bodies.values() for x in b), f"points, farthest {r:.3f}")
    n1, n2 = round(60 / step), round(120 / step)
    places = [("twist", 60 * i / n1, 0) for i in range(n1 + 1)] + [("turn", 60, 120 * i / n2) for i in range(1, n2 + 1)]
    if "--only" in sys.argv:
        i = sys.argv.index("--only")
        move, lo, hi = sys.argv[i + 1], float(sys.argv[i + 2]), float(sys.argv[i + 3])
        places = [x for x in places if x[0] == move and lo - 1e-6 < x[1 if move == "twist" else 2] < hi + 1e-6]
    k, n = map(int, sys.argv[sys.argv.index("--part") + 1].split("/")) if "--part" in sys.argv else (1, 1)
    for what, twist, turn in places[k - 1::n]:
        ms = P.matrices(twist, ("URF", turn) if turn else None)
        P.pose(twist, ("URF", turn) if turn else None)
        hidden = {o.name for q in P.build.pieces.values() for o in q.children if o.hide_render}
        worst, count, pairs = (0, None, None), 0, {}
        for a, A in bodies.items():
            for b, B in bodies.items():
                rel = ms[b].T @ ms[a]
                if a == b or np.allclose(rel, np.eye(3)):
                    continue
                for pa, _, na in A:
                    if na in hidden:
                        continue
                    w = pa @ rel.T
                    for pb, tree, nb in B:
                        if nb in hidden:
                            continue
                        lo, hi = pb.min(0) + DEEP, pb.max(0) - DEEP
                        for p in w[np.all((w > lo) & (w < hi), axis=1)]:
                            d = inside(tree, p)
                            if d > DEEP:
                                count += 1
                                k = "/".join(sorted((na.split("-")[0], nb.split("-")[0])))
                                pairs[k] = max(pairs.get(k, 0), d)
                            if d > worst[0]:
                                worst = d, na, nb, np.round(ms[b] @ p, 3).tolist()
        print(f"{what} {twist:5.1f} {turn:5.1f}: deepest {worst[0]:.4f}, {count} points", {k: round(v, 4) for k, v in pairs.items()}, worst[1:], flush=True)


if __name__ == "__main__":
    main()
