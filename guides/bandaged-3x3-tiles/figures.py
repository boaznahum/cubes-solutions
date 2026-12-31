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
NUMBER = {b: k + 1 for k, b in enumerate((WGR, WGO, WBR, YBR, YBO, YGO, YGR))}

add = lambda a, b, k=1: tuple(x + k * y for x, y in zip(a, b))
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
flat = lambda v, s: ((v[0] - v[2]) * C30 * s, ((v[0] + v[2]) * .5 - v[1]) * s)


class P:
    """One panel. st: the cube. show: the blocks in colour (None: all). shadows: hidden faces. turn: the turn to do now, as an arrow.
    pink: blocks outlined. cyan: pair places outlined. ways: [(pair place, pair place)] arrows. numbers: {place name: text} or a list
    of (outward side, place, text). places: pair places that get their number, beside the arrows. title: above the cube; marks: tiles outlined, [(side, places)]; arrows: [(point, point)], straight; mono: a title in the letters of a sequence; sub: a small line under it."""

    def __init__(self, st, title="", sub="", show=None, shadows=("back",), turn="", pink=(), cyan=(), ways=(), numbers=(), mono=False, marks=(), arrows=(), places=()):
        self.__dict__.update({k: v for k, v in locals().items() if k != "self"})
        self.tiles = [(c, n, ps, M.BLOCK_OF[homes[0]]) for (c, n, ps), (_, homes) in zip(M.tiles(st), M.TILES)]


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
    ps = set(M.BLOCKS[place])
    seen = [(len(q), -k, n, d, q) for k, (n, d) in enumerate(faces(p)[::-1]) for _, m, q, _ in p.tiles if m == n and set(q) <= ps]
    assert seen, (place, "can't be seen")
    _, _, n, d, q = max(seen)
    mid = tuple(sum(x) / len(q) for x in zip(*q))
    ax = next(i for i in range(3) if n[i])
    return tuple(n[i] * (1.5 + d) if i == ax else mid[i] for i in range(3)), n


def number_spot(p, place):
    """Where the number of a pair place stands, clear of the arrows: on the pair's other long tile, else on the end of the tile away from the arrow."""
    best, n = spot(p, place)
    ps = set(M.BLOCKS[place])
    middles = []
    for m, d in faces(p)[::-1]:
        ax = next(i for i in range(3) if m[i])
        for _, k, q, _ in p.tiles:
            if k == m and len(q) == 2 and set(q) <= ps:
                middles.append((tuple(m[i] * (1.5 + d) if i == ax else (q[0][i] + q[1][i]) / 2 for i in range(3)), q))
    if not any(place in w for w in p.ways):
        return best
    for mid, _ in middles:
        if mid != best:
            return mid
    q = next(q for mid, q in middles if mid == best)
    along = tuple((b - a) / 2 for a, b in zip(*q))
    ends = [flat(spot(p, o)[0], 1) for w in p.ways if place in w for o in w if o != place]
    far = lambda x: min(math.dist(flat(x, 1), e) for e in ends)
    return max((add(best, along, .95), add(best, along, -.95)), key=far)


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
                sh.p.append(f'<text x="{ox + x:.1f}" y="{oy + y + .16 * s:.1f}" font-size="{.46 * s:.0f}" font-weight="700" fill="#000000" text-anchor="middle">{LETTER[now]}</text>')


def colour_of(p, colour, block):
    return colour if p.show is None or block in p.show else "grey"


def cube(sh, p, ox, oy, s):
    """The cube itself; real3d_guide.py puts the realistic one here."""
    for n in VIEW:
        flat_side(sh, p, n, 0, ox, oy, s)


def draw(sh, p, ox, oy, s):
    for h in p.shadows:
        flat_side(sh, p, HIDDEN[h], OUT_BY, ox, oy, s)
    cube(sh, p, ox, oy, s)
    cyan = [set(M.BLOCKS[b]) for b in p.cyan]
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
        assert d == 0 or "back" in p.shadows, "the back turns and isn't drawn"
        up = (0, 0, -1) if n[1] else (0, 1, 0)
        side = cross(n, up)                             # clockwise from outside: from up towards -side
        half, sign = (95 if "2" in p.turn else 52), (-1 if "'" in p.turn else 1)
        at = lambda a: tuple(n[i] * (1.5 + d) + 1.02 * (up[i] * math.cos(a) - side[i] * math.sin(a)) for i in range(3))
        pts = [flat(at(math.radians(sign * (-half + 2 * half * k / 30))), s) for k in range(31)]
        sh.purple([(ox + x, oy + y) for x, y in pts], .2 * s)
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
    for q in p.places:
        x, y = flat(number_spot(p, q), s)
        sh.p.append(f'<circle cx="{ox + x:.1f}" cy="{oy + y:.1f}" r="{.29 * s:.1f}" fill="{WHITE}" stroke="#1f1f1c" stroke-width="1.5"/>')
        sh.p.append(f'<text x="{ox + x:.1f}" y="{oy + y + .14 * s:.1f}" font-size="{.4 * s:.0f}" font-weight="700" fill="#1f1f1c" text-anchor="middle">{NUMBER[q]}</text>')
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


def strip(name, label, panels, cols=2, go=None, big=38):
    """Write NAME.svg and NAME-wide.svg. go: the moves between two panels, drawn at an arrow from the one to the other.
    big: how large a cube is at most on a phone. The words stand above the cube, or, beside a back that floats high, in the empty corner."""
    if len(sys.argv) > 1 and not any(a in name for a in sys.argv[1:]):
        return
    rs = [reach(p.shadows) for p in panels]
    words = 26 * any(p.title for p in panels) + 19 * any(p.sub for p in panels)
    for wide in (False, True)[:1 if BW else 2]:
        n = min(cols, len(panels)) if wide else 1
        rows = [range(k, min(k + n, len(panels))) for k in range(0, len(panels), n)]
        broad = max(r[0] + r[1] for r in rs)            # the widest panel sets the size of all cubes
        s = min(34, (820 / n - 16 - (100 if go else 0)) / broad) if wide else min(big, 324 / broad)
        cw, gap = broad * s + 16, (112 if wide else 74) if go else 0
        w = n * cw + (n - 1) * gap if wide else 340
        sh, y = Sheet(), 0
        for row in rows:
            up, down = (max(rs[k][i] for k in row) * s for i in (2, 3))
            corner = all(r[2] > 3 and r[0] < r[1] for r in (rs[k] for k in row))
            head = 8 + (max(0, words - 1.6 * s + 4) if corner else words)
            for k in row:
                p, r = panels[k], rs[k]
                x = (k % n) * (cw + gap) + (w - cw) / 2 * (not wide)
                mid = x + cw / 2
                tx = mid + (r[0] - r[1]) * s / 2 - .9 * s * corner              # the middle of the words
                tx = max(tx, x + 4 + max(.31 * 18 * len(p.title), .26 * 14 * len(p.sub)))      # not over the left edge
                ox, oy = mid + (r[0] - r[1]) * s / 2, y + head + up
                if p.title:
                    sh.text(tx, y + 22, p.title, 18, True, "ink mono" if p.mono else "ink")
                if p.sub:
                    sh.text(tx, y + 41, p.sub, 14, cls="muted")
                draw(sh, p, ox, oy, s)
                if go and k:
                    ls = lines_of(go)
                    if wide:
                        cx = x - gap / 2
                        for i, l in enumerate(ls):
                            sh.text(cx, oy - 18 - 23 * (len(ls) - 1 - i), l, 18, True, "ink mono")
                        sh.go(cx - 30, oy, cx + 30, oy)
                    else:
                        cy = y - gap + 8
                        sh.go(56, cy, 56, cy + 54)
                        for i, l in enumerate(ls):
                            sh.text(82, cy + 33 + 23 * (i - (len(ls) - 1) / 2), l, 18, True, "ink mono", "start")
            h = y + head + up + down + 12
            y = h + (0 if wide else gap)
        sh.save(name + ("-wide" if wide else "") + ".svg", w, h, label)


# ---- the cubes that are drawn ------------------------------------------------------------------------------------------
def _mixed():
    """Every exchange of the pairs in the solved shape, made only as far as somebody asks."""
    seen, made = {M.order(M.SOLVED)}, [dict(M.SOLVED)]
    for st in made:
        yield st
        for c in ("white-green", "yellow", "last", "white-green back", "yellow back", "last back"):
            new = M.run(M.CIRCLES[c], st)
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


def case(name, want, seq, pairs, colour=(), back=False):
    """Before -> after of pairs that go to another place. want: where the pairs lie; pairs: the ones that go; colour: others in colour."""
    st0 = lying(want)
    st1 = M.run(seq, st0)
    ways = [(where(st0, p), where(st1, p)) for p in pairs]
    show = FRAME + list(pairs) + list(colour)
    sh = LEFT_BACK                                      # "add the shadow of the left, I can find it easily" (Boaz, 31 December)
    say = ", ".join(f"the {p} pair goes from the place {a} to the place {b}" for p, (a, b) in zip(pairs, ways))
    strip(name, f"Before and after {seq.replace(chr(39), '&#39;')}: {say}",
          [P(st0, "Before", show=show, shadows=sh, pink=pairs, cyan=[b for _, b in ways], ways=ways, places=list(dict.fromkeys(q for w in ways for q in w))),
           P(st1, "After", show=show, shadows=sh, pink=pairs, places=[b for _, b in ways])], go=seq)


def series(name, st, seq, pink=(), show=None, cols=3, first=1, last=True, what=""):
    """The cube before each turn, with the arrow of that turn; at the end the cube after the last one."""
    out, k = [], first
    for i, mv in enumerate(seq.split() + ([""] if last else [])):
        hidden = {"back"}
        seen = {n for _, n, _, b in M_tiles(st) if b in pink}
        if pink and not seen & set(VIEW + [HIDDEN["back"]]):
            hidden |= {h for h, n in HIDDEN.items() if n in seen}
        out.append(P(st, f"{k}. {mv}" if mv else "After", show=show, shadows=tuple(sorted(hidden)), turn=mv, pink=pink, mono=bool(mv)))
        st, k = (M.move(st, mv) if mv else st), k + 1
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
    strip("pair", "One pair in colour and outlined, its corner marked C and its edge marked E; then the same pair after a turn of the right side: corner and edge are still together",
          [P(s, "A pair", "C = corner, E = edge", show=[YBO], shadows=("bottom",), pink=[YBO], numbers=ends([(1, -1, 1.5), (1.5, -1, 1)], [(1, 0, 1.5), (1.5, 0, 1)])),
           P(M.move(s, "R"), "After the turn R", "still together", show=[YBO], shadows=(), pink=[YBO], numbers=ends([(1, 1.5, 1), (1.5, 1, 1)], [(1, 1.5, 0), (1.5, 1, 0)]))], 2)
    for name, of in (("pairs-white", (WGR, WGO, WBR)), ("pairs-yellow", (YBR, YBO, YGO, YGR))):
        strip(name, "One pair on each cube, all else grey: " + ", ".join(of), [alone(b, b, "pair") for b in of], 2)
    arms = [(f, M.ARMS[f]) for f in "UFRB"]
    strip("arms", "One arm on each cube, all else grey: white, blue, orange, green",
          [alone(b, f"{M.COLOUR[f]} arm", f"points at {M.COLOUR[M.points_at(s, f)]}") for f, b in arms], 2)
    strip("others", "The fixed block in colour, then the single corner in colour, all else grey",
          [alone("fixed", "fixed block", "red and yellow"), alone("single", "single corner", "white, blue, orange")], 2)
    strip("same-pair", "The white-green-red pair at home, and the same pair at another place, all else grey",
          [alone(WGR, "At home", WGR), alone(WGR, "Somewhere else", WGR, lying({WGR: YBO}))], 2)
    long, small = ((n, ps) for n, ps in (((0, 0, 1), YBR), ((1, 0, 0), "single")) for n, ps in [next((m, q) for _, m, q, b in M_tiles(s) if m == n and b == ps)])
    strip("tiles", "The solved cube with one long tile and one small tile outlined",
          [P(s, "L = long tile, S = small tile", shadows=(), marks=[long, small], numbers=[(middle(*long), "L"), (middle(*small), "S")])], 1)
    strip("hold", "The solved cube in its hold: white on top, blue in front, orange on the right; the left side is red, the back green, the bottom yellow",
          [P(s, shadows=("back", "bottom", "left"))], 1)


def fig_free():
    """A side that an arm blocks, one that a pair blocks, a free one."""
    _, states, _ = M.shape_graph()
    seen = lambda st, b: sum(n in VIEW for _, n, _, c in M_tiles(st) if c == b)
    arm = next(st for st in states if M.blockers(st, "U") == ["arm-blue", YBO])     # an arm in the way is never alone
    pair = max((st for st in states if len(M.blockers(st, "U")) == 1 and M.blockers(st, "U")[0] in PAIRS), key=lambda st: seen(st, M.blockers(st, "U")[0]))
    strip("free", "Three cubes. An arm points up at white: white is blocked. A pair stands half in the white layer: blocked. Nothing crosses the edge of the white layer: free",
          [P(arm, "Blocked by an arm", "It points at white", pink=["arm-blue"], shadows=()),
           P(pair, "Blocked by a pair", "Half in the white layer", pink=M.blockers(pair, "U"), shadows=()),
           P(M.SOLVED, "Free", "Nothing crosses its edge", turn="U", shadows=())], 3)


def fig_moves():
    back = M.run("R")                                   # on this cube the green side is free
    assert "B" in M.free(back)
    for mv in M.MOVES:
        st = back if mv[0] == "B" else M.SOLVED
        sh = ("back",) if mv[0] == "B" else ()
        nm = "m-" + mv.replace("'", "-back")
        strip(nm, f"Before and after {mv.replace(chr(39), '&#39;')}", [P(st, "Before", turn=mv, shadows=sh), P(M.move(st, mv), "After", shadows=sh)], go=mv)


MIXED = "U F R' F'"                                     # the mixed cube of the story and of the picture "Ready, not ready"


EVERY = ("back", "bottom", "left")


def middle(n, ps):
    """The middle of a tile, on its side."""
    return tuple(1.5 * n[i] if n[i] else sum(p[i] for p in ps) / len(ps) for i in range(3))


def goal_panel(step, **k):
    show = {1: FRAME, 2: FRAME + [WGR, WGO], 3: FRAME + [WGR, WGO, YGO, YBR], 4: None}[step]
    return P(M.SOLVED, show=show, **{"shadows": ("back",) if BW else EVERY, **k})


def fig_goals():
    strip("story", "Five cubes: mixed; every tile lies right, the pairs grey; the two white-green pairs in colour; two yellow pairs too; solved",
          [P(M.run(MIXED, lying({WGR: YBO, WGO: YBR, YGO: WBR})), "Mixed", shadows=EVERY), goal_panel(1, title="After step 1", sub="the shape"),
           goal_panel(2, title="After step 2", sub="two white-green pairs"), goal_panel(3, title="After step 3", sub="two yellow pairs"),
           goal_panel(4, title="After step 4", sub="solved")], 3)
    strip("goal-1", "Goal of step 1: the arms, the fixed block and the single corner as on the solved cube, the pairs grey", [goal_panel(1)], 1)
    mixed = M.run(MIXED, lying({WGR: YBO, WGO: YBR, YGO: WBR}))
    extra = [(n, ps) for _, n, ps, b in M_tiles(mixed) if n in VIEW and len(ps) == 1 and b != "single"]
    orange = [(n, ps) for _, n, ps, b in M_tiles(mixed) if b == M.ARMS["R"] and n in VIEW and len(ps) == 2]
    way = {f: (tuple(1.5 * k for k in M.NORMAL[f])) for f in "UFR"}
    points = lambda st: [(add(way[f], M.NORMAL[M.points_at(st, f)], -.3), add(way[f], M.NORMAL[M.points_at(st, f)], 1.2)) for f in "UFR"]
    strip("ready", "Left a cube that is ready: the only small tiles on top, front and right are the single corner; the white arm points left, blue down, orange to the back. Right one that is not: two more small tiles, and the orange arm points up",
          [P(M.SOLVED, "Ready", "3 small tiles, arrows right", show=FRAME, shadows=(), pink=["single"], arrows=points(M.SOLVED)),
           P(mixed, "Not ready", "1, 2, 3 are wrong", show=FRAME, shadows=(), marks=extra, arrows=points(mixed)[2:],
             numbers=[(middle(*extra[0]), "1"), (middle(*extra[1]), "2"), (add(middle(*orange[0]), (0, -1, 0), .75), "3")])], 2)
    strip("goal-2", "Goal of step 2: the white-green-red and the white-green-orange pair are home, the other pairs grey", [goal_panel(2, pink=[WGR, WGO])], 1)
    strip("goal-3", "Goal of step 3: the yellow-green-orange and the yellow-blue-red pair are home too, three pairs grey", [goal_panel(3, pink=[YGO, YBR])], 1)
    strip("goal-4", "Goal of step 4: the solved cube", [goal_panel(4)], 1)


def fig_parts():
    """Step 1 by parts: white, blue, orange, and the cubes with a sequence that goes straight to ready."""
    arm = lambda st, f: (add(tuple(1.5 * k for k in M.NORMAL[f]), M.NORMAL[M.points_at(st, f)], -.3), add(tuple(1.5 * k for k in M.NORMAL[f]), M.NORMAL[M.points_at(st, f)], 1.2))
    states = M.shape_graph()[1]
    far = {f: next(st for st in states if all(M.points_at(st, g) == M.points_at(M.SOLVED, g) for g in "UFR"[:k]) and M.points_at(st, f) != M.points_at(M.SOLVED, f) and f in M.free(st)) for k, f in enumerate("UFR")}
    way = {"U": "left", "F": "down", "R": "to the back"}
    for k, f in enumerate("UFR"):
        now = far[f]
        turn = next(q for q in ("", "'", "2") if M.points_at(M.move(now, f + q), f) == M.points_at(M.SOLVED, f))
        strip(f"part-{k + 1}", f"The long {M.COLOUR[f]} tile, first another way, then {way[f]}", [
            P(now, "Not yet", f"{M.COLOUR[f]} points another way", show=FRAME, shadows=(), arrows=[arm(now, g) for g in "UFR"[:k + 1]]),
            P(M.move(now, f + turn), "Good", f"{M.COLOUR[f]} points {way[f]}", show=FRAME, shadows=(), arrows=[arm(M.move(now, f + turn), g) for g in "UFR"[:k + 1]])], 2)
    for part, seqs in M.PARTS.items():
        strip(f"part-{part}", "; ".join(f"{k}: {q.replace(chr(39), '&#39;')}" for k, q in enumerate(seqs, 1)),
              [P(M.part_start(q), str(k), q, show=FRAME, shadows=(), pink=["single"]) for k, q in enumerate(seqs, 1)], 3)


ROUND = {"white-green": (YGR, WGO, WGR), "yellow": (YBR, YGO, YBO), "last": (YGR, YBO, WBR)}


def fig_round():
    """Each circle in one picture: which pair goes where."""
    back = {} if BW else {c + "-back": (a, d, b) for c, (a, b, d) in ROUND.items()}
    for c, ps in {**ROUND, **back}.items():
        done = M.run(M.CIRCLES[c.replace("-back", " back")])
        assert all(where(done, ps[i]) == ps[(i + 1) % 3] for i in range(3)), c
        strip(("bw-" if BW else "") + "round-" + c, f"The circle: the pair at {ps[0]} goes to {ps[1]}, that one to {ps[2]}, that one to {ps[0]}",
              [P(M.SOLVED, show=FRAME + list(ps), ways=[(ps[i], ps[(i + 1) % 3]) for i in range(3)], pink=ps, places=() if BW else ps, shadows=("back",) if YGR in ps else ())], 1)


def fig_circles():
    six = lying({})
    strip_six = lambda n, seq: series(n, six, seq, show=FRAME, cols=3)
    strip_six("six", M.SIX)
    swaps = [(WGR, YGR), (YGR, WGR), (YBR, YBO), (YBO, YBR)]
    for nm, seq in (("six-does", M.SIX), ("six-back-does", M.SIX_BACK)):
        end = M.run(seq)
        assert all(where(end, a) == b for a, b in swaps)
        k = dict(show=FRAME + [WGR, YGR, YBR, YBO], shadows=("back",))
        strip(nm, f"Before and after {seq.replace(chr(39), '&#39;')}: the pairs at the places 1 and 7 change places, and so do those at 4 and 5; the blue and the green middle tile are turned away",
              [P(M.SOLVED, "Before", "ready", ways=swaps, places=[WGR, YGR, YBR, YBO], pink=[WGR, YGR, YBR, YBO], **k), P(end, "After", "not ready: blue, green", cyan=[], pink=[M.ARMS["F"], M.ARMS["B"]], **k)], go=seq)
    strip_six("six-back", M.SIX_BACK)
    follow = {"white-green": (WGR, YGR), "white-green back": (WGR, WGR), "yellow": (YGO, YBO), "yellow back": (YGO, YGO), "last": (WGO, WBR), "last back": (WGO, YBO)}
    for c, seq in M.CIRCLES.items():
        pair, at = follow[c]
        nm = "c-" + c.replace(" ", "-")
        t = seq.split()
        h = 6 if len(t) == 12 else 5
        mid = series(nm + "-a", lying({pair: at}), " ".join(t[:h]), pink=[pair], show=FRAME + [pair], last=False, what=f"The {pair} pair is outlined")
        series(nm + "-b", mid, " ".join(t[h:]), pink=[pair], show=FRAME + [pair], first=h + 1, what=f"The {pair} pair is outlined")
    fig_round()


def fig_places():
    strip(("bw-" if BW else "") + "places", "The solved cube with the numbers of the seven pairs' places; 7 is seen only on the back", [P(M.SOLVED, numbers={b: str(k) for b, k in NUMBER.items()})], 1)


def fig_bw():
    """The pictures of the black-and-white cheat sheet."""
    global BW
    BW = True
    fig_places()
    fig_round()
    strip("bw-goal-1", "The goal of step 1: every tile lies as on the solved cube; the arms, the fixed block and the single corner have letters, the pairs are grey", [goal_panel(1)], 1)
    BW = False


# The rows of the page: (name of the picture, where the pairs lie, circle, the pairs that go, others in colour)
CASES = {
    "2a": [("gate", {WGR: YGR}, "white-green", [WGR], []), ("home", {WGR: WGR}, "white-green back", [WGR], []), ("ybo", {WGR: YBO}, "last back", [WGR], []),
           ("wbr", {WGR: WBR}, "last", [WGR], []), ("ybr", {WGR: YBR}, "yellow back", [WGR], []), ("ygo", {WGR: YGO}, "yellow", [WGR], [])],
    "2b": [("ybo", {WGR: WGO, WGO: YBO}, "last back", [WGO], [WGR]), ("wbr", {WGR: WGO, WGO: WBR}, "last", [WGO], [WGR]),
           ("ybr", {WGR: WGO, WGO: YBR}, "yellow back", [WGO], [WGR]), ("ygo", {WGR: WGO, WGO: YGO}, "yellow", [WGO], [WGR])],
    "2c": [("both", {WGR: WGO, WGO: YGR}, "white-green", [WGO, WGR], [])],
    "3a": [("gate", {WGR: WGR, WGO: WGO, YGO: YBO}, "yellow", [YGO], [WGR, WGO]), ("home", {WGR: WGR, WGO: WGO, YGO: YGO}, "yellow back", [YGO], [WGR, WGO]),
           ("ygr", {WGR: WGR, WGO: WGO, YGO: YGR}, "last", [YGO], [WGR, WGO]), ("wbr", {WGR: WGR, WGO: WGO, YGO: WBR}, "last back", [YGO], [WGR, WGO])],
    "3b": [("ygr", {WGR: WGR, WGO: WGO, YGO: YBR, YBR: YGR}, "last", [YBR], [WGR, WGO, YGO]), ("wbr", {WGR: WGR, WGO: WGO, YGO: YBR, YBR: WBR}, "last back", [YBR], [WGR, WGO, YGO])],
    "3c": [("both", {WGR: WGR, WGO: WGO, YGO: YBR, YBR: YBO}, "yellow", [YGO, YBR], [WGR, WGO])],
    "4": [("ybo", {WGR: WGR, WGO: WGO, YGO: YGO, YBR: YBR, YGR: YBO}, "last back", [YGR, YBO, WBR], PAIRS),
          ("wbr", {WGR: WGR, WGO: WGO, YGO: YGO, YBR: YBR, YGR: WBR}, "last", [YGR, YBO, WBR], PAIRS)],
}
# The one case of a step that needs four circles: the second pair lies at the first one's home.
IN_THE_WAY = {"2": ({WGR: WGO, WGO: WGR}, ["white-green", "last", "white-green back", "last back"], WGO, WGR, []),
              "3": ({WGR: WGR, WGO: WGO, YGO: YBR, YBR: YGO}, ["yellow", "last back", "yellow back", "last"], YBR, YGO, [WGR, WGO])}


def way_steps(step):
    """The four circles one by one: the circle, where the pairs lie before it, and which of the two pairs it moves."""
    want, circles, second, first, _ = IN_THE_WAY[step]
    out, at = [], dict(want)
    for c in circles:
        st = M.run(M.CIRCLES[c], lying(at))
        after = {b: where(st, b) for b in at}
        out.append((c, at, [b for b in (second, first) if after[b] != at[b]]))
        at = after
    return out


def fig_cases():
    for step, rows in CASES.items():
        for nm, want, circle, pairs, others in rows:
            case(f"s{step}-{nm}", want, M.CIRCLES[circle], pairs, others, back=step != "4" and circle.startswith("last"))
    for step, (want, circles, second, first, others) in IN_THE_WAY.items():
        for k, (c, at, moved) in enumerate(way_steps(step), 1):
            case(f"s{step}-way-{k}", at, M.CIRCLES[c], moved, [b for b in at if b not in moved])


def fig_waits():
    """The goal of each part of steps 2 and 3: the pair at its place, with the number."""
    for nm, want, pair in (("s2a-goal", {WGR: WGO}, WGR), ("s2b-goal", {WGR: WGO, WGO: YGR}, WGO),
                           ("s3a-goal", {WGR: WGR, WGO: WGO, YGO: YBR}, YGO), ("s3b-goal", {WGR: WGR, WGO: WGO, YGO: YBR, YBR: YBO}, YBR)):
        strip(nm, f"The {pair} pair lies at place {NUMBER[want[pair]]}", [P(lying(want), show=FRAME + list(want), pink=[pair], places=[want[pair]], shadows=LEFT_BACK)], 1)


def fig_jaap():
    home = []
    for pair, rows in M.JAAP.items():
        for at, seq in rows.items():
            case(f"a-{NUMBER[pair]}-{NUMBER[at]}", {**{b: b for b in home}, pair: at}, seq, [pair], home, back=True)
        for (p, at), seq in M.JAAP_FIRST.items():
            if p == pair:
                case(f"a-{NUMBER[pair]}-{NUMBER[at]}", {**{b: b for b in home}, pair: at}, seq, [pair], home, back=True)
        home.append(pair)
        strip(f"a-goal-{NUMBER[pair]}", f"The {pair} pair is home" + (", and " + str(len(home) - 1) + " before it" if len(home) > 1 else ""),
              [P(M.SOLVED, show=None if len(home) == 5 else FRAME + home, pink=[pair], shadows=EVERY)], 1)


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
        for names in pool.map(drawn, (fig_cases, fig_waits, fig_circles, fig_jaap, fig_goals, fig_puzzle, fig_free, fig_moves, fig_places, fig_parts, fig_icon, fig_bw)):
            DRAWN.update(names)


if __name__ == "__main__":
    draw_all()
    if len(sys.argv) == 1:
        for old in {x for x in os.listdir(OUT) if x.endswith(".svg")} - DRAWN:
            os.remove(os.path.join(OUT, old))
            print("gone: img/" + old)
    print(f"wrote {len(DRAWN)} pictures")
