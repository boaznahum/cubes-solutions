"""The Polaris Cube drawn by Blender: realistic pictures and clips from a model.py state, a pose and a point of view.

Made once for the whole cube (the guide's pictures, the app and the videos), so there is one look. The pieces are
video's stand-in (tools/polaris-cube/video/standin.py, 9f11373a), chosen by the QA on 2026-12-26: whole solid pieces
of coloured plastic, as on Boaz's stickerless puzzle, a dark core, checked against model.py. Colours and light are
the guide's, from the photos taken in good light. The look (grooves, rounding, shine) is from his sharp photos of
2026-12-29, photos/corner-solved-red-blue-white-*.jpg; look_trial.py draws the model beside them.

Every cut of the puzzle goes through its centre, so each piece is a cone from the centre over its outline on the
cube's surface (half edge = 1). The outlines, on the face z = 1 with the middle at (0, 0):
  - corner / leaf: the plane y = 0.2 (1 + x). After the half twist it is the plane of a turn, so no leaf stands in a cut;
  - the star's tips and inner corners and the leaf's third side: read on the straight photos of the solved faces. The
    star's sides are straight there. A corner with its leaves stays inside a round cone about the diagonal, so it can twist.

    pip install bpy pillow numpy           # Blender as a Python package
    python3 real3d.py                      # checks shapes and poses against the guide's model.py, draws nothing
    python3 real3d.py OUT_DIR [--px N] [--samples N] [--gpu]    # also draws the sample stills

    import real3d
    real3d.build(state, grey=())           # once: the 38 pieces in the colours of a model.py state (turning position)
    real3d.pose(twist=60, turn=("URF", 120))   # each frame: degrees, anticlockwise seen from outside that corner
    real3d.render("out.png", front="F", top="U", yaw=-28, pitch=24, px=900)
    real3d.picture(state, "out.png", turning=("URF", 60))   # one still; turning counts clockwise, as render.py's

twist: one number for all 8 corners (0 = cube shape, 60 = turning position) or {corner: degrees}. "Right down" (URF')
is turn=("URF", 120). grey: places drawn grey, as model.py names them: ("star", n), ("corner", p), ("leaf", p, f).
Render settings as the other guides': orthographic camera, three area lights, one square on to each face that is seen,
a weak bluish world, no floor and no shadow, a see-through background, Cycles with denoising, "Standard" colours.
--gpu switches the graphics card on (graphics_card(): OptiX, else CUDA), for the hardware session.
"""
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "polaris-cube")
sys.path.insert(0, GUIDE)
from model import AXIS, CORNERS, FACE, START, cname, corner, faces_of, rot, run  # noqa: E402

GAP = 0.008                                # half the groove between corner and leaf, as a change of the slope 0.2
INNER = 0.38                               # the pieces end here, on the dark core
STAR_DEPTH = 0.09                          # the star is a plate; below it the corners' skirts, then the dark inside
TIP, INNER_CORNER = (0.985, 0.0), (0.25, 0.25)     # the star's outer edge: straight arms between its tips and its
#   inner bends, measured by the QA on the white and the red photo (star_leaf_measure.py). The tips are pointed and
#   the bends tight, as on Boaz's sharp photos from a corner (2026-12-29): rounded from 0.05 and from 0.06.
LEAF_END, LEAF_BLUNT, LEAF_FOOT = 0.43, 0.222, 0.012   # the leaf: its blunt end at x = LEAF_END, from the cut line
#   down to LEAF_BLUNT, and its foot this far from the edge's middle. So the groove along the star is wide at the
#   star's bend and narrow at its tip, as on the photos; a foot farther off lets one see through beside the tip.
# The look of 2026-12-29 (Boaz: "It's not similar to my real Polaris cube"; he approved the trial): clear grooves
# with rounded lips between thick rounded pieces, a floor in the grooves, a soft shine, no black inside.
FLOOR = 0.34         # the floor of the groove round a star: the skirts reach out as far as a star with its tips on
#   the edges and this bend
STEM = 0.30          # under its middle a star has a stem down to the inside, so wide for each 1 of depth: without
#   it one sees right through the puzzle beside a star's tip. It keeps within 17 degrees of the face's axis; the
#   corners with their leaves fill round cones that end 20 degrees from it.
BEVEL, BEVEL_TOP = 0.085, 0.55   # the rounding of a piece's edges, and how much of it round its top
LIP = 0.02           # the lips of the grooves between a corner and its leaves are rounded too
SKIRT_TOP = 0.84     # the skirts begin this far from the centre, as a part of the way to the face
SKIRT_ROOM = 0.006   # while it twists, the top of a skirt stays this far under the plates of the stars
SKIRT = 34.45        # degrees: a corner with its leaves fills this round cone about its diagonal (its leaves' feet are
#   on it). Below the star plates the cone is filled too, a skirt of the same colour: no background through the gaps
# Below the surface a corner with its leaves is round about its diagonal, so it twists past the stars' plates: at each
# height on the diagonal no farther out than this, 0.004 of room to the whole plate (QA's twist_room.py, 2026-12-27).
# Above and below the stars the radius just grows, so the body is smooth there. Not in the top RIM: the outlines win.
PROFILE = [(0.60, 0.879), (0.70, 0.729), (0.80, 0.543), (0.82, 0.535), (0.84, 0.532), (0.86, 0.533), (0.88, 0.538),
           (0.90, 0.548), (0.92, 0.560), (0.94, 0.572), (0.96, 0.584), (0.98, 0.597), (1.00, 0.610), (1.02, 0.626),
           (1.04, 0.646), (1.06, 0.671), (1.08, 0.698), (1.10, 0.727), (1.12, 0.758), (1.20, 0.929), (1.30, 1.129)]
#   (anew on 2026-12-29 for the thicker star: twist_room.py prints it)
RIM = 0.006          # the top of a piece, under its rounded rim, is not cut round; no more, or a twist carries this uncut
#   strip down into a star's plate (0.02: 0.0064 deep at 24 degrees)
# Colours of Boaz's puzzle, from the faces turned to the light in start-cube-white-red-green.jpg,
# start-turning-white.jpg and midturn-2-yellow-star-front.jpg (the straight photos are washed out).
# Yellow and orange a little stronger (2026-12-26), so a clip needs no extra light on the front.
COLOUR = {"U": (250, 105, 18), "D": (236, 30, 42), "F": (246, 218, 20),
          "B": (234, 234, 230), "R": (104, 212, 80), "L": (4, 86, 160)}   # blue less violet (2026-12-27)
GREY = (169, 167, 161)
DARK = (72, 68, 64)  # the inside: a shadow, not a black hole
BELOW = 700          # a weak fourth light on the face opposite the top: a face seen from below stays white, as in
#   the photos (2026-12-27); in the usual views, from above, that face is not seen
LIGHT = 0.30         # a little more than the lights of the 3x3 (900, 950, 850), for a puzzle of half-edge 1
# The point of view, (yaw, pitch) with F in front and U on top. VIEW is the one of the guide, the app and the videos (Boaz, 2026-12-30:
# "From now I want D for all app guide and video , but remember the other options when asked Polaris other view options").
# A: as the 3x3 guide. B: the guide's of 2026-12-29. C: straight at the front. D: front, left and top seen; right, back, bottom hidden.
VIEWS = {"A": (45, 35.26), "B": (28, 24), "C": (8, 18), "D": (-25, 22)}
VIEW = VIEWS["D"]
ROUGH, COAT, WORLD = 0.32, 0.25, 0.2   # a soft shine, so that the rounded edges catch the light, and a weaker sky
#   than the 3x3's (0.45): the photos' lit faces are stronger in colour, measured with colour_measure.py (2026-12-26)


def vec(*v):
    return np.array(v, float)


def star_points(n, a, b, tip, bend):
    """The 8 points of a star's outline on the face n: its tips along a and b, a bend between each two."""
    return [vec(*n) + x * u + y * w for u, w in ((a, b), (b, -a), (-a, -b), (-b, a)) for x, y in (tip, bend)]


def outlines(gap=GAP):
    """{piece: [(face letter, its outline on that face)]}, in the cube shape. A piece: ("star", face), ("corner", corner)
    or ("leaf", corner, face): the same names as the places of model.py. gap = 0: a corner and its leaves touch."""
    out = {}
    for n in AXIS.values():
        a = next(vec(*f) for f in AXIS.values() if np.dot(f, n) == 0)
        b = np.cross(n, a)
        out[("star", n)] = [(FACE[n], star_points(n, a, b, TIP, INNER_CORNER))]
    k = 0.2 + gap
    for p in CORNERS:
        for n in faces_of(p):
            a, b = [vec(*f) for f in faces_of(p) if f != n]
            tip = k / (1 - k)
            shape = [(1, 1), (1, 2 * k), (tip, tip), (2 * k, 1)]
            out.setdefault(("corner", p), []).append((FACE[n], [vec(*n) + x * a + y * b for x, y in shape]))
    k = 0.2 - gap
    shape = [(1, 2 * k), (LEAF_END, k * (1 + LEAF_END)), (LEAF_END, LEAF_BLUNT), (1, LEAF_FOOT)]
    for p in CORNERS:
        for f in faces_of(p):
            g = rot(p, f)                                      # the leaf (p, f) lies on the edge of the faces f and g
            third = next(vec(*h) for h in faces_of(p) if h not in (f, g))
            out[("leaf", p, f)] = [(FACE[n], [vec(*n) + x * vec(*o) + y * third for x, y in shape])
                                   for n, o in ((f, g), (g, f))]
    return out


def spin(axis, deg):
    """Matrix: anticlockwise about `axis`, seen from outside."""
    k = vec(*axis) / np.linalg.norm(axis)
    t, K = math.radians(deg), np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * (K @ K)


OUTLINES = outlines()
MIDDLE = {q: np.mean([v for _, pts in faces for v in pts], axis=0) for q, faces in OUTLINES.items()}


def side(piece, name):
    """> 0: this piece turns with the half of corner `name`, when every corner is twisted half a click anticlockwise."""
    v = MIDDLE[piece]
    return float(np.dot(v if piece[0] == "star" else spin(piece[1], 60) @ v, corner(name)))


def matrices(twist=None, turn=None):
    """{piece: its 3 x 3 matrix}. twist: {corner: degrees}, or a number for all 8. turn: (corner, degrees)."""
    if not isinstance(twist, dict):
        twist = {cname(p): twist or 0 for p in CORNERS}
    if turn and turn[1]:
        stuck = [c for c in map(cname, CORNERS) if twist.get(c, 0) != 60]
        assert not stuck, f"nothing turns while these corners aren't twisted half a click: {stuck}"
    out = {}
    for q in OUTLINES:
        m = np.eye(3) if q[0] == "star" else spin(q[1], twist.get(cname(q[1]), 0))
        if turn and side(q, turn[0]) > 0:
            m = spin(corner(turn[0]), turn[1]) @ m
        out[q] = m
    return out


def check():
    """The shapes and poses against model.py."""
    for p in CORNERS:                                          # after the half twist no piece stands in any cut
        for q, faces in OUTLINES.items():
            m = np.eye(3) if q[0] == "star" else spin(q[1], 60)
            d = [np.dot(m @ v, p) for _, pts in faces for v in pts]
            assert min(d) > -1e-9 or max(d) < 1e-9, f"{q} stands in the cut of {cname(p)}"
    base, places = matrices(60), {}                            # every coloured surface: where it is, and which way it looks
    key = lambda m, q, i: tuple(np.round(np.r_[m @ np.mean(OUTLINES[q][i][1], axis=0),  # noqa: E731
                                               m @ AXIS[OUTLINES[q][i][0]]], 4) + 0.0)
    for q, faces in OUTLINES.items():
        for i in range(len(faces)):
            place = (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[faces[i][0]]) if q[0] == "corner" else q
            places[key(base[q], q, i)] = place, i
    for name in map(cname, CORNERS):
        for deg, move in ((120, name + "'"), (-120, name)):
            now, end = matrices(60, (name, deg)), run(move)
            for q, faces in OUTLINES.items():
                for i in range(len(faces)):
                    place, j = places[key(now[q], q, i)]
                    home = (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[faces[i][0]]) if q[0] == "corner" else q
                    assert end[place] == START[home] and i * (q[0] == "leaf") == j * (q[0] == "leaf"), (move, q)
    print("real3d.py: ok, no piece stands in a cut, and all 16 turns end as in model.py")


# --- Blender -----------------------------------------------------------------------------------------------------------

def to_blender(v):
    """Model (right, up, front) to Blender (right, back, up)."""
    return float(v[0]), float(-v[2]), float(v[1])


def linear(rgb):
    c = [x / 255 for x in rgb]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def piece_colours(state, q, grey=()):
    """The colour of each face of piece q (in the order of OUTLINES[q]) in `state`."""
    if q in grey:
        return [GREY] * len(OUTLINES[q])
    if q[0] == "star":
        return [COLOUR[state[(q[1], q[1])].split()[1]]]
    if q[0] == "corner":
        return [COLOUR[state[(q[1], AXIS[letter])].split()[1].split(".")[1]] for letter, _ in OUTLINES[q]]
    c, f = state[q].split()[1].split(".")
    return [COLOUR[f], COLOUR[FACE[rot(corner(c), AXIS[f])]]]


def material(name, colour, rough=0.35, coat=0.2):
    import bpy
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = linear(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    return m


def rounded(pts, radius):
    """An outline with rounded corners; the points on the cube's own edges stay. radius: a function of the point."""
    out = []
    for i, v in enumerate(pts):
        r = 0 if np.sum(np.abs(v) > 0.9999) > 1 else radius(v)
        if not r:
            out.append(v)
            continue
        u, w = pts[i - 1] - v, pts[(i + 1) % len(pts)] - v
        u, w = u / np.linalg.norm(u), w / np.linalg.norm(w)
        a, b = v + u * r, v + w * r
        out += [(1 - t) ** 2 * a + 2 * t * (1 - t) * v + t * t * b for t in np.linspace(0, 1, 9)]
    return out


ROUND = {"star": lambda v: 0.05 if np.sum(np.abs(v) > 0.8) > 1 else 0.06,     # how far from a point of an
         "corner": lambda v: 0.15, "leaf": lambda v: 0.045}                       # outline its rounding starts


def skirts():
    """{(corner, face): [outlines]}: the parts of a wider star's outline (tips on the edges, bend FLOOR) that lie
    inside the round cone about the corner's diagonal. Below the star plate the corner with its leaves fills them:
    the floor of the groove between the star and the leaves."""
    from shapely.geometry import Polygon
    out, skirts.whole = {}, {}                                 # whole: {(corner, face): outlines}, before the cuts of the turns
    cos = math.cos(math.radians(SKIRT))
    for n in AXIS.values():
        a = next(vec(*f) for f in AXIS.values() if np.dot(f, n) == 0)
        b = np.cross(n, a)
        star = Polygon([(v @ a, v @ b) for v in rounded(star_points(n, a, b, (1.0, 0.0), (FLOOR, FLOOR)), ROUND["star"])])
        for p in CORNERS:
            if np.dot(p, n) < 0:
                continue
            d = vec(*p) / math.sqrt(3)
            ring = []
            for phi in np.linspace(0, 2 * math.pi, 180, endpoint=False):   # the cone meets the face in an ellipse
                lo, hi, u = 0.0, 4.0, math.cos(phi) * a + math.sin(phi) * b
                for _ in range(40):
                    t = (lo + hi) / 2
                    v = vec(*p) + t * u
                    lo, hi = (t, hi) if v @ d / np.linalg.norm(v) > cos else (lo, t)
                ring.append((v @ a, v @ b))
            part = star.intersection(Polygon(ring))
            for deg in np.arange(2.5, 60.1, 2.5):              # a skirt may not come out beside a star while it twists:
                for m in spin(p, deg):                         # its top stays under the plates' undersides, 6 straight
                    for s in (1, -1):                          # cuts for each angle, together a smooth outline
                        w = -s * m * SKIRT_TOP
                        part = part.intersection(halfplane(1 - STAR_DEPTH - SKIRT_ROOM + w @ vec(*n), w @ a, w @ b,
                                                           inside=True))
            part = part.buffer(-0.035).buffer(0.035, quad_segs=8)   # round ends, no thin tongues
            skirts.whole[(p, n)] = [[vec(*n) + x * a + y * b for x, y in g.exterior.coords[:-1]] for g in polygons(part)]
            owners = []                                        # a turn's cut goes between a corner and a leaf: the part
            for f in faces_of(p):                              # of a skirt under a leaf goes with that leaf
                g, t = rot(p, f), next(h for h in faces_of(p) if h not in (f, rot(p, f)))
                m = vec(*t) - 0.2 * (vec(*f) + vec(*g))        # the turn's plane after the half twist
                leafside = part.intersection(halfplane(m @ vec(*n), m @ a, m @ b))
                part = part.difference(leafside)
                owners.append((("leaf", p, f), leafside))
            out[(p, n)] = [(q, [vec(*n) + x * a + y * b for x, y in g.exterior.coords[:-1]])
                           for q, region in owners + [(("corner", p), part)]
                           for g in polygons(region.buffer(-0.005, join_style=2)) if g.area > 1e-5]   # room at the cut
    return out


def polygons(g):
    return [g] if g.geom_type == "Polygon" else [x for x in getattr(g, "geoms", []) if x.geom_type == "Polygon"]


def halfplane(c, bx, by, big=4.0, inside=False):
    """The polygon of the points (x, y) of the square of side 2 big where c + bx x + by y < 0 (inside: > 0)."""
    if inside:
        c, bx, by = -c, -bx, -by
    from shapely.geometry import Polygon
    box = [(-big, -big), (big, -big), (big, big), (-big, big)]
    val = [c + bx * x + by * y for x, y in box]
    out = []
    for i in range(4):
        (x0, y0), (x1, y1), v0, v1 = box[i], box[(i + 1) % 4], val[i], val[(i + 1) % 4]
        if v0 < 0:
            out.append((x0, y0))
        if (v0 < 0) != (v1 < 0):
            k = v0 / (v0 - v1)
            out.append((x0 + k * (x1 - x0), y0 + k * (y1 - y0)))
    return Polygon(out) if len(out) >= 3 else Polygon()


def lathe(p, segments=128):
    """A hidden object to cut away: all that lies farther from corner p's diagonal than PROFILE, under the top RIM."""
    import bpy
    import bmesh
    d = vec(*p) / math.sqrt(3)
    e1 = np.cross(d, vec(1, 0, 0) if abs(d[0]) < 0.9 else vec(0, 1, 0))
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(d, e1)
    ring = [(h, r) for h, r in PROFILE] + [(PROFILE[-1][0], 2.5), (PROFILE[0][0], 2.5)]
    bm = bmesh.new()
    vs = [[bm.verts.new(to_blender(h * d + r * (math.cos(w) * e1 + math.sin(w) * e2))) for h, r in ring]
          for w in np.linspace(0, 2 * math.pi, segments, endpoint=False)]
    for k in range(segments):
        for j in range(len(ring)):
            bm.faces.new([vs[k][j], vs[k][j - 1], vs[k - 1][j - 1], vs[k - 1][j]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"lathe-{cname(p)}")
    bm.to_mesh(mesh)
    bm.free()
    bm = bmesh.new()                                           # under the top: inside the 3 faces, RIM below them
    for c in np.array(np.meshgrid(*[(-3 * s, (1 - RIM) * s) for s in p])).reshape(3, -1).T:
        bm.verts.new(to_blender(c))
    bmesh.ops.convex_hull(bm, input=bm.verts)
    under = bpy.data.meshes.new(f"under-{cname(p)}")
    bm.to_mesh(under)
    bm.free()
    obs = [bpy.data.objects.new(m.name, m) for m in (mesh, under)]
    for o in obs:
        bpy.context.collection.objects.link(o)
        o.hide_render = True
    m = obs[0].modifiers.new("under", "BOOLEAN")
    m.operation, m.solver, m.object = "INTERSECT", "EXACT", obs[1]
    dg = bpy.context.evaluated_depsgraph_get()
    cut = bpy.data.meshes.new_from_object(obs[0].evaluated_get(dg))
    for o in obs:
        bpy.data.objects.remove(o)
    o = bpy.data.objects.new(f"lathe-{cname(p)}", cut)
    bpy.context.collection.objects.link(o)
    o.hide_render = True
    return o


def cut_away(o, cutter):
    """Takes `cutter` away from the mesh of `o`, for good."""
    import bpy
    m = o.modifiers.new("cut", "BOOLEAN")
    m.operation, m.solver, m.object = "DIFFERENCE", "EXACT", cutter
    dg = bpy.context.evaluated_depsgraph_get()
    mesh = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.remove(m)
    old, o.data = o.data, mesh
    bpy.data.meshes.remove(old)


def solid(name, faces, deep, middle, star=False, weights=(1.0, BEVEL_TOP)):
    """A new object: a cone from the centre over the outlines `faces` [(letter, points)], cut off at `deep` times the
    way to the face. Its edges on the cube's edges get the bevel weight weights[0], those round its top weights[1];
    it is rounded by a bevel modifier. Face i of `faces` and its walls get material i."""
    import bpy
    import bmesh
    bm, known = bmesh.new(), {}
    soft = bm.edges.layers.float.new("bevel_weight_edge")

    def vertex(v):
        k = tuple(np.round(v, 5))
        if k not in known:
            known[k] = bm.verts.new(to_blender(v))
        return known[k]
    used = {}
    for i, (letter, pts) in enumerate(faces):
        fan = [[vertex(v) for v in pts]]
        if star:                                               # hollow outline: triangles round its middle
            fan = [[vertex(vec(*AXIS[letter])), vertex(a), vertex(b)] for a, b in zip(pts, pts[1:] + pts[:1])]
        for vs in fan:
            bm.faces.new(vs).material_index = i
        for a, b in zip(pts, pts[1:] + pts[:1]):
            e = frozenset((tuple(np.round(a, 5)), tuple(np.round(b, 5))))
            used.setdefault(e, []).append((a, b, i))
    nxt = {}
    for lst in used.values():
        a, b, i = lst[0]
        if len(lst) == 2:                                      # two faces of one piece meet on the cube's edge
            bm.edges.get([vertex(a), vertex(b)])[soft] = weights[0]
        if len(lst) == 1:                                      # an edge of the outline: a wall down to the core
            f = bm.faces.new([vertex(a), vertex(b), vertex(b * deep), vertex(a * deep)])
            f.material_index = i
            bm.edges.get([vertex(a), vertex(b)])[soft] = weights[1]
            for s, t in ((a, b), (b, a)):
                nxt.setdefault(tuple(np.round(s * deep, 5)), []).append(tuple(np.round(t * deep, 5)))
    ring, last = [next(iter(nxt))], None                       # the bottom
    while True:
        step = next(t for t in nxt[ring[-1]] if t != last)
        last = ring[-1]
        if step == ring[0]:
            break
        ring.append(step)
    mid = bm.verts.new(to_blender(middle * deep))
    for s, t in zip(ring, ring[1:] + ring[:1]):
        bm.faces.new([known[s], known[t], mid])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    for f in mesh.polygons:
        f.use_smooth = True
    o = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(o)
    b = o.modifiers.new("round", "BEVEL")
    b.width, b.segments, b.limit_method = BEVEL, 4, "WEIGHT"
    b.use_clamp_overlap = True
    o.modifiers.new("flat", "WEIGHTED_NORMAL")
    return o


TOUCH = outlines(0)


def block_faces(p):
    """[(letter, outline)]: a corner with its 3 leaves as one body, on each of its 3 faces."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    out = []
    for n in faces_of(p):
        a, b = [vec(*f) for f in faces_of(p) if f != n]
        flat = []
        for q, faces in TOUCH.items():
            if q[0] != "star" and q[1] == p:
                flat += [Polygon([(v @ a, v @ b) for v in pts]) for letter, pts in faces if AXIS[letter] == n]
        whole = unary_union([g.buffer(1e-7, join_style=2) for g in flat]).buffer(-1e-7, join_style=2)
        pts = [vec(*n) + x * a + y * b for x, y in whole.simplify(1e-6).exterior.coords[:-1]]

        def radius(v):
            lo, hi = sorted((abs(v @ a), abs(v @ b)))
            if hi < 0.3:
                return ROUND["corner"](v)                      # the corner's tip
            return ROUND["leaf"](v) if abs(hi - LEAF_END) < 1e-3 and lo < 0.24 else 0   # a leaf's blunt end
        out.append((FACE[n], rounded(pts, radius)))
    return out


def block(p, state, grey, mat):
    """A corner with its leaves: rounded as one body, then cut by the 3 hairlines into the 4 pieces, which are put in
    build.pieces."""
    import bpy
    import bmesh
    faces = block_faces(p)
    o = solid(f"block-{cname(p)}", faces, INNER, vec(*p) * 0.6)
    o.modifiers.remove(o.modifiers["flat"])
    build.lathes[p] = lathe(p)
    m = o.modifiers.new("round inside", "BOOLEAN")             # round about the diagonal below the top: it twists
    m.operation, m.solver, m.object = "DIFFERENCE", "EXACT", build.lathes[p]   # past the stars
    cutters = []
    for f in faces_of(p):                                      # a thin wedge through the centre for each leaf
        g = rot(p, f)
        t = next(vec(*h) for h in faces_of(p) if h not in (f, g))
        F, G = vec(*f), vec(*g)
        pts = [u * (F + G) / 2 + w * (F - G) / 2 + k * u * t
               for u in (0.25, 3.0) for w in (-3.0, 3.0) for k in (0.2 - GAP, 0.2 + GAP)]
        bm = bmesh.new()
        for v in pts:
            bm.verts.new(to_blender(v))
        bmesh.ops.convex_hull(bm, input=bm.verts)
        mesh = bpy.data.meshes.new(f"cut-{cname(p)}-{FACE[f]}")
        bm.to_mesh(mesh)
        bm.free()
        c = bpy.data.objects.new(mesh.name, mesh)
        bpy.context.collection.objects.link(c)
        c.hide_render = True
        cutters.append((f, g, t, c))
        m = o.modifiers.new(f"cut {FACE[f]}", "BOOLEAN")
        m.operation, m.solver, m.object = "DIFFERENCE", "EXACT", c
    dg = bpy.context.evaluated_depsgraph_get()
    cut = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    for _, _, _, c in cutters:
        bpy.data.objects.remove(c)
    bpy.data.objects.remove(o)
    bm = bmesh.new()
    bm.from_mesh(cut)
    parts = {}                                                 # piece: its faces
    seen = set()
    for face in bm.faces:                                      # the loose parts
        if face.index in seen:
            continue
        group, todo = [], [face]
        seen.add(face.index)
        while todo:
            x = todo.pop()
            group.append(x)
            for e in x.edges:
                for y in e.link_faces:
                    if y.index not in seen:
                        seen.add(y.index)
                        todo.append(y)
        c = np.mean([np.array(x.calc_center_median()) for x in group], axis=0)
        c = vec(c[0], c[2], -c[1])                             # back to the model's axes
        q = ("corner", p)
        for f, g, t, _ in cutters:
            if c @ t < 0.2 * (c @ (vec(*f) + vec(*g))):
                q = ("leaf", p, f)
        parts.setdefault(q, []).extend(group)
    for q, group in parts.items():
        letters = [letter for letter, _ in OUTLINES[q]]
        axes = [vec(*AXIS[letter]) for letter in letters]
        model = lambda co: vec(co[0], co[2], -co[1])  # noqa: E731
        one = bmesh.new()
        verts = {}
        for x in group:
            vs = []
            for v in x.verts:
                if v.index not in verts:
                    verts[v.index] = one.verts.new(v.co)
                vs.append(verts[v.index])
            one.faces.new(vs)
        for i, a in enumerate(axes):                           # a wall that runs over a cube's edge: split it there
            for b in axes[i + 1:]:
                geom = one.verts[:] + one.edges[:] + one.faces[:]
                bmesh.ops.bisect_plane(one, geom=geom, plane_co=(0, 0, 0), plane_no=to_blender(a - b))
        for f in one.faces:                                    # the colour of the face it reaches, else of the nearer
            c = model(f.calc_center_median())
            f.material_index = int(np.argmax([max(model(v.co) @ a for v in f.verts) + 0.3 * c @ a for a in axes]))
        bmesh.ops.dissolve_limit(one, angle_limit=math.radians(1), verts=one.verts[:], edges=one.edges[:],
                                 delimit={"MATERIAL"})         # the cut leaves slivers: flat parts as one face again
        for f in one.faces:                                    # flat: a top (along its face's axis) or a wall (its
            c, nm = model(f.calc_center_median()), model(f.normal)   # plane goes through the centre); smooth: a bevel
            f.smooth = not (abs(nm @ c) < 0.02 * np.linalg.norm(c) or max(abs(nm @ a) for a in axes) > 0.9995)
        for e in one.edges:                                    # sharp where the cut or a wall meets the top
            e.smooth = not (e.is_manifold and e.calc_face_angle(0) > math.radians(30))
        mesh = bpy.data.meshes.new("-".join(map(str, q)))
        one.to_mesh(mesh)
        one.free()
        for colour in piece_colours(state, q, grey):
            mesh.materials.append(mat(colour))
        ob = bpy.data.objects.new(mesh.name, mesh)
        bpy.context.collection.objects.link(ob)
        build.pieces[q] = ob
    bm.free()
    assert len(parts) == 4, (cname(p), sorted(parts))
    fins(p)


def slots(p, n, mid):
    """Where the turn's plane (normal `mid`, through the centre) cuts the skirt of corner p under the star n: four
    corner points for each part. The skirts of the corner and of the leaf keep 0.005 away from it on each side."""
    from shapely.geometry import LineString, Polygon
    a, b = [vec(*f) for f in faces_of(p) if f != n]
    n = vec(*n)
    c, u = mid @ n, vec(mid @ a, mid @ b, 0)[:2]              # on the face: c + u . (x, y) = 0
    at, along = -c * u / (u @ u), np.array([-u[1], u[0]]) / np.linalg.norm(u)
    out = []
    for pts in skirts.whole.get((p, tuple(int(k) for k in n)), []):
        hit = Polygon([(v @ a, v @ b) for v in pts]).intersection(LineString([at - 4 * along, at + 4 * along]))
        for line in [hit] if hit.geom_type == "LineString" else getattr(hit, "geoms", []):
            if line.geom_type == "LineString" and line.length > 1e-4:
                s, t = [n + x * a + y * b for x, y in (line.coords[0], line.coords[-1])]
                out.append([s * INNER, t * INNER, t * (SKIRT_TOP - 0.01), s * (SKIRT_TOP - 0.01)])
    return out


def under_profile(p, e1, e2, room):
    """In the plane of e1 and e2: what is nearer to corner p's diagonal than PROFILE, less `room`. e1 is square to it."""
    from shapely.geometry import Polygon
    k = e2 @ vec(*p) / math.sqrt(3)
    right = []
    for h, r in [(0.2, PROFILE[0][1])] + PROFILE:
        y = h / k
        right.append((math.sqrt(max((r - room) ** 2 - y * y * (1 - k * k), 0)), y))
    return Polygon(right + [(-x, y) for x, y in reversed(right)]).buffer(0)


def fins(p):
    """Two thin plates in each hairline of corner p, and in the slot between the skirts under it: one belongs to the
    corner, one to the leaf, each on its own side of the turn's plane and in its piece's colour on that face. No view
    through the gap to the background, also from along it; in a turn the two slide past each other."""
    import bpy
    import bmesh
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    corner = build.pieces[("corner", p)]
    model = lambda co: vec(co[0], co[2], -co[1])  # noqa: E731
    for f in faces_of(p):
        g = rot(p, f)
        t = vec(*next(h for h in faces_of(p) if h not in (f, g)))
        FG = vec(*f) + vec(*g)
        wall = t - (0.2 + GAP) * FG                            # the corner's side of the hairline
        wall /= np.linalg.norm(wall)
        e1 = (vec(*f) - vec(*g)) / math.sqrt(2)
        mid = t - 0.2 * FG
        e2 = np.cross(mid / np.linalg.norm(mid), e1)
        flat = []
        for poly in corner.data.polygons:
            if abs(model(poly.normal) @ wall) > 0.9999 and abs(model(poly.center) @ wall) < 1e-4:
                xs = [model(corner.data.vertices[i].co) for i in poly.vertices]
                xs = [x - GAP * (FG @ x) * t for x in xs]       # onto the plane of the turn
                flat.append(Polygon([(x @ e1, x @ e2) for x in xs]).buffer(0))
        if not flat:
            continue
        wall = unary_union(flat)
        slot = unary_union([Polygon([(x @ e1, x @ e2) for x in quad]) for n in (f, g) for quad in slots(p, n, mid)])
        slot = slot.intersection(under_profile(p, e1, e2, 0.003)).buffer(-0.002)
        plate = {}                                             # the leaf's lies deeper, so that the line stays dark
        for kind, deep in (("corner", 0.01), ("leaf", 0.03)):
            plate[kind] = wall.buffer(-deep).union(slot).buffer(0.004, join_style=2).buffer(-0.004, join_style=2)
        for q, sign in ((("corner", p), 1), (("leaf", p, f), -1)):   # each on its own side of the turn's plane
            piece = build.pieces[q]
            for h, side in ((f, -1), (g, 1)):                  # the hairline runs over 2 faces: each half in the
                colour = piece.data.materials[[AXIS[x] for x, _ in OUTLINES[q]].index(h)]   # colour of its face
                half = halfplane(0, side, 0)
                for k, region in enumerate(polygons(plate[q[0]].intersection(half))):
                    pts = [x * e1 + y * e2 for x, y in region.exterior.coords[:-1]]
                    bm = bmesh.new()
                    a, b = [[bm.verts.new(to_blender(v + s * sign * GAP * (FG @ v) * t)) for v in pts] for s in (0.05, 0.7)]
                    bm.faces.new(a)
                    bm.faces.new(b[::-1])
                    for j in range(len(pts)):
                        bm.faces.new([a[j - 1], b[j - 1], b[j], a[j]])
                    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
                    mesh = bpy.data.meshes.new(f"fin-{cname(p)}-{FACE[f]}-{q[0]}-{FACE[h]}-{k}")
                    bm.to_mesh(mesh)
                    bm.free()
                    mesh.materials.append(colour)
                    o = bpy.data.objects.new(mesh.name, mesh)
                    o["slot"] = [AXIS[x] for x, _ in OUTLINES[q]].index(h)   # for paint()
                    bpy.context.collection.objects.link(o)
                    o.parent = piece


def stems():
    """Under its middle each star gets a stem down to the inside, in its own colour: see STEM."""
    import bpy
    import bmesh
    for q, star in list(build.pieces.items()):
        if q[0] != "star":
            continue
        n = vec(*q[1])
        a = next(vec(*f) for f in AXIS.values() if np.dot(f, q[1]) == 0)
        b = np.cross(n, a)
        bm = bmesh.new()
        for h in (SKIRT_TOP - 0.06, 1 - STAR_DEPTH + 0.01):
            for t in np.linspace(0, 2 * math.pi, 24, endpoint=False):
                bm.verts.new(to_blender(h * (n + STEM * (math.cos(t) * a + math.sin(t) * b))))
        bmesh.ops.convex_hull(bm, input=bm.verts)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh = bpy.data.meshes.new(f"stem-{star.name}")
        bm.to_mesh(mesh)
        bm.free()
        mesh.materials.append(star.data.materials[0])
        o = bpy.data.objects.new(mesh.name, mesh)
        o["slot"] = 0                                          # for paint()
        bpy.context.collection.objects.link(o)
        o.parent = star


def build(state=START, grey=()):
    """Makes the pieces and the core in a new scene, in the colours of `state`. Returns {piece: object}, also kept
    for pose()."""
    import bpy
    import bmesh
    bpy.ops.wm.read_factory_settings(use_empty=True)
    cache = {}

    def mat(c):
        if c not in cache:
            cache[c] = material(f"plastic {len(cache)}", c, 0.5 if c == GREY else ROUGH, 0 if c == GREY else COAT)
        return cache[c]
    build.mat = mat
    dark = material("inside", DARK, 0.6, 0)
    build.pieces, build.lathes = {}, {}
    for q, faces in OUTLINES.items():
        if q[0] != "star":
            continue
        faces = [(letter, rounded(pts, ROUND[q[0]])) for letter, pts in faces]
        o = solid("-".join(map(str, q)), faces, 1 - STAR_DEPTH, MIDDLE[q], star=True)
        for c in piece_colours(state, q, grey):
            o.data.materials.append(mat(c))
        build.pieces[q] = o
    under = skirts()                                           # first: the plates in the hairlines cover their slots too
    for p in CORNERS:                                          # a corner with its leaves: one body, then the hairlines
        block(p, state, grey, mat)

    for (p, n), parts in under.items():                        # below the star plates, round about the diagonal
        top = SKIRT_TOP
        corner_obj = build.pieces[("corner", p)]
        i = [AXIS[f] for f, _ in OUTLINES[("corner", p)]].index(n)
        for k, (q, pts) in enumerate(parts):
            bm = bmesh.new()
            up = [bm.verts.new(to_blender(v * top)) for v in pts]
            down = [bm.verts.new(to_blender(v * INNER)) for v in pts]
            bm.faces.new(up)
            bm.faces.new(down[::-1])
            for j in range(len(pts)):
                bm.faces.new([up[j - 1], down[j - 1], down[j], up[j]])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            mesh = bpy.data.meshes.new(f"skirt-{cname(p)}-{FACE[n]}-{k}")
            bm.to_mesh(mesh)
            bm.free()
            mesh.materials.append(corner_obj.data.materials[i])
            o = bpy.data.objects.new(mesh.name, mesh)
            bpy.context.collection.objects.link(o)
            cut_away(o, build.lathes[p])
            o["slot"], o["corner"] = i, cname(p)               # for paint()
            o.parent = build.pieces[q]                         # it twists and turns with its corner or leaf
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=SKIRT_TOP - 0.02)   # the dark inside,
    #   just under the skirts: seen through the gaps, never through to the other side
    bpy.context.object.data.materials.append(dark)
    for o in build.lathes.values():
        bpy.data.objects.remove(o)
    build.lathes = {}
    stems()
    for q, o in build.pieces.items():                          # the lips of the grooves, cut after all the rest
        if q[0] != "star":
            net = bmesh.new()                                  # points that lie on each other break the rounding of the lips
            net.from_mesh(o.data)
            bmesh.ops.remove_doubles(net, verts=net.verts, dist=1e-5)
            net.to_mesh(o.data)
            net.free()
            b = o.modifiers.new("lip", "BEVEL")
            b.width, b.segments, b.limit_method, b.angle_limit = LIP, 3, "ANGLE", math.radians(35)
            b.harden_normals = True
    pose(60)
    return build.pieces


def paint(state=START, grey=(), pale=()):
    """New colours on the built pieces, much quicker than another build(). grey: as build(); pale: names of pieces
    that are drawn pale, where the rest must stand out."""
    def mat(q, i):
        c = piece_colours(state, q, grey)[i]
        if q in pale:
            c = tuple(round(0.22 * x + 0.78 * 235) for x in c)
        return build.mat(c)
    for q, o in build.pieces.items():
        for i in range(len(o.data.materials)):
            o.data.materials[i] = mat(q, i)
        for ch in o.children:
            m = mat(("corner", corner(ch["corner"])) if "corner" in ch else q, ch["slot"])
            ch.data.materials[0] = m


def pose(twist=None, turn=None):
    """Puts the built pieces in place: see matrices()."""
    from mathutils import Matrix
    to = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    ms = matrices(twist, turn)
    for q, m in ms.items():
        build.pieces[q].matrix_world = Matrix((to @ m @ to.T).tolist()).to_4x4()


def graphics_card(scene):
    """Switch the graphics card on, for the hardware session: OptiX, else CUDA. False if there is none."""
    import bpy
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = kind
            prefs.get_devices()
        except TypeError:
            continue
        cards = [d for d in prefs.devices if d.type == kind]
        if cards:
            for d in prefs.devices:
                d.use = d.type == kind
            scene.cycles.device = "GPU"
            scene.cycles.denoising_use_gpu = True             # the noise removal on the card too: on hw's card
            return True                                       # 3.15 -> 1.37 s a picture, at most 3 of 255 different
    return False


def render(out, front="F", top="U", yaw=-28.0, pitch=24.0, px=1200, samples=32, gpu=False, scale=4.2, at=None, raw=False):
    """Draw the scene into `out` (PNG, see-through background). at="URF" looks straight at that corner, as render.py's.
    raw: one ray in the middle of each pixel and the colours as they are, for pictures that hold numbers. Returns the
    seconds it took."""
    import bpy
    from mathutils import Matrix
    from render import camera
    to = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)    # model to Blender, as pose()

    t0 = time.time()
    scene = bpy.context.scene
    for ob in [o for o in scene.objects if o.type in ("CAMERA", "LIGHT")]:
        bpy.data.objects.remove(ob)
    R = camera(front, top, yaw, pitch, 0, at) @ to.T                   # rows: right, up, towards the eye, in Blender
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    scene.collection.objects.link(cam)
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = R[0], R[1], R[2], R[2] * 10
    cam.matrix_world = Matrix(M.tolist())
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = scale
    scene.camera = cam

    seen = sorted(AXIS, key=lambda f: -float(np.dot(to @ np.array(AXIS[f], float), R[2])))[:3]   # the faces you see
    below = next(f for f in AXIS if np.dot(AXIS[f], AXIS[top]) < -0.5)          # the face opposite the top
    lights = list(zip(seen, (LIGHT * 900, LIGHT * 950, LIGHT * 850))) + [(below, LIGHT * BELOW)]
    for face, energy in lights:
        d = to @ np.array(AXIS[face], float)
        ld = bpy.data.lights.new(face, "AREA")
        ld.energy, ld.size = energy, 8
        ob = bpy.data.objects.new(face, ld)
        scene.collection.objects.link(ob)
        x = np.cross(np.array([0, 0, 1.0]) if abs(d[2]) < 0.9 else np.array([1, 0, 0.0]), d)
        x /= np.linalg.norm(x)
        L = np.eye(4)
        L[:3, 0], L[:3, 1], L[:3, 2], L[:3, 3] = x, np.cross(d, x), d, d * 6
        ob.matrix_world = Matrix(L.tolist())

    if not scene.world:
        world = bpy.data.worlds.new("w")
        world.use_nodes = True
        world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.8, 0.86, 1.0, 1)
        world.node_tree.nodes["Background"].inputs["Strength"].default_value = WORLD
        scene.world = world

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    if gpu and not graphics_card(scene):
        print("no graphics card: CPU")
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.pixel_filter_type, scene.cycles.filter_width = "BLACKMAN_HARRIS", 1.5
    scene.render.dither_intensity = 0 if raw else 1
    if raw:
        scene.cycles.samples, scene.cycles.use_denoising = 1, False
        scene.cycles.pixel_filter_type, scene.cycles.filter_width = "BOX", 0.01
    scene.render.resolution_x = scene.render.resolution_y = px
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Raw" if raw else "Standard"
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = os.path.abspath(out)
    bpy.ops.render.render(write_still=True)
    return time.time() - t0


def picture(state=START, out="polaris.png", cube=False, turning=None, grey=(), twist=None, **view):
    """One still: build, pose and render. turning = (corner, degrees) clockwise, as render.py's."""
    t0 = time.time()
    build(state, grey)
    pose(0 if cube else (60 if twist is None else twist), (turning[0], -turning[1]) if turning else None)
    render(out, **view)
    return time.time() - t0


def sample(outdir, px=900, samples=32, gpu=False):
    """The stills for the QA and Boaz: solved cube shape, turning position, the Right corner (URF) 60 degrees into
    "Right down", in the view of clip.py's start; and the cube shape and the turning position white in front and
    red on top, as in Boaz's photos start-cube-white-red-green.jpg and start-turning-white.jpg."""
    os.makedirs(outdir, exist_ok=True)
    build(START)
    shots = [("sample-cube.png", dict(twist=0), dict()), ("sample-turning.png", dict(twist=60), dict()),
             ("sample-turn-60.png", dict(twist=60, turn=("URF", 60)), dict()),
             ("sample-cube-as-photo.png", dict(twist=0), dict(front="B", top="D")),
             ("sample-turning-as-photo.png", dict(twist=60), dict(front="B", top="D"))]
    for name, p, view in shots:
        pose(**p)
        s = render(os.path.join(outdir, name), px=px, samples=samples, gpu=gpu, **view)
        print(f"wrote {os.path.join(outdir, name)} in {s:.0f} s")


if __name__ == "__main__":
    check()
    args = sys.argv[1:]
    if args and not args[0].startswith("--"):
        outdir = args.pop(0)
        gpu = "--gpu" in args
        args = [a for a in args if a != "--gpu"]
        opts = dict(zip(args[::2], args[1::2]))
        sample(outdir, px=int(opts.get("--px", 900)), samples=int(opts.get("--samples", 32)), gpu=gpu)
