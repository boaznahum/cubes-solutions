"""Draw the pictures for the bandaged 5x5 guide into img/*.svg, from model.py states.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
The cube is seen from the front, right and above (U, F and R). Under it is
its bottom face as the reader sees it after tipping the top away (the
bottom then faces them, its front edge on top). Long tiles are drawn as one
long tile. Pieces that moved get a thick outline; the piece the reader
tracks gets an orange one. Grey pieces don't matter yet.
"""
import math
import re
import json
import os
import random

import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.thead{fill:#f08a24}.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#26262a}
.halo{stroke:#fff;stroke-width:4px;paint-order:stroke;stroke-linejoin:round}.hot{stroke:#1f1f1c;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0d0d0f}.hot{stroke:#ecebe6}
.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}.halo{stroke:#1b1b19}}
</style>"""
HEX = {"U": "#f2d21b", "D": "#f4f4f0", "F": "#2f7fd0", "B": "#2fa35f",
       "R": "#d8312c", "L": "#f08236", "grey": "#a9a7a0"}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
C30, S30 = math.cos(math.radians(30)), 0.5
BAR_HOME = {p for b in M.BARS for p in b}
PARTNER = {a: b for a, b in M.BARS} | {b: a for a, b in M.BARS}


PHONE, LEAST = [0], 9.2        # how wide the page shows the picture on a phone (390 px; 0: not asked), and its smallest word there, in px (#289)
WORD = [0]                     # the smallest word of the picture that is drawn now, in its own units


class TooSmall(Exception):
    pass


def readable(draw, *args, wide=358, **kw):
    """Draw a picture so that no word in it is under LEAST px on a phone: first as it is; its words are too small for its
    width: once more with larger ones (a wider picture can need a third time)."""
    WORD[0], PHONE[0] = 0, wide
    try:
        while True:
            try:
                return draw(*args, **kw)
            except TooSmall as e:
                WORD[0] = e.args[0]
    finally:
        WORD[0], PHONE[0] = 0, 0


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p, self.least = w, h, label, [], 1e9

    def check(self):
        need = math.ceil(10 * LEAST * self.w / PHONE[0]) / 10 if PHONE[0] else 0
        if self.least < need:
            raise TooSmall(need)

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle", mono=False):
        size = max(size, WORD[0])
        self.least = min(self.least, size)
        b = ' font-weight="600"' if bold else ""
        m = ' font-family="ui-monospace,SFMono-Regular,Menlo,monospace"' if mono else ""
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b}{m} class="{cls}" '
                      f'text-anchor="{anchor}">{s}</text>')

    def arrow(self, x0, y, x1):
        self.p.append(f'<path d="M{x0},{y} L{x1-12},{y}" class="arrow" stroke-width="5"/>'
                      f'<path d="M{x1},{y} L{x1-16},{y-10} L{x1-16},{y+10} Z" class="head"/>')

    def save(self, name):
        self.check()
        with open(os.path.join(OUT, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" role="img" '
                    f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/" + name)


# ---- geometry -----------------------------------------------------------------
def proj(v, ox, oy, s):
    x, y, z = v
    return ox + (x - z) * C30 * s, oy + ((x + z) * S30 - y) * s


def pts(vs, ox, oy, s):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (proj(v, ox, oy, s) for v in vs))


def axes(n):
    return [tuple(1 if k == j else 0 for k in range(3)) for j in range(3) if n[j] == 0]


def quad(c, u, v, du, dv):
    return [tuple(c[i] + a * u[i] * du + b * v[i] * dv for i in range(3))
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def home_piece(st, slot):
    return M.STICKERS[st[slot]][0]


MIRROR = [False]   # True while drawing a mirrored state (red and orange swap back)


def sticker_fill(st, slot, show, show_pos=None):
    hp = home_piece(st, slot)
    if show_pos is not None and M.STICKERS[slot][0] not in show_pos:
        return HEX["grey"]
    if show is not None and not show(hp):
        return HEX["grey"]
    face = M.FACE_OF[M.STICKERS[st[slot]][1]]
    if MIRROR[0]:
        face = {"R": "L", "L": "R"}.get(face, face)
    return HEX[face]


def bar_tiles(st, face_normal):
    """Long tiles on one face: (slot a, slot b) of the two stickers a bar covers there."""
    out = []
    for a, b in M.BARS:
        loc = M.where(st)
        pa, pb = loc[a], loc[b]
        n = face_normal
        ax = [i for i in range(3) if n[i]][0]
        if pa[ax] == pb[ax] == 2 * n[ax]:
            out.append((M.SIDX[(pa, n)], M.SIDX[(pb, n)]))
    return out


HIDDEN = [((-1, 0, 0), "left"), ((0, 0, -1), "back"), ((0, -1, 0), "bottom")]
UNIT_D = 4.6       # the same, as close as in step 2's pictures
SHADOW_D = 6.5     # how far out the shadow faces float (cube half-width 2.5)


def _face(f, st, n, ox, oy, s, show, show_pos, off, bar_line, lines):
    """One face of the cube drawing; off moves it out (a shadow face: left, back or bottom,
    seen through the cube, Boaz 2026-12-21)."""
    sh = lambda c: tuple(c[i] + off[i] for i in range(3))  # noqa: E731
    u, v = axes(n)
    f.p.append(f'<polygon points="{pts(quad(sh(tuple(2.5*k for k in n)), u, v, 2.5, 2.5), ox, oy, s)}" class="body"/>')
    in_bar = set()
    for a, b in bar_tiles(st, n):
        in_bar |= {a, b}
        pa, pb = M.STICKERS[a][0], M.STICKERS[b][0]
        c = sh(tuple((pa[i] + pb[i]) / 2 + 0.5 * n[i] for i in range(3)))
        d = [i for i in range(3) if pa[i] != pb[i]][0]
        du = 0.93 if u[d] else 0.43
        dv = 0.93 if v[d] else 0.43
        f.p.append(f'<polygon points="{pts(quad(c, u, v, du, dv), ox, oy, s)}" '
                   f'fill="{sticker_fill(st, a, show, show_pos)}" class="ln" stroke-width="1"/>')
        if bar_line is True or (bar_line and (pa in bar_line or pb in bar_line)):
            lines.append(pts(quad(c, u, v, du + 0.04, dv + 0.04), ox, oy, s))
    for i, (p, nn) in enumerate(M.STICKERS):
        if nn != n or i in in_bar:
            continue
        c = sh(tuple(p[k] + 0.5 * n[k] for k in range(3)))
        f.p.append(f'<polygon points="{pts(quad(c, u, v, 0.43, 0.43), ox, oy, s)}" '
                   f'fill="{sticker_fill(st, i, show, show_pos)}" class="ln" stroke-width="1"/>')


def cube(f, st, ox, oy, s=13, hot=(), track=(), show=None, bar_line=False, show_pos=None, front=True, blk=(), shadows=False, target=(), only=None, away=()):
    """The cube from the front, right and above, as in every guide: the front is the left half of
    the drawing, marked "front" (Boaz, 2026-12-20). show(home piece) -> colour (else grey)."""
    if front:
        size = max(10, round(0.75 * s), WORD[0])
        edge = 2.5 * s + (1.03 * s + 1.2 * size) * S30 / C30      # the cube's lower edge over the right end of the word
        f.text(ox - 3.3 * s, oy + (max(4.6 * s, edge + 0.74 * size + 3) if s > 8 else 4.6 * s), "front", size, cls="muted")
    lines = []
    hidden = [(n, name) for n, name in HIDDEN if only is None or name in only]   # only: the shadow faces to draw
    if shadows:
        for n, name in hidden:
            off = tuple(SHADOW_D * k for k in n)
            _face(f, st, n, ox, oy, s, show, show_pos, off, bar_line, lines)   # their long tiles outlined too
            c = proj(tuple(2.5 * k + o for k, o in zip(n, off)), ox, oy, s)
            dy = {"bottom": 3.6 * s + 4}.get(name, -3.6 * s)
            f.text(c[0], c[1] + dy, name, max(10, round(0.75 * s)), cls="muted")
    for n in VIEW:
        _face(f, st, n, ox, oy, s, show, show_pos, (0, 0, 0), bar_line, lines)
    if bar_line:
        for q in lines:
            f.p.append(f'<polygon points="{q}" class="ln" fill="none" stroke-width="7" stroke-linejoin="round"/>'
                       f'<polygon points="{q}" class="track" fill="none" stroke-width="3.5" stroke-linejoin="round"/>')
    tiles, track = [p for p in track if isinstance(p[0], tuple)], [p for p in track if not isinstance(p[0], tuple)]
    _pair_marks(f, tiles, ox, oy, s, shadows, (("ln", 6), ("track", 3)), 0.97, 0.47, hidden, ' fill="none"')  # a long tile: one outline
    for p, cls, w, d in [(p, "hot", 2.6, 0.3) for p in hot] + [(p, "ln", 6, 0.47) for p in track] + \
            [(p, "track", 3, 0.47) for p in track]:
        faces = [(n, (0, 0, 0)) for n in VIEW] + \
            ([(n, tuple(SHADOW_D * k for k in n)) for n, _ in hidden] if shadows else [])  # hidden tiles too
        for n, off in faces:
            ax = [i for i in range(3) if n[i]][0]
            if p[ax] != 2 * n[ax]:
                continue
            u, v = axes(n)
            c = tuple(p[i] + 0.5 * n[i] + off[i] for i in range(3))
            f.p.append(f'<polygon points="{pts(quad(c, u, v, d, d), ox, oy, s)}" class="{cls}" fill="none" '
                       f'stroke-width="{w}" stroke-linejoin="round"/>')
    if away:                                     # a tile that comes down (Boaz, 2026-12-23: "the same color in its new position")
        if not getattr(f, "away_style", False):
            f.p.insert(0, "<style>.away{stroke:#a22be0}@media screen and (prefers-color-scheme: dark){.away{stroke:#cf7bff}}</style>")
            f.away_style = True
        _pair_marks(f, away, ox, oy, s, shadows, (("ln", 6), ("away", 3)), 0.97, 0.47, hidden, ' fill="none"')
    target_marks(f, target, ox, oy, s, shadows)
    blocked_marks(f, blk, ox, oy, s, shadows)


def blocked_marks(f, blk, ox, oy, s, shadows=False):
    """Red outlines where another tile, lying so, would block the moves (M.step2_blockers):
    the tile's shape on each face you see (Boaz 2026-12-21: check before the moves)."""
    if blk and not getattr(f, "blk_style", False):    # only in pictures that have marks
        f.p.insert(0, "<style>.blk{stroke:#e3001b;fill:none}.blkh{stroke:#fff;fill:none}"
                      "@media screen and (prefers-color-scheme: dark){.blk{stroke:#ff4d4d}.blkh{stroke:#1b1b19}}</style>")
        f.blk_style = True
    if getattr(f, "whole_marks", False):    # step 2's list: only whole outlines (every tile shows whole on one face)
        blk = [("whole",) + tuple(p) for p in blk]
    _pair_marks(f, blk, ox, oy, s, shadows, (("blkh", 5), ("blk", 2.6)), 0.9, 0.4)


def target_marks(f, places, ox, oy, s, shadows=False):
    """Bold cyan outlines on the empty places, where tiles go (Boaz 2026-12-21)."""
    if places and not getattr(f, "tgt_style", False):
        f.p.insert(0, "<style>.tgt{stroke:#00b8e6;fill:none}.tgth{stroke:#fff;fill:none}"
                      "@media screen and (prefers-color-scheme: dark){.tgt{stroke:#33d6ff}.tgth{stroke:#1b1b19}}</style>")
        f.tgt_style = True
    _pair_marks(f, places, ox, oy, s, shadows, (("tgth", 7.5), ("tgt", 4.5)), 0.95, 0.46)


def _pair_marks(f, pairs, ox, oy, s, shadows, strokes, long, short, hidden=HIDDEN, more=""):
    """Outline a two-cell shape (or the one cell of it that shows) on every face it is on."""
    faces = [(n, (0, 0, 0)) for n in VIEW] + \
        ([(n, tuple(SHADOW_D * k for k in n)) for n, _ in hidden] if shadows else [])
    for *whole, w, x in pairs:
        for n, off in faces:
            ax = [i for i in range(3) if n[i]][0]
            on = [p for p in (w, x) if p[ax] == 2 * n[ax]]
            if not on or whole and len(on) == 1:    # whole: no small square for the end round the corner
                continue
            u, v = axes(n)
            if len(on) == 2:
                c = tuple((w[i] + x[i]) / 2 + 0.5 * n[i] + off[i] for i in range(3))
                d = [i for i in range(3) if w[i] != x[i]][0]
                q = quad(c, u, v, long if u[d] else short, long if v[d] else short)
            else:
                c = tuple(on[0][i] + 0.5 * n[i] + off[i] for i in range(3))
                q = quad(c, u, v, short, short)
            for cls, wd in strokes:
                f.p.append(f'<polygon points="{pts(q, ox, oy, s)}" class="{cls}"{more} stroke-width="{wd}" '
                           f'stroke-linejoin="round"/>')


def bottom(f, st, x, y, c=15, hot=(), track=(), show=None, label=True):
    """The bottom face as seen after tipping the top away: front edge on top, right still right."""
    f.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{5*c:.1f}" height="{5*c:.1f}" rx="3" class="body"/>')
    cell = {}
    for r in range(1, 6):
        for col in range(1, 6):
            p, n = M.grid_sticker("D", r, col)
            cell[p] = (x + (col - 1) * c, y + (r - 1) * c)
    tiles = bar_tiles(st, (0, -1, 0))
    in_bar = {s for t in tiles for s in t}
    for a, b in tiles:
        (xa, ya), (xb, yb) = cell[M.STICKERS[a][0]], cell[M.STICKERS[b][0]]
        x0, y0 = min(xa, xb), min(ya, yb)
        w = abs(xa - xb) + c
        h = abs(ya - yb) + c
        f.p.append(f'<rect x="{x0+1.2:.1f}" y="{y0+1.2:.1f}" width="{w-2.4:.1f}" height="{h-2.4:.1f}" rx="2" '
                   f'fill="{sticker_fill(st, a, show)}" class="ln" stroke-width="1"/>')
    for p, (cx, cy) in cell.items():
        i = M.SIDX[(p, (0, -1, 0))]
        if i in in_bar:
            continue
        f.p.append(f'<rect x="{cx+1.2:.1f}" y="{cy+1.2:.1f}" width="{c-2.4:.1f}" height="{c-2.4:.1f}" rx="2" '
                   f'fill="{sticker_fill(st, i, show)}" class="ln" stroke-width="1"/>')
    for p, cls, w, d in [(p, "hot", 2.4, 0.22) for p in hot] + [(p, "ln", 6, 0.03) for p in track] + \
            [(p, "track", 3, 0.03) for p in track]:
        if p not in cell:
            continue
        cx, cy = cell[p]
        f.p.append(f'<rect x="{cx+d*c:.1f}" y="{cy+d*c:.1f}" width="{c*(1-2*d):.1f}" height="{c*(1-2*d):.1f}" rx="2" '
                   f'class="{cls}" fill="none" stroke-width="{w}"/>')
    # the edge next to the front is always marked (Boaz, 2026-12-20: never make the reader guess)
    f.text(x + 2.5 * c, y - 6, "front edge", 10, cls="muted")
    if label:
        f.text(x + 2.5 * c, y + 5 * c + 16, "bottom, top tipped away", 12, cls="muted")


def unit(f, st, cx, top_y, hot=(), track=(), show=None, s=13, bar_line=False, only=frozenset({"bottom"})):
    """Cube and its bottom, centred on cx; top_y = top of the cube drawing. The bottom floats under the cube, seen
    through it, as in steps 2 and 3 (Boaz, 2026-12-23: the hidden faces the same way everywhere); until then it was
    bottom(), the square you see with the top tipped away. About 16 s high with its label."""
    global SHADOW_D
    old, SHADOW_D = SHADOW_D, UNIT_D
    cube(f, st, cx, top_y + 5 * s, s, hot=hot, track=track, show=show, bar_line=bar_line, shadows=True, only=only)
    SHADOW_D = old


# ---- what is shown in colour --------------------------------------------------
FRAME = {p for p in M.POSITIONS if M.kind(p) in ("corner", "midge", "centre")}
FRAME |= {PARTNER[p] for p in FRAME if p in PARTNER}   # pieces joined to the frame by a long tile
WINGS = {p for p in M.POSITIONS if M.kind(p) == "wing"}
TOP_W = {p for p in WINGS if p[1] == 2}
BOT_W = {p for p in WINGS if p[1] == -2}
XS = {p for p in M.POSITIONS if M.kind(p) == "x"}
TS = {p for p in M.POSITIONS if M.kind(p) == "t"}
X_UP = {p for p in XS if p[1] == 2}
T_UP = {p for p in TS if p[1] == 2}

SHOW = {
    "1": FRAME,
    "2a": FRAME | TOP_W,
    "2b": FRAME | TOP_W | BOT_W,
    "2c": FRAME | WINGS,
    "3a": FRAME | WINGS | X_UP,
    "3b": FRAME | WINGS | XS,
    "4a": FRAME | WINGS | XS | T_UP,
    "4b": set(M.POSITIONS),
}


def shower(key, extra=()):
    keep = SHOW[key] | set(extra)
    return lambda hp: hp in keep


# ---- pictures -----------------------------------------------------------------
def split_moves(seq):
    mv = seq.split()
    if len(mv) <= 5:
        return [seq]
    h = (len(mv) + 1) // 2
    return [" ".join(mv[:h]), " ".join(mv[h:])]


def tool_fig(name, step, seq, cycle, title, label, track=None):
    """Before -> after for a sequence that cycles three pieces: the tracked piece goes from
    the source to the target, and the after picture has the three pieces home."""
    src, tgt, buf = cycle
    if track:          # track another piece of the cycle (one the reader can see)
        src, tgt = track
    st1 = M.SOLVED
    st0 = M.run(M.invert(seq))
    show = shower(step, extra=(tgt,))
    w, h = 470, 345
    f = Fig(w, h, label)
    f.text(w / 2, 22, title, 17, True)
    hot = set(cycle)
    unit(f, st0, 82, 36, hot=hot - {src}, track=(src,), show=show, s=16)
    unit(f, st1, w - 82, 36, hot=hot - {tgt}, track=(tgt,), show=show, s=16)
    lines = split_moves(seq)
    y = 104 - 10 * (len(lines) - 1)
    for i, ln in enumerate(lines):
        f.text(w / 2, y + 21 * i, ln, 16, True, mono=True)
    f.arrow(w / 2 - 50, 126, w / 2 + 50)
    f.save(name)


def cheat_fig(name, step, seq, cycle, label, track=None, lines=None, st0=None, st1=None, hot=None):
    """The cheat sheet's copy: no title (the tile has one), moves big, under the arrow."""
    src, tgt, buf = cycle if cycle else (None, None, None)
    if track:
        src, tgt = track
    st1 = M.SOLVED if st1 is None else st1
    st0 = M.run(M.invert(seq)) if st0 is None else st0
    show = shower(step, extra=(tgt,))
    hot = set(cycle) if hot is None else set(hot)
    w, h = 350, 222
    f = Fig(w, h, label)
    unit(f, st0, 60, 4, hot=hot - {src}, track=(src,), show=show)
    unit(f, st1, w - 60, 4, hot=hot - {tgt}, track=(tgt,), show=show)
    f.arrow(w / 2 - 34, 62, w / 2 + 34)
    lines = lines or split_moves(seq)
    for i, ln in enumerate(lines):
        f.text(w / 2, 108 + 24 * i, ln, 19, True, mono=True)
    f.save(name)


def goal_fig(name, key, label, title):
    w, h = 200, 290
    f = Fig(w, h, label)
    f.text(w / 2, 20, title, 15, True)
    unit(f, M.SOLVED, w / 2, 32, show=shower(key))
    f.save(name)


def face3x3_fig():
    """One face split 2-1-2: with two-layer turns the 5x5 is a 3x3. Only the 9 tiles that
    count in step 1 (corners, edge middles, centre) are in colour."""
    c, gap = 40, 14
    w, h = 330, 300
    f = Fig(w, h, "One face of the 5x5, split into a 3x3: two rows, one row, two rows, and the same across. "
                  "Only nine tiles are in colour: the four corners, the middle tile of each edge, and the centre. "
                  "The rest are grey.")
    x0, y0 = 30, 34
    off = [0, c, 2 * c + gap, 3 * c + 2 * gap, 4 * c + 2 * gap]   # 2-1-2 blocks
    size = 5 * c + 2 * gap
    f.p.append(f'<rect x="{x0 - 6}" y="{y0 - 6}" width="{size + 12}" height="{size + 12}" rx="8" class="body"/>')
    for r in range(5):
        for k in range(5):
            col = HEX["F"] if r in (0, 2, 4) and k in (0, 2, 4) else HEX["grey"]
            f.p.append(f'<rect x="{x0 + off[k] + 3}" y="{y0 + off[r] + 3}" width="{c - 6}" height="{c - 6}" '
                       f'rx="5" fill="{col}" class="ln" stroke-width="1"/>')
    xl = x0 + size + 18
    for txt, a, b in [("2 layers", 0, 2), ("1", 2, 3), ("2 layers", 3, 5)]:
        ya = y0 + (off[a] + off[b - 1] + c) / 2 + 5
        f.text(xl, ya, txt, 14, anchor="start", cls="muted")
    for txt, a, b in [("2", 0, 2), ("1", 2, 3), ("2", 3, 5)]:
        xa = x0 + (off[a] + off[b - 1] + c) / 2
        f.text(xa, y0 - 14, txt, 14, cls="muted")
    f.save("face3x3.svg")


def chunks_fig():
    """A scrambled cube: one 3x3 corner chunk and one 3x3 edge chunk in their real colours,
    the rest grey. The corner and the edge middle (the tiles that name the chunk) outlined."""
    import random
    st = M.scramble(random.Random(3), bars=M.BARS)
    corner = {p for p in M.POSITIONS if p[0] >= 1 and p[1] >= 1 and p[2] >= 1}
    edge = {p for p in M.POSITIONS if p[0] == 0 and p[1] >= 1 and p[2] >= 1}
    w, h = 300, 250
    f = Fig(w, h, "A scrambled cube. In colour: the 2x2x2 chunk at the top front right corner (a 3x3 corner) "
                  "and the chunk in the middle of the top front edge (a 3x3 edge). Their tiles are mixed colours. "
                  "The real corner and the edge middle are outlined.")
    cube(f, st, w / 2, 125, 22, track=((2, 2, 2), (0, 2, 2)), show_pos=corner | edge)
    f.save("chunks.svg")


def parity_fig():
    st0 = M.parity_swap()
    st1 = M.run(M.PARITY_CASE, st0)
    a, b = (-2, -1, 2), (2, -1, 2)
    show = shower("2c")
    w, h = 470, 345
    f = Fig(w, h, "The parity case: the two front low edge halves swapped. Do d' (one turn of the layer "
                  "next to D), then Q: F d B D2 B' d' B D2 B' F'. The centres it moves are fixed later.")
    f.text(w / 2, 22, "Parity: two low halves swapped", 17, True)
    unit(f, st0, 82, 36, hot={a}, track=(b,), show=show, s=16)
    unit(f, st1, w - 82, 36, hot={b}, track=(a,), show=show, s=16)
    for i, ln in enumerate(("d'  then Q:", "F d B D2 B'", "d' B D2 B' F'")):
        f.text(w / 2, 84 + 21 * i, ln, 16, True, mono=True)
    f.arrow(w / 2 - 50, 146, w / 2 + 50)
    f.save("parity.svg")


def solved_fig():
    w, h = 300, 250
    f = Fig(w, h, "The puzzle solved, seen from the front, right and above. On each side face the top two "
                  "rows are five upright long tiles: each top corner, top edge half and top edge middle "
                  "shares a tile with the piece under it.")
    cube(f, M.SOLVED, w / 2, 125, 22, bar_line=True)
    f.save("solved.svg")


def names_fig():
    """One face, flat, with each kind of piece named."""
    c = 46
    w, h = 560, 300
    f = Fig(w, h, "The pieces of one face: corners, edge middles, edge halves, centre, X-centres and T-centres.")
    x0, y0 = 30, 30
    kinds = {"corner": "#e9c46a", "wing": "#8ab17d", "midge": "#2a9d8f", "x": "#e76f51",
             "t": "#9c89b8", "centre": "#6b6a64"}
    for r in range(1, 6):
        for col in range(1, 6):
            p, n = M.grid_sticker("F", r, col)
            k = M.kind(p)
            f.p.append(f'<rect x="{x0+(col-1)*c+2}" y="{y0+(r-1)*c+2}" width="{c-4}" height="{c-4}" rx="5" '
                       f'fill="{kinds[k]}" class="ln" stroke-width="1.2"/>')
            f.text(x0 + (col - 0.5) * c, y0 + (r - 0.5) * c + 6, {"corner": "C", "wing": "E", "midge": "M",
                                                                  "x": "X", "t": "T", "centre": ""}[k], 16, True)
    names = [("C", "corner", "corner"), ("M", "edge middle", "midge"), ("E", "edge half (2 per edge)", "wing"),
             ("X", "X-centre", "x"), ("T", "T-centre", "t"), ("", "centre (fixed)", "centre")]
    for i, (a, b, k) in enumerate(names):
        y = y0 + 16 + i * 40
        f.p.append(f'<rect x="{x0+5*c+40}" y="{y-16}" width="26" height="26" rx="4" fill="{kinds[k]}" '
                   f'class="ln" stroke-width="1"/>')
        f.text(x0 + 5 * c + 53, y + 3, a, 13, True)
        f.text(x0 + 5 * c + 78, y + 3, b, 15, anchor="start")
    f.save("names.svg")


def notation_fig():
    items = [("R", "right face"), ("r", "next to R, like R"), ("Rw", "both: R and r"),
             ("M", "middle, like L"), ("D", "bottom face"), ("d", "next to D, like D"),
             ("E", "middle, like D"), ("F", "front face"), ("f", "next to F, like F"),
             ("S", "middle, like F"), ("y", "whole cube, like U")]
    cols = 4
    cw, ch = 180, 206
    rows = -(-len(items) // cols)
    f = Fig(cw * cols, ch * rows, "The moves. Each small cube shows the layer that turns in colour, "
                                   "with an arrow for where its stickers go.")
    s = 13
    for i, (mv, sub) in enumerate(items):
        row, colm = divmod(i, cols)
        in_row = min(cols, len(items) - row * cols)
        x = cw / 2 + cw * colm + cw * (cols - in_row) / 2
        y = ch * row
        f.text(x, y + 22, mv, 20, True, mono=True)
        f.text(x, y + 42, sub, 12, cls="muted")
        ax, layers, k = M.move_spec(mv)
        ox, oy = x, y + 120
        cube(f, M.SOLVED, ox, oy, s, show=lambda hp, ax=ax, layers=layers: hp[ax] in layers)
        # one arrow on a visible face the layer crosses, along the turn
        k = k if k <= 2 else k - 4  # -1 = clockwise about +axis end
        sg = 1 if k > 0 else -1
        lay = sorted(layers)
        mid = (lay[0] + lay[-1]) / 2
        for n in VIEW:
            nax = [j for j in range(3) if n[j]][0]
            if nax == ax:
                continue
            other = [j for j in range(3) if j not in (ax, nax)][0]
            c0 = [0.0, 0.0, 0.0]
            c0[nax] = 2.55
            c0[ax] = mid
            # motion of the face point under rotation about ax (sign sg): omega x r
            w = [0, 0, 0]
            w[ax] = sg
            r = c0
            vel = (w[1] * r[2] - w[2] * r[1], w[2] * r[0] - w[0] * r[2], w[0] * r[1] - w[1] * r[0])
            if abs(vel[other]) < 1e-9:
                continue
            d = 1 if vel[other] > 0 else -1
            a0 = list(c0)
            a1 = list(c0)
            a0[other] = -1.7 * d
            a1[other] = 1.7 * d
            (x0, y0), (x1, y1) = proj(a0, ox, oy, s), proj(a1, ox, oy, s)
            ang = math.atan2(y1 - y0, x1 - x0)
            move_arrow(f, f"M{x0:.1f},{y0:.1f} L{x1 - 6*math.cos(ang):.1f},{y1 - 6*math.sin(ang):.1f}",
                       [f"M{x1:.1f},{y1:.1f} L{x1 + 9*math.cos(ang+2.6):.1f},{y1 + 9*math.sin(ang+2.6):.1f} "
                        f"L{x1 + 9*math.cos(ang-2.6):.1f},{y1 + 9*math.sin(ang-2.6):.1f} Z"], 3)
            break
    f.save("notation.svg")


def blocked_fig():
    """Solved: U alone is blocked by the long tiles; Uw (top two layers) is free."""
    w, h = 470, 230
    f = Fig(w, h, "Solved, the long tiles cross the cut under the top layer: U alone is blocked, "
                  "Uw (the top two layers together) turns freely.")
    for i, (mv, ok) in enumerate((("U", "blocked"), ("Uw", "free"))):
        x = w / 4 + i * w / 2
        ax, layers, k = M.move_spec(mv)
        f.text(x, 24, f"{mv}: {ok}", 17, True)
        cube(f, M.SOLVED, x, 125, 13, show=lambda hp, layers=layers: hp[1] in layers, bar_line=(mv == "U"))
    f.save("blocked.svg")


def story_fig():
    w, h = 4 * 170, 290
    f = Fig(w, h, "The four steps: 1 the frame (corners, edge middles, centres), 2 the edge halves, "
                  "3 the X-centres, 4 the T-centres. Grey pieces don't matter yet.")
    for i, (key, t) in enumerate((("1", "1. Frame"), ("2c", "2. Edges"), ("3b", "3. X-centres"),
                                  ("4b", "4. T-centres"))):
        x = 85 + 170 * i
        f.text(x, 20, t, 15, True)
        unit(f, M.SOLVED, x, 32, show=shower(key))
    f.save("story.svg")


def icon_fig():
    s = 5.6
    f = Fig(64, 64, "Bandaged 5x5")
    cube(f, M.SOLVED, 32, 32, s)
    # strip the text style for a light icon
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Bandaged 5x5">'
                 '<style>.ln{stroke:#1f1f1c}.body{fill:#26262a}</style>' + "\n".join(f.p) + "</svg>\n")
    print("wrote img/icon.svg")


# The sequences, with the step whose pictures they belong to and their titles.
TOOL_FIGS = [
    ("A", "2a", "A: from the bottom, left half"),
    ("B", "2a", "B: from the bottom, right half"),
    ("C", "2a", "C: from the front-right upright edge"),
    ("Am", "2a", "A mirrored: from the bottom, right half"),
    ("Bm", "2a", "B mirrored: from the bottom, left half"),
    ("Cm", "2a", "C mirrored: from the front-left upright edge"),
    ("V", "2b", "V: low front-left half to the bottom"),
    ("Vm", "2b", "V mirrored: low front-right half to the bottom"),
    ("Q", "2c", "Q: three low halves round"),
    ("XU", "3a", "XU: bottom to top"),
    ("XFR", "3b", "XFR: front, lower right"),
    ("XFL", "3b", "XFL: front, lower left"),
    ("XUR", "3b", "XUR: front, upper right"),
    ("XUL", "3b", "XUL: front, upper left"),
    ("TU", "4a", "TU: bottom to top"),
    ("TFR", "4b", "TFR: front, right of the centre"),
    ("TFL", "4b", "TFL: front, left of the centre"),
    ("TFD", "4b", "TFD: front, under the centre"),
]


# ---- the page now: Boaz's plan (2026-12-20) -------------------------------------
CENTRES = {p for p in M.POSITIONS if M.kind(p) == "centre"}
TOP_FRAME = {p for p in M.POSITIONS if p[1] == 2 and M.kind(p) in ("corner", "midge")}
YELLOW_LAYER = TOP_FRAME | {PARTNER[p] for p in TOP_FRAME if p in PARTNER} | CENTRES
EDGE_TILE = {p for b in M.EDGE_TILES for p in b}          # the 8 edge half + X-centre tiles
EDGE_WINGS = {p for p, q in M.EDGE_TILES}
# Tiles mixed among their places (each stays on its side of centre), by step 4's swaps.
MIX_SEQ = " ".join([M.STEP4["left: front and left face"], "y", M.STEP4["right: front and back"], "y'",
                    M.STEP4["right: front and right face"], "y2", M.STEP4["left: front and left face"], "y2"])
MIX = M.run(MIX_SEQ, M.SOLVED, M.BARS, check=True)
# End of step 2: tiles up and mixed, the yellow layer solved, the rest of the 3x3 mixed (the beginner
# guide's middle- and last-layer sequences, two-layer, with the cube turned over, never touch it).
_bg = M._beginner()
NOW2_SEQ = "x2 " + M.wide(" ".join([_bg.EDGE_RIGHT, "U2", _bg.FRU, "U'", _bg.CYCLE, "U", _bg.EDGE_LEFT, "U",
                                    _bg.SWAP, "U2", _bg.EDGE_RIGHT, "U'", _bg.FUR])) + " x2"
NOW2 = M.run(NOW2_SEQ, MIX, M.BARS, check=True)
NOW3 = M.run(NOW2_SEQ, M.SOLVED, M.BARS, check=True)     # end of step 3: tiles home, the rest of the 3x3 still mixed
assert all(NOW2[i] == MIX[i] for p in YELLOW_LAYER - CENTRES for i in M.PIECE_ST[p]), "yellow layer kept"


def goal_new(name, st, keep, label, title, outline=(), track=(), back=False):
    """outline: home places of long tiles, track: places of single pieces, both in orange. back: the back face floats
    behind the cube too, where the outlined places are on it (Boaz, 2026-12-26: a hidden face that matters is drawn)."""
    w, h, cx, up = (214, 290, 77, 42) if back else (200, 248, 100, 0)      # up: room for the back face above the cube
    f = Fig(w, h, label)
    f.text(w / 2, 20, title, 15, True)
    unit(f, st, cx, 32 + up, show=lambda hp: hp in keep, bar_line=set(outline) or False, track=track,
         only={"bottom", "back"} if back else {"bottom"})
    f.save(name)


NET_POS = {"U": (1, 0), "L": (0, 1), "F": (1, 1), "R": (2, 1), "B": (3, 1), "D": (1, 2)}


def net(f, st, x0, y0, keep, outline=(), c=17, gap=7):
    """The cube unfolded: yellow on top, then orange, blue, red, green in a row, white under blue."""
    for face, (i, j) in NET_POS.items():
        fx, fy = x0 + i * (5 * c + gap), y0 + j * (5 * c + gap)
        f.p.append(f'<rect x="{fx-2}" y="{fy-2}" width="{5*c+4}" height="{5*c+4}" rx="3" class="body"/>')
        cell = {}
        for r in range(1, 6):
            for col in range(1, 6):
                p, n = M.grid_sticker(face, r, col)
                cell[p] = (fx + (col - 1) * c, fy + (r - 1) * c)
        tiles = bar_tiles(st, M.NORMAL[face])
        inbar = {s for t in tiles for s in t}
        fill = lambda slot: sticker_fill(st, slot, lambda hp: hp in keep)
        for a, b in tiles:
            (xa, ya), (xb, yb) = cell[M.STICKERS[a][0]], cell[M.STICKERS[b][0]]
            x, y = min(xa, xb), min(ya, yb)
            w, h = abs(xa - xb) + c, abs(ya - yb) + c
            f.p.append(f'<rect x="{x+1.5:.1f}" y="{y+1.5:.1f}" width="{w-3:.1f}" height="{h-3:.1f}" rx="2" '
                       f'fill="{fill(a)}" class="ln" stroke-width="1"/>')
            if M.STICKERS[st[a]][0] in outline or M.STICKERS[st[b]][0] in outline:
                f.p.append(f'<rect x="{x+0.5:.1f}" y="{y+0.5:.1f}" width="{w-1:.1f}" height="{h-1:.1f}" rx="3" '
                           f'fill="none" class="track" stroke-width="2.4"/>')
        for p, (x, y) in cell.items():
            i_ = M.SIDX[(p, M.NORMAL[face])]
            if i_ in inbar:
                continue
            f.p.append(f'<rect x="{x+2:.1f}" y="{y+2:.1f}" width="{c-4}" height="{c-4}" rx="2" '
                       f'fill="{fill(i_)}" class="ln" stroke-width="1"/>')


def start_goal(name, label, pairs, bar_line=False):
    """Where a step starts and its goal: two cubes (state, what is in colour, title), the left, back and bottom faces
    floating close by (nets_fig says why)."""
    global SHADOW_D
    f = Fig(0, 0, label)
    old, SHADOW_D = SHADOW_D, 4.6                 # as close as step 2's pictures
    s = 12
    for i, (st, keep, title) in enumerate(pairs):
        ox = i * 21.5 * s
        f.text(ox, -9.2 * s, title, 15, True)
        cube(f, st, ox, 0, s, show=lambda hp, k=keep: hp in k, bar_line=bar_line, shadows=True)
    SHADOW_D = old
    x0, y0, x1, y1 = _bbox(f.p)
    y0 -= 16                                        # the titles' tops (_bbox sees the text's baseline)
    f.w, f.h = x1 - x0 + 16, y1 - y0 + 16
    f.p = [f'<g transform="translate({8 - x0:.0f},{8 - y0:.0f})">'] + f.p + ["</g>"]
    f.save(name)


def nets_fig():
    """Where step 5 starts and its goal: two cubes, the left, back and bottom faces floating close by, seen through
    it, as in step 2 (Boaz, 2026-12-22: shadow faces "much better" than the unfolded nets; "make the shadow closer
    as possible to the cube but still make it clear")."""
    start_goal("nets3.svg", "Two cubes, seen from the front and right, the front the left half, marked front; the left, back and "
               "bottom faces float next to each, seen through it. Left: now, at the end of step 4: the yellow layer "
               "of the big 3x3 with its centres, the centres and the 8 edge-half long tiles (orange outline) home "
               "are in colour. Right: the goal of step 5: on every face the 4 corners, the 4 edge middles and the "
               "centre in its colour; the long tiles still home.",
               ((NOW3, TILES_KEEP | YELLOW_CENTRES, "Now: end of step 4"),
                (M.SOLVED, STEP4_KEEP | YELLOW_CENTRES, "Goal of step 5")), bar_line=set(EDGE_TILE))


def end_of_step5():
    """A cube at the end of step 5, still turned over: the small pieces mixed by step 6's own moves, from every side and
    after every turn of U (undone), so that only they move. The same cube every time."""
    rnd, st = random.Random(6), S5B
    seqs = [c[3] for c in M.STEP5B] + [M.step5c_moves(seq, 1) for _, seq, *_ in M.STEP5C] + [c[3] for c in M.STEP5D]
    for _ in range(80):
        y, u, back = rnd.choice([("", ""), ("y", "y'"), ("y2", "y2"), ("y'", "y")]), *rnd.choice([("", ""), ("U", "U'"), ("U2", "U2"), ("U'", "U")])
        st = M.run(" ".join(filter(None, [y[0], u, rnd.choice(seqs), back, y[1]])), st, M.BARS, check=True)
    moved = {M.STICKERS[S5B[i]][0] for i in range(len(st)) if st[i] != S5B[i]}      # by their home places
    assert not moved & (STEP4_KEEP | YELLOW_CENTRES), "only small pieces are mixed"
    return st


def step6_fig():
    start_goal("goal6.svg", "Two cubes, turned over (yellow at the bottom, white on top), seen from the front and right, the "
               "front the left half, marked front; the left, back and bottom faces float next to each, seen through it. "
               "Left: now, at the end of step 5: on every face the corners, edge middles and centre in its colour and the "
               "long tiles and the yellow face home; the small pieces between them are mixed. Right: the goal of step 6: solved.",
               ((end_of_step5(), set(M.POSITIONS), "Now: end of step 5"), (S5B, set(M.POSITIONS), "Goal of step 6")))


# -- step 4: the top seen from above, the side faces' top two rows folded out round it
def fold_cells(c, g):
    """sticker slot -> (x, y) of its cell, top seen from above with front at the bottom,
    each side face's two top rows folded out (row next to yellow first)."""
    cell = {}
    for i, (p, n) in enumerate(M.STICKERS):
        x, y, z = p
        if n == (0, 1, 0):
            cell[i] = ((x + 4) * c + 0, (z + 4) * c)
        elif y >= 1 and n == (0, 0, 1):
            cell[i] = ((x + 4) * c, (6 + 3 - y) * c + g)
        elif y >= 1 and n == (0, 0, -1):
            cell[i] = ((x + 4) * c, (y - 1) * c - g)
        elif y >= 1 and n == (1, 0, 0):
            cell[i] = ((6 + 3 - y) * c + g, (z + 4) * c)
        elif y >= 1 and n == (-1, 0, 0):
            cell[i] = ((y - 1) * c - g, (z + 4) * c)
    return cell


def topfold(f, st, ox, oy, keep, hot=(), c=19, g=4):
    """Draw it with its top-left cell corner at ox, oy. Returns slot -> cell centre."""
    cell = fold_cells(c, g)
    f.p.append(f'<rect x="{ox + 2*c - 3}" y="{oy + 2*c - 3}" width="{5*c + 6}" height="{5*c + 6}" rx="4" class="body"/>')
    for n, (x, y, w, h) in {(0, 0, 1): (2, 7, 5, 2), (0, 0, -1): (2, 0, 5, 2), (1, 0, 0): (7, 2, 2, 5),
                            (-1, 0, 0): (0, 2, 2, 5)}.items():
        dx = g if n == (1, 0, 0) else (-g if n == (-1, 0, 0) else 0)
        dy = g if n == (0, 0, 1) else (-g if n == (0, 0, -1) else 0)
        f.p.append(f'<rect x="{ox + x*c - 3 + dx}" y="{oy + y*c - 3 + dy}" width="{w*c + 6}" height="{h*c + 6}" '
                   f'rx="4" class="body"/>')
    fill = lambda slot: sticker_fill(st, slot, lambda hp: hp in keep)
    centre = {}
    done = set()
    for n in ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0)):
        for a, b in bar_tiles(st, n):
            if a not in cell or b not in cell:
                continue
            (xa, ya), (xb, yb) = cell[a], cell[b]
            x, y = ox + min(xa, xb), oy + min(ya, yb)
            w, h = abs(xa - xb) + c, abs(ya - yb) + c
            pieces = {M.STICKERS[a][0], M.STICKERS[b][0]}
            f.p.append(f'<rect x="{x+1.5:.1f}" y="{y+1.5:.1f}" width="{w-3:.1f}" height="{h-3:.1f}" rx="3" '
                       f'fill="{fill(a)}" class="ln" stroke-width="1"/>')
            if pieces & set(hot):
                f.p.append(f'<rect x="{x+5:.1f}" y="{y+5:.1f}" width="{w-10:.1f}" height="{h-10:.1f}" rx="2" '
                           f'fill="none" class="hot" stroke-width="2.6"/>')
            for p in pieces:
                centre[p] = (x + w / 2, y + h / 2)
            done |= {a, b}
    for i, (x, y) in cell.items():
        if i in done:
            continue
        f.p.append(f'<rect x="{ox + x + 1.5:.1f}" y="{oy + y + 1.5:.1f}" width="{c-3}" height="{c-3}" rx="2" '
                   f'fill="{fill(i)}" class="ln" stroke-width="1"/>')
    return centre


PURPLE, EDGE = "#8f35e6", "#ffffff"   # every movement arrow, as in the apps; the outlines keep the other colours


def move_arrow(f, d, heads, w=4.2):
    """A movement arrow: purple with a white edge (Boaz, 2026-12-28). d: the path of its line, which ends inside the
    head; heads: the paths of its heads. The arrow between a cube before and after is Fig.arrow, and stays blue."""
    f.p.append(f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="{w + 3.4:.1f}" stroke-linecap="round"/>')
    for h in heads:
        f.p.append(f'<path d="{h}" fill="{EDGE}" stroke="{EDGE}" stroke-width="3.4" stroke-linejoin="round"/>')
    f.p.append(f'<path d="{d}" fill="none" stroke="{PURPLE}" stroke-width="{w}" stroke-linecap="round"/>')
    for h in heads:
        f.p.append(f'<path d="{h}" fill="{PURPLE}"/>')


def swap_arrow(f, a, b, bend):
    """A two-headed arrow from point a to point b, bowed by `bend` (px, to the left of a->b)."""
    (x0, y0), (x1, y1) = a, b
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    cx, cy = mx - dy / ln * bend, my + dx / ln * bend
    heads = []
    for (px, py), (qx, qy) in (((x0, y0), (cx, cy)), ((x1, y1), (cx, cy))):
        ang = math.atan2(py - qy, px - qx)
        heads.append(f'M{px + 4*math.cos(ang):.1f},{py + 4*math.sin(ang):.1f} '
                     f'L{px + 14*math.cos(ang + 2.55):.1f},{py + 14*math.sin(ang + 2.55):.1f} '
                     f'L{px + 14*math.cos(ang - 2.55):.1f},{py + 14*math.sin(ang - 2.55):.1f} Z')
    move_arrow(f, f"M{x0:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {x1:.1f},{y1:.1f}", heads, 4.5)


STEP4_KEEP = FRAME | EDGE_TILE
# Page step 3 (tiles home, since 2026-12-21 before the 3x3 is finished): only the yellow layer and the tiles matter.
TILES_KEEP = YELLOW_LAYER | EDGE_TILE
FACE_POS = {"F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}


def place_wing(face, side):
    return [p for p in EDGE_WINGS if M.tile_place(p) == (face, side)][0]


def swap_states(seq):
    before = M.run(seq, M.SOLVED, M.BARS, check=True)
    after = M.run(seq, before, M.BARS, check=True)
    assert all(v == k for k, v in M.tile_places(after).items())
    return before, after


def swap_fig(name, key, title, label, cheat=False):
    seq = M.STEP4[key]
    before, after = swap_states(seq)
    (fa, sa), (fb, sb) = M.STEP4_SWAP[key]
    wa, wb = place_wing(fa, sa), place_wing(fb, sb)
    hot_b = {wa, wb} | {PARTNER[wa], PARTNER[wb]}
    c = 17 if cheat else 19
    size = 9 * c + 8
    mid = 128 if cheat else 150
    top = 8 if cheat else 34
    w = 2 * size + mid + 24
    h = top + size + (12 if cheat else 34)
    f = Fig(w, h, label)
    if not cheat:
        f.text(w / 2, 22, title, 17, True)
    x1 = 12 + 4
    cen = topfold(f, before, x1, top + 4, TILES_KEEP, hot=hot_b, c=c)
    x2 = 12 + size + mid + 4
    topfold(f, after, x2, top + 4, TILES_KEEP, hot=hot_b, c=c)
    # arrows from one tile's place to the other's, ending at the edge of the yellow face
    def edge_pt(wpos):
        x, y = cen[wpos]
        n = FACE_POS[M.tile_place(wpos)[0]]
        k = 1.25 * c
        return x - n[0] * k, y - n[2] * k
    pa, pb = edge_pt(wa), edge_pt(wb)
    bend = 0 if {fa, fb} == {"F", "B"} else (-1.4 * c if sa == "L" else 1.4 * c)
    swap_arrow(f, pa, pb, bend)
    lines = split_moves(seq) if len(seq.split()) > 3 else [seq]
    ym = top + 4 + size / 2
    fs = 17 if cheat else 16
    for i, ln in enumerate(lines):
        f.text(w / 2, ym - 18 - 22 * (len(lines) - 1) + 22 * i, ln, fs, True, mono=True)
    f.arrow(w / 2 - 44, ym + 4, w / 2 + 44)
    if not cheat:
        for x in (x1, x2):
            f.text(x + size / 2 - 4, top + size + 26, "front", 12, cls="muted")
    f.save(name)


def face_panel(f, st, face, x, y, c=14, hot=(), show=None, label=""):
    """One side face drawn flat as the reader sees it when that face is turned to the front (yellow up,
    left still left). Returns position -> cell centre."""
    n = M.NORMAL[face]
    f.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{5*c:.1f}" height="{5*c:.1f}" rx="3" class="body"/>')
    cell = {}
    for r in range(1, 6):
        for col in range(1, 6):
            p, _ = M.grid_sticker(face, r, col)
            cell[p] = (x + (col - 1) * c, y + (r - 1) * c)
    tiles = bar_tiles(st, n)
    in_bar = {s_ for t in tiles for s_ in t}
    for a, b in tiles:
        (xa, ya), (xb, yb) = cell[M.STICKERS[a][0]], cell[M.STICKERS[b][0]]
        x0, y0 = min(xa, xb), min(ya, yb)
        f.p.append(f'<rect x="{x0+1.2:.1f}" y="{y0+1.2:.1f}" width="{abs(xa-xb)+c-2.4:.1f}" height="{abs(ya-yb)+c-2.4:.1f}" '
                   f'rx="2" fill="{sticker_fill(st, a, show)}" class="ln" stroke-width="1"/>')
    for p, (cx, cy) in cell.items():
        i = M.SIDX[(p, n)]
        if i in in_bar:
            continue
        f.p.append(f'<rect x="{cx+1.2:.1f}" y="{cy+1.2:.1f}" width="{c-2.4:.1f}" height="{c-2.4:.1f}" rx="2" '
                   f'fill="{sticker_fill(st, i, show)}" class="ln" stroke-width="1"/>')
    for p in hot:
        if p in cell:
            cx, cy = cell[p]
            f.p.append(f'<rect x="{cx+0.6:.1f}" y="{cy+0.6:.1f}" width="{c-1.2:.1f}" height="{c-1.2:.1f}" rx="2" '
                       f'class="hot" fill="none" stroke-width="2.6"/>')
    for i, ln in enumerate(label.split("\n") if label else []):
        f.text(x + 2.5 * c, y + 5 * c + 15 + 13 * i, ln, 11, cls="muted")
    return {p: (cx + c / 2, cy + c / 2) for p, (cx, cy) in cell.items()}


def swap_shadow_fig(name, title, label, seq, pairs, cheat=False):
    """Step 3 swaps (Boaz, 2026-12-21): the cube from the front and right, the hidden faces (left, back,
    bottom) floating next to it seen through it, as in step 2's pictures; a two-headed arrow between the two
    places of each swap; before, the moves, after."""
    global SHADOW_D
    before, after = swap_states(seq)
    wings = [place_wing(*pl) for pr in pairs for pl in pr]
    hot = set(wings) | {PARTNER[w] for w in wings}
    show = lambda hp: hp in TILES_KEEP  # noqa: E731
    only = {{"L": "left", "B": "back"}[pl[0]] for pr in pairs for pl in pr if pl[0] in "LB"}   # Boaz: only the faces used
    old, SHADOW_D = SHADOW_D, 4.6
    f = Fig(0, 0, label)
    s = 13

    def mid(w, ox, oy):
        n = FACE_POS[M.tile_place(w)[0]]
        off = tuple(SHADOW_D * k for k in n) if n in ((-1, 0, 0), (0, 0, -1)) else (0, 0, 0)
        a = [face_pt(x, n)[i] + off[i] for x in (w, PARTNER[w]) for i in range(3)]
        return proj(tuple((a[i] + a[i + 3]) / 2 for i in range(3)), ox, oy, s)
    cube(f, before, 0, 0, s, hot=hot, show=show, shadows=bool(only), only=only)
    for (pa, pb) in pairs:
        wa, wb = place_wing(*pa), place_wing(*pb)
        swap_arrow(f, mid(wa, 0, 0), mid(wb, 0, 0), 1.2 * s)
    x0, y0, x1, y1 = _bbox(f.p)
    if cheat:       # the cheat sheet: the before picture alone, with the arrow and the moves under it (CLAUDE.md)
        lines = split_moves(seq) if len(seq.split()) > 3 else [seq]
        for i, ln in enumerate(lines):
            f.text((x0 + x1) / 2, y1 + 22 + 21 * i, ln, 17, True, mono=True)
        SHADOW_D = old
        bx0, by0, bx1, by1 = _bbox(f.p)
        f.w, f.h = bx1 - bx0 + 16, by1 - by0 + 16
        f.p = [f'<g transform="translate({8 - bx0:.0f},{8 - by0:.0f})">'] + f.p + ["</g>"]
        f.save(name)
        return
    ax = x1 + 16
    lines = split_moves(seq) if len(seq.split()) > 3 else [seq]
    ym = (y0 + y1) / 2
    for i, ln in enumerate(lines):
        f.text(ax + 60, ym - 14 - 21 * (len(lines) - 1) + 21 * i, ln, 16, True, mono=True)
    f.arrow(ax, ym + 6, ax + 120)
    cube(f, after, ax + 136 - x0, 0, s, hot=hot, show=show, shadows=bool(only), only=only)
    SHADOW_D = old
    f.text((x0 + x1) / 2, y0 - 14, "before", 13, cls="muted")
    f.text(ax + 136 + (x1 - x0) / 2, y0 - 14, "after", 13, cls="muted")
    bx0, by0, bx1, by1 = _bbox(f.p)
    if title:                                   # the cheat sheet has its own captions
        f.text((bx0 + bx1) / 2, by0 - 16, title, 17, True)
        bx0, by0, bx1, by1 = _bbox(f.p)
    f.w, f.h = bx1 - bx0 + 16, by1 - by0 + 34
    f.p = [f'<g transform="translate({8 - bx0:.0f},{26 - by0:.0f})">'] + f.p + ["</g>"]
    f.save(name)


SHADOW_SAY = ("Seen from the front and right; the front is the left half, marked front. A hidden face that the swap "
              "uses (the left face, the back) floats next to the cube, seen through it (a shadow), as in step 2. ")


def swap_view_fig(name, key, title, label):
    swap_shadow_fig(name, title, label, M.STEP4[key], [M.STEP4_SWAP[key]])


def double_view_fig(name, title, label):
    key, seq = list(M.STEP4_DOUBLE.items())[0]
    swap_shadow_fig(name, title, label, seq, list(M.STEP4_DOUBLE_SWAP[key]))


SWAP_FIGS = [
    ("swapL-fb", "left: front and back", "Left of centre: front and back"),
    ("swapL-fl", "left: front and left face", "Left of centre: front and left face"),
    ("swapR-fb", "right: front and back", "Right of centre: front and back"),
    ("swapR-fr", "right: front and right face", "Right of centre: front and right face"),
]


# -- step 2: one tile down -------------------------------------------------------
def mx(p):
    return (-p[0], p[1], p[2])


def mirror_state(st):
    """The state seen in a mirror (x -> -x). Drawn flipped back, it shows the real cube from the front left."""
    out = [0] * M.NS
    for i, (p, n) in enumerate(M.STICKERS):
        hp, hn = M.STICKERS[st[i]]
        out[M.SIDX[(mx(p), mx(n))]] = M.SIDX[(mx(hp), mx(hn))]
    return tuple(out)


def arrow3d(f, a, b, ox, oy, s, bend=0.0, thin=False):
    """A purple arrow on the cube drawing from 3D point a to 3D point b (thin: a thinner one)."""
    (x0, y0), (x1, y1) = proj(a, ox, oy, s), proj(b, ox, oy, s)
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    cx, cy = (x0 + x1) / 2 - dy / ln * bend, (y0 + y1) / 2 + dx / ln * bend
    ang = math.atan2(y1 - cy, x1 - cx)
    ex, ey = x1 - 9 * math.cos(ang), y1 - 9 * math.sin(ang)
    hl = 14 if thin else 17
    move_arrow(f, f"M{x0:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}",
               [f"M{x1:.1f},{y1:.1f} L{x1 - hl*math.cos(ang - 0.5):.1f},{y1 - hl*math.sin(ang - 0.5):.1f} "
                f"L{x1 - hl*math.cos(ang + 0.5):.1f},{y1 - hl*math.sin(ang + 0.5):.1f} Z"], 2.6 if thin else 4.2)


def face_pt(p, n):
    return tuple(p[i] + 0.5 * n[i] for i in range(3))


STEP2_SHOW = YELLOW_LAYER | EDGE_TILE
CASE_TEXT = {"standing": "Standing", "lying": "Lying across row 4", "flat": "Flat on white"}


def case_fig(name, kind, side, title, label, cheat=False):
    target, seq = M.STEP2[(kind, side)]
    before = M.run(M.invert(seq))
    after = M.SOLVED
    home = [(p, q) for p, q in M.EDGE_TILES if M.tile_place(p) == ("F", side)][0]
    loc = M.where(before)
    assert (loc[home[0]], loc[home[1]]) == target
    w0, x0 = target
    # where the arrow starts: the tile's middle on a face you see (flat: its end on the front's bottom row)
    if kind == "flat":
        start = face_pt(w0, (0, 0, 1))
    else:
        n = (0, 0, 1) if x0[2] == 2 else (1 if x0[0] > 0 else -1, 0, 0)
        a, b = face_pt(w0, n), face_pt(x0, n)
        start = tuple((a[i] + b[i]) / 2 for i in range(3))
    end = (home[0][0], 1.5, 2.5)
    bend = {("standing", "R"): -1.6, ("lying", "R"): 1.4, ("flat", "R"): -1.4,
            ("standing", "L"): 1.6, ("lying", "L"): -1.4, ("flat", "L"): 1.4}[(kind, side)]
    tr_b, tr_a = target, home
    show = lambda hp: hp in STEP2_SHOW
    if cheat:
        w, h, s, c, top = 350, 140, 13, 15, 4
        lx, rx = 60, w - 60
    else:
        w, h, s, c, top = 470, 212, 16, 18, 36
        lx, rx = 82, w - 82
    f = Fig(w, h, label)
    if not cheat:
        f.text(w / 2, 22, title, 17, True)
    # no bottom square: the tile is always on the front, or its yellow end is (Boaz, 2026-12-20)
    blk = () if cheat else M.step2_blockers(before, seq)    # the cheat sheet waits (Boaz 2026-12-20)
    for cx, st, tr, arrow in ((lx, before, tr_b, True), (rx, after, tr_a, False)):
        cube(f, st, cx, top + 5 * s, s, track=tr, show=show, blk=blk if arrow else ())
        if arrow:
            arrow3d(f, start, end, cx, top + 5 * s, s, bend * s)
    lines = split_moves(seq)
    if cheat:
        f.arrow(w / 2 - 34, 62, w / 2 + 34)
        for i, ln in enumerate(lines):
            f.text(w / 2, 108 + 24 * i, ln, 19, True, mono=True)
    else:
        y = 104 - 10 * (len(lines) - 1)
        for i, ln in enumerate(lines):
            f.text(w / 2, y + 21 * i, ln, 16, True, mono=True)
        f.arrow(w / 2 - 50, 126, w / 2 + 50)
    f.save(name)


# ---- step 2 phase 1: the easy moves (preview; not on the page yet) ------------
P1_TITLE = {"standing": "Standing on the front", "flat": "Flat on white, end at the front edge",
            "flat-yellow": "Flat on yellow, end at the back edge", "lying": "Lying on the right face, at the back"}
P1_START = {"standing": (0, 0, 1), "flat": (0, 0, 1), "flat-yellow": (0, 1, 0), "lying": (1, 0, 0)}


def phase1_fig(name, kind, label):
    make, seq, place = M.STEP2_FIG_MAKE[kind]
    before = M.run(make)
    after = M.run(seq, before)
    lb = M.where(before)
    home = [(p, q) for p, q in M.EDGE_TILES if M.tile_place(p) == place][0]
    homes = set(home)
    show = lambda hp: hp in YELLOW_LAYER or hp in homes  # noqa: E731
    w0, x0 = lb[home[0]], lb[home[1]]
    n = P1_START[kind]
    a, b = face_pt(w0, n), face_pt(x0, n)
    start = tuple((a[i] + b[i]) / 2 for i in range(3))
    end = (1 if place[1] == "R" else -1, 1.5, 2.5)
    bend = {"standing": 1.6, "flat": 1.4, "flat-yellow": -1.2, "lying": -1.4}[kind]
    w, h, s, top = 470, 212, 16, 36
    lx, rx = 82, w - 82
    f = Fig(w, h, label)
    f.text(w / 2, 22, P1_TITLE[kind], 17, True)
    for cx, st, arrow in ((lx, before, True), (rx, after, False)):
        loc = M.where(st)
        cube(f, st, cx, top + 5 * s, s, track=[loc[x] for x in homes], show=show)
        if arrow:
            arrow3d(f, start, end, cx, top + 5 * s, s, bend * s)
    lines = split_moves(seq)
    y = 104 - 10 * (len(lines) - 1)
    for i, ln in enumerate(lines):
        f.text(w / 2, y + 21 * i, ln, 16, True, mono=True)
    f.arrow(w / 2 - 50, 126, w / 2 + 50)
    f.save(name)


# ---- step 2: the extra moves (a turn blocked; flat on yellow, front place full) --------------
def _tile_at(st, cells):
    """The home pieces (wing, X-centre) of the edge-half tile that covers these two cells now."""
    inv = {v: k for k, v in M.where(st).items()}
    at = {inv[M.grid_sticker(c[0], int(c[1]), int(c[2]))[0]] for c in cells.split()}
    return [t for t in M.EDGE_TILES if set(t) == at][0]


def _tile_mid(st, tile):
    loc = M.where(st)
    q = loc[tile[1]]
    n = [k for k in range(3) if abs(q[k]) == 2][0]
    normal = tuple((1 if q[n] > 0 else -1) if k == n else 0 for k in range(3))
    a, b = face_pt(loc[tile[0]], normal), face_pt(q, normal)
    return tuple((a[i] + b[i]) / 2 for i in range(3))


# name: (title, (made from solved by, moves) from model, the tile followed (cells before), the
# tile that blocks (cells before) or None, the arrow's bend)
def _x(table, key):
    v = table[key]
    return v[0], v[1]


STEP2X = {
    "s2-yellow": ("Flat on yellow, the front place full", lambda: _x(M.STEP2_MORE, "yellow-L"), "U12 U22", None, -1.3),
    "s2-blk-flat": ("Flat on white: make it stand", lambda: _x(M.STEP2_BLOCKED, "flat-L"), "D12 D22", None, 1.4),
    "s2-blk-lying": ("Lying at the left edge: up on the right face", lambda: _x(M.STEP2_BLOCKED, "lying-L"), "F41 F42", None, -1.6),
    "s2-blk-turn": ("r blocked: quarter turn round it", lambda: _x(M.STEP2_MORE, "turn-R"), "D12 D22", "F44 F45", 1.4),
    "s2-blk-flip": ("Lying at the right edge: r2 round it", lambda: _x(M.STEP2_BLOCKED, "flip-R"), "U14 U24", "F44 F45", 1.6),
    "s2-blk-stand": ("Lying on the side at the back, F blocked", lambda: _x(M.STEP2_MORE, "stand-R"), "R44 R45", "F44 F54", -1.4),
    "s2-blk-wide": ("Lying at the left edge, Lw' f Lw blocked", lambda: _x(M.STEP2_MORE, "wide-L"), "F41 F42", None, -1.6),
}


def step2x_fig(name, label):
    title, get, cells, blocker, bend = STEP2X[name]
    make, seq = get()
    before = M.run(make)
    after = M.run(seq, before)
    tile = _tile_at(before, cells)
    homes = set(tile)
    if name == "s2-yellow":     # the front tile that drops is followed too
        homes |= set(_tile_at(after, "D12 D22"))
    shown = set(homes) | (set(_tile_at(before, blocker)) if blocker else set())
    show = lambda hp: hp in YELLOW_LAYER or hp in shown  # noqa: E731
    start, end = _tile_mid(before, tile), _tile_mid(after, tile)
    if name == "s2-blk-turn":    # it goes up at the back: point at its top edge, which shows on top
        end = face_pt(M.where(after)[tile[0]], (0, 1, 0))
    w, h, s, top = 470, 212, 16, 36
    lx, rx = 82, w - 82
    f = Fig(w, h, label)
    f.text(w / 2, 22, title, 17, True)
    for cx, st, first in ((lx, before, True), (rx, after, False)):
        loc = M.where(st)
        cube(f, st, cx, top + 5 * s, s, track=[loc[x] for x in homes], show=show)
        if first:
            arrow3d(f, start, end, cx, top + 5 * s, s, bend * s)
    lines = split_moves(seq)
    y = 104 - 10 * (len(lines) - 1)
    for i, ln in enumerate(lines):
        f.text(w / 2, y + 21 * i, ln, 16, True, mono=True)
    f.arrow(w / 2 - 50, 126, w / 2 + 50)
    f.save(name + ".svg")


# ---- step 5a: the yellow centres ---------------------------------------------
YELLOW_CENTRES = {p for p in M.POSITIONS if p[1] == 2 and M.kind(p) in ("x", "t")}
# Page step 4 (since 2026-12-21, Boaz: the yellow side before the 3x3): the rest of the 3x3 is grey.
STEP5A_SHOW = TILES_KEEP | BAR_HOME | YELLOW_CENTRES
STEP5A_ALL = FRAME | BAR_HOME | YELLOW_CENTRES       # after page step 5: the 3x3 done too
STEP5A_SETUP = {"x-row4-L": "F'", "t-row3-R": "F", "t-row3-L": "F'"}   # turn the front, a case, turn it back
STEP5A_TITLE = {"x-row4-R": "X-centre: front, row 4, right", "x-row4-L": "X-centre: front, row 4, left: F' first",
                "x-white": "X-centre: on white, front left", "t-row4": "T-centre: front, row 4, middle",
                "t-row3-R": "T-centre: front, row 3, right: F first", "t-row3-L": "T-centre: front, row 3, left: F' first",
                "t-white": "T-centre: on white, front"}


def curve_arrow(f, x0, y0, x1, y1, cx, cy, thin=False):
    """The arrow of arrow3d, in picture coordinates, through control point (cx, cy)."""
    ang = math.atan2(y1 - cy, x1 - cx)
    ex, ey = x1 - 9 * math.cos(ang), y1 - 9 * math.sin(ang)
    hl = 14 if thin else 17
    move_arrow(f, f"M{x0:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}",
               [f"M{x1:.1f},{y1:.1f} L{x1 - hl*math.cos(ang - 0.5):.1f},{y1 - hl*math.sin(ang - 0.5):.1f} "
                f"L{x1 - hl*math.cos(ang + 0.5):.1f},{y1 - hl*math.sin(ang + 0.5):.1f} Z"], 2.6 if thin else 4.2)


def s5a_fig(name, case, label, cheat=False):
    cname, k, src, tgt, seq = case
    before, after = M.run(M.invert(seq)), M.SOLVED
    diff = {p for p in M.POSITIONS if any(before[i] != after[i] for i in M.PIECE_ST[p])}
    white = src[1] == -2
    show = lambda hp: hp in STEP5A_SHOW
    if cheat:
        w, s, top = 390, 13, 4
        lx, rx = 62, w - 62
    else:
        w, s, top = 470, 16, 36
        lx, rx = 82, w - 82
    h = top + (15.7 * s + 12 if white else 10 * s + 12)
    f = Fig(w, h, label)
    if not cheat:
        f.text(w / 2, 22, STEP5A_TITLE[cname], 17, True)
    for cx, st, tr, hot in ((lx, before, src, diff - {src}), (rx, after, tgt, diff - {tgt})):
        oy = top + 5 * s
        if white and st is before:
            unit(f, st, cx, top, hot=hot, track=(tr,), show=show, s=s)
        else:
            cube(f, st, cx, oy, s, hot=hot, track=(tr,), show=show)
    oy = top + 5 * s
    x1, y1 = proj(face_pt(tgt, (0, 1, 0)), lx, oy, s)
    if white:
        q = face_pt(src, (0, -1, 0))
        x0, y0 = proj((q[0], q[1] - UNIT_D, q[2]), lx, oy, s)              # on the floating bottom
        curve_arrow(f, x0, y0, x1, y1, lx - 2.6 * s, (y0 + y1) / 2 + 2 * s)
    else:
        bend = {"x-row4-R": -1.0, "x-row4-L": 1.0, "t-row4": -1.2, "t-row3-R": -1.2, "t-row3-L": 1.2}[cname]
        arrow3d(f, face_pt(src, (0, 0, 1)), face_pt(tgt, (0, 1, 0)), lx, oy, s, bend * s)
    lines = split_moves(seq)
    if cname in STEP5A_SETUP:   # the front turn, the case, the front turn back: one per line
        mv = seq.split()
        lines = [mv[0]] + split_moves(" ".join(mv[1:-1])) + [mv[-1]]
    if cheat:
        f.arrow(w / 2 - 34, 62, w / 2 + 34)
        for i, ln in enumerate(lines):
            f.text(w / 2, 104 + 23 * i, ln, 18, True, mono=True)
    elif len(lines) == 4:
        for i, ln in enumerate(lines):
            f.text(w / 2, 52 + 20 * i, ln, 15, True, mono=True)
        f.arrow(w / 2 - 50, 126, w / 2 + 50)
    else:
        y = 104 - 10 * (len(lines) - 1)
        for i, ln in enumerate(lines):
            f.text(w / 2, y + 21 * i, ln, 16, True, mono=True)
        f.arrow(w / 2 - 50, 131, w / 2 + 50)
    f.save(name)


# ---- step 5b: the side edges, the cube held turned over (yellow at the bottom, blue in front)
S5B = M.run(M.HOLD5B)
STEP5B_SHOW = STEP5A_ALL | set(M.SIDE_HALVES)


def s5b_fig(name, case, label, cheat=False):
    cname, src, tgt, seq = case
    before, after = M.run(M.invert(seq), S5B), S5B
    diff = {p for p in M.POSITIONS if any(before[i] != after[i] for i in M.PIECE_ST[p])}
    show = lambda hp: hp in STEP5B_SHOW
    if cheat:
        w, s, top = 390, 13, 4
        lx, rx = 62, w - 62
    else:
        w, s, top = 470, 16, 36
        lx, rx = 82, w - 82
    h = top + 10 * s + 12
    f = Fig(w, h, label)
    if not cheat:
        f.text(w / 2, 22, {"right": "Top colour = right face: to the right",
                           "left": "Top colour = left face: to the left"}[cname], 17, True)
    oy = top + 5 * s
    for cx, st, tr in ((lx, before, src), (rx, after, tgt)):
        cube(f, st, cx, oy, s, hot=diff - {tr}, track=(tr,), show=show)
    arrow3d(f, face_pt(src, (0, 0, 1)), face_pt(tgt, (0, 0, 1)), lx, oy, s, (1.2 if cname == "right" else -1.2) * s)
    lines = split_moves(seq)
    if cheat:
        f.arrow(w / 2 - 34, 62, w / 2 + 34)
        for i, ln in enumerate(lines):
            f.text(w / 2, 104 + 23 * i, ln, 18, True, mono=True)
    else:
        y = 104 - 10 * (len(lines) - 1)
        for i, ln in enumerate(lines):
            f.text(w / 2, y + 21 * i, ln, 16, True, mono=True)
        f.arrow(w / 2 - 50, 131, w / 2 + 50)
    f.save(name)



# ---- step 5c: the white edges, held as in 5b
WHITE_HALVES = {p for p in M.POSITIONS if M.kind(p) == "wing" and p[1] == -2}      # homes (yellow up)
STEP5C_SHOW = STEP5B_SHOW | WHITE_HALVES
SIDE_NAME = {"FR": "front edge, right half", "FL": "front edge, left half", "RF": "right edge, front half",
             "RB": "right edge, back half", "LF": "left edge, front half", "LB": "left edge, back half",
             "BR": "back edge, right half", "BL": "back edge, left half"}
S5C_TITLE = {"A": "Left edge, front half; white on top: forwards",
             "A2": "Right edge, front half; white on the side: backwards",
             "B": "Right edge, back half; white on top: forwards",
             "B2": "Left edge, back half; white on the side: backwards",
             "A'": "Right edge, front half; white on top: forwards",
             "A'2": "Left edge, front half; white on the side: backwards",
             "B'": "Left edge, back half; white on top: forwards",
             "B'2": "Right edge, back half; white on the side: backwards",
             "S": "Back left; white on top: forwards", "S2": "Front left; white on the side: backwards",
             "S'": "Back right; white on top: forwards", "S'2": "Front right; white on the side: backwards"}


def flat_arrow(f, p0, p1, cen, face, s, thin=False):
    """An arrow between two stickers on the drawing, bent away from the circle's middle; a short one
    (neighbouring stickers at a corner) loops out past the corner. Ends stop short of the stickers."""
    (x0, y0), (x1, y1) = p0, p1
    ln = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln
    mx_, my_ = (x0 + x1) / 2, (y0 + y1) / 2
    if ln < 2.6 * s:
        ref, k = face, 1.9 * s
    else:
        ref, k = cen, 0.75 * s
    side = 1.0 if (mx_ - ref[0]) * nx + (my_ - ref[1]) * ny >= 0 else -1.0
    qx, qy = mx_ + side * k * nx, my_ + side * k * ny
    def towards(px, py, d):                                 # move a point d towards the control point
        dl = math.hypot(qx - px, qy - py)
        return px + (qx - px) * d / dl, py + (qy - py) * d / dl
    x0, y0 = towards(x0, y0, 0.45 * s)
    x1, y1 = towards(x1, y1, 0.45 * s)
    ang = math.atan2(y1 - qy, x1 - qx)
    hl = 12 if thin else 15
    ex, ey = x1 - 0.6 * hl * math.cos(ang), y1 - 0.6 * hl * math.sin(ang)
    move_arrow(f, f"M{x0:.1f},{y0:.1f} Q{qx:.1f},{qy:.1f} {ex:.1f},{ey:.1f}",
               [f"M{x1:.1f},{y1:.1f} L{x1 - hl*math.cos(ang - 0.5):.1f},{y1 - hl*math.sin(ang - 0.5):.1f} "
                f"L{x1 - hl*math.cos(ang + 0.5):.1f},{y1 - hl*math.sin(ang + 0.5):.1f} Z"], 2.4 if thin else 4.2)


def s5c_lines(setup, seq, times):
    body = M.step5c_moves(seq, times).split()
    lines = [" ".join(body[:4]), " ".join(body[4:])]
    if setup:
        lines = [setup] + lines + [M.invert(setup)]
    return lines


def s5c_fig(fname, name, setup, seq, times, src, tgt, label, base):
    moves = M.step5c_moves(seq, times, setup)
    before, after = M.run(M.invert(moves), base), base
    diff = {p for p in M.POSITIONS if any(before[i] != after[i] for i in M.PIECE_ST[p])}
    ps, pt = M.SLOT5C[src], M.SLOT5C[tgt]
    show = lambda hp: hp in STEP5C_SHOW
    # the before cube, with the arrows, drawn bigger (Boaz: "the arrow is not clear")
    w, s, s2, top = 470, 22, 15, 36
    lx, rx = 16 + 4.4 * s, w - 10 - 4.4 * s2
    h = top + 10.6 * s + 10
    f = Fig(w, h, label)
    f.text(w / 2, 22, S5C_TITLE[name], 17, True)
    oy = top + 5.3 * s
    cube(f, before, lx, oy, s, hot=diff - {ps}, track=(ps,), show=show)
    cube(f, after, rx, oy, s2, hot=diff - {pt}, track=(pt,), show=show)
    # the whole circle: the tracked half's arrow thick, the other two thin (Boaz: show the pattern)
    cyc = M._slot_cycle(moves, M.run(M.invert(moves), base))
    pos = {k: proj(face_pt(M.SLOT5C[k], (0, 1, 0)), lx, oy, s) for k in cyc}
    cx = sum(v[0] for v in pos.values()) / 3
    cy = sum(v[1] for v in pos.values()) / 3
    fx, fy = proj((0, 2.5, 0), lx, oy, s)                 # the middle of the top face
    for a, b in sorted(cyc.items(), key=lambda kv: kv[0] == src):
        flat_arrow(f, pos[a], pos[b], (cx, cy), (fx, fy), s, thin=(a != src))
    lines = s5c_lines(setup, seq, times)
    mx = (lx + 4.4 * s + rx - 4.4 * s2) / 2
    y = oy - 10 * (len(lines) - 1)
    for i, ln in enumerate(lines):
        f.text(mx, y + 20 * i, ln, 15, True, mono=True)
    f.arrow(mx - 38, y + 20 * len(lines) + 4, mx + 38)
    f.save(fname)


def s5c_parity_fig(fname, label):
    """5c parity: two white halves swapped -> u -> (the side halves turned round) -> 5b again, 5c again -> done."""
    a, b = M.SLOT5C["FR"], M.SLOT5C["FL"]
    # the two front white halves swapped as on the real cube (the edge looks flipped in the middle): the
    # usual big-cube parity sequence does that (it's blocked on this cube, but only the picture uses it);
    # the centres it moves are put back, they are grey here anyway
    st = M.run("r2 B2 U2 l U2 r' U2 r U2 F2 r F2 l' B2 r2", S5B)
    cen = {i for p in M.POSITIONS if M.kind(p) in ("x", "t") for i in M.PIECE_ST[p]}
    before = tuple(S5B[i] if i in cen else st[i] for i in range(len(st)))
    assert {p for p in M.POSITIONS if any(before[i] != S5B[i] for i in M.PIECE_ST[p])} == {a, b}
    mid = M.run(M.STEP5C_PARITY, before)
    side = {p for p in M.POSITIONS if M.kind(p) == "wing" and p[1] == 1}      # the side halves, held
    show = lambda hp: hp in STEP5C_SHOW
    w, s, top = 600, 16, 40
    xs = (76, 300, 524)
    h = top + 10.6 * s + 30
    f = Fig(w, h, label)
    f.text(w / 2, 22, "Parity: two white halves swapped", 17, True)
    oy = top + 5.3 * s
    cube(f, before, xs[0], oy, s, track=(a, b), show=show)
    cube(f, mid, xs[1], oy, s, hot=side, show=show)
    cube(f, S5B, xs[2], oy, s, show=show)
    arrow3d(f, (1.6, 1, 2.5), (-1.4, 1, 2.5), xs[1], oy, s, -1.2 * s, thin=True)   # the row goes left, as U
    for x0, x1, lines in ((xs[0], xs[1], ["u"]), (xs[1], xs[2], ["6a again,", "then 6b"])):
        mx = (x0 + x1) / 2
        y = oy - 18 - 9 * (len(lines) - 1)
        for i, ln in enumerate(lines):
            f.text(mx, y + 18 * i, ln, 14, True, mono=(ln == "u"))
        f.arrow(mx - 26, y + 18 * len(lines) - 2, mx + 26)
    f.save(fname)



# ---- step 5d: the last centres, filled from the white top (the store)
S5D_TITLE = {"x": "X-centre, row 2, left", "x mirror": "X-centre, row 2, right", "t row 2": "T-centre, row 2, middle",
             "t row 3": "T-centre, row 3, left", "t row 3 mirror": "T-centre, row 3, right"}


def s5d_fig(fname, case, label):
    nm_, tgt, src, seq = case
    base = S5B
    before, after = M.run(M.invert(seq), base), base
    diff = {p for p in M.POSITIONS if any(before[i] != after[i] for i in M.PIECE_ST[p])}
    ps, pt = M.SPOT5D[src], M.SPOT5D[tgt]
    w, s, s2, top = 470, 22, 15, 36
    lx, rx = 16 + 4.4 * s, w - 10 - 4.4 * s2
    h = top + 10.6 * s + 10
    f = Fig(w, h, label)
    f.text(w / 2, 22, S5D_TITLE[nm_], 17, True)
    oy = top + 5.3 * s
    cube(f, before, lx, oy, s, hot=diff - {ps}, track=(ps,))
    cube(f, after, rx, oy, s2, hot=diff - {pt}, track=(pt,))
    # the circle: the dropped piece's arrow thick, the other two thin
    lb, ls = M.where(before), M.where(after)
    inv = {v: k for k, v in lb.items()}
    def norm(p):
        return (0, 0, 1) if p[2] == 2 else (0, 1, 0)
    pos = {p: proj(face_pt(p, norm(p)), lx, oy, s) for p in diff}
    cx = sum(v[0] for v in pos.values()) / 3
    cy = sum(v[1] for v in pos.values()) / 3
    fx, fy = proj((0, 2.5, 0), lx, oy, s)
    for a in sorted(diff, key=lambda p: p == ps):
        b = ls[inv[a]]
        flat_arrow(f, pos[a], pos[b], (cx, cy), (fx, fy), s, thin=(a != ps))
    mv = seq.split()
    lines = [" ".join(mv[:4]), " ".join(mv[4:])]
    mx = (lx + 4.4 * s + rx - 4.4 * s2) / 2
    y = oy - 10 * (len(lines) - 1)
    for i, ln in enumerate(lines):
        f.text(mx, y + 20 * i, ln, 15, True, mono=True)
    f.arrow(mx - 38, y + 20 * len(lines) + 4, mx + 38)
    f.save(fname)


def times_fig():
    """Step 5's last part: one cube with a number on each side of the top front right corner (#285): how many times to do
    the twist when its white is there. The numbers come from model.times_twist()."""
    at, seq = M.times_twist(), "(Rw' Dw' Rw Dw) ×2"
    f = Fig(300, 338, f"How many times to do (Rw' Dw' Rw Dw) x2, for the corner at the top front right. White on top: {at['U']}. "
                      f"On the right: {at['R']}. In front: {at['F']}.")
    s, ox, oy, corner = 25, 150, 176, (2, 2, 2)
    f.text(ox, 24, "Front right corner: where is its white?", 15, True)
    f.text(ox, 43, "The number: how many times", 13, cls="muted")
    cube(f, S5B, ox, oy, s, show=lambda hp: hp in CENTRES or hp == home_piece(S5B, M.SIDX[(corner, (0, 1, 0))]))
    for face, n in sorted(at.items(), key=lambda kv: -kv[1]):
        nm = M.NORMAL[face]
        q = pts(quad(face_pt(corner, nm), *axes(nm), 0.47, 0.47), ox, oy, s)
        f.p.append(f'<polygon points="{q}" class="ln" fill="none" stroke-width="7" stroke-linejoin="round"/>'
                   f'<polygon points="{q}" class="track" fill="none" stroke-width="4" stroke-linejoin="round"/>')
    for face, n in at.items():
        x, y = proj(face_pt(corner, M.NORMAL[face]), ox, oy, s)
        f.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9.5" fill="#fff" stroke="#1f1f1c" stroke-width="1.3"/>'
                   f'<text x="{x:.1f}" y="{y + 5.3:.1f}" font-size="15" font-weight="700" fill="#1f1f1c" text-anchor="middle">{n}</text>')
    f.text(ox, 330, seq, 17, True, mono=True)
    f.save("times-twist.svg")


def two_down_fig(name, other, label):
    """Step 2, two tiles down (Boaz's cube): the cube and its bottom, before and after Dw2 l Dw l."""
    before = M.run(M.STEP2_TWO_MAKE[other])
    after = M.run(M.STEP2_TWO, before)
    lb = M.where(before)
    down = [(p, q) for p, q in M.EDGE_TILES if M.tile_places(before)[M.tile_place(p)] is None]
    tr_b = [lb[x] for t in down for x in t]
    la = M.where(after)
    now = M.tile_places(after)
    up = [(p, q) for p, q in down if now[M.tile_place(p)] == ("F", "L")][0]
    still = [(p, q) for p, q in M.EDGE_TILES if now[M.tile_place(p)] is None]
    tr_a = [la[x] for t in [up] + still for x in t]
    w, h, s, c, top = 470, 330, 16, 15, 36
    lx, rx = 92, w - 92
    f = Fig(w, h, label)
    f.text(w / 2, 22, "Two tiles down: one stands under the place, one lies on white", 15, True)
    show = lambda hp: hp in STEP2_SHOW
    w0, x0 = ((1, -2, 2), (1, -1, 2))
    a, b = face_pt(w0, (0, 0, 1)), face_pt(x0, (0, 0, 1))
    start = tuple((a[i] + b[i]) / 2 for i in range(3))
    for cx, st, tr, arrow in ((lx, before, tr_b, True), (rx, after, tr_a, False)):
        unit(f, st, cx, top, track=tr, show=show, s=s)
        if arrow:
            arrow3d(f, start, (-1, 1.5, 2.5), cx, top + 5 * s, s, 1.6 * s)
    f.text(w / 2, 112, M.STEP2_TWO, 16, True, mono=True)
    f.arrow(w / 2 - 50, 132, w / 2 + 50)
    f.save(name)


def _bbox(parts):
    xs, ys = [], []
    for p in parts:
        for a, b in re.findall(r"(-?\d+\.?\d*),(-?\d+\.?\d*)", p):
            xs.append(float(a))
            ys.append(float(b))
        xs += [float(a) for a in re.findall(r' x="(-?\d+\.?\d*)"', p)]
        ys += [float(b) for b in re.findall(r' y="(-?\d+\.?\d*)"', p)]
    return min(xs), min(ys), max(xs), max(ys)


def _check_of(cid):
    """An alg's own check (algs.json): what the reader must see before the moves."""
    with open(os.path.join(HERE, "algs.json"), encoding="utf-8") as fh:
        return next(c for c in json.load(fh)["cases"] if c["id"] == cid)["conditions"]["check"]


def list_fig(num, cid, moves, make):
    """A step 2 case (Boaz 2026-12-22): drawn from the alg's own check, so the picture and the data can't differ.
    Orange: the tile. Cyan: the free slot it goes to. Purple (Boaz, 2026-12-23: "any time the x is free that mean you
    destroy it use purple before after, instead the dash"): the other slot that the moves empty, and in the cube after,
    where a tile from it lies. In a green case it must be free; in case 10 a tile stands there and comes down. No purple:
    every tile that is up stays up. Flat on yellow the tile goes to the opposite slot (cyan); the front slot, where the
    tile lies, is always free: no mark. Red: every place where another long tile blocks the moves. The left, back and
    bottom faces float next to the cube only when something is marked on them. Then the moves and the cube after."""
    global SHADOW_D
    S, mirror, chk = 17, cid.endswith("-L"), _check_of(cid)
    cells = lambda w: w.split()[-2:]  # noqa: E731
    spot = lambda cs: tuple(M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in cs)  # noqa: E731
    slot = {M.tile_place(t[0]): tuple(t) for t in M.EDGE_TILES}
    before = M.step2_list_cube(moves, make)
    after = M.run(moves, before)
    who = lambda at: [t for t in M.EDGE_TILES if {M.where(before)[x] for x in t} == set(at)]  # noqa: E731
    src = cells(next(w for w in chk if w.startswith("tile")))
    tile = who(spot(src))[0]
    free = [w.split()[1:] for w in chk if w.startswith("empty")]
    over = src[0][0] == "U"                                 # flat on yellow: it goes to the opposite slot
    front = [w for w in free if over or w[0] != "B"]        # where the tile goes (cyan)
    back = [w for w in free if not over and w[0] == "B"] + [w.split()[1:] for w in chk if w.startswith("full")]
    red = [cells(w) for w in chk if w.startswith("not tile")]
    there = who(slot[tuple(back[0])]) if back else []       # the tile that stands in that back slot
    moved = M.where(M.run(moves))                           # place before -> place after
    lost = slot[tuple(back[0])] if back else ()             # purple: that slot, if the moves empty it
    land = tuple(moved[p] for p in lost)
    lost, land = ([], []) if land == lost else ([lost], [land])
    assert not lost or set(land[0]) not in map(set, slot.values()), cid     # a tile there would come down
    assert bool(lost) == (bool(back) and (over or not there)), cid        
    ends = {n for n, k in (("left", (0, -2)), ("back", (2, -2)), ("bottom", (1, -2))) if land and all(p[k[0]] == k[1] for p in land[0])}
    show = lambda hp: hp in YELLOW_LAYER or hp in tile or any(hp in t for t in there)  # noqa: E731
    faces = {r[0][0] for r in red} | {w[0] for w in front} | {src[0][0]} | {w[0] for w in back}
    only = tuple(n for n, c in (("left", "L"), ("back", "B"), ("bottom", "D")) if c in faces)
    f = Fig(0, 0, f"Case {num}{' mirror' if mirror else ''}. Orange outline: the tile. {'Cyan outline: the free slot. ' * bool(front)}"
                  f"{('Purple outline: the tile that comes down. ' if there else 'Purple outline: the slot that the moves empty, and where a tile from it would lie after. ') * bool(lost)}{'Red outlines: another long tile there blocks the moves. ' * bool(red)}{moves}. After.")
    f.whole_marks = True
    old, SHADOW_D = SHADOW_D, 4.6
    at = lambda st: [tuple(M.where(st)[x] for x in tile)]  # noqa: E731  one outline round the long tile (Boaz, 2026-12-23: "B is beautiful")
    cube(f, before, 0, 0, S, track=at(before), show=show, shadows=True, only=only,
         target=[slot[tuple(w)] for w in front], blk=[spot(r) for r in red], away=lost)
    either = not back and not over and front and front[0][0] == "F"         # 2 and 4: the opposite slot may be free or occupied
    if back or over or either:
        x = proj((2.5, 0, -2.5), 0, 0, S)[0] + 10
        y = proj((2.5, -2.5, -2.5 - SHADOW_D), 0, 0, S)[1]
        opposite = over or either or front[0][0] == "F" and front[0][1] != back[0][1]     # straight across; L and R as seen from outside each face
        f.text(x, y + 24, "opposite slot:" if opposite else "back slot:", 13, cls="muted", anchor="start")
        f.text(x, y + 42 + max(0, WORD[0] - 16), "free or occupied" if either else "occupied" if there else "free", 16, True, anchor="start")
    if "left" in only:
        x, y = proj((-2.5 - SHADOW_D, -2.5, 2.5), 0, 0, S)
        size = max(12, WORD[0])
        for i, word in enumerate(("front", "edge")):           # two lines: one would run into the cube
            f.text(x - 4, y + 4 + (i + 0.85) * size, word, size, cls="muted", anchor="start")
    ax = _bbox(f.p)[2] + 14
    long = max(96, 11.5 * len(moves) + 16)
    f.text(ax + long / 2, -20, moves, 18, True, mono=True)
    f.arrow(ax, -6, ax + long)
    aside = ("left",) if front and front[0][0] == "L" else ("back",) if over else () if front else ("bottom",)
    aside = tuple(n for n in ("left", "back", "bottom") if n in aside or n in ends)
    cube(f, after, ax + long + (122 if "left" in aside else 64), 0, 13, track=at(after), show=show,
         shadows=bool(aside), only=aside or None, front=False, away=land)
    SHADOW_D = old
    x0, y0, x1, y1 = _bbox(f.p)
    y0 = min([y0] + [float(y) - 0.75 * float(k) + 4 for y, k in re.findall(r'<text [^>]*y="(-?[\d.]+)" font-size="([\d.]+)"', "".join(f.p))])      # the top of the words
    f.w, f.h = x1 - x0 + 16, y1 - y0 + 20
    f.p = [f'<g transform="translate({8 - x0:.0f},{12 - y0:.0f})">'] + f.p + ["</g>"]
    f.save(f"s2l-{num}-{cid}.svg")


STEP2X_LABELS = {
    "s2-yellow": "Seen from the front and right; the front is the left half, marked front. Before: a tile (orange "
                 "outline) lies flat on yellow in the left-of-centre column, its end at the back edge; the place under "
                 "it in front holds a tile (orange outline); the place behind is empty. A purple arrow takes the top "
                 "tile into the front place. l. After: it stands there; the front tile lies flat on white under it.",
    "s2-blk-flat": "Seen from the front and right. Before: the place left of centre in front is empty; a tile (orange "
                   "outline) lies flat on white under it, its end at the front edge. A purple arrow takes it to the "
                   "right face. l Dw' l'. After: it stands in the right face's bottom two rows.",
    "s2-blk-lying": "Seen from the front and right. Before: a tile (orange outline) lies across row 4 of the front at "
                    "the left edge; the right face's place next to the front is empty. A purple arrow takes it there. "
                    "Lw' f Lw. After: it stands on the right face, next to the front.",
    "s2-blk-turn": "Seen from the front and right. Before: a tile (in colour) lies across row 4 of the front at the "
                   "right edge and blocks r; the front-left place is empty; under it a tile (orange outline) lies flat "
                   "on white, its end at the front edge. A purple arrow takes it up. Fw2 r Fw2. After: it stands in "
                   "the back place behind the front-right one (its top edge shows on top); the lying tile has not moved.",
    "s2-blk-flip": "Seen from the front and right. Before: a tile (in colour) lies across row 4 of the front at the "
                   "right edge and blocks r; a tile (orange outline) lies flat on yellow in the right-of-centre "
                   "column, its end at the back edge. A purple arrow takes it to the left-of-centre column, end at "
                   "the front edge. Fw2 r2 Fw2. After: it is there; the lying tile has not moved.",
    "s2-blk-stand": "Seen from the front and right. Before: the place right of centre in front is empty; a tile "
                    "(in colour) stands in the front's bottom two rows right under it; a tile (orange outline) lies "
                    "across row 4 of the right face at the back. A purple arrow takes it into the place. Fw d' Fw'. "
                    "After: it stands in the place; the standing tile has moved to the left face.",
    "s2-blk-wide": "Seen from the front and right. Before: a tile (orange outline) lies across row 4 of the front at "
                   "the left edge; the right face's place next to the front is empty. A purple arrow takes it there. "
                   "Rw' Fw l Fw' Rw. After: it stands on the right face, next to the front.",
}


def main():
    """The pictures on the page now (step 1). The step 2 to 4 pictures of the earlier draft
    (tool_fig, cheat_fig, parity_fig, story_fig) come back as the new steps are written."""
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old != "bw":                      # the black-and-white sheet's: tools/bandaged-5x5/bw_sheet.py
            os.remove(os.path.join(OUT, old))
    solved_fig()
    readable(names_fig)
    readable(notation_fig)
    readable(blocked_fig)
    face3x3_fig()
    chunks_fig()
    st1 = M.run("r2 f2", M.SOLVED, M.BARS, check=True)   # some edge-half tiles still down
    goal_new("goal1.svg", st1, YELLOW_LAYER, "Goal of step 1: the yellow layer of the big 3x3: yellow on top, "
             "each top corner and edge middle in place with its long tile, side colours matching the centres. "
             "Grey pieces don't matter yet.", "Goal of step 1")
    goal_new("goal2.svg", MIX, YELLOW_LAYER, "Goal of step 2: the yellow layer, and the 8 edge-half long tiles "
             "(orange outline) up next to yellow, in any colour. Grey pieces don't matter yet.", "Goal of step 2",
             outline=EDGE_TILE)
    goal_new("goal3.svg", NOW3, TILES_KEEP, "Goal of step 3: the yellow layer, and the top two rows of every "
             "side face solved: five long tiles of the face's colour. The rest of the 3x3 and the small pieces "
             "are grey: they don't matter yet.", "Goal of step 3")
    goal_new("goal5.svg", M.SOLVED, STEP4_KEEP | YELLOW_CENTRES, "Goal of step 5: every face's corners, edge middles and centre in "
             "its colour, like a solved 3x3, and the long tiles still home. Grey pieces don't matter yet.",
             "Goal of step 5")
    readable(double_view_fig, "swap-double.svg", "Two swaps at once",
                    SHADOW_SAY + "Before: the long tiles left of "
                    "centre on the front and the right face are swapped, and the long tiles right of centre on the "
                    "back and the left face are swapped (thick outlines, two two-headed arrows). "
                    + list(M.STEP4_DOUBLE.values())[0] + ". After: all four on their own faces.")
    readable(nets_fig)
    for nm, key, title in SWAP_FIGS:
        (fa, sa), (fb, sb) = M.STEP4_SWAP[key]
        where_ = {"F": "front", "B": "back", "L": "left face", "R": "right face"}
        lab2 = (SHADOW_SAY + f"Before: the long tiles {'left' if sa == 'L' else 'right'} of centre on the {where_[fa]} and the "
                f"{where_[fb]} are swapped (thick outline, two-headed arrow). {M.STEP4[key]}. After: both on their own faces.")
        readable(swap_view_fig, nm + ".svg", key, title, lab2)
        # the cheat sheet too: floating faces, as the guide (Boaz, 2026-12-22: "redraw the cheat sheet swap
        # pictures with floating faces"; they were the top seen from above, side rows folded out)
        swap_shadow_fig("cheat-" + nm + ".svg", "", lab2.replace(" After: both on their own faces.", " Then both are on "
                        "their own faces."), M.STEP4[key], [M.STEP4_SWAP[key]], cheat=True)
    where2 = {("standing", "R"): "standing in the bottom two rows of the front, left of centre",
              ("lying", "R"): "lying across row 4 of the front, in its right half",
              ("flat", "R"): "lying flat on white, its yellow end in the front's bottom row, right under the empty place",
              ("standing", "L"): "standing in the bottom two rows of the front, right of centre",
              ("lying", "L"): "lying across row 4 of the front, in its left half",
              ("flat", "L"): "lying flat on white, its yellow end in the front's bottom row, right under the empty place"}
    short = {("standing", "R"): "standing on the front", ("lying", "R"): "row 4 of the front",
             ("flat", "R"): "flat on white, under it", ("standing", "L"): "standing on the front",
             ("lying", "L"): "row 4 of the front", ("flat", "L"): "flat on white, under it"}
    for (kind, side), (target, seq) in M.STEP2.items():
        nm = f"s2-{kind}-{side}"
        sd = "right" if side == "R" else "left"
        title = f"Place {sd} of centre: {short[(kind, side)]}"
        lab = (f"Seen from the front and right; the front is the left half. Before: the front's top two rows have an "
               f"empty place {sd} of centre; the tile (orange outline) is {where2[(kind, side)]}. A purple arrow "
               f"takes it up. {seq}. After: the tile stands in the empty place.")
        case_fig(nm + ".svg", kind, side, title, lab)
        case_fig("cheat-" + nm + ".svg", kind, side, title, lab, cheat=True)
    for kind in M.STEP2_FIG_MAKE:
        phase1_fig(f"s2p1-{kind}.svg", kind, f"Step 2 phase 1, {P1_TITLE[kind].lower()}: before, the tile (orange "
                   f"outline) and a purple arrow to its place; {M.STEP2_FIG_MAKE[kind][1]}; after, the tile up. "
                   f"Only the yellow layer and the tile are in colour.")
    for nm, lab in STEP2X_LABELS.items():
        step2x_fig(nm, lab)
    two_down_fig("s2-two-down.svg", ("L", "R"),
                 "Seen from the front and right, with the bottom (white) drawn below, top tipped away. Before: the "
                 "empty place is left of centre in the front's top two rows; one tile (orange outline) stands in the "
                 "front's bottom two rows, right of centre; another lies flat on white across the left edge, next to "
                 "the front row; it blocks the l turns. A purple arrow takes the standing tile up. Dw2 l Dw l. "
                 "After: that tile stands in the place; at most one tile is still down (orange outline).")
    for num, _, _, algs in M.STEP2_LIST:          # step 2's cases (Boaz 2026-12-22)
        for cid, moves, make in algs:
            readable(list_fig, num, cid, moves, make, wide=338)
    goal_new("goal4.svg", NOW3, STEP5A_SHOW, "Goal of step 4: the 8 small pieces inside the yellow face "
             "yellow; the yellow layer and the long tiles still home. The rest of the 3x3 and the other small pieces "
             "are grey: they don't matter yet.", "Goal of step 4")
    where5 = {"x-row4-R": "a yellow X-centre in row 4 of the front, right; it goes to the top spot nearest the front-right corner",
              "x-row4-L": "a yellow X-centre in row 4 of the front, left; F' takes it to row 4 right, then the row 4 case takes it to the top spot nearest the front-right corner; its last f and the F that turns the front back join into Fw",
              "x-white": "a yellow X-centre on white, nearest the front-left corner (bottom square below); it goes to the top spot nearest the front-right corner",
              "t-row4": "a yellow T-centre in row 4 of the front, middle; it goes to the top spot next to the front edge",
              "t-row3-R": "a yellow T-centre in row 3 of the front, right of centre; F takes it to row 4, then the row 4 case takes it to the top spot next to the front edge; its last f' and the F' that turns the front back join into Fw'",
              "t-row3-L": "a yellow T-centre in row 3 of the front, left of centre; F' takes it to row 4, then the row 4 case, with f the other way, takes it to the top spot next to the front edge; its last f and the F that turns the front back join into Fw",
              "t-white": "a yellow T-centre on white, nearest the front (bottom square below); it goes to the top spot next to the front edge"}
    for case in M.STEP5A:
        lab = (f"Seen from the front and right; the front is the left half. Before: {where5[case[0]]}, which is not "
               f"yellow (grey). Purple arrow. {case[4]}. After: that top spot is yellow.")
        readable(s5a_fig, f"s5a-{case[0]}.svg", case, lab)
        if case[0] not in STEP5A_SETUP:     # the sheet gives the front turn in words
            s5a_fig(f"cheat-s5a-{case[0]}.svg", case, lab, cheat=True)
    times_fig()
    readable(step6_fig)
    goal_new("goal5b.svg", S5B, STEP5B_SHOW, "Goal of step 6a, the cube turned over: yellow at the bottom, white on "
             "top, blue in front. The upper half of each side edge home, so the side edges are whole; the 3x3, the "
             "long tiles and the yellow face still solved. Grey: the white edges' halves and the centres, which "
             "don't matter yet.", "Goal of step 6a")
    for case in M.STEP5B:
        where = {"right": "in the top edge in front, left half: blue on the front, the right face's colour on top; "
                          "it goes to the upper half of the front-right edge",
                 "left": "in the top edge in front, right half: blue on the front, the left face's colour on top; "
                         "it goes to the upper half of the front-left edge"}[case[0]]
        lab = (f"The cube turned over (yellow at the bottom, white on top), seen from the front and right; the "
               f"front is the left half. Before: an edge half with no white {where} (purple arrow). {case[3]}. "
               f"After: it is home.")
        readable(s5b_fig, f"s5b-{case[0]}.svg", case, lab)
    goal_new("goal5c1.svg", S5B, STEP5B_SHOW | {p for p in WHITE_HALVES if abs(p[2]) == 2},
             "Goal of part 1 of step 6b, the cube held as in 6a: the front and back white edges whole. Grey: the "
             "left and right white edges' halves and the centres, which don't matter yet.", "Goal of 6b part 1")
    goal_new("goal5c.svg", S5B, STEP5C_SHOW, "Goal of step 6b, the cube held as in 6a: yellow at the bottom, "
             "white on top, blue in front. The 4 white edges whole: both halves of each edge home; everything "
             "solved before stays solved. Grey: the side and white centres, which don't matter yet.",
             "Goal of step 6b")
    for name, seq, times, src, tgt in M.STEP5C:
        lab = (f"The cube held as in 6a (white on top), seen from the front and right; the front is the left half. "
               f"Before: a half of the front edge in the {SIDE_NAME[src]}, white "
               f"{'on top' if times == 1 else 'on the side'}; a purple arrow takes it to the {SIDE_NAME[tgt]}. "
               f"{M.step5c_moves(seq, times)}. After: it is home.")
        readable(s5c_fig, f"s5c-{name.replace(chr(39), 'm')}.svg", name, "", seq, times, src, tgt, lab, S5B)
    readable(s5c_parity_fig, "s5c-parity.svg", "The cube held as in 6b (white on top), three pictures. First: the 4 white edges "
                   "done except two halves of the front edge, swapped (orange outline). u turns only the layer next to "
                   "U (purple arrow): the 4 side halves from 6a move round (thick outline). Then 6a again and 6b "
                   "again, by their recipes: everything solved, nothing swapped.")
    S5C2 = M.run("y", S5B)
    goal_new("goal5c2.svg", S5C2, STEP5C_SHOW, "Goal of part 2 of step 6b, the cube turned with y: the last two white edges, "
             "in front and behind (orange outline), whole too, so all 4 white edges are whole. The back face floats behind "
             "the cube, seen through it, the two halves of the edge behind outlined there too. Grey: the side and white "
             "centres, which don't matter yet.", "Goal of 6b part 2",
             track=[(x, 2, z) for z in (2, -2) for x in (-1, 1)], back=True)
    for name, setup, seq, times, src, tgt in M.STEP5C_LAST:
        lab = (f"Part 2, the cube turned so the last two white edges are in front and behind; seen from the front "
               f"and right. Before: the half for the {SIDE_NAME[tgt]} is in the {SIDE_NAME[src]}, white "
               f"{'on top' if times == 1 else 'on the side'}; the {'right' if tgt == 'FR' else 'left'} half of the "
               f"back edge is home. Purple arrow. {M.step5c_moves(seq, times, setup)}. After: it is home.")
        readable(s5c_fig, f"s5c-{name.replace(chr(39), 'm')}.svg", name, setup, seq, times, src, tgt, lab, S5C2)
    WHERE5D = {"F22": "row 2 of the front, left", "F24": "row 2 of the front, right", "F23": "row 2 of the front, middle",
               "F32": "row 3 of the front, left", "F34": "row 3 of the front, right",
               "U42": "the top's X-centre next to the front edge, left", "U44": "the top's X-centre next to the front edge, right",
               "U43": "the top's T-centre next to the front edge", "U32": "the top's left T-centre"}
    goal_new("goal5d.svg", S5B, set(M.POSITIONS), "Goal of step 6c, the cube held as in 6b (white on top): solved, "
             "every face one colour.", "Goal of step 6c")
    for case in M.STEP5D:
        nm_, tgt, src, seq = case
        lab = (f"The cube held as in 6b (white on top), seen from the front and right; the front is the left half. "
               f"Before: a piece of the front's colour on top, in {WHERE5D[src]}; the spot in {WHERE5D[tgt]} has a wrong "
               f"piece. Arrows: the top piece (orange outline) drops into the spot, the wrong piece goes up to the top. {seq}. "
               f"After: the spot has the front's colour.")
        readable(s5d_fig, f"s5d-{nm_.replace(' ', '-')}.svg", case, lab)
    icon_fig()


if __name__ == "__main__":
    main()
