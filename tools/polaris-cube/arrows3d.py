"""The arrow of a move as a solid thing in the Blender scene of real3d.py: the axis straight out of the corner and a ring
round it whose head shows the way (Boaz, 2026-12-29, #217). The shapes and sizes are the app's
(apps/polaris-cube/src/solid.js and arrows.js). Only real3d_guide.py uses it.

put(corner, way, wide, eye, ink) adds one arrow, clear() takes all away. The light of the cube falls on it, it throws a
shadow, and what stands before it hides it. The white edge is a second, thicker body of which only the far side is seen.
"""
import numpy as np

EDGE = 0.022                # how much thicker the white body is
TURN, TWIST, WHOLE = 0.66, 0.42, 0.8    # the ring of half the puzzle, of one corner, and of the whole puzzle
RING = 1.24                 # where the ring is, in corners from the middle
TILT = 0.36                 # a ring seen from its edge is only a line: it leans so much towards the reader
VERSION = "1de0109c"        # part of the name of a finished drawing: change it when an arrow looks different


def unit(v):
    return v / (np.linalg.norm(v) or 1)


def sweep(net, circles, around=48):
    """Circles round a line, each (middle, direction, radius), joined to a skin; net = (points, faces)."""
    pts, faces = net
    first, side = len(pts), None
    for m, d, r in circles:
        if side is None:
            side = np.cross(d, [0, 1, 0] if abs(d[1]) < 0.9 else [1, 0, 0])
        side = unit(side - (side @ d) * d)
        up = np.cross(d, side)
        pts += [m + r * (side * np.cos(a) + up * np.sin(a)) for a in np.arange(around) / around * 2 * np.pi]
    for j in range(len(circles) - 1):
        for i in range(around):
            a, b = first + j * around + i, first + j * around + (i + 1) % around
            faces.append((a, b, b + around, a + around))


def rod(net, line, r, long, wide, more):
    """A rod along the points of `line`, round at its start, with a cone at its end. more: so much thicker everywhere."""
    line = [np.asarray(p, float) for p in line]
    dirs = [unit(line[min(i + 1, len(line) - 1)] - line[max(i - 1, 0)]) for i in range(len(line))]
    R, W, end, d = r + more, wide + more, line[-1], dirs[-1]
    start = [(line[0] - dirs[0] * R * k, dirs[0], R * np.sqrt(1 - k * k)) for k in (0.9999, 0.95, 0.8, 0.5, 0.2)]
    sweep(net, start + [(p, q, R) for p, q in zip(line, dirs)])
    back, tip = end - d * more, end + d * (long + more * 2.2)
    sweep(net, [(back, d, W * 0.001), (back, d, W * 0.93), (back + d * 0.012, d, W), (tip - d * 0.03, d, W * 0.06), (tip, d, W * 0.001)])


def edge_on(c, eye):
    return bool(abs(unit(np.asarray(eye, float)) @ unit(np.asarray(c, float))) < 0.2)


def lines(c, way, wide, eye):
    """The two lines of an arrow: the axis and the ring. eye: the direction to the reader's eye."""
    c, eye = np.asarray(c, float), unit(np.asarray(eye, float))
    k = unit(c)
    out = eye - (eye @ k) * k
    far = 0.97 + max(0.53, min(1.05, 0.35 / np.linalg.norm(out)))              # longer if it points at us
    if edge_on(c, eye):
        k = unit(k + TILT * eye)
        out = eye - (eye @ k) * k
    u = unit(out)
    sign = 1 if way == "ccw" else -1
    ring = [c * RING + wide * (np.cos(t) * u + np.sin(t) * np.cross(k, u)) for t in np.radians(np.linspace(-245, 40, 90)) * sign]
    return [c * f for f in (0.9, 0.95, 1, far - 0.22)], ring


def material(name, ink, edge=False, flat=None):
    """Purple as the cube's plastic; edge: white that shines by itself, and only on the side turned away from the eye.
    flat: a number instead, for the picture that holds numbers."""
    import bpy
    import real3d as R
    name = f"arrow {name} {ink} {flat}"
    m = bpy.data.materials.get(name)
    if m:
        return m
    if not edge and flat is None:
        return R.material(name, ink)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    e, o = t.nodes.new("ShaderNodeEmission"), t.nodes.new("ShaderNodeOutputMaterial")
    e.inputs["Color"].default_value = (1, 1, 1, 1) if flat is None else (flat / 255,) * 3 + (1,)
    if not edge:
        t.links.new(e.outputs[0], o.inputs["Surface"])
        return m
    g, mix, clear_ = t.nodes.new("ShaderNodeNewGeometry"), t.nodes.new("ShaderNodeMixShader"), t.nodes.new("ShaderNodeBsdfTransparent")
    t.links.new(g.outputs["Backfacing"], mix.inputs[0])
    t.links.new(clear_.outputs[0], mix.inputs[1])
    t.links.new(e.outputs[0], mix.inputs[2])
    t.links.new(mix.outputs[0], o.inputs["Surface"])
    return m


def clear():
    import bpy
    for o in put.objects:
        bpy.data.objects.remove(o)
    put.objects = []


def put(c, way, wide, eye, ink):
    import bpy
    axis, ring = lines(c, way, wide, eye)
    for name, more in (("body", 0), ("edge", EDGE)):
        net = ([], [])
        rod(net, axis, 0.055, 0.4, 0.13, more)
        rod(net, ring, 0.045, 0.29, 0.12, more)
        me = bpy.data.meshes.new(name)
        me.from_pydata([(p[0], -p[2], p[1]) for p in net[0]], [], net[1])      # as real3d.to_blender
        me.update()
        for p in me.polygons:
            p.use_smooth = True
        o = bpy.data.objects.new(f"arrow {name}", me)
        bpy.context.scene.collection.objects.link(o)
        me.materials.append(material(name, tuple(ink), edge=bool(more)))
        if more:                                             # the eye alone sees it
            for ray in ("diffuse", "glossy", "transmission", "volume_scatter", "shadow"):
                setattr(o, "visible_" + ray, False)
        o["arrow"] = 254 if more else 253
        put.objects.append(o)


put.objects = []
