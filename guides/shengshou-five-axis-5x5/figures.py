"""Draw the pictures for the ShengShou Five Axis 5x5 page into img/*.svg, from model.py states.

Run:  python3 figures.py
It also draws the cheat sheet's pictures again in black and white, into img/bw/ (see BW).
The puzzle is drawn as you hold it: the front vertical edge toward you, seen a little from
above, so the top and the right and left faces show. Each SVG carries its own light/dark
colours. Pieces that moved get a white ring inside the sticker; the piece the reader tracks is outlined in
orange; pieces that don't matter in a step are grey.
"""
import math
import os

import model as m

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}
.hot{stroke:#ffffff;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#6b6a64;fill:none}.frame{stroke:#9a988f}.head{fill:#6b6a64}
.turn{stroke:#1f62c8;fill:none}.thead{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.arrow{stroke:#a6a49b}.head{fill:#a6a49b}
.turn{stroke:#8fb6f0}.thead{fill:#8fb6f0}}
</style>"""
HEX = {"U": "#f2d21b", "D": "#f4f4f0", "L": "#2fa35f", "R": "#d8312c", "B": "#2f7fd0"}
GREY = "#c9c7c0"
PURPLE, HALO = "#8f35e6", "#ffffff"   # movement arrows: purple with a white edge, as in the apps
BW_GREY = "#dcdcdc"                               # black and white: a piece that doesn't matter
# Black-and-white print version (img/bw/, for cheat-sheet-bw.html; Boaz prints in black and white,
# 2026-12-19): every piece that matters carries its colour's letter, a piece that doesn't matter is
# blank white, and the orange marks and the arrows are black and dashed.
BW = False
LET = {"U": "Y", "D": "W", "L": "G", "R": "R", "B": "B"}
BW_PICS = {"s1-row.svg", "s1-col.svg", "s1-case1.svg", "s1-case2.svg", "s2-top1.svg", "s2-top2.svg",
           "s3-case1.svg", "s3-case2.svg", "s3-case3.svg", "s4-right.svg", "s4-left.svg",
           "s4-bot-a.svg", "s4-bot-a-rev.svg", "s4-bot-b.svg", "s4-bot-b-rev.svg", "s4-parity.svg"}
BODY = "#26262a"
ELEV = math.radians(36)


def proj(v, ox, oy, s):
    x, y, z = v
    return ox + x * s, oy - (z * math.cos(ELEV) + y * math.sin(ELEV)) * s


# ---- sticker outlines -------------------------------------------------------
TRI = [(0.0, -2 * m.H / 3), (m.W / 2, m.H / 3), (-m.W / 2, m.H / 3)]


def clip(poly, f, lo, hi):
    """Keep the part of a 2D polygon with lo <= dist(f) <= hi."""
    for sign, lim in ((1, lo), (-1, hi)):
        out = []
        n = len(poly)
        for i in range(n):
            a, b = poly[i], poly[(i + 1) % n]
            da = sign * (m.dist(f, *a) - lim)
            db = sign * (m.dist(f, *b) - lim)
            if da >= 0:
                out.append(a)
            if da * db < 0:
                t = da / (da - db)
                out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        poly = out
        if not poly:
            return []
    return poly


BANDS = [(0, m.CUT[0]), (m.CUT[0], m.CUT[1]), (m.CUT[1], m.H)]


def _outlines():
    """place -> list of 3D points of its sticker outline."""
    out = {}
    for b in [(i, j, k) for i in range(3) for j in range(3) for k in range(3)]:
        poly = TRI
        for f, bi in zip(m.SIDES, b):
            poly = clip(poly, f, *BANDS[bi])
        if len(poly) < 3 or abs(_area(poly)) < 1e-6:
            continue
        for face, z in (("U", m.ZH / 2), ("D", -m.ZH / 2)):
            place = m.snap(face, *_area_centroid(poly), z)
            out[place] = [(x, y, z) for x, y in poly]
    for f in m.SIDES:
        nx, ny = m.NORM[f]
        tx, ty = -ny, nx
        cx, cy = m.RIN * nx, m.RIN * ny
        a, b = m.CUT[0] / m.H, m.CUT[1] / m.H
        cols = [0, a, b, 1 - b, 1 - a, 1]          # column edges along the face, from the cuts
        for i in range(5):
            s0, s1 = -m.W / 2 + m.W * cols[i], -m.W / 2 + m.W * cols[i + 1]
            for r in range(5):
                z0, z1 = m.ROWS[r], m.ROWS[r + 1]
                pts = [(cx + s * tx, cy + s * ty, z) for s, z in ((s0, z0), (s1, z0), (s1, z1), (s0, z1))]
                sm, zm = (s0 + s1) / 2, (z0 + z1) / 2
                place = m.snap(f, cx + sm * tx, cy + sm * ty, zm)
                out[place] = pts
    assert len(out) == len(m.PLACES), (len(out), len(m.PLACES))
    return out


def _area(poly):
    n = len(poly)
    return sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n)) / 2


def _area_centroid(poly):
    a = cx = cy = 0.0
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        c = x0 * y1 - x1 * y0
        a += c
        cx += (x0 + x1) * c
        cy += (y0 + y1) * c
    return cx / (3 * a), cy / (3 * a)


OUTLINE = _outlines()
VISIBLE = ["U", "L", "R"]


def shrink(poly, k=0.86):
    c = [sum(p[i] for p in poly) / len(poly) for i in range(3)]
    return [tuple(c[i] + (p[i] - c[i]) * k for i in range(3)) for p in poly]


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []
        self.clip = None                          # the close-up's frame while drawing in it (for letters)
        self.gap = 0                              # black-and-white: letter size, so arrows stop short of letters

    def text(self, x, y, s, size=15, bold=False, cls="ink", anchor="middle"):
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def arrow(self, x0, x1, y):
        self.p.append(f'<line x1="{x0}" y1="{y}" x2="{x1 - 10}" y2="{y}" class="arrow" stroke-width="3"/>')
        self.p.append(f'<polygon points="{x1},{y} {x1 - 12},{y - 7} {x1 - 12},{y + 7}" class="head"/>')

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>")

    def save(self, name):
        if BW and name not in BW_PICS:
            return
        sub = "bw/" if BW else ""
        with open(os.path.join(OUT, sub + name), "w") as f:
            f.write(self.svg() + "\n")
        print("wrote img/" + sub + name)


def letters(f, items):
    """Black-and-white: write each (x, y, letter, room) on its sticker; room = the sticker's size.
    One size for the whole picture, smaller only where a sticker is much too small for it."""
    if not items:
        return
    rooms = sorted(r for *_, r in items)
    big = 0.8 * rooms[len(rooms) // 2]
    for x, y, t, r in items:
        fs = min(big, 1.15 * r)
        if f.clip:                                # leave out letters cut by the close-up's frame
            x0, y0, x1, y1 = f.clip
            if not (x0 + 0.4 * fs < x < x1 - 0.4 * fs and y0 + 0.45 * fs < y < y1 - 0.45 * fs):
                continue
        f.gap = max(f.gap, fs)
        f.p.append(f'<text x="{x:.1f}" y="{y + fs * 0.36:.1f}" font-size="{fs:.1f}" font-weight="800" '
                   f'text-anchor="middle" style="font-family:Arial,Helvetica,sans-serif" fill="#000" stroke="#fff" '
                   f'stroke-width="{fs * 0.2:.1f}" stroke-linejoin="round" paint-order="stroke">{t}</text>')


def _mid_room(pts):
    """Middle of a sticker and the room a letter has in it: about its width across (area / longest span),
    so a long thin slanted sticker gives a small letter that stays inside it."""
    xs, ys = [a for a, _ in pts], [b for _, b in pts]
    n = len(pts)
    area = abs(sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))) / 2
    across = max(math.hypot(a[0] - b[0], a[1] - b[1]) for a in pts for b in pts)   # its longest span
    return sum(xs) / len(xs), sum(ys) / len(ys), 1.15 * area / across


def pstr(vs, ox, oy, s):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (proj(v, ox, oy, s) for v in vs))


def _turned(face, turn):
    """The face that shows in face's place when the puzzle is drawn turned `turn` thirds
    (turn=1: the back face shows on the right, the right face on the left)."""
    if face not in m.SIDES:
        return face
    a = (m.FACE_ANG[face] - 120 * turn) % 360
    return {330: "R", 210: "L", 90: "B"}[a]


def _rot_pts(poly, turn):
    ang = math.radians(-120 * turn)
    c, s_ = math.cos(ang), math.sin(ang)
    return [(x * c - y * s_, x * s_ + y * c, z) for x, y, z in poly]


BULGE = 0.10                                  # how much the faces bulge (pillowed, like the real puzzle)
CORNER_R = math.sqrt((2 * m.H / 3) ** 2 + (m.ZH / 2) ** 2)   # centre to a prism corner
SHADE = {"U": -0.05, "R": 0.06, "L": 0.16}      # per visible face: lighter (<0) or darker (>0)
LINE = "#2a2a2e"


def bulge(p):
    """Push a point out from the centre: most in the middle of a face, not at all at the corners."""
    x, y, z = p
    r = math.sqrt(x * x + y * y + z * z)
    g = max(0.0, 1 - (r / CORNER_R) ** 2)
    k = 1 + BULGE * g * CORNER_R / max(r, 1e-9)
    return (x * k, y * k, z * k)


def dense(poly, n=6):
    """The polygon with each side cut into n, so it can curve once bulged."""
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        out += [tuple(a[j] + (b[j] - a[j]) * t / n for j in range(3)) for t in range(n)]
    return out


def shade(hexc, k):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    if k >= 0:
        return "#%02x%02x%02x" % tuple(int(c * (1 - k)) for c in (r, g, b))
    return "#%02x%02x%02x" % tuple(int(c + (255 - c) * -k) for c in (r, g, b))


SHADOW_D = 0.84                                 # how far the back face floats behind the puzzle: its top rows show
SHADOW_ALL = 1.45                               # ... and here nearly all of it shows (step 2)


def behind(p, d):
    """A point of the back face, on the floating copy of it: seen from the front through the puzzle, left stays left."""
    x, y, z = bulge(p)
    return x, 2 * m.RIN + d - y, z


def puzzle(f, st, ox, oy, s=120, hot=(), track=(), grey=lambda home: False, thin=False, turn=0, shadow=0):
    """Draw state st (place -> home place), pillowed. hot / track: cells to outline (white ring /
    orange outline). grey(home place) -> True draws that sticker grey. turn: draw the puzzle turned
    that many thirds round (top on top), to show the back face. shadow: the back face floats that far behind the puzzle."""
    P = lambda pts: pstr([bulge(q) for q in dense(pts)], ox, oy, s)
    lw = max(0.6, min(1.6, s / 75))               # thinner lines on small pictures (the icon)
    zt, zb = m.ZH / 2, -m.ZH / 2
    v0, v1, v2 = [(x, y) for x, y in TRI]
    body = {"U": [(*v0, zt), (*v1, zt), (*v2, zt)],
            "R": [(*v0, zb), (*v1, zb), (*v1, zt), (*v0, zt)],
            "L": [(*v2, zb), (*v0, zb), (*v0, zt), (*v2, zt)]}
    if not any('id="shine"' in q for q in f.p):
        f.p.append('<defs><linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">'
                   '<stop offset="0" stop-color="#fff" stop-opacity="0.28"/>'
                   '<stop offset="0.45" stop-color="#fff" stop-opacity="0"/>'
                   '<stop offset="0.8" stop-color="#fff" stop-opacity="0.12"/>'
                   '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')
    marks, lets, floating = [], [], []
    for place, poly in OUTLINE.items() if shadow else ():
        if _turned(place[0], turn) == "B":
            poly = [behind(q, shadow) for q in dense(_rot_pts(poly, turn))]
            if m.cell(place) in track:
                floating.append([behind(q, shadow) for q in dense(_rot_pts(shrink(OUTLINE[place], 0.9), turn))])
            home = st[place]
            fill = (BW_GREY if grey(home) else "#ffffff") if BW else GREY if grey(home) else HEX[home[0]]
            f.p.append(f'<polygon points="{pstr(poly, ox, oy, s)}" fill="{fill}" stroke="{LINE}" '
                       f'stroke-width="{lw:.1f}" stroke-linejoin="round"/>')
            if BW and not grey(home):
                x, y, r = _mid_room([proj(q, ox, oy, s) for q in poly])
                lets.append((x, y, LET[home[0]], r))
    for face in VISIBLE:
        f.p.append(f'<polygon points="{P(body[face])}" fill="{BODY}" stroke="{BODY}" stroke-width="{2 * lw:.1f}" '
                   f'stroke-linejoin="round"/>')
    for place, poly in OUTLINE.items():
        face = _turned(place[0], turn)
        if face not in VISIBLE:
            continue
        poly = _rot_pts(poly, turn)
        home = st[place]
        col = GREY if grey(home) else HEX[home[0]]
        fill = shade(col, SHADE[face])
        if BW and grey(home):                     # black and white: no colour at all; a piece that
            fill = shade(BW_GREY, SHADE[face])    # doesn't matter is light grey, one that matters white
        elif BW:                                  # with its colour's letter
            fill = shade("#ffffff", SHADE[face] * 0.5)
            pts = [proj(bulge(q), ox, oy, s) for q in poly]
            lets.append((*_mid_room(pts)[:2], LET[home[0]], _mid_room(pts)[2]))
        f.p.append(f'<polygon points="{P(poly)}" fill="{fill}" stroke="{LINE}" '
                   f'stroke-width="{lw:.1f}" stroke-linejoin="round"/>')
        c = m.cell(place)
        if c in track:
            marks.append((poly, "track"))
        elif c in hot:
            marks.append((poly, "hot"))
    for face in VISIBLE:                            # the shine, then a firm outline round each face
        f.p.append(f'<polygon points="{P(body[face])}" fill="url(#shine)"/>')
    for face in VISIBLE:
        f.p.append(f'<polygon points="{P(body[face])}" fill="none" stroke="{BODY}" stroke-width="{1.6 * lw:.1f}" '
                   f'stroke-linejoin="round"/>')
    for poly, cls in marks:
        if cls == "hot":        # a white ring inside the sticker, with a dark edge so it shows on white too
            pts = P(shrink(poly, 0.62))
            f.p.append(f'<polygon points="{pts}" stroke="{BODY}" fill="none" stroke-width="6" stroke-linejoin="round"/>')
            f.p.append(f'<polygon points="{pts}" class="hot" stroke-width="2.5" stroke-linejoin="round"/>')
        elif BW:
            f.p.append(f'<polygon points="{P(shrink(poly, 0.9))}" fill="none" stroke="#000" '
                       f'stroke-width="{max(4, min(6, s / 20)):.1f}" stroke-linejoin="round"/>')   # bold: the source
        else:
            f.p.append(f'<polygon points="{P(shrink(poly, 0.9))}" class="track" stroke-width="{max(2, min(4, s / 30)):.1f}" '
                       f'stroke-linejoin="round"/>')
    for poly in floating:                           # the piece to follow, on the floating face too
        style = 'fill="none" stroke="#000"' if BW else 'class="track"'
        f.p.append(f'<polygon points="{pstr(poly, ox, oy, s)}" {style} stroke-width="{max(2, min(4, s / 30)):.1f}" '
                   f'stroke-linejoin="round"/>')
    letters(f, lets)


def moved_cells(a, b):
    """Cells whose piece differs between states a and b (visible pieces only)."""
    return {m.cell(p) for p in m.PLACES if a[p] != b[p] and not m.plain(m.cell(p))}


box_point = lambda v: v                       # the pictures' frames are measured on the flat prism


def _centre_box(pred=None, faces=("R", "L"), shadow=0):
    """Bounding box (at scale 1, origin 0) of the side-centre stickers of the two front faces
    (or of the stickers whose cell passes pred), widened by about one sticker so the reader
    sees where on the face they sit."""
    pred = pred or (lambda c: m.is_side_centre(c))
    pts = [proj(box_point(v), 0, 0, 1) for p, poly in OUTLINE.items()
           if p[0] in faces and pred(m.cell(p)) for v in poly]
    if shadow:
        pts += [proj(behind(v, shadow), 0, 0, 1) for p, poly in OUTLINE.items() if p[0] == "B" and pred(m.cell(p)) for v in poly]
    xs, ys = [a for a, _ in pts], [b for _, b in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    px, py = (x1 - x0) * (0.06 if shadow else 0.12), (y1 - y0) * (0.06 if shadow else 0.12)
    return x0 - px, x1 + px, y0 - py, y1 + py


def closeup(f, st, cx, cy, size, key, box=None, faces=("R", "L"), **kw):
    """Draw st as a close-up of the side centres (or of the cells passing box), filling a
    size x size square at (cx, cy)."""
    x0, x1, y0, y1 = _centre_box(box, faces, kw.get("shadow", 0))
    k = size / max(x1 - x0, y1 - y0)
    w, h = (x1 - x0) * k, (y1 - y0) * k
    ox, oy = cx - k * (x0 + x1) / 2, cy - k * (y0 + y1) / 2
    f.p.append(f'<clipPath id="cl{key}"><rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" '
               f'height="{h:.1f}" rx="10"/></clipPath><g clip-path="url(#cl{key})">')
    f.clip = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    f.frame = f.clip
    puzzle(f, st, ox, oy, s=k, **kw)
    f.clip = None
    f.p.append(f'</g><rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" '
               f'class="frame" fill="none" stroke-width="2" stroke-dasharray="6 5"/>')
    return ox, oy, k


def cycle_arrows(f, before, after, t, only, out=(), more=()):
    """Purple arrows on a picture drawn with transform t = (ox, oy, k): from each piece whose home
    cell is in `only` to the cell the moves take it. A 3-cycle shows as a triangle, as in the leaflet."""
    ox, oy, k = t

    def at(c):                                    # middle of the piece's visible stickers
        pts = [proj(bulge(tuple(sum(v[i] for v in poly) / len(poly) for i in range(3))), ox, oy, k)
               for p, poly in OUTLINE.items() if m.cell(p) == c and p[0] in VISIBLE]
        return sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)

    where = {h: m.cell(p) for p, h in after.items()}
    if getattr(f, "ring", False):                 # black-and-white single picture: arrows round the outside
        return ring_arrows(f, before, after, at, where, only, out, more)
    moves, outs = {}, {}
    for p, h in before.items():
        if m.cell(h) in only and where[h] != m.cell(p):
            moves[m.cell(p)] = where[h]
        if m.cell(h) in out and where[h] != m.cell(p):
            outs[m.cell(p)] = where[h]
    for c0, c1 in moves.items():
        if moves.get(c1) == c0:                   # a swap: one two-headed arrow
            if c0 < c1:
                piece_arrow(f, *at(c0), *at(c1), both=True)
        else:
            piece_arrow(f, *at(c0), *at(c1))
    for c0, c1 in outs.items():                   # the wrong piece: a cross on it, a dark dashed arrow out
        x0, y0 = at(c0)
        out_arrow(f, x0, y0, *at(c1))
        r = 9
        for sx in (1, -1):
            f.p.append(f'<line x1="{x0 - r:.1f}" y1="{y0 - sx * r:.1f}" x2="{x0 + r:.1f}" y2="{y0 + sx * r:.1f}" '
                       f'stroke="#fff" stroke-width="8" stroke-linecap="round"/>')
        for sx in (1, -1):
            f.p.append(f'<line x1="{x0 - r:.1f}" y1="{y0 - sx * r:.1f}" x2="{x0 + r:.1f}" y2="{y0 + sx * r:.1f}" '
                       f'stroke="#222" stroke-width="4" stroke-linecap="round"/>')


def ring_arrows(f, before, after, at, where, only, out, more=()):
    """Black-and-white single picture (Boaz, 2026-12-19, his sketch): an arrow from one face to the other
    goes round the outside of the picture, not across the stickers: out from the piece to a ring just
    outside the picture, along it, and in to where the piece goes. A swap is two arrows, the one from the
    right face over the top and the other under the bottom, so together they make a loop. An arrow that
    stays on one face is short and straight. A move you can't see (two pieces that look the same trade
    places) gets no arrow. The wrong piece going out (`out`) gets a cross and a dotted arrow."""
    x0, y0, x1, y1 = f.frame
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2 + 14, (y1 - y0) / 2 + 14
    vis = lambda c: [p for p in m.PLACES if m.cell(p) == c and p[0] in VISIBLE]
    same = lambda c: all(before[p][0] == after[p][0] for p in vis(c))
    faces = lambda c: {p[0] for p in vis(c)} - {"U"}
    shown = lambda c: any(f.shown(before[p]) for p in vis(c))      # it has a letter
    arrows, seen = [], set()
    for p, h in before.items():
        c0, c1 = m.cell(p), where[h]
        if c0 == c1 or (c0, c1) in seen:
            continue
        kind = ("in" if m.cell(h) in only else "out" if m.cell(h) in out else
                "more" if m.cell(h) in more else None)   # more: the third piece of a 3-cycle (dotted)
        if kind is None or (same(c0) and same(c1)):
            continue
        seen.add((c0, c1))
        arrows.append((c0, c1, kind))
    swapped = {(c0, c1) for c0, c1, _ in arrows if any(a == c1 and b == c0 for a, b, _ in arrows)}

    def ring(a):                                  # a rounded box just outside the picture
        c, s_ = math.cos(a), math.sin(a)
        return (cx + rx * math.copysign(abs(c) ** 0.5, c), cy + ry * math.copysign(abs(s_) ** 0.5, s_))
    ang = lambda q: math.atan2((q[1] - cy) / ry, (q[0] - cx) / rx)
    # A cycle of three or more pieces: every arrow bows outward, like a circle (Boaz, 2026-12-20:
    # some bowed in and some out). The outside of a cycle is on the left of travel when it runs
    # clockwise on the page, on the right when it runs anticlockwise.
    nxt = {c0: c1 for c0, c1, _ in arrows}
    turn = {}
    for c0, c1, _ in arrows:
        loop, c = [c0], c1
        while c != c0 and c in nxt and len(loop) < 8:
            loop.append(c)
            c = nxt[c]
        if c != c0 or len(loop) < 3:
            continue
        q = [at(c) for c in loop]
        area = sum(q[i][0] * q[i - 1][1] - q[i - 1][0] * q[i][1] for i in range(len(q))) / 2
        span = max(math.dist(a, b) for a in q for b in q)
        if abs(area) > 0.08 * span * span:        # a real triangle, not three pieces in a row
            turn[(c0, c1)] = 1 if area > 0 else -1
    # Swaps that don't go round the outside (pieces on the top, e.g. the parity sequence): one arrow with a
    # head at each end. Two such swaps whose ends take turns along the edge would cross (Boaz, 2026-12-20:
    # the parity picture), so the first bows out, away from the middle of the top, and the second bows in.
    inner = [(c0, c1) for c0, c1, _ in arrows if (c0, c1) in swapped and c0 < c1
             and (faces(c0) & faces(c1) or not faces(c0) or not faces(c1))]
    bow = {}
    if inner:
        g = [at(c) for pr in inner for c in pr]
        gx, gy = sum(x for x, _ in g) / len(g), sum(y for _, y in g) / len(g)
        inner.sort(key=lambda pr: -math.dist(at(pr[0]), at(pr[1])))      # the longer one outside
        for i, (c0, c1) in enumerate(inner):
            p0, p1 = at(c0), at(c1)
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            nx, ny = -(p1[1] - p0[1]), p1[0] - p0[0]                     # the bend direction for b > 0
            out = (nx * (mx - gx) + ny * (my - gy)) > 0                  # b > 0 bows away from the middle
            bow[(c0, c1)] = (0.3 if out else -0.3) * (1 if i == 0 else -1)
    for c0, c1, kind in arrows:
        p0, p1 = at(c0), at(c1)
        gap = 0.55 * f.gap + 4
        if (c0, c1) in swapped and (c1, c0) in bow:
            continue                              # drawn once, with both heads, from the other end
        if (c0, c1) in bow:
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            b = bow[(c0, c1)]
            mx, my = (p0[0] + p1[0]) / 2 - dy * b, (p0[1] + p1[1]) / 2 + dx * b
            pts = [p0] + [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * mx + t * t * p1[0],
                           (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * my + t * t * p1[1]) for t in (0.25, 0.5, 0.75)] + [p1]
            pts[0] = _toward(pts[0], pts[1], gap + 6)
            pts[-1] = _toward(pts[-1], pts[-2], gap + 6)
            _path_arrow(f, pts, dotted=(kind != "in"), both=True)
            continue
        if (c0, c1) not in swapped or faces(c0) & faces(c1) or not faces(c0) or not faces(c1):
            # not a swap between the faces (e.g. the step 1 corners): a gently bent arrow, bent to its
            # right, so an arrow out of a piece and one into it don't lie on each other
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            b = 0.18 if kind == "in" else -0.18 if kind == "out" else 0.25
            if (c0, c1) in turn:
                b = turn[(c0, c1)] * abs(b)
            mx, my = (p0[0] + p1[0]) / 2 - dy * b, (p0[1] + p1[1]) / 2 + dx * b
            pts = [p0] + [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * mx + t * t * p1[0],
                           (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * my + t * t * p1[1]) for t in (0.25, 0.5, 0.75)] + [p1]
            pts[0] = _toward(pts[0], pts[1], gap)
            pts[-1] = _toward(pts[-1], pts[-2], gap + 6)
            _path_arrow(f, pts, dotted=(kind != "in"))
        elif (c0, c1) in swapped:
            # round the outside in straight legs with round corners (2026-12-27: no kinks). From the right face:
            # out to the side, over the top, down into the left piece; from the left face: out to the side,
            # under the bottom, up into the right piece. So the two arrows part at a right angle.
            sx = cx + rx if p0[0] > p1[0] else cx - rx
            sy = cy - ry if p0[0] > p1[0] else cy + ry
            pts = _rounded([p0, (sx, p0[1]), (sx, sy), (p1[0], sy), p1], 26)
            pts[0] = _toward(pts[0], pts[1], gap)
            pts[-1] = _toward(pts[-1], pts[-2], gap + 6)
            _path_arrow(f, pts, dotted=(kind != "in"), legs=True)
        else:
            a0, a1 = ang(p0), ang(p1)
            d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi          # the shorter way round
            e = math.copysign(min(0.3, abs(d) / 4), d)                # legs slant the way they go, so the arrow
            a0, d = a0 + e, d - 2 * e                                   # out of a piece and the one into it part
            n = max(2, int(abs(d) / 0.2))
            pts = [p0] + [ring(a0 + d * i / n) for i in range(n + 1)] + [p1]
            pts[0] = _toward(pts[0], pts[1], gap)
            pts[-1] = _toward(pts[-1], pts[-2], gap + 6)
            _path_arrow(f, pts, dotted=(kind != "in"))
        if kind == "out" and not shown(c0):
            _cross(f, *p0)                        # a cross only where no letter would be hidden


def _overlap(u0, u1, a0, d):
    """How much of the sweep (a0, d) lies on the sweep (u0, u1), as a share of the shorter one."""
    def cover(a, s, k=60):
        return {round(((a + s * i / k) % (2 * math.pi)) / 0.05) for i in range(k + 1)}
    x, y = cover(u0, u1), cover(a0, d)
    return len(x & y) / min(len(x), len(y))


def _toward(a, b, g):
    dx, dy = b[0] - a[0], b[1] - a[1]
    dd = math.hypot(dx, dy) or 1
    return a[0] + dx / dd * min(g, dd * 0.5), a[1] + dy / dd * min(g, dd * 0.5)


def _rounded(pts, r, n=8):
    """The corners of a line of straight legs made round (radius r, less where a leg is short)."""
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        g = min(r, math.dist(a, b) / 2, math.dist(b, c) / 2)
        p, q = _toward(b, a, g), _toward(b, c, g)
        out += [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * b[0] + t * t * q[0],
                 (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * b[1] + t * t * q[1]) for t in (i / n for i in range(n + 1))]
    return out + [pts[-1]]


def _cross(f, x0, y0, r=9):
    for col, w in (("#fff", 8), ("#222", 4)):
        for sx in (1, -1):
            f.p.append(f'<line x1="{x0 - r:.1f}" y1="{y0 - sx * r:.1f}" x2="{x0 + r:.1f}" y2="{y0 + sx * r:.1f}" '
                       f'stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def tips(name, w, back=None):
    """The arrow heads of a colour picture: name, and name + "w" under it, a little bigger, for the white edge. w: how big;
    back: the name of the heads at the start of a two-headed arrow."""
    one = ('<marker id="{}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="{}" markerHeight="{}" '
           'markerUnits="userSpaceOnUse" overflow="visible" orient="{}"><path d="M0,0 L10,5 L0,10 z" {}/></marker>')
    ink, edge = f'fill="{PURPLE}"', f'fill="{HALO}" stroke="{HALO}" stroke-width="2.4" stroke-linejoin="round"'
    return "<defs>" + "".join(one.format(n, w, w, way, ink) + one.format(n + "w", w, w, way, edge)
                              for n, way in ((name, "auto"), (back, "auto-start-reverse")) if n) + "</defs>"


def two_lines(f, d, w, name, back=None, dash="", cap="round"):
    """A purple arrow with a white edge along the path d."""
    for col, wide, more, e in ((HALO, w + 4, ' stroke-linecap="round"', "w"), (PURPLE, w, f' stroke-linecap="{cap}"{dash}', "")):
        f.p.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wide}"{more} marker-end="url(#{name}{e})"'
                   + (f' marker-start="url(#{back}{e})"' if back else "") + "/>")


def _path_arrow(f, pts, dotted=False, both=False, legs=False):
    """A smooth arrow through pts (Catmull-Rom curve), black dashed (dotted for a piece going out).
    both=True: a head at each end (a swap), drawn as two halves from the middle out. legs=True: straight from
    point to point (_rounded has made the corners round)."""
    if both:
        k = len(pts) // 2
        _path_arrow(f, pts[k:], dotted)
        _path_arrow(f, pts[k::-1], dotted)
        if not BW:
            f.p[-4:] = [f.p[-4], f.p[-2], f.p[-3], f.p[-1]]      # both white edges first: none lies on the other half
        return
    if not any('id="ah"' in q for q in f.p):
        piece_arrow(f, -100, -100, -90, -100)    # only to add the arrow-head markers
        f.p.pop(); f.p.pop()
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    if legs:
        d += "".join(f" L{x:.1f},{y:.1f}" for x, y in pts[1:])
    for i in range(0 if legs else len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    if not BW and not dotted:                     # colour: the piece you want
        two_lines(f, d, 4.5, "ah")
        return
    if not BW:                                    # colour: store pieces, dotted
        if not any('id="ao"' in q for q in f.p):
            f.p.append(tips("ao", 16))
        two_lines(f, d, 4, "ao", dash=' stroke-dasharray="0.1 7"')
        return
    dash = 'stroke-dasharray="0.1 7" stroke-linecap="round"' if dotted else 'stroke-dasharray="10 6"'
    f.p.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')
    f.p.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{4 if dotted else 4.5}" {dash} '
               f'marker-end="url(#ah)"/>')


def out_arrow(f, x0, y0, x1, y1):
    """Where the wrong piece goes: a dashed arrow (dotted black in black-and-white)."""
    if not BW and not any('id="ao"' in q for q in f.p):
        f.p.append(tips("ao", 14))
    elif not any('id="ao"' in q for q in f.p):
        f.p.append('<defs><marker id="ao" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" '
                   'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker></defs>')
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    x0, y0, x1, y1 = x0 + ux * 14, y0 + uy * 14, x1 - ux * 12, y1 - uy * 12
    if not BW:
        two_lines(f, f"M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}", 3.5, "ao", dash=' stroke-dasharray="7 5"', cap="butt")
        return
    f.p.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#fff" stroke-width="8" '
               f'stroke-linecap="round"/>')
    f.p.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#222" stroke-width="3.5" '
               'stroke-dasharray="0.1 6" stroke-linecap="round" marker-end="url(#ao)"/>')      # dotted, unlike the dashed one in


def piece_arrow(f, x0, y0, x1, y1, both=False):
    head = "#000"
    if not BW and not any('id="ah"' in q for q in f.p):
        f.p.append(tips("ah", 18.4, "ah2"))
    elif not any('id="ah"' in q for q in f.p):
        f.p.append('<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.6" '
                   f'markerHeight="4.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{head}"/></marker>'
                   '<marker id="ah2" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.6" '
                   f'markerHeight="4.6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{head}"/>'
                   '</marker></defs>')
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    g0, g1 = (13 if both else 6), 13
    if BW:                                        # stop short of the letters at both ends
        g0 = 0.55 * f.gap + (10 if both else 3)
        g1 = 0.55 * f.gap + 10
    x0, y0, x1, y1 = x0 + ux * g0, y0 + uy * g0, x1 - ux * g1, y1 - uy * g1
    if BW:
        f.p.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#fff" '
                   f'stroke-width="9" stroke-linecap="round"/>')
        f.p.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#000" stroke-dasharray="9 5" '
                   f'stroke-width="4.5" stroke-linecap="butt" marker-end="url(#ah)"'
                   + (' marker-start="url(#ah2)"' if both else '') + '/>')
        return
    two_lines(f, f"M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}", 4, "ah", "ah2" if both else None)


FLAT_BULGE = 0.035                            # the flat top/bottom drawings bulge a little too


def flat_bulge(x, y):
    """The flat drawings are pillowed: the face bulges out between its corners."""
    r0 = 2 * m.H / 3                              # centre to a corner of the triangle
    r = math.hypot(x, y)
    k = 1 + FLAT_BULGE * max(0.0, 1 - (r / r0) ** 2) * r0 / max(r, 1e-9)
    return x * k, y * k


def flat(f, st, face, cx, cy, size, grey, rim=False, sides=False):
    """The top (face U) or bottom (face D) drawn flat, as you see it. The top from above, front
    corner at the bottom of the picture. The bottom as you see it when you tip the puzzle's top away
    from you: the front corner points up, and left stays left (Boaz, 2026-12-18).
    rim: also draw the side faces' row next to it, folded out flat, so an edge shows both colours."""
    k = size / m.W
    zt = m.ZH / 2 if face == "U" else -m.ZH / 2
    up = face == "D"                              # the bottom's triangle points up

    def sc(x, y):                                 # same bounding box either way
        return (cx + x * k, cy + y * k + m.H * k / 3) if up else (cx + x * k, cy - y * k)
    bz = flat_bulge

    def dn(pts, n=6):                             # cut each side into n so it can curve
        out = []
        for i in range(len(pts)):
            p, q = pts[i], pts[(i + 1) % len(pts)]
            out += [tuple(p[j] + (q[j] - p[j]) * t / n for j in range(len(p))) for t in range(n)]
        return out

    S = lambda pts: " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    tri = [sc(*bz(x, y)) for x, y in dn(TRI, 12)]
    if not any('id="fshine"' in q for q in f.p):
        f.p.append('<defs><radialGradient id="fshine" cx="0.4" cy="0.3" r="0.75">'
                   '<stop offset="0" stop-color="#fff" stop-opacity="0.26"/>'
                   '<stop offset="0.6" stop-color="#fff" stop-opacity="0.04"/>'
                   '<stop offset="1" stop-color="#000" stop-opacity="0.10"/></radialGradient></defs>')
    f.p.append(f'<polygon points="{S(tri)}" fill="{BODY}" stroke="{BODY}" stroke-width="3" stroke-linejoin="round"/>')
    if sides:                                     # a strip in each side face's colour, outside the triangle
        for g in m.SIDES:
            mid = next(p for p in m.PLACES if p[0] == g and m.cell(p)[3] == 2 and m.is_side_centre(m.cell(p))
                       and m.cell(p)[(m.SIDES.index(g) + 1) % 3] == m.cell(p)[(m.SIDES.index(g) + 2) % 3])
            nx, ny = m.NORM[g]
            ends = [(x, y) for x, y in TRI if abs(x * nx + y * ny - m.RIN) < 1e-6]
            d1, d2 = m.W * 0.06, m.W * 0.13
            edge = [bz(*q) for q in dn(ends, 10)[:11]] + [bz(*ends[1])]
            pts = [sc(x + nx * d1, y + ny * d1) for x, y in edge] + [sc(x + nx * d2, y + ny * d2) for x, y in edge[::-1]]
            f.p.append(f'<polygon points="{S(pts)}" fill="{"#ffffff" if BW else HEX[st[mid][0]]}" stroke="{LINE}" stroke-width="1.6" '
                       f'stroke-linejoin="round"/>')
            if BW:                                # the side's letter just outside its strip
                ex, ey = [(a + b) / 2 for a, b in zip(*ends)]
                d3 = m.W * 0.25
                lx, ly = sc(ex + nx * d3, ey + ny * d3)
                if abs(nx) < 0.2:                 # the strip along the top or bottom of the picture: its
                    lx -= m.W * 0.36 * k          # letter off to the left, clear of the labels and arrows
                fs = size * 0.13
                f.p.append(f'<text x="{lx:.1f}" y="{ly + fs * 0.36:.1f}" font-size="{fs:.1f}" font-weight="800" '
                           f'text-anchor="middle" style="font-family:Arial,Helvetica,sans-serif" class="ink">'
                           f'{LET[st[mid][0]]}</text>')
    row = 4 if face == "U" else 0
    centre, lets = {}, []
    for place, poly in OUTLINE.items():
        if place[0] == face:
            pts = [sc(*bz(x, y)) for x, y, _ in dn(poly)]
            centre[m.cell(place)] = (sum(a for a, _ in pts) / len(pts), sum(b for _, b in pts) / len(pts))
        elif rim and place[0] in m.SIDES and m.cell(place)[3] == row:
            nx, ny = m.NORM[place[0]]
            pts = [sc(x + nx * abs(zt - z), y + ny * abs(zt - z)) for x, y, z in shrink(poly)]
            band = [sc(x + nx * abs(zt - z), y + ny * abs(zt - z)) for x, y, z in poly]
            f.p.append(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in band)}" fill="{BODY}" '
                       f'stroke="{BODY}" stroke-width="3" stroke-linejoin="round"/>')
        else:
            continue
        home = st[place]
        col = GREY if grey(home) else HEX[home[0]]
        if BW and grey(home):
            col = BW_GREY
        elif BW:
            col = "#ffffff"
            x, y, r = _mid_room(pts)
            lets.append((x, y, LET[home[0]], r))
        f.p.append(f'<polygon points="{S(pts)}" fill="{col}" stroke="{LINE}" stroke-width="2.4" stroke-linejoin="round"/>')
    f.p.append(f'<polygon points="{S(tri)}" fill="url(#fshine)"/>')
    f.p.append(f'<polygon points="{S(tri)}" fill="none" stroke="{BODY}" stroke-width="2.5" stroke-linejoin="round"/>')
    letters(f, lets)
    return centre


def flat_pair(name, label, before, after, show, moves="", rim=False, arrows=False, lines=None, swaps=()):
    """Before -> after of the top and the bottom, drawn flat: top row the top, bottom row the bottom.
    The moves and the arrow sit between the rows. rim: with the side faces' rows folded out.
    arrows: purple arrows on the before picture from each moved piece to where it goes."""
    yt, yb, size, mid = (150, 470, 210, 300) if rim else (120, 400, 230, 268)
    f = Fig(720, 640 if rim else 540, label)
    grey = lambda h: not show(h)
    f.text(165, 30, "Before", size=22, bold=True)
    f.text(555, 30, "After", size=22, bold=True)
    pos = {}
    for x, st in ((165, before), (555, after)):
        ct = flat(f, st, "U", x, yt, size, grey, rim)
        cb = flat(f, st, "D", x, yb, size, grey, rim)
        if st is before:
            pos = {**ct, **cb}
    f.text(360, yt - 70 if rim else yt + 20, "Top", size=20, bold=True, cls="muted")
    f.text(360, yb + 20, "Bottom", size=20, bold=True, cls="muted")
    f.text(360, yb + 44, "(top tipped", size=16, cls="muted")
    f.text(360, yb + 64, "away from you)", size=16, cls="muted")
    for c0, c1 in swaps:                          # double arrows: these two places trade colours
        piece_arrow(f, *pos[c0], *pos[c1], both=True)
    if arrows:
        where = {h: m.cell(p) for p, h in after.items()}
        for c in sorted({m.cell(p) for p, h in before.items()
                         if show(h) and where[h] != m.cell(p) and m.cell(p) in pos}):
            h = next(h for p, h in before.items() if m.cell(p) == c)
            piece_arrow(f, *pos[c], *pos[where[h]])
    fs, step = (24, 28) if lines is None else (19, 23)
    if lines is None:
        toks = moves.split()
        n = -(-len(moves) // 12)
        per = -(-len(toks) // n)
        lines = [" ".join(toks[i:i + per]) for i in range(0, len(toks), per)]
    for i, ln in enumerate(lines):
        f.p.append(f'<text x="360" y="{mid - step * (len(lines) - 1 - i)}" font-size="{fs}" font-weight="700" '
                   f'class="ink" text-anchor="middle" xml:space="preserve" '
                   f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{ln}</text>')
    f.p.append(f'<line x1="300" y1="{mid + 24}" x2="404" y2="{mid + 24}" class="arrow" stroke-width="5"/>')
    f.p.append(f'<polygon points="420,{mid + 24} 400,{mid + 13} 400,{mid + 35}" class="head"/>')
    f.save(name)


def _move_lines(moves, width):
    """Split a move sequence into lines of about `width` characters, as even as they come."""
    toks = moves.split()
    n = max(1, -(-len(moves) // width))
    per = -(-len(toks) // n)
    return [" ".join(toks[i:i + per]) for i in range(0, len(toks), per)]


def _blocks(moves):
    """Step 4b's sequences, one block per line (Boaz, 2026-12-20: the parity sequence is X U X U' X;
    A and B the same way). The turn after a block stays on its line, so the blocks line up."""
    x, a, b = "ML B ML TB ML MB", "TL D L D' TL", "TR D' R D TR"
    for lines in ([x + "  U", x + "  U'", x],
                  ["L", a + "  U", a + "  U'", "L"], ["L  U", a + "  U'", a, "L"],
                  ["R", b + "  U'", b + "  U", "R"], ["R  U'", b + "  U", b, "R"]):
        if " ".join(lines).split() == moves.split():
            return lines
    return None


def _texts(f, lines, cx, y0, dy, size, left):
    """Move lines centred on cx; with left=True they start at the same x, so repeated blocks line up."""
    w = 0.6 * size * max(len(ln) for ln in lines)
    for i, ln in enumerate(lines):
        x, anchor = (cx - w / 2, "start") if left else (cx, "middle")
        f.p.append(f'<text x="{x:.0f}" y="{y0 + dy * i}" font-size="{size}" font-weight="700" class="ink" '
                   f'text-anchor="{anchor}" xml:space="preserve" '
                   f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{ln}</text>')


def _single(name, label, before, after, grey, show, moves, cycle, full, box, times, out, more, head, mark, shadow):
    """One big before picture (Boaz, 2026-12-19): the moves above it, the arrows on it, no after picture.
    The black-and-white sheet and (as one-*.svg) the colour cheat sheet use it."""
    high = 580 if shadow == SHADOW_ALL else 470
    wide = 356 if name.startswith("s4-") or name == "s1-col.svg" else 420   # narrow, so it is bigger on the sheet
    f = Fig(wide, high, label)                # the moves above it, arrows on it; no after picture
    edges = (lambda c: m.is_side_centre(c) or m.is_side_edge(c)) if full else None
    blk = _blocks(moves)
    lines = head or blk or (_move_lines(moves, 18) + (["twice"] if times == 2 else []))   # head: own words
    _texts(f, lines, wide / 2, 34, 30, 27, left=bool(blk) and not head)
    top = 34 + 30 * (len(lines) - 1) + 40
    size = min(high - 130, high - (45 if shadow else 30) - top, wide - 16)
    hl = {m.cell(p) for p, h in before.items() if m.cell(h) in mark}   # mark: the source, outlined bold
    t = closeup(f, before, wide / 2, top + size / 2, size, name.split(".")[0] + "b", box=box or edges, grey=grey,
                track=hl, shadow=shadow)
    if shadow:
        f.text(wide / 2, high - 8, "On top: the back face, seen through the puzzle", size=15, cls="muted")
    f.ring, f.shown = True, show
    cycle_arrows(f, before, after, t, set(cycle), set(out), set(more))
    f.save(name)


def pair(name, label, before, after, show, moves="", cycle=(), full=False, box=None, times=1, out=(), more=(),
         head=None, mark=(), shadow=0, sheet=True):
    """Before -> after as the tutorial leaflet draws it: two close-ups of the side centres side by
    side, the moves over the arrow, and only the pieces that matter in colour.
    show(home place) -> True draws that piece in its colour; every other piece is grey.
    shadow: how far the back face floats behind the puzzle (0: it isn't drawn); then the pictures are bigger, with the moves above them."""
    grey = lambda h: not show(h)
    if BW and not sheet:
        return
    if cycle and sheet:                           # one big before picture for the cheat sheets
        _single(name if BW else "one-" + name, label, before, after, grey, show, moves, cycle, full, box, times,
                out, more, head, mark, shadow)
        if BW:
            return
    blk = _blocks(moves)
    lines = blk or _move_lines(moves, 24)
    size = 228 if not shadow else 300 if shadow == SHADOW_D else 400
    y = 30 * len(lines) + 30 + size / 2 if shadow else 150
    xb, xa = (165, 555) if shadow else (140, 580)
    low = y + size / 2 + (16 if shadow == SHADOW_ALL and not mark else 0)    # room for an arrow under the picture
    f = Fig(720, low + 62 if shadow else 330, label)   # the guide: before -> after, arrows on the before picture
    edges = (lambda c: m.is_side_centre(c) or m.is_side_edge(c)) if full else None
    tb = {m.cell(p) for p, h in before.items() if m.cell(h) in mark}   # the piece you want: outlined,
    ta = {m.cell(p) for p, h in after.items() if m.cell(h) in mark}    # before and after
    t = closeup(f, before, xb, y, size, name.split(".")[0] + "b", box=box or edges, grey=grey, track=tb, shadow=shadow)
    fb = f.frame
    closeup(f, after, xa, y, size, name.split(".")[0] + "a", box=box or edges, grey=grey, track=ta, shadow=shadow)
    if cycle:                                     # arrows on the before picture: where these pieces go
        f.frame, f.ring, f.shown = fb, True, show
        cycle_arrows(f, before, after, t, set(cycle), set(out), set(more))
    if shadow:
        _texts(f, lines, 360, 30, 30, 26, left=bool(blk))
        f.p.append(f'<line x1="328" y1="{y}" x2="378" y2="{y}" class="arrow" stroke-width="5"/>')
        f.p.append(f'<polygon points="394,{y} 374,{y - 11} 374,{y + 11}" class="head"/>')
        f.text(xb, low + 26, "Before", size=22, bold=True)
        f.text(xa, low + 26, "After", size=22, bold=True)
        f.text(360, low + 52, "On top: the back face, seen through the puzzle", size=20, cls="muted")
        return f.save(name)
    if blk:                                       # one block per line: smaller, to fit between the pictures
        _texts(f, blk, 360, 150 - 21 * (len(blk) - 1), 21, 16, left=True)
    else:
        toks = moves.split()
        n = -(-len(moves) // 12)                  # lines of about 12 characters fit between the pictures
        per = -(-len(toks) // n)
        lines = [" ".join(toks[i:i + per]) for i in range(0, len(toks), per)]
        if times == 2:
            lines.append("twice")
        _texts(f, lines, 360, 150 - 28 * (len(lines) - 1), 28, 24, left=False)
    f.p.append('<line x1="300" y1="172" x2="404" y2="172" class="arrow" stroke-width="5"/>')
    f.p.append('<polygon points="420,172 400,161 400,183" class="head"/>')
    f.text(140, 318, "Before", size=20, bold=True)
    f.text(580, 318, "After", size=20, bold=True)
    f.save(name)


def _rows_single(fname, label, before, grey, moves, swaps):
    """Step 3 as one big before picture (Boaz, 2026-12-19): the top above the bottom (top tipped away),
    the moves above, arrows from the top to the bottom. The black-and-white sheet and (as one-*.svg) the
    colour cheat sheet use it."""
    lines = _move_lines(moves, 18)            # bottom), the moves above it, the arrows on it
    top = 34 + 30 * (len(lines) - 1)
    f = Fig(440, top + 700, label)
    for i, ln in enumerate(lines):
        f.p.append(f'<text x="220" y="{34 + 30 * i}" font-size="27" font-weight="700" class="ink" '
                   f'text-anchor="middle" xml:space="preserve" '
                   f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{ln}</text>')
    up = flat(f, before, "U", 220, top + 190, 240, grey, sides=True)
    over = flat(f, before, "D", 220, top + 480, 240, grey, sides=True)
    f.text(48, top + 75, "Top", size=19, bold=True, cls="muted")
    f.text(52, top + 420, "Bottom", size=19, bold=True, cls="muted")
    f.text(52, top + 440, "(top tipped", size=13, cls="muted")
    f.text(52, top + 456, "away)", size=13, cls="muted")
    for ct, cb in swaps:
        piece_arrow(f, *up[ct], *over[cb], both=True)
    f.save(fname)


def rows_pair(name, label, before, after, show, moves="", swaps=()):
    """Before -> after: the top looking down on it as you hold it, and the bottom as you see it when you
    tip the top away from you: its front corner points up, its base (blue) is nearest you, and green
    stays on the left (Boaz, 2026-12-19: "if you look at the bottom you see the triangle with the base
    in front"). A strip on each side in that side face's colour shows how the puzzle is held.
    swaps: (top cell, bottom cell) pairs, joined by an purple double arrow from the top to the bottom."""
    grey = lambda h: not show(h)
    _rows_single(name if BW else "one-" + name, label, before, grey, moves, swaps)
    if BW:
        return
    f = Fig(720, 660, label)
    pos = {}
    for x, st in ((165, before), (555, after)):
        c1 = flat(f, st, "U", x, 140, 210, grey, sides=True)
        c2 = flat(f, st, "D", x, 450, 210, grey, sides=True)
        if st is before:
            pos = {"up": c1, "over": c2}
    f.text(165, 30, "Before", size=22, bold=True)
    f.text(555, 30, "After", size=22, bold=True)
    f.text(360, 120, "Top", size=19, bold=True, cls="muted")
    f.text(360, 470, "Bottom", size=19, bold=True, cls="muted")
    f.text(360, 494, "(top tipped away)", size=16, cls="muted")

    def at(c, t):
        return pos[t][c]
    for ct, cb in swaps:
        piece_arrow(f, *at(ct, "up"), *at(cb, "over"), both=True)
    toks = moves.split()
    n = -(-len(moves) // 12)
    per = -(-len(toks) // n)
    lines = [" ".join(toks[i:i + per]) for i in range(0, len(toks), per)]
    for i, ln in enumerate(lines):
        f.p.append(f'<text x="360" y="{282 - 28 * (len(lines) - 1 - i)}" font-size="24" font-weight="700" '
                   f'class="ink" text-anchor="middle" xml:space="preserve" '
                   f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{ln}</text>')
    f.p.append('<line x1="300" y1="306" x2="404" y2="306" class="arrow" stroke-width="5"/>')
    f.p.append('<polygon points="420,306 400,295 400,317" class="head"/>')
    f.save(name)


def before_after(name, label, before, after, grey=lambda h: False, track=(), caption=("Before", "After"),
                 block=(), marks=None, moves=""):
    """block: cells (places in space) to outline in orange in both pictures, e.g. a turning layer.
    Pieces that are grey in both pictures get no outline."""
    hot = {c for c in moved_cells(before, after)
           if not all(grey(before[p]) and grey(after[p]) for p in m.PLACES if m.cell(p) == c)}
    trk_b = {m.cell(p) for p in m.PLACES if m.cell(before[p]) in track} | set(block)
    trk_a = {m.cell(p) for p in m.PLACES if m.cell(after[p]) in track} | set(block)
    if marks:                                    # cells to outline in orange, picture by picture
        trk_b, trk_a = marks
    toks = moves.replace("(", "").replace(")", "").split()
    lines = []
    if toks:
        n = -(-len(" ".join(toks)) // 14)              # lines needed at 14 characters each
        per = -(-len(toks) // n)                       # split the moves evenly over them
        lines = [" ".join(toks[i:i + per]) for i in range(0, len(toks), per)]

    f = Fig(560, 300, label)
    puzzle(f, before, 140, 160, hot=hot, track=trk_b, grey=grey)
    f.arrow(250, 310, 150)
    for i, ln in enumerate(lines):
        y = 138 - 19 * (len(lines) - 1 - i)
        f.p.append(f'<text x="280" y="{y}" font-size="16" font-weight="700" class="ink" text-anchor="middle" '
                   f'xml:space="preserve" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">{ln}</text>')
    puzzle(f, after, 420, 160, hot=hot, track=trk_a, grey=grey)
    f.text(140, 290, caption[0], bold=True)
    f.text(420, 290, caption[1], bold=True)
    f.save(name)


def layer_cells(face, bands):
    i = m.SIDES.index(face)
    return {m.cell(p) for p in m.PLACES if m.cell(p)[i] in bands}


def single(name, label, st, grey=lambda h: False, hot=(), track=(), turn=0):
    f = Fig(280, 300, label)
    puzzle(f, st, 140, 160, hot=hot, track=track, grey=grey, turn=turn)
    f.save(name)


def views(name, label, st, grey=lambda h: False):
    """The same state twice: from the front (green left, red right) and turned a third
    so the back face (blue) shows on the right."""
    f = Fig(560, 320, label)
    puzzle(f, st, 140, 160, grey=grey)
    puzzle(f, st, 420, 160, grey=grey, turn=1)
    f.text(140, 300, "From the front", size=22, bold=True)
    f.text(420, 300, "Back face on the right", size=22, bold=True)
    f.save(name)


def icon():
    f = Fig(64, 64, "ShengShou Five Axis 5x5")
    s = 40
    puzzle(f, m.IDENT, 32, 33, s=s)
    # drop the outline strokes for a clean small icon
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        body = "\n".join(p for p in f.p)
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
                 f'aria-label="ShengShou Five Axis 5x5">{body}</svg>\n')
    print("wrote img/icon.svg")


def main():
    os.makedirs(os.path.join(OUT, "bw"), exist_ok=True)
    I = m.IDENT
    top = lambda h: m.cell(h)[3] == 4
    bottom_corner = lambda h: m.is_corner(m.cell(h)) and m.cell(h)[3] == 0

    single("solved.svg", "The puzzle solved, seen from the front edge and a little above: "
           "yellow top, green left face, red right face.", I)
    # notation
    before_after("move-u.svg", "U: the top layer turns a third of a turn clockwise, seen from above. "
                 "The top row of the red face moves to the green face.", I, m.apply(I, "U"),
                 caption=("Solved", "After U"), moves="U")
    before_after("move-r.svg", "R: the outer layer of the red face turns half round. Its top row "
                 "goes to the bottom, and the column of the green face next to the front edge "
                 "turns blue.", I, m.apply(I, "R"), caption=("Solved", "After R"), moves="R")

    before_after("move-tu.svg", "TU: the top layer and the inner layer under it turn together, a third of a "
                 "turn, the same way as U. Outlined in orange: that thick block.", I, m.apply(I, m.notation("TU")),
                 caption=("Solved", "After TU"), block={c for c in m.ALL_CELLS if c[3] >= 3}, moves="TU")
    before_after("move-mu.svg", "MU: only the inner layer under the top turns, a third of a turn, the same "
                 "way as U. Outlined in orange: that layer.", I, m.apply(I, m.notation("MU")),
                 caption=("Solved", "After MU"), block={c for c in m.ALL_CELLS if c[3] == 3}, moves="MU")
    # the leaflet's inner moves (as read from the model): TR = outer + middle layer, MR = middle only
    before_after("move-tr.svg", "TR: the right face's outer and middle layers turn together, half round. "
                 "Outlined in orange: that thick block.", I, m.apply(I, "R r"),
                 caption=("Solved", "After TR"), block=layer_cells("R", (0, 1)), moves="TR")
    before_after("move-mr.svg", "MR: only the middle layer of the right face turns, half round. "
                 "Outlined in orange: that thin layer.", I, m.apply(I, "r"),
                 caption=("Solved", "After MR"), block=layer_cells("R", (1,)), moves="MR")

    # step 1: side centres
    g1 = lambda h: not m.is_side_centre(m.cell(h))
    views("goal1.svg", "Goal of step 1: the 3 by 3 block of centre pieces in the middle of each side face "
           "is one colour. Everything else is grey: it doesn't matter yet.", I, grey=g1)
    gx = lambda h: not m.is_cross(h)
    blue_cross = lambda h: not (m.is_cross(h) and h[0] == "B")
    views("goal1a.svg", "Goal of 1a, the first cross: the cross of the back face (blue) is one colour. "
          "Seen from the front everything is still grey; seen from the right the blue cross shows.",
          I, grey=blue_cross)
    views("goal1b.svg", "Goal of 1b, the second and third crosses: the green (left) and red (right) faces "
          "have their crosses too, and the blue cross at the back stays done. The centre corners and "
          "everything else are grey.", I, grey=gx)
    # 1a: one inner turn brings one piece. The puzzle held with the face to build (blue) on the right
    hold = {}
    for p in m.PLACES:
        (x, y, z), = _rot_pts([p[1:]], 1)
        hold[p] = m.snap(_turned(p[0], 1), x, y, z)
    turned = {hold[p]: p for p in m.PLACES}       # place -> the piece there: solved, turned a third
    for nm, seq, spot, src, what in (
            ("s1-first1.svg", "MU'", ("R", 2, 3), ("L", 2, 3), "above the middle on both faces"),
            ("s1-first2.svg", "MB", ("R", 3, 4), ("L", 3, 2), "next to the back edge on both faces")):
        done, a = turned, m.SPOT[spot]
        b = m.apply(done, m.inverse(m.notation(seq)))
        keep = {done[p] for p in m.PLACES if p[0] == "R" and m.is_cross(p)}
        assert b[m.SPOT[src]] == done[a]
        pair(nm, f"Step 1a: {seq}. The blue face, on the right, is being built. Before: its cross lacks one piece; a "
             f"blue one waits on the left face, {what}. Purple arrow: it comes to the right face. After: the blue "
             "cross is done. Everything else is grey: nothing else matters yet.",
             b, done, show=lambda h, k=keep: h in k, moves=seq, cycle={m.cell(done[a])}, sheet=False)
    # step 1 before -> after, drawn like the leaflet: only the pieces that matter in colour
    mids = {p for p in m.PLACES if m.is_side_centre(m.cell(p)) and m.centre_spot(p)[1:] == (3, 3)}
    for nm, seq, what in (("s1-row.svg", m.S1_ROW, "the green piece below the red middle and the red piece "
                           "above the green middle swap; the two beside the red middle swap too"),
                          ("s1-col.svg", m.S1_COL, "the green piece left of the red middle and the red piece "
                           "left of the green middle swap; the two above and below the red middle swap too")):
        mv = m.notation(seq)
        bef = m.apply(I, mv)                      # the swap is its own inverse: this is the problem it fixes
        keep = {h for p, h in bef.items() if m.is_cross(h) and bef[p] != I[p]} | mids
        back = {h for h in m.PLACES if m.is_cross(h) and h[0] == "B"} if nm == "s1-col.svg" else set()
        pair(nm, f"{seq}. Before: {what.split(';')[0].replace('swap', 'are in each other' + chr(39) + 's places')}. "
             f"After: {what}. Only those pieces and the middles are coloured. Two-headed purple arrows: "
             "the pieces that swap.", bef, I,
             show=lambda h, k=keep | back: h in k, moves=seq, cycle={m.cell(h) for h in keep if h not in mids},
             shadow=SHADOW_ALL if back else 0)
    # 1b worked example: one picture per move; the cross pieces in colour, the rest grey
    st = m.apply(I, m.inverse(m.notation(" ".join(m.S1_EXAMPLE))))
    for k, mv in enumerate(m.S1_EXAMPLE, 1):
        nxt = m.apply(st, m.notation(mv))
        pair(f"s1-ex{k}.svg", f"Worked example, move {k}: {mv}. Only the cross pieces are coloured.",
             st, nxt, show=lambda h: m.is_cross(h), moves=mv)
        st = nxt
    # 1c: where to look. The four centre corners next to the front edge, outlined in orange
    look = {m.cell(m.SPOT[k]) for k in (("L", 2, 4), ("L", 4, 4), ("R", 2, 2), ("R", 4, 2))}
    f = Fig(400, 330, "Where to look in 1c: the four centre corners next to the front edge, outlined in "
            "orange: the top and bottom of the green face's right column and of the red face's left column.")
    closeup(f, I, 200, 160, 300, "s1look", track=look, grey=lambda h: not m.is_side_centre(m.cell(h)))
    f.save("s1-look.svg")
    # 1c cases, one face at a time (Boaz, 2026-12-19): the face being fixed (red, right) in colour;
    # the left face is only a store, so it is grey except the corner that comes in and the one
    # that goes out. Arrows: only those two.
    sp = lambda k: m.cell(m.SPOT[k])
    for k, seq, src, out in (("1", m.S1_C2UP, ("R", 4, 2), ("L", 4, 2)),   # home of the piece coming in / going out
                             ("2", m.S1_C2, ("R", 2, 2), ("L", 2, 2))):
        mv = m.notation(seq)
        keep = {m.SPOT[src], m.SPOT[out]}
        pair(f"s1-case{k}.svg", f"Step 1c, case {k}: {seq}. The red face (right) is the one being fixed. "
             "Before: a red corner on the green face, a green corner on the red face. Purple arrows: the red "
             "one comes in, the green one goes out to the green face. After: the red face has one more good "
             "corner; nothing else on it moved. The green face is grey: it doesn't matter here.",
             m.apply(I, m.inverse(mv)), I,
             show=lambda h, kp=keep: (m.is_side_centre(m.cell(h)) and h[0] == "R") or h in kp, moves=seq,
             cycle={sp(src)}, out={sp(out)},             # like step 2: the one going out to the store gets a cross
             more={m.cell(h) for p, h in m.apply(m.IDENT, mv).items()       # and the third: the store piece
                   if m.cell(p) != m.cell(h)} - {sp(src), sp(out)})          # that fills the place left

    # step 2: side edges. Coloured: side centres and side-edge pieces; the rest is grey
    s2show = lambda h: m.is_side_centre(m.cell(h)) or m.is_side_edge(m.cell(h))
    views("goal2.svg", "Goal of step 2: on each side edge the upper wing, middle piece and lower wing show "
          "the same two colours the same way. The edges need not be in their places yet: here the "
          "blue/red edge is at the front, upside down. Top and bottom are grey.",
          m.apply(I, "R"), grey=lambda h: not s2show(h))
    # Step 2, Boaz's way (2026-12-19): the front edge is built one wing at a time; the back-right
    # edge is only a store. In colour: the side centres, the front edge's own pieces (the one coming
    # in among them). Grey: the store's other pieces and the back-left edge (they don't matter here).
    # Arrow: only the wing that comes in.
    base = m.apply(I, "L")                        # front edge: green/blue, so its wings stand out on the red face
    front = {h for p, h in base.items() if m.is_side_edge(m.cell(p)) and m.edge_slot(m.cell(p))[0] == "F"}
    s2case = lambda h: m.is_side_centre(m.cell(h)) or h in front
    # Boaz, 2026-12-20: two cases for the top wing; the bottom wing is done the same way with the puzzle
    # turned over (B, case, B). Case 1: store bottom -> front top. Case 2: store top -> front top, case 1
    # backwards. Arrows: dashed/purple the wing you want, dotted the store's two other pieces of the cycle.
    for nm, k, seq, src in (("s2-top1.svg", 1, m.S2_TOP, "bottom"), ("s2-top2.svg", 2, m.S2_TOP_BACK, "top")):
        mv = m.notation(seq)
        b2 = m.apply(base, m.inverse(mv))
        comes = {m.cell(h) for p, h in b2.items() if h in front and m.edge_slot(m.cell(p))[0] == "B"}
        wrong = {m.cell(h) for p, h in b2.items() if h not in front and m.is_side_edge(m.cell(p))
                 and m.edge_slot(m.cell(p))[0] == "F"}   # the wrong wing at the front: it goes out to the store
        pair(nm, f"Step 2, case {k}: the front's top wing is wrong; the wing it needs is at the store's {src} (the "
             f"back-right edge, the far end of the red face), outlined. Moves: {seq}" +
             (" (case 1 backwards)" if k == 2 else "") + ". Arrows: the wing comes to the front's top; dotted: the "
             "wrong wing goes out to the store and the store's other wing moves along. After: the front edge has "
             "one more good wing. Grey pieces don't matter here.",
             b2, base, show=s2case, moves=seq, full=True, cycle=comes, out=wrong,
             more={m.cell(h) for p, h in m.apply(m.IDENT, mv).items() if m.cell(p) != m.cell(h)} - comes - wrong,
             head=(["Case 1 backwards"] + _move_lines(seq, 18)) if k == 2 else None, mark=comes, shadow=SHADOW_ALL)

    # step 3: the top and bottom centres, drawn flat. Coloured: the plain centre pieces
    s3show = lambda h: m.plain(m.cell(h))
    points = lambda h: s3show(h) and m.plain_spot(m.cell(h))[1] == "V"      # the ones that point at a corner
    for nm, which, show3 in (("goal3.svg", "its six centre pieces are", s3show),
                             ("goal3a.svg", "the three centre pieces that point at a corner are", points)):
        f = Fig(560, 320, f"Goal of step 3{' (corner pieces)' if show3 is points else ''}. Left, the top seen from above: "
                f"{which} yellow. Right, the bottom as you see it with the top tipped away from you (front corner up, "
                f"blue base nearest you, green still on the left): {which} white. Everything else is grey.")
        flat(f, I, "U", 140, 140, 210, lambda h: not show3(h), sides=True)
        flat(f, I, "D", 420, 120, 210, lambda h: not show3(h), sides=True)
        f.text(140, 300, "Top", size=22, bold=True)
        f.text(420, 300, "Bottom (top tipped away)", size=18, bold=True)
        f.save(nm)
    for nm, seq, what in (("s3-case1.svg", m.S3_CASE1, "a white corner piece at the back-right of the top and "
                           "a yellow one at the front of the bottom"),
                          ("s3-case2.svg", m.S3_CASE2, "a white side piece by the right face on top and a "
                           "yellow one by the right face at the bottom"),
                          ("s3-case3.svg", m.S3_CASE3, "white corner pieces at the front and back-left of the "
                           "top and yellow ones at the front and back-left of the bottom")):
        mv = m.notation(seq)
        b3 = m.apply(I, m.inverse(mv))
        wrong = sorted({m.cell(p) for p in m.PLACES if m.plain(m.cell(p)) and b3[p][0] != p[0]})
        swaps = [(c, c[:3] + (0,)) for c in wrong if c[3] == 4]   # top place and the bottom one under it
        if len(swaps) == 1:                                       # case 1 and 2: one each, wherever they are
            swaps = [(swaps[0][0], next(c for c in wrong if c[3] == 0))]
        assert {c for pr in swaps for c in pr} == set(wrong), (seq, wrong)
        rows_pair(nm, f"Step 3: {seq}. Top row: the top from above. Bottom row: the bottom, top tipped away "
                  f"from you (front corner up, green still left). Before: {what}. "
                  "Arrows: these swap colours. After: top all yellow, bottom all white.", b3, I, show=s3show,
                  moves=seq, swaps=swaps)

    # step 4: the top and bottom edges, drawn flat with the side faces' rows folded out
    s4show = lambda h: m.is_flat_edge(m.cell(h))
    g4 = m.apply(I, "R")
    f = Fig(560, 320, "Goal of step 4, from the front: as you hold it (yellow on top) and turned over like a "
            "steering wheel (white on top). On every top and bottom edge the three pieces match. The right "
            "face has been turned, so a white/red edge is on top: that is fine. Everything else is grey.")
    grey4 = lambda h: not s4show(h)
    puzzle(f, g4, 140, 160, grey=grey4)
    puzzle(f, m.flipped(g4), 420, 160, grey=grey4)
    f.text(140, 300, "Yellow on top", size=22, bold=True)
    f.text(420, 300, "Turned over", size=22, bold=True)
    f.save("goal4.svg")
    g4a = m.apply(I, "R")
    on_top = {h for p, h in g4a.items() if m.cell(p)[3] == 4}     # by where the piece is now
    views("goal4a.svg", "Goal of 4a: the three top edges paired: on each, the three pieces between the corners "
          "show the same two colours. The top-right edge is white/red: a white edge on top is fine. "
          "Everything else is grey.", g4a, grey=lambda h: not (s4show(h) and h in on_top))
    for nm, seq, slot, what in (("s4-right.svg", m.S4_RIGHT, "tR-L", "the piece at the front end of the "
                                 "bottom-left edge goes up to the front end of the top-right edge"),
                                ("s4-left.svg", m.S4_LEFT, "tL-R", "the piece at the front end of the "
                                 "bottom-right edge goes up to the front end of the top-left edge")):
        mv = m.notation(seq)
        home = m.cell(m.FSPOT[slot])
        top_edge = lambda h: m.is_flat_edge(m.cell(h)) and m.cell(h)[3] == 4
        pair(nm, f"Step 4a: {seq}. Before: the front end of the top edge is empty (grey); its piece waits "
             f"at the bottom, at the front. Arrow: {what}. After: the top edge is filled. "
             "Only the top edges and that piece are in colour.",
             m.apply(I, m.inverse(mv)), I, show=top_edge, moves=seq, cycle={home}, box=lambda c: True)
    # 4b: the puzzle turned over (white on top), drawn from the front like 4a
    over_top = lambda h: m.is_flat_edge(m.cell(h)) and m.cell(h)[3] == 0     # old bottom, now on top
    g4b = m.flipped(m.apply(I, "R"))
    views("goal4b.svg", "Goal of 4b, with the puzzle turned over (white on top, front edge still toward you): "
          "the three edges now on top are paired too. Here one of them is yellow/red. Everything else is grey.",
          g4b, grey=lambda h: not (m.is_flat_edge(m.cell(h)) and h in {q for p, q in g4b.items() if m.cell(p)[3] == 4}))
    for nm, seq, up, what in (("s4-bot-a.svg", m.S4F_A, m.S4_BOT_A, "the end pieces at the back of the left edge, the front of "
                           "the right edge and the right of the back edge go round"),
                          ("s4-bot-b.svg", m.S4F_B, m.S4_BOT_B, "the end pieces at the front of the left edge, the left of "
                           "the back edge and the back of the right edge go round"),
                          ("s4-bot-a-rev.svg", m.S4F_A_REV, m.flip_names(m.S4F_A_REV), "A backwards: the "
                           "same three end pieces go round the other way"),
                          ("s4-bot-b-rev.svg", m.S4F_B_REV, m.flip_names(m.S4F_B_REV), "B backwards: the "
                           "same three end pieces go round the other way"),
                          ("s4-parity.svg", m.S4F_PARITY, m.S4_PARITY_BOT, "the left and back edges swap their end pieces")):
        mv = m.notation(up)                       # the same turns, named upright: the model's frame
        b4 = m.flipped(m.apply(I, m.inverse(mv)))
        a4 = m.flipped(I)
        cyc = {m.cell(h) for p, h in m.apply(I, mv).items() if m.is_flat_edge(m.cell(h)) and m.cell(p) != m.cell(h)}
        pair(nm, f"Step 4b, puzzle turned over (white on top): {seq}. Arrows: {what}. "
             "Only the edges now on top are in colour.", b4, a4, show=over_top, moves=seq,
             cycle=cyc, box=lambda c: c[3] >= 3, shadow=SHADOW_D)     # close up on the top two layers

    # step 5: the side edges in place. Coloured: side centres and side edges
    views("goal5.svg", "Goal of step 5: the three side edges in their places and the right way up, so each "
          "side face is one colour between its top and bottom rows. Top and bottom are grey.",
          I, grey=lambda h: not s2show(h))
    mv = m.notation(m.S5_FLIP)
    pair("s5-flip.svg", f"Step 5: {m.S5_FLIP}. Before: the back-right and back-left edges are upside down. "
         "After: they are the right way up.",
         m.apply(I, m.inverse(mv)), I, show=s2show, moves=m.S5_FLIP, full=True)

    # step 6: bottom edges
    g6 = lambda h: top(h) or bottom_corner(h)
    single("goal6.svg", "Goal of step 6: the side faces done below the top layer, bottom corners "
           "grey because they come later, top layer grey.", I, grey=g6)
    edge = m.edge_group(4, "L")
    pre6 = m.apply(I, m.inverse(m.STEP6))
    before_after("step6.svg", "Step 6. Before: the bottom edge of the red face is missing; its edge, "
                 "outlined in orange, sits in the top layer above the green face. After R U' R it is "
                 "in place.", pre6, I, grey=g6, track=m.edge_group(0, "R"), moves=m.STEP6)

    # step 7: bottom corners
    g7 = top
    single("goal7.svg", "Goal of step 7: everything below the top layer done. The top layer is "
           "grey: it doesn't matter yet.", I, grey=g7)
    pre7 = m.apply(I, m.inverse(m.STEP7))
    before_after("step7.svg", "Step 7. Before: the bottom front corner is missing; its corner, "
                 "outlined in orange, sits at the top right-back. After the sequence it is in place.",
                 pre7, I, grey=g7, track=[m.corner("B-F")], moves=m.STEP7)

    # step 8: top corners
    pre8a = m.apply(I, m.inverse(m.STEP8_CW))
    before_after("step8-case1.svg", "Step 8, case 1. Before: the three top corners each need to go one "
                 "place clockwise, seen from above. After the sequence they are in place.", pre8a, I, moves=m.STEP8_CW)
    pre8b = m.apply(I, m.inverse(m.STEP8_ACW))
    before_after("step8-case2.svg", "Step 8, case 2. Before: the three top corners each need to go one "
                 "place anticlockwise, seen from above. After the sequence they are in place.", pre8b, I, moves=m.STEP8_ACW)
    if not BW:
        icon()


if __name__ == "__main__":
    main()
    BW = True                                     # again, black and white, for the cheat sheet
    main()
