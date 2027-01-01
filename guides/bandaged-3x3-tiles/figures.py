"""Draw the pictures of the guide into img/*.svg, from the states of model.py. The page has the realistic cube: run
tools/bandaged-3x3-tiles/real3d_guide.py instead; this file alone puts the flat pictures back.

Run:  python3 figures.py [part of a name ...]      without a name: all of them, and old files that nobody draws go away

Every picture is a row of panels (class P), one cube each. NAME.svg has them one below the other, for a phone; NAME-wide.svg
beside each other, for a computer. The cube: front, right and top; the back floats beside it, seen through the cube, wherever
it matters. Grey: a pair that doesn't matter now. Pink outline: the block to look at. Cyan outline: its place. Purple: arrows.
"""
import concurrent.futures
import json
import math
import os
import sys

import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")
STYLE = """<style>
.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#1d1d20}.go{stroke:#1f62c8;fill:none}.goh{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}.mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
@media screen and (prefers-color-scheme: dark){.ink{fill:#ecebe6}.muted{fill:#a6a49b}.body{fill:#0a0a0c;stroke:#4a4a4e}.go{stroke:#8fb6f0}.goh{fill:#8fb6f0}}
</style>"""
LOOK = json.load(open(os.path.join(HERE, "look.json"), encoding="utf-8"))
HEX = dict(LOOK["colours"], grey="#bdbbb4")
PINK, CYAN, PURPLE, WHITE = "#ff2bd6", "#00c8ff", "#8f35e6", "#ffffff"
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
HIDDEN = {"left": (-1, 0, 0), "back": (0, 0, -1), "bottom": (0, -1, 0)}
OUT_BY = 3.25                                           # how far out a hidden face floats, as in the 3x3 guide
NAME_AT = {"left": (0.75, 1.95), "back": (-0.75, 1.95), "bottom": (-1.75, 1.35)}
C30 = math.cos(math.radians(30))
PAIRS = M.PAIRS
WGR, WGO, YGR, YGO, YBR, YBO, WBR = M.WGR, M.WGO, M.YGR, M.YGO, M.YBR, M.YBO, M.WBR
LETTER = {"white": "W", "yellow": "Y", "blue": "B", "green": "G", "red": "R", "orange": "O"}
BW = False                                              # True: for the black-and-white sheet, letters in place of colours
FRAME = [b for b in M.BLOCKS if b not in PAIRS]         # arms, fixed block, single corner: always in colour
NUMBER = {b: k + 1 for k, b in enumerate((*M.LAYER_ORDER, WGO, YGO, YBO))}    # only for the names of the files and their order

# Where a corner lies, in the hold of steps 2 and 3. No numbers (Boaz, 31 December: "Why need to remember places every piece has its color code").
AT = {YGR: "bottom back left", WBR: "bottom front right", YBR: "bottom back right", WGR: "bottom front left", WGO: "top front left", YGO: "top back left", YBO: "top back right"}

def held_at(top, bottom, front, back, left, right):
    """The same places, with other sides on top, below, in front ..."""
    return {b: " ".join(w for w, c in (("top", top), ("bottom", bottom), ("front", front), ("back", back), ("left", left), ("right", right)) if c in b.split("-")) for b in AT}


AT_WHITE = held_at("white", "yellow", "blue", "green", "red", "orange")
AT_BLUE = held_at("blue", "green", "orange", "red", "yellow", "white")

add = lambda a, b, k=1: tuple(x + k * y for x, y in zip(a, b))
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
flat = lambda v, s: ((v[0] - v[2]) * C30 * s, ((v[0] + v[2]) * .5 - v[1]) * s)


class P:
    """One panel. st: the cube. show: the blocks in colour (None: all). shadows: hidden faces. turn: the turn to do now, as an arrow.
    pink: blocks outlined. cyan: pair places outlined. ways: [(pair place, pair place)] arrows. numbers: {place name: text} or a list
    of (outward side, place, text). small: for the cheat sheet, without the bottom. whole: 1 or -1, the whole cube turns round the single corner, clockwise or back. title: above the cube; marks: tiles outlined, [(side, places)]; arrows: [(point, point)], straight; mono: a title in the letters of a sequence; sub: a small line under it."""

    def __init__(self, st, title="", sub="", show=None, shadows=("back",), turn="", pink=(), cyan=(), ways=(), numbers=(), mono=False, marks=(), arrows=(), hold="white", whole=0, small=False):
        self.__dict__.update({k: v for k, v in locals().items() if k != "self"})
        # hold "orange": the whole cube turned round the single corner, orange on top, white in front, blue on the right
        # hold "blue": the other way round it, blue on top, orange in front, white on the right
        self.held = held = {"orange": lambda q: (q[2], q[0], q[1]), "blue": lambda q: (q[1], q[2], q[0]), "white": tuple}[hold]
        self.tiles = [(c, held(n), tuple(held(q) for q in ps), M.BLOCK_OF[homes[0]]) for (c, n, ps), (_, homes) in zip(M.tiles(st), M.TILES)]
        if not BW and not small and "bottom" not in shadows:              # an outlined corner or centre with a tile at the bottom: the bottom is shown too (Boaz, 1 January)
            to = [self.block(b) for b in cyan]
            if any(n == HIDDEN["bottom"] and (b in pink or (n, ps) in marks or any(set(ps) <= c for c in to)) for _, n, ps, b in self.tiles):
                self.shadows = (*shadows, "bottom")

    def block(self, place):
        """The pieces of a pair place, as this panel shows them."""
        return {self.held(q) for q in M.BLOCKS[place]}


def reach(shadows):
    """How far a panel goes from the middle of its cube, for s = 1: left, right, up, down."""
    d = OUT_BY
    return ((3 + d) * C30 if "left" in shadows else 3 * C30, (3 + d) * C30 if "back" in shadows else 3 * C30,
            (1.5 + d) / 2 + 2.25 if {"left", "back"} & set(shadows) else 3, 3 + d if "bottom" in shadows else 3)


def ring(ps, n, inset, out=0.0):
    """The outline of a tile over the places ps on the side n, with round corners; out: how far away that side floats."""
    u = next(a for a in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if not any(x and y for x, y in zip(a, n)))
    v = cross(n, u)
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    us, vs = [dot(p, u) for p in ps], [dot(p, v) for p in ps]
    x0, x1, y0, y1, r = min(us) - .5 + inset, max(us) + .5 - inset, min(vs) - .5 + inset, max(vs) + .5 - inset, .13
    out_ = []
    for cx, cy, a in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)):
        for k in range(0, 91, 30):
            t = math.radians(a + k)
            x, y = cx + r * math.cos(t), cy + r * math.sin(t)
            out_.append(tuple(n[i] * (1.5 + out) + u[i] * x + v[i] * y for i in range(3)))
    return out_


class Sheet:
    def __init__(self):
        self.p = []

    def poly(self, vs, ox, oy, s, attrs):
        pts = " ".join(f"{ox + x:.1f},{oy + y:.1f}" for x, y in (flat(v, s) for v in vs))
        self.p.append(f'<polygon points="{pts}" {attrs}/>')

    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle"):
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{" font-weight=%s600%s" % (chr(34), chr(34)) if bold else ""} class="{cls}" text-anchor="{anchor}">{s}</text>')

    def purple(self, pts, w):
        """An arrow along points on the paper, w thick, with a white edge."""
        (x0, y0), (x1, y1) = pts[-4], pts[-1]
        t, hl = math.atan2(y1 - y0, x1 - x0), 2.8 * w
        head = "M" + " L".join(f"{x1 + k * math.cos(t + e):.1f},{y1 + k * math.sin(t + e):.1f}" for k, e in ((0, 0), (hl, 2.6), (hl, -2.6))) + " Z"
        stay = [p for p in pts if math.dist(p, pts[-1]) > .75 * hl] or pts[:2]
        line = '<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in stay) + '" fill="none" stroke-linecap="round" stroke-linejoin="round" '
        e = max(3, .6 * w)
        if BW:
            self.p.append(line + f'stroke="{WHITE}" stroke-width="{w + e:.1f}"/><path d="{head}" fill="{WHITE}" stroke="{WHITE}" stroke-width="{e:.1f}" stroke-linejoin="round"/>'
                          + line.replace("round", "butt", 1) + f'stroke="#000000" stroke-width="{.75 * w:.1f}" stroke-dasharray="{1.6 * w:.1f} {.8 * w:.1f}"/><path d="{head}" fill="#000000"/>')
            return
        self.p.append(line + f'stroke="{WHITE}" stroke-width="{w + e:.1f}"/><path d="{head}" fill="{WHITE}" stroke="{WHITE}" stroke-width="{e:.1f}" stroke-linejoin="round"/>'
                      + line + f'stroke="{PURPLE}" stroke-width="{w:.1f}"/><path d="{head}" fill="{PURPLE}"/>')

    def go(self, x0, y0, x1, y1):
        t = math.atan2(y1 - y0, x1 - x0)
        tip = [(x1 + k * math.cos(t + e), y1 + k * math.sin(t + e)) for k, e in ((0, 0), (17, 2.6), (17, -2.6))]
        self.p.append(f'<path d="M{x0:.0f},{y0:.0f} L{x1 - 11 * math.cos(t):.0f},{y1 - 11 * math.sin(t):.0f}" class="go" stroke-width="5"/>'
                      f'<path d="M' + " L".join(f"{a:.1f},{b:.1f}" for a, b in tip) + ' Z" class="goh"/>')

    def save(self, name, w, h, label):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        DRAWN.add(name)


DRAWN = set()


def drawn(f):
    """Draw one group of pictures, in a process of its own; give back their names."""
    f()
    return DRAWN


def faces(p):
    """The sides that a panel shows: (outward direction, how far it floats)."""
    return [(HIDDEN[h], OUT_BY) for h in p.shadows] + [(n, 0) for n in VIEW]


def spot(p, place):
    """The middle of the pair that lies at this place, on the best side of the panel: (point, side)."""
    ps = p.block(place)
    seen = [(len(q), -k, n, d, q) for k, (n, d) in enumerate(faces(p)[::-1]) for _, m, q, _ in p.tiles if m == n and set(q) <= ps]
    assert seen, (place, "can't be seen")
    _, _, n, d, q = max(seen)
    mid = tuple(sum(x) / len(q) for x in zip(*q))
    ax = next(i for i in range(3) if n[i])
    return tuple(n[i] * (1.5 + d) if i == ax else mid[i] for i in range(3)), n


def flat_side(sh, p, n, d, ox, oy, s):
    """One side with its tiles, flat."""
    name = next((h for h, m in HIDDEN.items() if m == n and d), None)
    u = next(a for a in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if not any(x and y for x, y in zip(a, n)))
    v = cross(n, u)
    c = tuple((1.5 + d) * k for k in n)
    sh.poly([add(add(c, u, a), v, b) for a, b in ((-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5))], ox, oy, s, 'class="body"')
    if name:
        x, y = flat(c, s)
        sh.text(ox + x + NAME_AT[name][0] * s, oy + y + NAME_AT[name][1] * s, name, 13, cls="muted")
    for c_, m, ps, b in p.tiles:
        if m == n:
            now = colour_of(p, c_, b)
            sh.poly(ring(ps, n, .07, d), ox, oy, s, f'fill="{HEX[now] if not BW else "#ffffff" if now != "grey" else "#d6d6d6"}"')
            if BW and now != "grey":                    # the letter lies at the end of a long tile: arrows and numbers stand in its middle
                at = tuple(1.04 * x - .04 * y for x, y in zip(ps[0], ps[-1]))
                x, y = flat(tuple(n[i] * (1.5 + d) if n[i] else at[i] for i in range(3)), s)
                sh.p.append(f'<text x="{ox + x:.1f}" y="{oy + y + (.22 if p.small else .2) * s:.1f}" font-size="{(.64 if p.small else .58) * s:.0f}" font-weight="700" fill="#000000" stroke="#ffffff" stroke-width="{.14 * s:.1f}" paint-order="stroke" data-letter="" text-anchor="middle">{LETTER[now]}</text>')


def colour_of(p, colour, block):
    return colour if p.show is None or block in p.show else "grey"


def cube(sh, p, ox, oy, s):
    """The cube itself; real3d_guide.py puts the realistic one here."""
    for n in VIEW:
        flat_side(sh, p, n, 0, ox, oy, s)


def draw(sh, p, ox, oy, s):
    start = len(sh.p)
    draw_all_of(sh, p, ox, oy, s)
    if BW:                                              # letters lie over the arrows, with a white rim: no arrow hides a colour
        sh.p[start:] = sorted(sh.p[start:], key=lambda x: "data-letter" in x)


def draw_all_of(sh, p, ox, oy, s):
    for h in p.shadows:
        flat_side(sh, p, HIDDEN[h], OUT_BY, ox, oy, s)
    cube(sh, p, ox, oy, s)
    cyan = [p.block(b) for b in p.cyan]
    for n, d in faces(p):
        for _, m, ps, b in p.tiles:
            if m != n:
                continue
            for on, colour in ((any(set(ps) <= c for c in cyan), CYAN), (b in p.pink or (n, ps) in p.marks, PINK)):
                if on:
                    r = ring(ps, n, .06, d)
                    sh.poly(r, ox, oy, s, f'fill="none" stroke="{WHITE}" stroke-width="{(.14 if BW else .24) * s:.1f}" stroke-linejoin="round"')
                    sh.poly(r, ox, oy, s, f'fill="none" stroke="{colour if not BW else "#000000"}" stroke-width="{(.09 if BW else .14) * s:.1f}" stroke-linejoin="round"')
    if p.turn:
        n = M.NORMAL[p.turn[0]]
        d = OUT_BY if n not in VIEW else 0
        assert d == 0 or next(h for h, m in HIDDEN.items() if m == n) in p.shadows, "the side that turns isn't drawn"
        up = (0, 0, -1) if n[1] else (0, 1, 0)
        side = cross(n, up)                             # clockwise from outside: from up towards -side
        half, sign = (95 if "2" in p.turn else 52), (-1 if "'" in p.turn else 1)
        at = lambda a: tuple(n[i] * (1.5 + d) + 1.02 * (up[i] * math.cos(a) - side[i] * math.sin(a)) for i in range(3))
        pts = [flat(at(math.radians(sign * (-half + 2 * half * k / 30))), s) for k in range(31)]
        sh.purple([(ox + x, oy + y) for x, y in pts], .2 * s)
    if p.whole:                                         # seen along the single corner, so on paper it is a circle through the middles of the three sides
        for start in (-150, -30, 90):
            pts = [math.radians(start + p.whole * (18 + 84 * k / 24)) for k in range(25)]
            sh.purple([(ox + 1.5 * s * math.cos(a), oy + 1.5 * s * math.sin(a)) for a in pts], .2 * s)
    for a, b in p.arrows:
        (x0, y0), (x1, y1) = flat(a, s), flat(b, s)
        sh.purple([(ox + x0 + (x1 - x0) * k / 12, oy + y0 + (y1 - y0) * k / 12) for k in range(13)], .2 * s)
    ends = [flat(spot(p, a)[0], s) for a, _ in p.ways]      # of three arrows, each bows away from the middle of the circle
    mid = [sum(c) / len(ends) for c in zip(*ends)] if len(ends) == 3 else None
    for a, b in p.ways:
        (x0, y0), (x1, y1) = (flat(spot(p, q)[0], s) for q in (a, b))
        dist = math.hypot(x1 - x0, y1 - y0)
        bow = .22 * dist
        if mid and ((x0 + x1) / 2 - mid[0]) * (y1 - y0) - ((y0 + y1) / 2 - mid[1]) * (x1 - x0) < 0:
            bow = -bow
        qx, qy = (x0 + x1) / 2 + (y1 - y0) / dist * bow, (y0 + y1) / 2 - (x1 - x0) / dist * bow
        pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * qx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * qy + t * t * y1) for t in (k / 24 for k in range(25))]
        sh.purple([(ox + x, oy + y) for x, y in pts], .17 * s)
    for place, label in (p.numbers.items() if isinstance(p.numbers, dict) else p.numbers):
        x, y = flat(spot(p, place)[0] if isinstance(place, str) else place, s)
        sh.p.append(f'<circle cx="{ox + x:.1f}" cy="{oy + y:.1f}" r="{(.31 if BW else .36) * s:.1f}" fill="{WHITE}" stroke="#1f1f1c" stroke-width="1.5"/>')
        sh.p.append(f'<text x="{ox + x:.1f}" y="{oy + y + .17 * s:.1f}" font-size="{(.42 if BW else .48) * s:.0f}" font-weight="700" fill="#1f1f1c" text-anchor="middle">{label}</text>')
    sh.text(ox - 1.5 * s * C30 - .45 * s, oy + 1.5 * s * 1.75 + 2, "front", 13, cls="muted")


def lines_of(moves):
    t = moves.split()
    k = -(-len(t) // 4)
    size = [len(t) // k + (i < len(t) % k) for i in range(k)]
    return [" ".join(t[sum(size[:i]):sum(size[:i + 1])]) for i in range(k)]


HIGH = 790                      # no picture for a computer is higher: its screen has 800


def strip(name, label, panels, cols=2, go=None, big=38, tight=False):
    """Write NAME.svg and NAME-wide.svg. go: the moves between two panels, drawn at an arrow from the one to the other;
    a list: the moves (and after | a word) between each two, all cubes one after the other: from top to bottom on a phone,
    two in a row on a computer, each with its arrow on its left.
    big: how large a cube is at most on a phone. tight: one file, no room beside the cube (cheat sheet). The words stand above the cube, or, beside a back that floats high, in the empty corner."""
    if len(sys.argv) > 1 and not any(a in name for a in sys.argv[1:]):
        return
    rs = [reach(p.shadows) for p in panels]
    words = 26 * any(p.title for p in panels) + 19 * any(p.sub for p in panels)
    flow = isinstance(go, list)
    for wide in (False, True)[:1 if BW or tight else 2]:
        file, wide = name + ("-wide" if wide else ""), wide
        n = min(cols, len(panels)) if wide else 1
        rows = [range(k, min(k + n, len(panels))) for k in range(0, len(panels), n)]
        broad = max(r[0] + r[1] for r in rs)            # the widest panel sets the size of all cubes
        s = min(34, (820 / n - 16 - (112 if flow else 100 if go else 0)) / broad) if wide else min(big, 324 / broad)
        corner = [all(r[2] > 3 and r[0] < r[1] for r in (rs[k] for k in row)) for row in rows]
        head = lambda c, s: 8 + (max(0, words - 1.6 * s + 4) if c else words)
        high = lambda s: sum(head(c, s) + sum(max(rs[k][i] for k in row) for i in (2, 3)) * s + 12 for row, c in zip(rows, corner))
        while wide and high(s) > HIGH:
            s -= .1
        cw, gap = broad * s + 16, (112 if wide else 74) if go else 0
        fine = 13 if wide and not go and max(.47 * 14 * len(p.sub) for p in panels) > cw - 12 else 14        # long moves keep a gap to the next cube's
        lead = gap if wide and flow else 0              # room for the arrow on the left of the first cube in a row
        w = n * cw + (n - 1) * gap + lead if wide else broad * s + 8 if tight else 340
        sh, y = Sheet(), 0
        for row, corner_ in zip(rows, corner):
            up, down = (max(rs[k][i] for k in row) * s for i in (2, 3))
            top = head(corner_, s)
            for k in row:
                p, r = panels[k], rs[k]
                x = lead + (k % n) * (cw + gap) + (w - cw) / 2 * (not wide)
                mid = x + cw / 2
                tx = mid + (r[0] - r[1]) * s / 2 - .9 * s * corner_              # the middle of the words
                tx = max(tx, x + 4 + max(.31 * 18 * len(p.title), .26 * 14 * len(p.sub)))      # not over the left edge
                ox, oy = mid + (r[0] - r[1]) * s / 2, y + top + up
                if p.title:
                    sh.text(tx, y + 22, p.title, 18, True, "ink mono" if p.mono else "ink")
                if p.sub:
                    sh.text(tx, y + 41, p.sub, fine, cls="muted")
                draw(sh, p, ox, oy, s)
                if go and k:
                    seq, _, word = (go[k - 1] if flow else go).partition("|")
                    ls = lines_of(seq) + [word] * bool(word)
                    if wide:
                        cx = x - gap / 2
                        for i, l in enumerate(ls):
                            plain = flow and l == word
                            sh.text(cx, oy - 18 - 23 * (len(ls) - 1 - i), l, 14 if plain else 18, not plain, "muted" if plain else "ink mono")
                        sh.go(cx - 30, oy, cx + 30, oy)
                    else:
                        cy = y - gap + 8
                        sh.go(56, cy, 56, cy + 54)
                        for i, l in enumerate(ls):
                            sh.text(82, cy + 33 + 23 * (i - (len(ls) - 1) / 2), l, 18, True, "ink mono", "start")
            h = y + top + up + down + 12
            y = h + (0 if wide else gap)
        sh.save(file + ".svg", w, h, label)


# ---- the cubes that are drawn ------------------------------------------------------------------------------------------
def _mixed():
    """Every exchange of the pairs in the solved shape, made only as far as somebody asks."""
    seen, made = {M.order(M.SOLVED)}, [dict(M.SOLVED)]
    for st in made:
        yield st
        for c in ("loop", "back", "front", "top"):
            new = M.run(M.from_hand(M.LAYER[c]), st)
            if M.order(new) not in seen:
                seen.add(M.order(new))
                made.append(new)


_known, _more = [], _mixed()


LEFT_BACK = ("back", "left")                             # the hidden sides of every picture in which the reader looks for a pair


def lying(want):
    """A cube in the solved shape with these pairs at these places: {pair: place}. The fewest circles away from the solved one."""
    fits = lambda st: all(M.block_places(st, p)[0] == M.BLOCKS[q][0] for p, q in want.items())
    for st in _known:
        if fits(st):
            return st
    for st in _more:
        _known.append(st)
        if fits(st):
            return st
    raise AssertionError(want)


def where(st, pair):
    return M.BLOCK_OF[M.block_places(st, pair)[0]]


def case(name, want, seq, pairs, colour=(), titles=("Before", "After"), ways=None, shadows=LEFT_BACK):
    """Before -> after in the hold of steps 2 and 3. want: where the pairs lie; seq: in the letters of that hold; pairs: the ones that go;
    colour: others in colour; ways: the arrows, if there are more than those of the pairs."""
    st0 = lying(want)
    st1 = M.run(M.from_hand(seq), st0)
    goes = [(where(st0, p), where(st1, p)) for p in pairs]
    show = FRAME + list(pairs) + list(colour)
    say = ", ".join(f"the {p} corner goes from {AT[a]} to {AT[b]}" for p, (a, b) in zip(pairs, goes))
    k = dict(show=show, shadows=shadows, hold="orange")
    ways = ways or goes
    strip(name, f"Before and after {seq.replace(chr(39), '&#39;')}: {say}",
          [P(st0, titles[0], pink=pairs, cyan=[b for _, b in goes], ways=ways, **k),
           P(st1, titles[1], pink=pairs, **k)], go=seq)


def series(name, st, seq, pink=(), show=None, cols=3, first=1, last=True, what=""):
    """The cube before each turn, with the arrow of that turn; at the end the cube after the last one. The hold of steps 2 and 3."""
    out, k = [], first
    for i, mv in enumerate(seq.split() + ([""] if last else [])):
        out.append(P(st, f"{k}. {mv}" if mv else "After", show=show, shadows=LEFT_BACK, turn=mv, pink=pink, mono=bool(mv), hold="orange"))
        st, k = (M.move(st, M.from_hand(mv)) if mv else st), k + 1
    strip(name, f"The cube before each turn of {seq.replace(chr(39), '&#39;')}, an arrow for the turn" + (f", and after the last one. {what}" if last else f". {what}"), out, cols, big=32)
    return st


def M_tiles(st):
    return P(st).tiles


# ---- the pictures ------------------------------------------------------------------------------------------------------
def alone(block, title, sub, st=M.SOLVED):
    """One part in colour, all else grey, with just the hidden sides on which it has a tile."""
    on = {n for _, n, _, b in M_tiles(st) if b == block}
    return P(st, title, sub, show=[block], shadows=tuple(h for h in ("back", "bottom", "left") if HIDDEN[h] in on))


def fig_puzzle():
    s = M.SOLVED
    ends = lambda corner, edge: [(q, "C") for q in corner] + [(q, "E") for q in edge]
    strip("pair", "One corner with its edge, in colour and outlined, the corner marked C and the edge E; then the same after a turn of the right face: corner and edge are still together",
          [P(s, "A corner", "C = corner, E = edge", show=[YBO], shadows=("bottom",), pink=[YBO], numbers=ends([(1, -1, 1.5), (1.5, -1, 1)], [(1, 0, 1.5), (1.5, 0, 1)])),
           P(M.move(s, "R"), "After the turn R", "still together", show=[YBO], shadows=(), pink=[YBO], numbers=ends([(1, 1.5, 1), (1.5, 1, 1)], [(1, 1.5, 0), (1.5, 1, 0)]))], 2)
    for name, of in (("pairs-white", (WGR, WGO, WBR)), ("pairs-yellow", (YBR, YBO, YGO, YGR))):
        strip(name, "One corner on each cube, all else grey: " + ", ".join(of), [alone(b, b, "corner") for b in of], 2)
    arms = [(f, M.ARMS[f]) for f in "UFRB"]
    strip("arms", "One centre on each cube, all else grey: white, blue, orange, green",
          [alone(b, f"{M.COLOUR[f]} centre", f"points at {M.COLOUR[M.points_at(s, f)]}") for f, b in arms], 2)
    strip("others", "The red and yellow centre in colour, then the single corner in colour, all else grey",
          [alone("fixed", "red and yellow centre", "stuck together"), alone("single", "single corner", "white, blue, orange")], 2)
    strip("same-pair", "The white-green-red corner at home, and the same corner at another place, all else grey",
          [alone(WGR, "At home", WGR), alone(WGR, "Somewhere else", WGR, lying({WGR: YBO}))], 2)
    long, small = ((n, ps) for n, ps in (((0, 0, 1), YBR), ((1, 0, 0), "single")) for n, ps in [next((m, q) for _, m, q, b in M_tiles(s) if m == n and b == ps)])
    strip("tiles", "The solved cube with one long tile and one small tile outlined",
          [P(s, "L = long tile", "S = small tile", shadows=(), marks=[long, small], numbers=[(middle(*long), "L"), (middle(*small), "S")])], 1)
    strip("hold", "The solved cube in its hold: white on top, blue in front, orange on the right; the left face is red, the back green, the bottom yellow",
          [P(s, shadows=("back", "bottom", "left"))], 1)


def fig_free():
    """A side that an arm blocks, one that a pair blocks, a free one."""
    _, states, _ = M.shape_graph()
    seen = lambda st, b: sum(n in VIEW for _, n, _, c in M_tiles(st) if c == b)
    arm = next(st for st in states if M.blockers(st, "U") == ["arm-blue", YBO])     # an arm in the way is never alone
    pair = max((st for st in states if len(M.blockers(st, "U")) == 1 and M.blockers(st, "U")[0] in PAIRS), key=lambda st: seen(st, M.blockers(st, "U")[0]))
    strip("free", "Three cubes. The blue centre points up at white: white is blocked. A corner stands half in the white layer: blocked. Nothing crosses the edge of the white layer: free",
          [P(arm, "Blocked by a centre", "It points at white", pink=["arm-blue"], shadows=()),
           P(pair, "Blocked by a corner", "Half in the white layer", pink=M.blockers(pair, "U"), shadows=()),
           P(M.SOLVED, "Free", "Nothing crosses its edge", turn="U", shadows=())], 3)


def fig_moves():
    back = M.run("R")                                   # on this cube the green side is free
    assert "B" in M.free(back)
    for mv in M.MOVES:
        st = back if mv[0] == "B" else M.SOLVED
        sh = ("back",) if mv[0] == "B" else ()
        nm = "m-" + mv.replace("'", "-back")
        strip(nm, f"Before and after {mv.replace(chr(39), '&#39;')}", [P(st, "Before", turn=mv, shadows=sh), P(M.move(st, mv), "After", shadows=sh)], go=mv)


def fig_new_hold():
    """From the hold of step 1 to that of steps 2 and 3, and the one side that is new there."""
    strip("new-hold", "The same ready cube twice: white on top, blue in front, orange on the right; then the whole cube turned: orange on top, white in front, blue on the right. The single corner stays where it was",
          [P(M.SOLVED, "Step 1", "white on top", show=FRAME, shadows=(), pink=["single"]), P(M.SOLVED, "Now", "orange on top", show=FRAME, shadows=(), pink=["single"], hold="orange")], 2)
    st = M.run(M.from_hand("U2"))                       # here the green side is free
    for mv in ("L", "L'"):                          # not L2: "2" is explained once (Boaz, 1 January)
        k = dict(shadows=("left",), hold="orange")
        strip("m-" + mv.replace("'", "-back"), f"Before and after {mv.replace(chr(39), '&#39;')}, orange on top", [P(st, "Before", turn=mv, **k), P(M.move(st, M.from_hand(mv)), "After", **k)], go=mv)


MIXED = "U F R' F'"                                     # the mixed cube of the story and of the picture "Ready, not ready"


EVERY = ("back", "bottom", "left")


def middle(n, ps):
    """The middle of a tile, on its side."""
    return tuple(1.5 * n[i] if n[i] else sum(p[i] for p in ps) / len(ps) for i in range(3))


def goal_panel(step, **k):
    show = {1: FRAME, 2: FRAME + list(M.LAYER_ORDER), 3: None}[step]
    return P(M.SOLVED, show=show, **{"shadows": ("back",) if BW else EVERY, "hold": "white" if step == 1 else "orange", **k})


def fig_goals():
    strip("story", "Four cubes: mixed; every tile lies right, the corners grey; held with orange on top, the four corners of the bottom layer in colour; solved",
          [P(M.run(MIXED, lying({WGR: YBO, WGO: YBR, YGO: WBR})), "Mixed", "white on top", shadows=EVERY), goal_panel(1, title="After step 1", sub="ready, white on top"),
           goal_panel(2, title="After step 2", sub="the bottom layer, orange on top"), goal_panel(3, title="After step 3", sub="solved")], 2)
    strip("goal-1", "Goal of step 1: the centres and the single corner as on the solved cube, the other corners grey", [goal_panel(1)], 1)
    mixed = M.run(MIXED, lying({WGR: YBO, WGO: YBR, YGO: WBR}))
    extra = [(n, ps) for _, n, ps, b in M_tiles(mixed) if n in VIEW and len(ps) == 1 and b != "single"]
    orange = [(n, ps) for _, n, ps, b in M_tiles(mixed) if b == M.ARMS["R"] and n in VIEW and len(ps) == 2]
    way = {f: (tuple(1.5 * k for k in M.NORMAL[f])) for f in "UFR"}
    points = lambda st: [(add(way[f], M.NORMAL[M.points_at(st, f)], -.3), add(way[f], M.NORMAL[M.points_at(st, f)], 1.2)) for f in "UFR"]
    strip("ready", "Left a cube that is ready: the only small tiles on top, front and right are the single corner; the white centre points left, blue down, orange to the back. Right one that is not: two more small tiles, and the orange centre points up",
          [P(M.SOLVED, "Ready", "3 small tiles, arrows right", show=FRAME, shadows=(), pink=["single"], arrows=points(M.SOLVED)),
           P(mixed, "Not ready", "1, 2, 3 are wrong", show=FRAME, shadows=(), marks=extra, arrows=points(mixed)[2:],
             numbers=[(middle(*extra[0]), "1"), (middle(*extra[1]), "2"), (add(middle(*orange[0]), (0, -1, 0), .75), "3")])], 2)
    strip("goal-2", "Goal of step 2: the four corners with red are home in the bottom layer, the three corners on top grey", [goal_panel(2, pink=list(M.LAYER_ORDER))], 1)
    strip("goal-3", f"Goal of step 3: the solved cube, orange on top; the {WGO} corner is {AT[WGO]}", [goal_panel(3, pink=[WGO])], 1)


def fig_parts():
    """Step 1 by parts: white, blue, orange, and the cubes with a sequence that goes straight to ready."""
    arm = lambda st, f: (add(tuple(1.5 * k for k in M.NORMAL[f]), M.NORMAL[M.points_at(st, f)], -.3), add(tuple(1.5 * k for k in M.NORMAL[f]), M.NORMAL[M.points_at(st, f)], 1.2))
    states = M.shape_graph()[1]
    far = {f: next(st for st in states if all(M.points_at(st, g) == M.points_at(M.SOLVED, g) for g in "UFR"[:k]) and M.points_at(st, f) != M.points_at(M.SOLVED, f) and f in M.free(st)) for k, f in enumerate("UFR")}
    way = {"U": "left", "F": "down", "R": "to the back"}
    for k, f in enumerate("UFR"):
        now = far[f]
        turn = next(q for q in ("", "'", "2") if M.points_at(M.move(now, f + q), f) == M.points_at(M.SOLVED, f))
        strip(f"part-{k + 1}", f"The {M.COLOUR[f]} centre, first another way, then {way[f]}", [
            P(now, "Not yet", f"{M.COLOUR[f]} points another way", show=FRAME, shadows=(), arrows=[arm(now, g) for g in "UFR"[:k + 1]]),
            P(M.move(now, f + turn), "Good", f"{M.COLOUR[f]} points {way[f]}", show=FRAME, shadows=(), arrows=[arm(M.move(now, f + turn), g) for g in "UFR"[:k + 1]])], 2)
    for part, seqs in M.PARTS.items():
        strip(f"part-{part}", "; ".join(f"{k}: {q.replace(chr(39), '&#39;')}" for k, q in enumerate(seqs, 1)),
              [P(M.part_start(q), str(k), q, show=FRAME, shadows=(), pink=["single"]) for k, q in enumerate(seqs, 1)], 3 if len(seqs) < 9 else 5)


def fig_sheet():
    """The cubes of step 1 that need moves, one by one, for the cheat sheet (its moves stand under them in the HTML)."""
    for part, seqs in M.PARTS.items():
        for k, q in enumerate(seqs, 1):
            strip(("bw-" if BW else "") + f"s-{part}-{k}", f"The cube before {q.replace(chr(39), '&#39;')}", [P(M.part_start(q), show=FRAME, shadows=(), pink=["single"], small=True)], 1, tight=True)


def way_of(name):
    """The places a sequence sends round, in order, with an arrow from each to the next."""
    rounds = next(c for _, s, c in M.CHECKS if s == M.from_hand(M.LAYER[name]))
    return [(a, b) for c in (rounds if isinstance(rounds, list) else [rounds]) for a, b in zip(c, c[1:] + c[:1])]


def fig_rounds():
    """What the loop and the top circle do, each in one picture."""
    for nm, say in (("loop", "The loop: arrows from bottom front left to top front left, to bottom back right, to top back right, to top back left, and back to bottom front left. Bottom front right and bottom back left stay grey: they are not in it"), ("top", "The top circle: arrows from top front left to top back right, to top back left, and back to top front left")):
        ps = [x for x, _ in way_of(nm)]
        strip(("bw-" if BW else "") + nm, say, [P(M.SOLVED, show=FRAME + ps, ways=way_of(nm), pink=ps, shadows=EVERY if nm == "loop" else LEFT_BACK if BW else (), hold="orange")], 1)


def fig_turn_the_cube(pair):
    """The corner lies where the loop doesn't come: the whole cube back to white on top, the loop twice, orange on top again."""
    st = [lying({pair: WBR})]
    for _ in range(2):
        st.append(M.run(M.LAYER["loop"], st[-1]))       # held with white on top, its letters are the model's own
    at = [where(x, pair) for x in st]
    k = dict(pink=[pair], show=FRAME + [pair], shadows=LEFT_BACK)
    loop = M.LAYER["loop"]
    say = [f"{AT[at[0]]}, orange on top", *(f"{AT_WHITE[x]}, white on top" for x in at), f"{AT[at[2]]}, orange on top"]
    does = ["x y", loop, loop, "y' x'"]
    strip("into-loop", (f"The {pair} corner. Before: {say[0]}. " + " ".join(f"Do {m}. After: {s}." for m, s in zip(does, say[1:]))).replace("'", "&#39;"),
          [P(st[0], "Before: " + AT[at[0]], "orange on top, not in the loop", hold="orange", whole=1, **k),
           *(P(st[i], "After: " + AT_WHITE[at[i]], "white on top", cyan=[at[i + 1]], ways=[(at[i], at[i + 1])], **k) for i in (0, 1)),
           P(st[2], "After: " + AT_WHITE[at[2]], "white on top", whole=-1, **k),
           P(st[2], "After: " + AT[at[2]], "orange on top, in the loop", hold="orange", **k)],
          go=["x y|the whole cube", loop, loop, "y' x'|the whole cube"])


# Steps 2.1 to 2.4: the corner, what carries it round, where it stops, what brings it home from there.
GO_HOME = {1: (YGR, "loop", WGO, "back"), 2: (WBR, "loop", WGR, "front"), 3: (YBR, "loop", YBR, None), 4: (WGR, "top", YGO, "swap"), 5: (WGO, "top", WGO, None)}      # 5: step 3


def now(step):
    """Every "Now the corner is ..." of a step, in order: (picture, place, sequence, next place). The reader starts at the one where his corner is
    (Boaz, 31 December: not "before" and "after", but where it is now, what to do, where it is then). The last one is home: no sequence."""
    pair, nm, goal, last = GO_HOME[step]
    goes = dict(way_of(nm))
    at = [goes[goal]]
    while at[-1] != goal:
        at.append(goes[at[-1]])
    rows = [(x, nm, y) for x, y in zip(at, at[1:])] + ([(goal, last, pair)] if last else [])
    return [(f"now-{step}-{i}", *row) for i, row in enumerate(rows, 1)] + [(f"p{step}-goal" if step < 5 else "goal-3", pair, None, None)]


def fig_now():
    k = dict(show=FRAME + [YGR], pink=[YGR], shadows=LEFT_BACK, hold="orange")
    strip("sub-goals-1", f"The three goals of step 2.1: the {YGR} corner is in the loop, at one of the five places with a blue outline; then it is {AT[WGO]}, the temporary destination; then it is home, {AT[YGR]}",
          [P(M.SOLVED, "Sub-goal 1: in the loop", "at one of these five places", cyan=[x for x, _ in way_of("loop")], shadows=LEFT_BACK, hold="orange", show=FRAME),
           P(lying({YGR: WGO}), "Sub-goal 2", "temporary: " + AT[WGO], **k),
           P(M.SOLVED, "Main goal", "home: " + AT[YGR], **k)], 3)
    k = dict(show=FRAME + [WBR, YGR], pink=[WBR], shadows=LEFT_BACK, hold="orange")
    strip("sub-goals-2", f"The two goals of step 2.2: the {WBR} corner is {AT[WGR]}, the temporary destination; then it is home, {AT[WBR]}",
          [P(lying({YGR: YGR, WBR: WGR}), "Sub-goal", "temporary: " + AT[WGR], **k), P(M.SOLVED, "Main goal", "home: " + AT[WBR], **k)], 2)
    st, k = [lying({YGR: YGR, WBR: WGR}), M.SOLVED], {**k, "hold": "blue"}      # home with the loop: the whole cube turned so that its home is in the loop
    strip("loop-home", f"The {WBR} corner. Before: {AT[WGR]}, orange on top. Do y&#39; x&#39;. After: {AT_BLUE[WGR]}, blue on top. "
          f"Do {M.LAYER['loop']}. After: {AT_BLUE[WBR]}, blue on top. Do x y. After: {AT[WBR]}, orange on top.".replace("'", "&#39;"),
          [P(st[0], "Before: " + AT[WGR], "orange on top", whole=-1, **{**k, "hold": "orange"}),
           P(st[0], "After: " + AT_BLUE[WGR], "blue on top", cyan=[WBR], ways=[(WGR, WBR)], **k),
           P(st[1], "After: " + AT_BLUE[WBR], "blue on top", whole=1, **k),
           P(st[1], "After: " + AT[WBR], "orange on top, home", **{**k, "hold": "orange"})],
          go=["y' x'|the whole cube", M.LAYER["loop"], "x y|the whole cube"])
    home = [YGR, WBR, YBR]
    k = dict(show=FRAME + [WGR, *home], pink=[WGR], shadows=LEFT_BACK, hold="orange")
    strip("sub-goals-4", f"The two goals of step 2.4: the {WGR} corner is {AT[YGO]}, the temporary destination; then it is home, {AT[WGR]}",
          [P(lying({**{b: b for b in home}, WGR: YGO}), "Sub-goal", "temporary: " + AT[YGO], **k), P(M.SOLVED, "Main goal", "home: " + AT[WGR], **k)], 2)
    for step, (pair, *_) in GO_HOME.items():
        home = [GO_HOME[k][0] for k in range(1, step)]
        for name, x, nm, y in now(step)[:-1]:
            strip(name, f"Orange on top, before {M.LAYER[nm].replace(chr(39), '&#39;')}: the {pair} corner goes from {AT[x]} to {AT[y]}",
                  [P(lying({**{b: b for b in home}, pair: x}), show=FRAME + [pair, *home] if step < 5 else None, pink=[pair], cyan=[y], ways=[(x, y)], shadows=LEFT_BACK, hold="orange")], 1)

def fig_layer():
    """Steps 2 and 3: the loop, the parts of the bottom layer, the top."""
    a, b, c, d = M.LAYER_ORDER
    fig_rounds()
    home = []
    for k, pair in enumerate(M.LAYER_ORDER, 1):
        home.append(pair)
        strip(f"p{k}-goal", f"The {pair} corner is home, {AT[pair]}" + (", with those before it" if k > 1 else ""),
              [P(M.SOLVED, show=FRAME + home, pink=[pair], shadows=EVERY, hold="orange")], 1)
    L = M.LAYER
    fig_turn_the_cube(a)
    fig_now()


def fig_turns():
    """Every sequence turn by turn, one pair outlined."""
    for nm, pair, at in (("loop", WGR, WGR), ("back", YGR, WGO), ("front", WBR, WGR), ("top", WGO, YGO), ("swap", WGR, YGO)):
        t = M.LAYER[nm].split()
        h = 6 if len(t) > 8 else 9
        k = dict(pink=[pair], show=FRAME + [pair])
        mid = series(f"t-{nm}-a", lying({pair: at}), " ".join(t[:h]), last=len(t) <= h, what=f"The {pair} corner is outlined", **k)
        if len(t) > h:
            series(f"t-{nm}-b", mid, " ".join(t[h:]), first=h + 1, what=f"The {pair} corner is outlined", **k)


def fig_home():
    """Where a corner belongs: where the centres of its three colours meet."""
    strip("where-home", "The white-blue-red corner on top at the front left; then at home, where the white, the blue and the red centre meet",
          [P(lying({WBR: WGO}), "Where does it go?", "the white-blue-red corner", show=FRAME + [WBR], pink=[WBR], shadows=("left", "bottom"), hold="orange"),
           P(M.SOLVED, "Here", "white, blue and red meet", show=FRAME + [WBR], pink=[WBR], shadows=("left", "bottom"), hold="orange")], 2)


def fig_bw():
    """The pictures of the black-and-white cheat sheet."""
    global BW
    BW = True
    fig_rounds()
    strip("bw-goal-1", "The goal of step 1: every tile lies as on the solved cube; the centres and the single corner have letters, the other corners are grey", [goal_panel(1)], 1)
    fig_sheet()
    for step in range(1, 5):                            # step 2: the last move of each corner, to its home
        pair = GO_HOME[step][0]
        _, x, nm, y = now(step)[-2]
        strip(f"bw-home-{step}", f"Orange on top, before {M.LAYER[nm].replace(chr(39), '&#39;')}: the {pair} corner goes from {AT[x]} to {AT[y]}",
              [P(lying({**{GO_HOME[k][0]: GO_HOME[k][0] for k in range(1, step)}, pair: x}), show=FRAME + [GO_HOME[k][0] for k in range(1, step + 1)], pink=[pair], cyan=[y], ways=[(x, y)], shadows=LEFT_BACK, hold="orange")], 1)
    BW = False


def fig_jaap():
    home = []
    for pair, rows in M.JAAP.items():
        for at, seq in rows.items():
            case(f"a-{NUMBER[pair]}-{NUMBER[at]}", {**{b: b for b in home}, pair: at}, M.to_hand(seq), [pair], home)
        for (p, at), seq in M.JAAP_FIRST.items():
            if p == pair:
                case(f"a-{NUMBER[pair]}-{NUMBER[at]}", {**{b: b for b in home}, pair: at}, M.to_hand(seq), [pair], home)
        home.append(pair)
        strip(f"a-goal-{NUMBER[pair]}", f"The {pair} corner is home" + (", and " + str(len(home) - 1) + " before it" if len(home) > 1 else ""),
              [P(M.SOLVED, show=None if len(home) == 5 else FRAME + home, pink=[pair], shadows=EVERY, hold="orange")], 1)


def fig_icon():
    sh = Sheet()
    p = P(M.SOLVED, shadows=())
    for n in VIEW:
        u = next(a for a in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if not any(x and y for x, y in zip(a, n)))
        v = cross(n, u)
        sh.poly([add(add(tuple(1.5 * k for k in n), u, a), v, b) for a, b in ((-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5))], 32, 32, 10.5, 'fill="#1d1d20"')
        for c, m, ps, _ in p.tiles:
            if m == n:
                sh.poly(ring(ps, n, .08), 32, 32, 10.5, f'fill="{HEX[c]}"')
    with open(os.path.join(OUT, "icon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Bandaged 3x3 with 2x1 tiles">\n' + "\n".join(sh.p) + "\n</svg>\n")
    DRAWN.add("icon.svg")


def draw_all():
    """All groups side by side, into OUT."""
    os.makedirs(OUT, exist_ok=True)
    with concurrent.futures.ProcessPoolExecutor() as pool:
        for names in pool.map(drawn, (fig_layer, fig_turns, fig_new_hold, fig_jaap, fig_goals, fig_puzzle, fig_free, fig_moves, fig_home, fig_parts, fig_sheet, fig_icon, fig_bw)):
            DRAWN.update(names)


if __name__ == "__main__":
    draw_all()
    if len(sys.argv) == 1:
        for old in {x for x in os.listdir(OUT) if x.endswith(".svg")} - DRAWN:
            os.remove(os.path.join(OUT, old))
            print("gone: img/" + old)
    print(f"wrote {len(DRAWN)} pictures")
