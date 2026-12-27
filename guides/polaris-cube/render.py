"""Draws the Polaris Cube in 3D from a model state and a point of view.

    from model import START, run
    from render import draw
    draw(run("URF ulb URF'"), "out.png", front="F", top="U", yaw=-25, pitch=25)

The state is a model.py state (turning position). `cube=True` draws the same
pieces with the corners twisted back half a click (the cube shape).

Shapes: measured from Boaz's photo of one solved face (tools/polaris-cube/photos/face-solved-yellow.jpg), with
the cube's half edge = 1:
  - a star's tips are at the middles of the face's edges, its inner corners
    are on the diagonals at V_IN from the centre;
  - a corner's sticker runs CUT along each edge from the corner;
  - a leaf is the wedge on the rest of that half edge; it shows one triangle
    on each of its two faces.
A corner and its 3 leaves form one cap that twists about the cube's diagonal.
Assumed, not measured: how the pieces look inside (the walls are plain dark
cones) and the colours' exact shades.

Needs numpy and Pillow.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from model import AXIS, CORNERS, FACE, START, add, cname, corner, faces_of, rot

V_IN = 0.25       # star's inner corner: (V_IN, V_IN) from the face centre (see check_shapes)
CUT = 0.60      # corner sticker's length along an edge
APEX = 0.42     # the cap's inner point: APEX * corner
HALF = 60.0     # turning position = cube shape + this twist, anticlockwise

# Boaz's puzzle: orange up, yellow front, green right (README, "Colours").
COLOUR = {"U": (255, 122, 20), "D": (226, 38, 44), "F": (250, 214, 20),
          "B": (246, 246, 242), "R": (60, 200, 70), "L": (30, 110, 220)}
INSIDE = (38, 38, 40)
GREY = (176, 175, 170)                                       # a surface that doesn't matter (draw's only=)


def _v(*p):
    return np.array(p, dtype=float)


def _spin(axis, deg):
    """Matrix: turn `deg` anticlockwise about `axis`, seen from outside."""
    k = _v(*axis) / np.linalg.norm(axis)
    t = math.radians(deg)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * (K @ K)


def piece_colours(piece):
    """'corner URF.F' -> F's colour; 'leaf URF.F' -> (F's colour, the next face's)."""
    kind, name = piece.split()
    c, f = name.split(".") if "." in name else (None, name)
    if kind == "leaf":
        g = FACE[rot(corner(c), AXIS[f])]
        return COLOUR[f], COLOUR[g]
    return COLOUR[f]


def polygons(state, cube=False):
    """All surfaces: (corner points, colour, part id, outward normal or None, place)."""
    out = []
    pid = [0]
    home = [None]                                            # the piece's own direction
    kind = [None]

    def put(pts, colour, same=False, sticker=True, place=None):
        if not same:
            pid[0] += 1
        out.append((np.array(pts), colour, pid[0], sticker, place, home[0], kind[0]))

    for n in AXIS.values():                                  # the 6 stars
        a, b = [f for f in AXIS.values() if np.dot(f, n) == 0 and sum(f) > 0]
        if np.dot(np.cross(a, b), n) < 0:
            a, b = b, a
        n_, a_, b_ = _v(*n), _v(*a), _v(*b)
        home[0], kind[0] = n, "star"
        rim = []
        for k in range(4):
            c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
            c2, s2 = [(1, 1), (-1, 1), (-1, -1), (1, -1)][k]
            rim += [n_ + c * a_ + s * b_, n_ + V_IN * (c2 * a_ + s2 * b_)]
        colour = piece_colours(state[(n, n)])
        pid[0] += 1
        for k in range(8):
            put([n_, rim[k], rim[(k + 1) % 8]], colour, True, True, ("star", n))
            put([rim[k], rim[(k + 1) % 8], 0.35 * n_], INSIDE, True, False)

    for p in CORNERS:                                        # the 8 caps
        M = np.eye(3) if cube else _spin(p, HALF)
        p_ = _v(*p)
        home[0] = p
        fs = faces_of(p)
        for n in fs:
            a, b = [f for f in fs if f != n]
            n_, a_, b_ = _v(*n), _v(*a), _v(*b)
            v = n_ + V_IN * (a_ + b_)
            ea, eb = n_ + a_ + (1 - CUT) * b_, n_ + b_ + (1 - CUT) * a_
            home[0], kind[0] = p, "corner"
            put([M @ q for q in (p_, ea, v, eb)], piece_colours(state[(p, n)]),
                place=("corner", p, n))
            for other, e, t in ((a, ea, n_ + a_), (b, eb, n_ + b_)):
                # the wedge on edge n-other is the leaf place of the face that
                # comes first clockwise: (p, f) with rot(p, f) = the second face
                f = n if rot(p, n) == other else other
                cf, cg = piece_colours(state[("leaf", p, f)])
                home[0], kind[0] = f, "leaf"                 # a leaf turns with its star
                put([M @ q for q in (e, t, v)], cf if f == n else cg,
                    place=("leaf", p, f, n))
                put([M @ q for q in (t, v, APEX * p_)], INSIDE, sticker=False)
    home[0], kind[0] = None, None
    h = 0.62                                                 # a dark core
    for n in AXIS.values():
        a, b = [f for f in AXIS.values() if np.dot(f, n) == 0 and sum(f) > 0]
        n_, a_, b_ = h * _v(*n), h * _v(*a), h * _v(*b)
        put([n_ + a_ + b_, n_ - a_ + b_, n_ - a_ - b_, n_ + a_ - b_], INSIDE, sticker=False)
    return out


def camera(front="F", top="U", yaw=0.0, pitch=0.0, roll=0.0, at=None):
    """Rows = right, up, towards-the-eye. Start: face `front` to you, `top` up.
    yaw: walk round to the right; pitch: rise above; roll: tilt the picture.
    at='URF' looks straight at that corner instead (top still sets 'up')."""
    f, u = _v(*AXIS[front]), _v(*AXIS[top])
    if at:
        f = _v(*corner(at)) / math.sqrt(3)
        u = u - np.dot(u, f) * f
        u /= np.linalg.norm(u)
    r = np.cross(u, f)
    R = np.array([r, u, f])
    for axis, deg in (((0, 1, 0), -yaw), ((1, 0, 0), pitch), ((0, 0, 1), roll)):
        R = _spin(axis, deg) @ R
    return R


def leaf_keys(names):
    """("leaf", "ULB", "B") entries of a list -> {(corner point, face vector)}."""
    return {(corner(n[1]), AXIS[n[2]]) for n in names if isinstance(n, tuple) and n[0] == "leaf"}


def draw(state=START, out=None, front="F", top="U", yaw=None, pitch=None, roll=0.0,
         at=None, cube=False, size=640, marks=(), axes=(), turning=None, labels=False, zoom=None, lift="", key=None, along=None, fade=None,
         bg=(251, 250, 247), dist=9.0, only=None, outline=()):
    """Draw `state`; returns the PIL image and saves it to `out` if given.

    marks: places to ring, each (place, label). A place is ('star', 'F'),
    ('corner', 'URF') or ('leaf', 'URF', 'F') (the leaf in star F's gap at URF).
    axes: rotation corners to show, each (corner, spin, label): an arrow out of
    the corner, at right angles to the cut the half turns on, and a round arrow
    (a 4th item sets the colour of that corner's lines)
    for the direction: spin "cw" (as "URF"), "ccw" (as "URF'") or None. With a
    spin the cut is drawn too: the border you can see between the pieces of
    the half that turns and the pieces that stay. In the cube shape nothing
    turns, so there only the arrow is drawn.
    turning: (corner, degrees): draw that half part of the way through a turn,
    clockwise seen from outside the corner (120 = one click).
    labels: number every coloured surface you can see and letter every corner
    point of those surfaces, so the picture can be discussed ("the cut goes
    from C to F, between 7 and 8"). Give a list of names instead of True to
    show only those (with key=). The key is left in draw.key:
    {number: place, letter: (x, y, z)}.
    lift: stars to leave out, e.g. "F", to see what they hide (their outline
    is drawn as a thin line). key: an earlier draw.key; its numbers and letters
    are kept for the same surfaces and points, new ones get new names
    (numbers above the old ones, small letters).
    along: a rotation corner; the eye is moved the shortest way into that
    corner's cut, so the cut is seen edge-on, as one straight line (the view
    Boaz found the most accurate, 2026-12-05).
    fade: a rotation corner; the pieces that do NOT turn with it are drawn
    pale, so the half that turns stands out.
    only: what stays in colour, every other surface is grey: corner names, e.g.
    ("DLF",), "corners" (all of them), "stars" (all of them), and leaf places
    as ("leaf", "ULB", "B") (the leaf in star B's gap at corner ULB).
    outline: leaf places, as in only: the biggest visible side of each gets a thick orange border.
    After drawing, draw.spots = {place: (x, y)}: the middle, in the picture's
    pixels, of each surface you can see: ("corner", p, f), ("leaf", p, f, n), ("star", n).
    zoom: the puzzle's size in the picture (0.27 fills it; labels stay the
    same between two pictures only at the same view and zoom).
    """
    yaw = (0.0 if at else -28.0) if yaw is None else yaw
    pitch = (0.0 if at else 24.0) if pitch is None else pitch
    R = camera(front, top, yaw, pitch, roll, at)
    if along:                                                # move the eye into that corner's cut
        k = _v(*corner(along)) / math.sqrt(3)
        f = R[2] - np.dot(R[2], k) * k
        f /= np.linalg.norm(f)
        u = R[1] - np.dot(R[1], f) * f
        u /= np.linalg.norm(u)
        R = np.array([np.cross(u, f), u, f])
    lifted = set(lift)
    axes = [tuple(a) + ((194, 37, 92),) * (4 - len(a)) for a in axes]   # 4th: the line's colour
    S = size * 2                                             # draw at double size
    scale = S * (zoom or (0.155 if axes else 0.27)) * dist   # with axes: leave room for the arrows
    col = np.zeros((S, S, 3)) + np.array(bg, dtype=float)
    depth = np.full((S, S), -1e9)
    ident = np.zeros((S, S), dtype=int)
    outer = np.zeros((S, S), dtype=bool)                     # a coloured surface, not the inside
    light = _v(0.35, 0.75, 0.56)
    light /= np.linalg.norm(light)
    where = {}
    shown = {}                                               # pid -> (place, corner points)
    full = {}                                                # place -> [(centre, pid)], every surface

    def project(q):
        c = R @ q
        k = scale / (dist - c[2])
        return S / 2 + c[0] * k, S / 2 - c[1] * k, c[2]

    homes = {}
    for pts, colour, pid, sticker, place, home, kind in polygons(state, cube):
        if kind == "star" and FACE[home] in lifted:
            continue
        homes[pid] = home
        if turning and home is not None and np.dot(home, corner(turning[0])) > 0:
            pts = pts @ _spin(corner(turning[0]), -turning[1]).T
        nrm = np.cross(pts[1] - pts[0], pts[2] - pts[0])
        centre = pts.mean(axis=0)
        if np.dot(nrm, centre) < 0:
            nrm = -nrm
        nrm = R @ (nrm / np.linalg.norm(nrm))
        eye_dir = _v(0, 0, dist) - R @ centre
        if sticker and np.dot(nrm, eye_dir) <= 0:
            continue                                         # faces away
        if place:
            shown.setdefault(pid, (place, []))[1].extend(pts if place[0] != "star" else pts[1:])
            where.setdefault(place[:3] if place[0] == "leaf" else place[:2], []).append((centre, pid))
            full.setdefault(place, []).append((centre, pid))
        shade = 0.86 + 0.14 * max(0.0, float(np.dot(nrm, light))) if sticker else 0.8
        rgb = np.array(colour) * shade
        if fade and sticker and np.dot(home, corner(fade)) < 0:
            rgb = rgb * 0.22 + 255 * 0.78                    # stays: pale
        if only is not None and sticker and not (
                place and (place[0] == "corner" and ("corners" in only or place[1] in [corner(c) for c in only
                                                                                       if isinstance(c, str)
                                                                                       and c != "stars"])
                           or place[0] == "star" and "stars" in only
                           or place[0] == "leaf" and (place[1], place[2]) in leaf_keys(only))):
            rgb = np.array(GREY) * shade
        scr = [project(q) for q in pts]
        for i in range(1, len(scr) - 1):                     # fan of triangles
            (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = scr[0], scr[i], scr[i + 1]
            xa, xb = max(int(min(x0, x1, x2)), 0), min(int(max(x0, x1, x2)) + 1, S - 1)
            ya, yb = max(int(min(y0, y1, y2)), 0), min(int(max(y0, y1, y2)) + 1, S - 1)
            den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if xa > xb or ya > yb or abs(den) < 1e-9:
                continue
            ys, xs = np.mgrid[ya:yb + 1, xa:xb + 1] + 0.5
            w0 = ((y1 - y2) * (xs - x2) + (x2 - x1) * (ys - y2)) / den
            w1 = ((y2 - y0) * (xs - x2) + (x0 - x2) * (ys - y2)) / den
            w2 = 1 - w0 - w1
            z = w0 * z0 + w1 * z1 + w2 * z2
            sub = depth[ya:yb + 1, xa:xb + 1]
            hit = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6) & (z > sub)
            sub[hit] = z[hit]
            col[ya:yb + 1, xa:xb + 1][hit] = rgb
            ident[ya:yb + 1, xa:xb + 1][hit] = pid
            outer[ya:yb + 1, xa:xb + 1][hit] = sticker

    seam = np.zeros((S, S), dtype=bool)                      # dark lines between parts
    seam[:, 1:] |= ident[:, 1:] != ident[:, :-1]
    seam[1:, :] |= ident[1:, :] != ident[:-1, :]
    wide = seam.copy()
    for dy in (-2, -1, 0, 1, 2):
        for dx in (-2, -1, 0, 1, 2):
            if dx * dx + dy * dy <= 5:
                wide |= np.roll(np.roll(seam, dy, 0), dx, 1)
    col[wide] = (24, 24, 26)

    def grow(mask, r):
        big = mask.copy()
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    big |= np.roll(np.roll(mask, dy, 0), dx, 1)
        return big

    for name, spin, _, ink in axes:                          # the cut between the two halves
        if not spin or cube:
            continue                                         # in the cube shape nothing turns
        side_of = np.zeros(max(homes) + 1, dtype=int)
        for i, h in homes.items():
            if h is not None:
                side_of[i] = 1 if np.dot(h, corner(name)) > 0 else -1
        side = side_of[ident]
        ys, xs = np.mgrid[0:S, 0:S] + 0.5                    # the dark inside: by where it is
        k = scale / (dist - depth)
        pts = np.stack([(xs - S / 2) / k, -(ys - S / 2) / k, depth], axis=-1) @ R
        inside = ~outer & (ident > 0)
        side[inside] = np.where(pts[inside] @ _v(*corner(name)) > 0, 1, -1)
        cut = np.zeros((S, S), dtype=bool)
        cut[:, 1:] |= side[:, 1:] * side[:, :-1] < 0
        cut[1:, :] |= side[1:, :] * side[:-1, :] < 0
        cut &= grow(outer, 2)                               # not across the dark inside
        col[grow(cut, 7)] = (255, 255, 255)
        col[grow(cut, 4)] = ink
    if outline:                                              # an orange border round the leaves named:
        keys = leaf_keys(outline)                            # round each one's biggest visible side only, so a
        pids = []                                            # bit of its other side peeking out isn't taken for
        for k in keys:                                       # a second leaf
            mine = {i for pl, lst in full.items() if pl[0] == "leaf" and (pl[1], pl[2]) == k for _, i in lst}
            if mine:
                pids.append(max(mine, key=lambda i: int((ident == i).sum())))
        mask = np.zeros((S, S), dtype=bool)
        for i in pids:                                       # and of that side only its biggest visible part
            m = ident == i
            try:
                from scipy.ndimage import label
                parts, n = label(m)
                if n > 1:
                    m = parts == 1 + int(np.argmax(np.bincount(parts.ravel())[1:]))
            except ImportError:
                pass
            mask |= m
        col[grow(mask, 9) & ~mask] = (255, 255, 255)
        col[grow(mask, 6) & ~mask] = (240, 120, 0)
    im = Image.fromarray(col.clip(0, 255).astype("uint8")).resize((size, size), Image.LANCZOS)

    draw.spots = {}
    for mk, lst in full.items():
        seen = []
        for c, i in lst:
            x, y, _ = project(c)
            if 0 <= x < S and 0 <= y < S and ident[int(y), int(x)] == i:
                seen.append(c)
        if seen:
            x, y, _ = project(np.mean(seen, axis=0))
            draw.spots[mk] = (x * size / S, y * size / S)

    if marks:
        d = ImageDraw.Draw(im)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size // 22)
        except OSError:
            font = ImageFont.load_default()
        for place, label in marks:
            mk = (place[0], AXIS[place[1]]) if place[0] == "star" else \
                (place[0], corner(place[1])) + ((AXIS[place[2]],) if place[0] == "leaf" else ())
            if mk not in where:
                continue                                     # not seen from here
            seen = [(c, i) for c, i in where[mk]
                    if ident[int(project(c)[1]), int(project(c)[0])] == i]
            if not seen:
                continue                                     # hidden behind another piece
            x, y, _ = project(np.mean([c for c, _ in seen], axis=0))
            x, y = x / 2, y / 2
            r = size * (0.05 if place[0] == "leaf" else 0.085)
            d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255), width=6)
            d.ellipse([x - r, y - r, x + r, y + r], outline=(194, 37, 92), width=3)
            if label:
                d.text((x, y - r - size // 40), label, font=font, anchor="ms",
                       fill=(22, 22, 20), stroke_width=3, stroke_fill=(255, 255, 255))
    if axes:
        big = im.resize((S, S), Image.LANCZOS)
        d = ImageDraw.Draw(big)
        pink, white = (194, 37, 92), (255, 255, 255)
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", S // 24)

        def stroke(pts3, width):
            pts = [project(q)[:2] for q in pts3]
            d.line(pts, fill=white, width=width + 8, joint="curve")
            d.line(pts, fill=pink, width=width, joint="curve")

        def head(tip, back, width):
            (x, y), (bx, by) = project(tip)[:2], project(back)[:2]
            ux, uy = x - bx, y - by
            n = math.hypot(ux, uy) or 1.0
            ux, uy = ux / n * width * 3.2, uy / n * width * 3.2
            tri = [(x + ux, y + uy), (x - ux * 0.3 - uy * 0.75, y - uy * 0.3 + ux * 0.75),
                   (x - ux * 0.3 + uy * 0.75, y - uy * 0.3 - ux * 0.75)]
            d.polygon(tri, fill=pink, outline=white)

        for name, spin, label, pink in axes:
            p = _v(*corner(name))
            k = p / math.sqrt(3)
            stroke([p * 0.98, p * 1.62], 12)
            head(p * 1.62, p * 1.5, 12)
            if spin and not cube:                            # round arrow about the axis
                e1 = np.cross(k, _v(0.3, 1, 0.1))
                e1 /= np.linalg.norm(e1)
                e2 = np.cross(k, e1)
                sign = -1 if spin == "cw" else 1             # cw seen from outside
                arc = [p * 1.30 + 0.48 * (math.cos(sign * t) * e1 + math.sin(sign * t) * e2)
                       for t in np.linspace(0.2, 5.9, 60)]
                stroke(arc, 8)
                head(arc[-1], arc[-3], 9)
            if label:
                x, y, _ = project(p * 1.80 + _v(0, 0.1, 0))
                half = d.textlength(label, font=font) / 2 + 12
                x, y = min(max(x, half), S - half), min(max(y, S // 30), S - S // 30)
                d.text((x, y), label, font=font, anchor="mm", fill=(22, 22, 20),
                       stroke_width=6, stroke_fill=white)
        im = big.resize((size, size), Image.LANCZOS)
    for f in lifted:                                         # where the lifted star was
        n = AXIS[f]
        a, b = [g for g in AXIS.values() if np.dot(g, n) == 0 and sum(g) > 0]
        n_, a_, b_ = _v(*n), _v(*a), _v(*b)
        rim = []
        for k in range(4):
            c, s_ = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
            c2, s2 = [(1, 1), (-1, 1), (-1, -1), (1, -1)][k]
            rim += [n_ + c * a_ + s_ * b_, n_ + V_IN * (c2 * a_ + s2 * b_)]
        xy = [tuple(t / 2 for t in project(q)[:2]) for q in rim + rim[:1]]
        ImageDraw.Draw(im).line(xy, fill=(120, 120, 120), width=2)
    if labels:
        d = ImageDraw.Draw(im)
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(size // 42, 11))
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(size // 50, 10))
        faces, points = [], []
        for pid, (place, pts) in shown.items():
            c = _v(*place[1]) * 1.0 if place[0] == "star" else np.mean(pts, axis=0)
            x, y, _ = project(c)
            if not (0 <= x < S and 0 <= y < S) or ident[int(y), int(x)] != pid:
                continue                                     # its middle is hidden
            faces.append((y, x, pid, place))
            for q in pts:
                px, py, _ = project(q)
                win = ident[max(int(py) - 7, 0):int(py) + 8, max(int(px) - 7, 0):int(px) + 8]
                if (win == pid).sum() < 6:
                    continue                                 # this corner point is hidden
                if all(np.linalg.norm(q - o[2]) > 0.03 and math.hypot(px - o[1], py - o[0]) > 16
                       for o in points):
                    points.append((py, px, q))
        old = dict(key or {})
        key = {}
        faces.sort(key=lambda f: (round(f[0] / (S / 14)), f[1]))
        old_no = {tuple(map(tuple, v[1:])) if False else repr(v): k for k, v in old.items() if k.isdigit()}
        free = iter(range(max([int(k) for k in old if k.isdigit()] or [0]) + 1, 999))
        for y, x, pid, place in faces:
            name = old_no.get(repr(place)) or str(next(free))
            key[name] = place
            if labels is not True and name not in labels:
                continue
            d.text((x / 2, y / 2), name, font=font, anchor="mm", fill=(22, 22, 20),
                   stroke_width=3, stroke_fill=(255, 255, 255))
        points.sort(key=lambda f: (round(f[0] / (S / 14)), f[1]))
        old_pt = [(k, _v(*v)) for k, v in old.items() if not k.isdigit()]
        names = [a + b for a in [""] + list("ABCDEFGH") for b in "ABCDEFGHJKLMNPQRSTUVWXYZ"]
        small_names = [a + b for b in [""] + list("23456789") for a in "abcdefghjkmnpqrstuvwxyz"]
        fresh = iter(names if not old else [n for n in small_names if n not in old])
        for y, x, q in points:
            name = next((k for k, o in old_pt if np.linalg.norm(o - q) < 2e-3), None) or next(fresh)
            key[name] = tuple(round(float(t), 3) for t in q)
            if labels is not True and name not in labels:
                continue
            x, y = x / 2, y / 2
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(22, 22, 20), outline=(255, 255, 255))
            ox, oy = x - size / 2, y - size / 2
            n = math.hypot(ox, oy) or 1.0
            tx, ty = x + ox / n * size / 40, y + oy / n * size / 40
            box = d.textbbox((tx, ty), name, font=small, anchor="mm")
            d.rounded_rectangle([box[0] - 4, box[1] - 3, box[2] + 4, box[3] + 3], 5,
                                fill=(255, 255, 255), outline=(22, 22, 20))
            d.text((tx, ty), name, font=small, anchor="mm", fill=(22, 22, 20))
        draw.key = key
    if out:
        im.save(out)
    return im


def check_shapes():
    """The shapes agree with what Boaz found on the puzzle. In the cube shape
    some piece crosses every cut, so nothing turns. After the half twist every
    corner is on its own side of every cut and every leaf is on its star's
    side, so the halves turn, and a leaf goes with its star. Both only just
    fit: V_IN = 0.25 and CUT = 0.60 are the sizes where they touch the cut.
    (Measured on the photo: about 0.29 and 0.60; the real star is rounded.)"""
    for m in CORNERS:                                        # the cut: plane through the centre
        crossing = 0
        for p in CORNERS:
            M = _spin(p, HALF)
            side = 1 if np.dot(p, m) > 0 else -1
            for n in faces_of(p):
                a, b = [f for f in faces_of(p) if f != n]
                n_, a_, b_ = _v(*n), _v(*a), _v(*b)
                v = n_ + V_IN * (a_ + b_)
                ea, eb = n_ + a_ + (1 - CUT) * b_, n_ + b_ + (1 - CUT) * a_
                for q in (_v(*p), ea, v, eb):
                    crossing += side * np.dot(q, m) < -1e-9
                    assert side * np.dot(M @ q, m) > -1e-9, ("corner", p, m)
                for other, e, t in ((a, ea, n_ + a_), (b, eb, n_ + b_)):
                    f = n if rot(p, n) == other else other
                    for q in (e, t, v):
                        assert np.dot(f, m) * np.dot(M @ q, m) > -1e-9, ("leaf", p, f, m)
        assert crossing
    print("ok  shapes: the cube shape blocks every turn; in the turning position every corner "
          "and every leaf (with its star) is clear of every cut")


if __name__ == "__main__":
    check_shapes()
