"""Draw the pictures of the Redi Barrel guide into img/*.svg, from model.py states and the shape in barrel.py.

Run:  pip install numpy; python3 figures.py [NAME ...]          (names: only these)
One point of view for the whole page: the gap of the front looks straight at the reader, the eye above, so the top end is seen
whole and both columns of the front are equally wide. Grey: doesn't matter now. Pink outline: the piece that is followed; cyan: its place. Purple arrows: where a piece goes,
or how a corner turns. What the eye doesn't see is drawn as shadow pictures, seen through the barrel, each pulled straight out of its
own side: the back to the upper right, the bottom straight down.
"""
import concurrent.futures
import math
import os
import random
import sys

import numpy as np

import barrel as B
import model as M

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get("FIG_OUT") or os.path.join(HERE, "img")
STYLE = """<style>
.ink{fill:#1f1f1c}.muted{fill:#6b6a64}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){.ink{fill:#ecebe6}.muted{fill:#a6a49b}}
</style>"""
#         flat end,  side,      inside (when a piece stands out)
SHADES = {"red": ("#d03a4a", "#bb2638", "#7d1422"), "blue": ("#5599c9", "#3a80b2", "#235476"), "yellow": ("#fdf04a", "#f2e01a", "#a99c0a"),
          "green": ("#74c33d", "#5bab2a", "#39701a"), "grey": ("#d3d1ca", "#bfbdb5", "#8a887f")}
LINE, PURPLE, PINK, CYAN = "#1f1f1c", "#8f35e6", "#ff2bd1", "#19c8f5"
INK = False                                                             # True while a picture of the black-and-white sheet is drawn: letters, no colours
INKS = {True: ("#dadada", "#cfcfcf", "#9a9a9a"), False: ("#fff", "#fff", "#9a9a9a")}       # a grey piece, a piece that matters
VIEW = B.View(0, 32)
LOW = B.View(0, -12)                                                    # from a little below: the turn of a corner at the bottom
CORNER = {"R": "UFR", "L": "UFL", "D": "DFR", "1": "UFR", "2": "UFL", "3": "DFR", "4": "DFL"}
PAINT = {}                                                              # {piece: colour}: a barrel drawn by its colours alone, each piece in the shape of its place
def name_of(p): return PAINT.get(p, M.COLOUR[p])
R = 100                                                                 # points for one radius


def part_turn(st, a, degrees):
    """Corner a turned clockwise by any angle, with its three edges."""
    k = np.array(a) / 3 ** .5; t = -math.radians(degrees)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    T = np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
    return {p: T @ np.array(r) if M.app(r, p) == a or M.kind(p) != "corner" and M.dot(a, M.app(r, p)) == 2 else r for p, r in st.items()}


def middle(where):
    """A point of the surface in the middle of a place."""
    x, y, z = M.place(where)
    if x and y and z: return (x * .707, y * .74, z * .707)
    return (x * .707, 0, z * .707) if not y else (x * .62, 1, z * .62) if y > 0 else (x, -.66, z)


class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.p = w, h, label, []

    def text(s, x, y, t, size=16, bold=False, cls="muted", anchor="middle"):
        s.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{" font-weight=" + chr(34) + "600" + chr(34) if bold else ""} class="{cls}" text-anchor="{anchor}">{t}</text>')

    def line(s, pts, colour, width, extra=""):
        s.p.append(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')

    def arrow(s, pts, colour=PURPLE, width=5):
        """A line with a head at its end, on a white border."""
        (x0, y0), (x1, y1) = pts[-3], pts[-1]
        if INK: colour = LINE
        n = math.hypot(x1 - x0, y1 - y0); u, v = (x1 - x0) / n, (y1 - y0) / n; q = width * 2.6
        head = [(x1 + u * q * .6, y1 + v * q * .6), (x1 - u * q * .7 - v * q * .8, y1 - v * q * .7 + u * q * .8), (x1 - u * q * .7 + v * q * .8, y1 - v * q * .7 - u * q * .8)]
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in head) + "Z"
        s.line(pts, "#fff", width + 3.5); s.p.append(f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>')
        s.line(pts, colour, width); s.p.append(f'<path d="{d}" fill="{colour}"/>')

    def barrel(s, cx, cy, st, colour=None, r=R, rings={}, far=False, part=None, view=VIEW, roll=0):
        """colour(piece) -> a name of SHADES, None = its own. rings: {piece: outline colour}."""
        scene = B.picture(st, view, far, part); c, sn = math.cos(math.radians(roll)), math.sin(math.radians(roll))
        xy = lambda pts: [(cx + r * (x * c + y * sn), cy - r * (y * c - x * sn)) for x, y in pts]
        for l in scene.labels:
            p = M.PIECES[l // 4] if l != B.BLACK else None
            fill = ("#111111" if INK else "#17171a") if p is None else SHADES[(colour and colour(p)) or name_of(p)][l % 4]
            if far and p is not None: fill = SHADES[(colour and colour(p)) or name_of(p)][B.END if l % 4 != B.WALL else B.WALL]      # flat and plain
            if INK and p is not None: fill = INKS[bool(colour and colour(p))][l % 4]
            d = "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in xy(ring)) + "Z" for ring in scene.rings(l))
            s.p.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd"/>')
        who = lambda l: None if l in (-1, B.BLACK) else l // 4
        for one, two, pts in scene.arcs:
            same = who(one) is not None and who(one) == who(two)
            s.line(xy(pts), LINE, .6 if same else 1.7 * r / R, ' opacity=".55"' if same else "")
        for p, col in rings.items():
            for one, two, pts in scene.arcs:
                if (who(one) == B.ID[p]) != (who(two) == B.ID[p]): s.line(xy(pts), LINE if INK else col, 4.5 * r / R, ' stroke-dasharray="2 9"' if INK and col == CYAN else "")
        return [(M.PIECES[l // 4], l % 4, [xy(g) for g in scene.rings(l)]) for l in scene.labels if l != B.BLACK and l % 4 != B.WALL]

    def letters(s, seen, colour, flat=(), free=()):
        """A letter on each piece that matters, where there is most room; the flat side of the pieces `flat` gets stripes."""
        best = {}
        for p, side, rings_ in seen:
            if colour and colour(p) or p in free: continue
            if p in flat and side == B.END:
                d = "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in g) + "Z" for g in rings_)
                s.p.append(f'<defs><pattern id="st" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="1.6" height="6" fill="{LINE}"/></pattern></defs><path d="{d}" fill="url(#st)" fill-rule="evenodd"/>')
            a = np.vstack([np.array(q) for q in rings_]); b = np.vstack([np.roll(np.array(q), -1, 0) for q in rings_]); d = b - a; long2 = np.maximum((d ** 2).sum(1), 1e-9)
            for x in np.linspace(a[:, 0].min(), a[:, 0].max(), 25)[1:-1]:
                for y in np.linspace(a[:, 1].min(), a[:, 1].max(), 25)[1:-1]:
                    over = (a[:, 1] > y) != (b[:, 1] > y)
                    if (x < d[over, 0] * (y - a[over, 1]) / d[over, 1] + a[over, 0]).sum() % 2:            # inside
                        t = np.clip(((x - a[:, 0]) * d[:, 0] + (y - a[:, 1]) * d[:, 1]) / long2, 0, 1)
                        room = np.hypot(a[:, 0] + t * d[:, 0] - x, a[:, 1] + t * d[:, 1] - y).min()
                        if room > best.get(p, (0,))[0]: best[p] = (room, x, y)
        for p, (room, x, y) in best.items():
            if room > 6: s.p.append(f'<text x="{x:.1f}" y="{y + 5.5:.1f}" font-size="16" font-weight="700" fill="{LINE}" stroke="#fff" stroke-width="3" paint-order="stroke" text-anchor="middle">{name_of(p)[0].upper()}</text>')
    def at(s, cx, cy, p, r=R, view=VIEW):
        x, y = view.flat(p); return cx + r * x, cy - r * y

    def number(s, cx, cy, n, r=R):
        """The letter of a corner, on it."""
        x, y = s.at(cx, cy, middle(CORNER[n]), r)
        s.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{13 * min(1, r / 85):.1f}" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
                   f'<text x="{x:.1f}" y="{y + 6.3 * min(1, r / 85):.1f}" font-size="{18 * min(1, r / 85):.0f}" font-weight="700" fill="#1f1f1c" text-anchor="middle">{n}</text>')

    def turn(s, cx, cy, move, r=R, view=VIEW):
        """The arrow of one turn, round its corner."""
        a = np.array(M.NUMBER[move[0]]) / 3 ** .5
        u = np.cross(a, view.eye); u /= np.linalg.norm(u); v = np.cross(a, u)
        way = 1 if move[1:] else -1                            # seen from outside, u to v is anticlockwise
        pts = [a * 1.02 + .62 * (math.cos(t) * u + math.sin(t) * v) for t in (way * (math.radians(-30) + math.radians(k * 10)) + (math.pi if way < 0 else 0) for k in range(25))]
        s.arrow([s.at(cx, cy, p, r, view) for p in pts])

    def front(s, cx, cy, r=R, view=VIEW):
        x, y = s.at(cx, cy, (0, -1, 1), r, view); s.text(x, y + 20, "front", 13)

    def goes(s, cx, cy, a, b, r=R, both=False):
        """The purple arrow from place a to place b, a little bent."""
        spot = lambda w: (w[0] * .55, 1, w[2] * .55) if INK and a[0] == b[0] == "U" and len(a) == len(b) else w      # with letters: nearer to the middle
        (x0, y0), (x1, y1) = s.at(cx, cy, spot(middle(a)), r), s.at(cx, cy, spot(middle(b)), r)
        mx, my = (x0 + x1) / 2 - (y1 - y0) * .16, (y0 + y1) / 2 + (x1 - x0) * .16
        pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1) for t in [k / 16 for k in range(17)]]
        if both: s.arrow(pts[::-1], width=4)
        s.arrow(pts, width=4)

    def save(s, name):
        with open(os.path.join(OUT, name + ".svg"), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{s.label}">{STYLE}' + "\n".join(s.p) + "</svg>\n")
        print("wrote img/" + name + ".svg")



# ---- pictures with more than one barrel: below each other for a phone, beside each other for a computer and for paper ----
def cell(st, title="", lines=(), only=None, pink=(), cyan=(), goes=(), turn=None, numbers="", bottom=False, view=VIEW, both=False, tick=None, flat=(), paint=None):
    """only: the homes of the pieces in colour, None = all. pink, cyan: places. goes: (from, to) places. paint: {place: colour}."""
    return dict(paint=paint, st=st, title=title, lines=lines, only=only, pink=pink, cyan=cyan, goes=goes, turn=turn, numbers=numbers, bottom=bottom, view=view, both=both, tick=tick, flat=flat)


def draw(f, c, cx, cy, r):
    st, only = c["st"], c["only"]; PAINT.clear(); PAINT.update({M.at(st, M.place(w)): k for w, k in (c["paint"] or {}).items()})
    grey = None if only is None else lambda p: None if p in only else "grey"
    rings = {M.at(st, M.place(w)): CYAN for w in c["cyan"]} | {M.at(st, M.place(w)): PINK for w in c["pink"]}
    seen = f.barrel(cx, cy, st, grey, r, rings, view=c["view"]); f.front(cx, cy, r, c["view"])
    if c["bottom"]:
        y = cy + 1.58 * r; f.barrel(cx, y, st, grey, r, rings, True, "bottom"); f.text(cx, y + 1.38 * r + 14, "bottom, seen through", 13)
    if c["turn"]: f.turn(cx, cy, c["turn"], r)
    for n in c["numbers"]: f.number(cx, cy, n, r)
    for a, b in c["goes"]: f.goes(cx, cy, a, b, r, c["both"])
    if c["tick"]:
        x, y = f.at(cx, cy, middle(c["tick"]), r); f.line([(x - 8, y), (x - 2, y + 6), (x + 9, y - 7)], "#fff", 8); f.line([(x - 8, y), (x - 2, y + 6), (x + 9, y - 7)], "#1f1f1c", 4)
    if INK: f.letters(seen, grey, {M.at(st, M.place(w)) for w in c["flat"]},
                      {M.at(st, M.place(w)) for w in [CORNER[n] for n in c["numbers"]] + [c["tick"]] * bool(c["tick"])})


SHEET = {n: n for n in ("bring-1", "up-right", "up-left", "twist", "out", "mid-1", "mid-2", "mid-3", "mid-4", "last-1", "last-2", "swap-1", "swap-2")}


def sheet(name, c):
    """One barrel of the cheat sheets, in colour and with letters."""
    global INK
    for INK in (False, True):
        f = Fig(200, 232, c["title"] or name); draw(f, c, 100, 108, 74); f.save(("bw/" if INK else "cheat-") + name)
    INK = False


def chain(name, label, cells, steps=None, per_row=3):
    """steps: the words on the arrow from each barrel to the next; None: no arrows."""
    for c in cells:
        assert len(c["title"]) < 27 and all(len(t) < 27 for t in c["lines"]), ("too wide for a phone", c["title"], c["lines"])
    if name in SHEET: sheet(SHEET[name], cells[1 if name == "out" else 0])
    r = 74; tall = lambda c: 2.78 * r + 24 + (1.58 * r + 12 if c["bottom"] else 0)
    gap = 54 if steps else 18
    f = Fig(400, round(sum(map(tall, cells)) + gap * (len(cells) - 1) + 12), label); y = 6
    for k, c in enumerate(cells):
        cy = y + 1.39 * r; draw(f, c, 102, cy, r)
        words = [(c["title"], True)] * bool(c["title"]) + [(t, False) for t in c["lines"]]
        for j, (t, bold) in enumerate(words): f.text(214, cy + 5 + 21 * (j - (len(words) - 1) / 2), t, 15, bold, "ink" if bold else "muted", "start")
        y += tall(c)
        if k + 1 < len(cells):
            if steps:
                f.arrow([(102, y + 6), (102, y + 20), (102, y + gap - 14)], "#1f62c8", 4); f.text(122, y + 30, steps[k], 18, True, "ink", "start")
            y += gap
    f.save(name)
    if len(cells) == 1: return
    r = 84; rows = [cells[i:i + per_row] for i in range(0, len(cells), per_row)]
    wide, arrow = 210, 128 if steps else 30
    most = max(len(row) for row in rows); W = most * wide + (most - 1) * arrow + (70 if len(rows) > 1 and steps else 0)
    high = [34 + max(tall(c) for c in row) * r / 74 + 20 * max(len(c["lines"]) for c in row) + 14 for row in rows]
    full = max(W, 3 * wide + 2 * 128); f = Fig(round(full), round(sum(high)), label); y = 0; k = 0       # two barrels not larger than three
    for row, h in zip(rows, high):
        for i, c in enumerate(row):
            cx = (full - W) / 2 + wide / 2 + i * (wide + arrow); cy = y + 34 + 1.39 * r
            f.text(cx, y + 20, c["title"], 16, True, "ink"); draw(f, c, cx, cy, r)
            for j, t in enumerate(c["lines"]): f.text(cx, cy + 1.39 * r + 46 + 20 * j + (1.58 * r + 14 if c["bottom"] else 0), t, 15)
            k += 1
            if steps and k < len(cells):
                x = cx + wide / 2 + 6
                if i + 1 < len(row): f.arrow([(x, cy), (x + 20, cy), (x + arrow - 26, cy)], "#1f62c8", 4); f.text(x + arrow / 2 - 8, cy - 16, steps[k - 1], 17, True, "ink")
                else: f.arrow([(x, cy), (x + 20, cy), (x + 44, cy)], "#1f62c8", 4); f.text(x + 24, cy - 16, steps[k - 1], 17, True, "ink")
        y += h
    f.save(name + "-wide")


# ---- the states ----------------------------------------------------------------------------------
ENDS = lambda y: {p for p in M.PIECES if p[1] == y}
TOPC, LONG = {p for p in M.CORNERS if p[1] == 1}, {p for p in M.EDGES if p[1] == 0}
CHECK = [q for _, q, _ in M.CHECKS]
UP_RIGHT, UP_LEFT, MID_RIGHT, MID_LEFT, ALONG_RIGHT, ALONG_LEFT, GO_RIGHT, GO_LEFT, SWAP = CHECK
where = lambda st, p: M.name(M.app(st[p], p))


def first(seq=""): return M.run("y " + seq)              # the first layer is up; yellow at the front left, blue at the front right
def second(seq=""): return M.run("flip " + seq)          # it is down; red at the front left, blue at the front right
BLUE = M.at(first(), M.place("UF")); THREE = {p for p in M.EDGES if p[1] == 1} - {BLUE}
SEEN1, SEEN2 = TOPC | THREE | {BLUE}, set(M.CORNERS) | ENDS(1) | LONG
assert M.COLOUR[BLUE] == "blue" and second()[BLUE] and M.COLOUR[M.at(second(), M.place("FR"))] == "blue"


def first_layer_done():
    """The layer at the top done, all else mixed."""
    rnd, st = random.Random(5), first()
    for _ in range(30): st = M.turn(st, rnd.choice([c for c in M.CORNERS if c[1] == -1]), rnd.choice((1, 2)))
    return st


def to(st, p, corner, goal):
    """One turn of `corner` that brings piece p to the place `goal`: (the sign, the state)."""
    for n, i in ((1, ""), (2, "'")):
        new = M.turn(st, M.place(corner), n)
        if where(new, p) == goal: return i, new
    raise AssertionError((where(st, p), goal))


# ---- the pictures --------------------------------------------------------------------------------
def solved():
    f = Fig(260, 320, "A solved Redi Barrel"); f.barrel(130, 150, M.start()); f.front(130, 150); f.save("solved")


def letters():
    f = Fig(260, 320, "The front: corner R top right, L top left, D bottom right"); f.barrel(130, 150, first())
    for n in "RLD": f.number(130, 150, n)
    f.front(130, 150); f.save("letters"); sheet("letters", cell(first(), "The letters of the corners", numbers="RLD"))


def pieces():
    st = first()
    chain("pieces", "The three kinds of pieces, each in colour, the others grey", [
        cell(st, "8 corners", ("They only twist. They", "never change places."), set(M.CORNERS)),
        cell(st, "8 edges", ("4 in the first layer, 4 in", "the last. Two of each", "colour, and identical."), {p for p in M.EDGES if p[1]}),
        cell(st, "4 middle edges", ("In the middle layer. They", "look like an eye. One of", "each colour."), LONG)])


def one_colour():
    chain("one-colour", "The five blue pieces of a solved barrel", [cell(first(), "The five blue pieces", ("Two corners, the middle", "edge between them, and", "two identical edges, one", "above and one below."), {p for p in M.PIECES if M.COLOUR[p] == "blue"}, bottom=True)])


def side():
    st = first()
    chain("side", "The blue edge at the top front; the blue corner is on its right", [cell(st, "The blue edge", ("Its corner, the blue one,", "is on its right."), TOPC | {p for p in M.EDGES if p[1] == 1}, ["UF"], ["UFR"])])


def moves():
    own = lambda st, m: {p for p in M.PIECES if M.app(st[p], p) == M.NUMBER[m[0]] or M.kind(p) != "corner" and M.dot(M.NUMBER[m[0]], M.app(st[p], p)) == 2}
    rows = ["R", "R'", "L", "L'", "D", "D'"]; st = first(); label = "Six turns, each before and after: " + ", ".join(rows)
    for name_, cols in (("moves", 1), ("moves-wide", 2)):
        f = Fig(390 * cols, 176 * 6 // cols + 4, label)
        for k, m in enumerate(rows):
            x, y = (k % cols) * 390, (k // cols) * 176; mine = own(st, m); grey = lambda p: None if p in mine else "grey"; cy = y + 82; r = 54; view = LOW if m[0] == "D" else VIEW
            f.text(x + 28, cy + 8, m, 24, True, "ink")
            f.barrel(x + 120, cy, st, grey, r, view=view); f.turn(x + 120, cy, m, r, view)
            f.arrow([(x + 196, cy), (x + 210, cy), (x + 232, cy)], "#1f62c8", 4)
            f.barrel(x + 312, cy, M.run(m, st), grey, r, view=view)
            for at in (120, 312): f.text(x + at, cy + 84, "front" if view is VIEW else "front, from a little below", 13)
        f.save(name_)


def story():
    chain("story", "The three goals", [
        cell(first_layer_done(), "1. First layer", ("Four corners and four", "edges, at the top."), ENDS(1)),
        cell(second(GO_RIGHT), "2. Middle layer", ("Turned over. The first", "layer is down. Corners", "and middle edges."), SEEN2),
        cell(second(), "3. Last layer", ("Its four edges: solved.",))])


def goal_1a(): chain("goal-1a", "The goal: the four corners of the first layer", [cell(first(M.inverse(UP_RIGHT)), "The corners", ("Four corners are done.", "Edges: not yet."), TOPC)])
def goal_1b(): chain("goal-1b", "The goal of the first layer", [cell(first_layer_done(), "The goal", ("Every edge has its", "corner on the right."), ENDS(1))])
def goal_2a(): chain("goal-2a", "The goal: the corners of the last layer, the first layer is down", [cell(second(f"{ALONG_RIGHT} y {MID_RIGHT} y y y"), "The corners", ("All 8 corners are done.", "The first layer is down."), set(M.CORNERS) | ENDS(1))])
def goal_2b(): chain("goal-2b", "The goal of the middle layer", [cell(second(GO_RIGHT), "The goal", ("Each middle edge is", "between the two corners", "of its colour."), SEEN2)])
def goal_3(): chain("goal-3", "The goal of the last layer: solved", [cell(second(), "The goal", ("Solved.",))])


def twist():
    st = M.turn(first(M.inverse(UP_RIGHT)), M.NUMBER["R"], 1)
    chain("twist", "A twisted corner, turned twice until it is done", [
        cell(st, "Corner R is twisted", ("Turn it.",), TOPC, numbers="R", turn="R"),
        cell(M.run("R", st), "Not yet", ("Once more.",), TOPC, numbers="R", turn="R"),
        cell(M.run("R R", st), "It is done", ("Its flat side is on top.",), TOPC, numbers="R")], ["R", "R"])


def place_():
    chain("place", "The place at the top front and its corner", [cell(first(M.inverse(UP_RIGHT)), "The place to fill", ("Cyan: top front. Its", "colour is that of corner", "R, on its right: blue."), TOPC | THREE, cyan=["UF"], goes=[("UFR", "UF")])])


def up():
    """The edge goes up from the middle layer: every move on the right, before and after on the left."""
    st = first(M.inverse(UP_RIGHT)); assert where(st, BLUE) == "FR"; seq = UP_RIGHT.split(); cells = []
    for k in range(5):
        now = M.run(" ".join(seq[:k]), st); w = where(now, BLUE)
        cells.append(cell(now, ["Front right", *("after " + m for m in seq[:3]), "In its place"][k], ("Pink: the blue edge.", "Cyan: its place.") if k == 0 else ("The rest of this layer is", "as it was.") if k == 4 else (), SEEN1,
                          [w], ["UF"] if k == 0 else [], [("FR", "UF")] if k == 0 else []))
    chain("up-right", "The blue edge goes from the middle layer, front right, to the top front", cells, seq)
    st = first(M.inverse(UP_LEFT)); assert where(st, BLUE) == "FL"
    chain("up-left", "The blue edge goes from the middle layer, front left, to the top front", [
        cell(st, "Front left", ("Pink: the blue edge.", "Cyan: its place."), SEEN1, ["FL"], ["UF"], [("FL", "UF")]),
        cell(first(), "In its place", ("The rest of this layer is", "as it was."), SEEN1, ["UF"])], [UP_LEFT])


def bring():
    st = first(M.inverse(UP_RIGHT))
    _, near = to(st, BLUE, "DFR", "DF"); i, _ = to(near, BLUE, "DFR", "FR")
    chain("bring-1", "The blue edge is at the bottom front; corner D brings it to the front right", [
        cell(near, "At the bottom front", ("Turn corner D.",), SEEN1, ["DF"], ["FR"], [("DF", "FR")], numbers="D"),
        cell(st, "Front right", ("Now it goes up as above.",), SEEN1, ["FR"])], ["D" + i])
    _, low = to(st, BLUE, "DFR", "DR"); i, _ = to(low, BLUE, "DFR", "FR"); _, back = to(low, BLUE, "DBR", "DB")
    chain("bring-2", "The blue edge is at the bottom at the back; the back right corner, then corner D", [
        cell(back, "At the back", ("Turn the bottom corner", "at the back right."), SEEN1, ["DB"], bottom=True),
        cell(low, "On the right", ("Now it touches corner D.",), SEEN1, ["DR"], numbers="D", bottom=True),
        cell(st, "Front right", ("Now it goes up as above.",), SEEN1, ["FR"])], ["back right", "D" + i])


def out():
    st = first(GO_RIGHT); assert where(st, BLUE) == "UR"
    held = M.run("y y y", st); assert where(held, BLUE) == "UF"; done = M.run(UP_RIGHT, held); assert where(done, BLUE) == "FL"; seen = TOPC | {BLUE, M.at(st, M.place("UB"))}
    chain("out", "The blue edge is in a wrong place of the first layer; the recipe takes it out", [
        cell(st, "In a wrong place", ("Pink: the blue edge.", "Cyan: its place."), seen, ["UR"], ["UF"]),
        cell(held, "Held at the top front", ("Now the recipe.",), seen, ["UF"]),
        cell(done, "It is out", ("In the middle layer.",), seen, ["FL"])], ["turn it round", UP_RIGHT])


def over():
    chain("over", "The barrel is turned over: the first layer goes down", [
        cell(M.run("y y y", first_layer_done()), "The first layer is done", ("Blue left, red right.",), ENDS(1)),
        cell(M.run("y y y flip", first_layer_done()), "Turned over", ("It is down now. Red is", "left, blue right."), ENDS(1))], ["over"])


def middle_cases():
    """Four recipes from place to place, and two of them twice."""
    for name_, seq, start, goal, words in (("mid-1", MID_RIGHT, "UF", "FR", "Top front"), ("mid-2", MID_LEFT, "UF", "FL", "Top front"), ("mid-3", ALONG_RIGHT, "FL", "FR", "Front left"),
                                           ("mid-4", ALONG_LEFT, "FR", "FL", "Front right"), ("mid-5", MID_RIGHT + " " + MID_RIGHT, "UL", "FR", "Top left"), ("mid-6", MID_LEFT + " " + MID_LEFT, "UR", "FL", "Top right")):
        along = name_ in ("mid-3", "mid-4")                                  # none at the top before; after it the other one is there
        end = second({"mid-3": M.inverse(MID_LEFT), "mid-4": M.inverse(MID_RIGHT)}.get(name_, f"{GO_RIGHT} y {GO_RIGHT} y y y")); st = M.run(M.inverse(seq), end); colour = {"FL": "red", "FR": "blue"}[goal]; half = seq[:len(seq) // 2]
        p = M.at(end, M.place(goal)); assert where(st, p) == start and M.COLOUR[p] == colour and M.kind(p) == "long edge"
        assert not along or not any(M.kind(M.at(st, M.place(w))) == "long edge" for w in ("UF", "UL", "UB", "UR"))
        cells = [cell(st, words, (f"Pink: {colour} middle edge.", "Cyan: its place."), SEEN2, [start], [goal], [(start, goal)]),
                 cell(end, "In its place", ("Now a middle edge is at", "the top: go on with it.") if along else ("The first layer and the", "corners are as before."), SEEN2, [goal])]
        if name_ in ("mid-5", "mid-6"):
            now = M.run(half, st); assert where(now, p) == "UF"; cells.insert(1, cell(now, "Top front", ("Now the same once more.",), SEEN2, ["UF"], [goal], [("UF", goal)]))
        chain(name_, f"The {colour} middle edge goes from the {words.lower()} to the front {'left' if goal == 'FL' else 'right'}", cells, [half.strip()] * 2 if len(cells) == 3 else [seq])


def opposite():
    """No middle edge at the top, and the wrong one belongs on the other side: the two blue and yellow ones exchanged, and two more."""
    end = second(); find = None; todo, seen = [end], {tuple(sorted(end.items()))}
    eye = lambda s, w: M.kind(M.at(s, M.place(w))) == "long edge"; ok = lambda s, w: eye(s, w) and M.COLOUR[M.at(s, M.place(w))] == M.COLOUR[M.at(s, M.place("U" + w))]
    for s in todo:
        for q in CHECK[:8]:
            for k in range(4):
                n = M.run(" ".join(["y"] * k + [q] + ["y"] * (-k % 4)), s); key = tuple(sorted(n.items()))
                if key in seen: continue
                seen.add(key); todo.append(n)
                if all(eye(n, w) for w in ("FL", "FR", "BR", "BL")) and M.COLOUR[M.at(n, M.place("FR"))] == M.COLOUR[M.at(n, M.place("UBL"))]: find = n; break
            if find: break
        if find: break
    p = M.at(find, M.place("FR")); after = M.run(MID_RIGHT, find); assert where(after, p) == "UL"
    chain("mid-out", "No middle edge is at the top; the one at the front right belongs on the opposite side; the recipe takes it to the top", [
        cell(find, "Its place is opposite", (f"Pink: {M.COLOUR[p]} middle edge.", "Hold it at the front", "right."), SEEN2, ["FR"]),
        cell(after, "It is at the top", ("Go on as above.",), SEEN2, ["UL"])], [MID_RIGHT])


TOPS = ("UF", "UL", "UB", "UR"); GOOD = {w: M.COLOUR[M.at(second(), M.place(w))] for w in TOPS}


def after(top, seq):
    """The colours of the four places at the top after a recipe; None when another place changes its colour."""
    st = second(); now = {M.at(st, M.place(w)): c for w, c in top.items()}; new = M.run(seq, st); see = lambda w: now.get(M.at(new, M.place(w)), M.COLOUR[M.at(new, M.place(w))])
    if any(see(w) != M.COLOUR[M.at(st, M.place(w))] for w in map(M.name, M.EDGES) if w not in TOPS): return None
    return {w: see(w) for w in TOPS}


def last():
    """By colours alone, as the reader sees them."""
    st = second(); W = lambda top: [w for w in TOPS if top[w] != GOOD[w]]; before = lambda seq: next(t for t in everything if after(t, seq) == GOOD)
    everything = [dict(zip(TOPS, t)) for t in __import__("itertools").permutations(GOOD.values())]
    for name_, seq, way_ in (("last-1", GO_RIGHT, [("UF", "UR"), ("UR", "UL"), ("UL", "UF")]), ("last-2", GO_LEFT, [("UF", "UL"), ("UL", "UR"), ("UR", "UF")])):
        top = before(seq); assert W(top) == ["UF", "UL", "UR"]
        chain(name_, "Three edges of the last layer are wrong; they go round", [cell(st, "Three wrong", ("The correct one is at", "the back (the tick)."), None, goes=way_, tick="UB", paint=top), cell(st, "Solved")], [seq])
    top = next(t for t in everything if len(W(t)) == 4 and len(W(after(t, GO_RIGHT))) == 3)
    chain("last-4", "All four edges of the last layer are wrong; after the recipe three are", [cell(st, "Four wrong", ("From any side.",), None, paint=top),
          cell(st, "Three wrong", ("The tick: this one is", "correct now."), None, tick=next(w for w in TOPS if w not in W(after(top, GO_RIGHT))), paint=after(top, GO_RIGHT))], [GO_RIGHT])
    top = before(SWAP); assert W(top) == ["UF", "UL"]
    chain("swap-1", "Two neighbours are swapped: the front one and the left one", [cell(st, "Two swapped", ("Hold them at the front", "and on the left."), None, goes=[("UF", "UL")], both=True, paint=top), cell(st, "Solved")], [SWAP])
    far = next(t for t in everything if after(t, GO_LEFT) == top); assert W(far) == ["UL", "UR"]
    chain("swap-2", "Two opposite edges are swapped: the left one and the right one", [cell(st, "Two swapped, opposite", ("Hold them on the left", "and on the right."), None, goes=[("UL", "UR")], both=True, paint=far),
          cell(st, "Now neighbours", ("At the front and on the", "left, as above."), None, goes=[("UF", "UL")], both=True, paint=top), cell(st, "Solved")], [GO_LEFT, SWAP])


def twins():
    """What the six moves do: the identical edges of one colour, one above and one below."""
    st = second(); red = M.at(st, M.place("UL")); low = next(p for p in M.EDGES if p != red and p[1] and M.COLOUR[p] == M.COLOUR[red]); w = where(st, low)
    chain("twins", "The two identical red edges: one in the last layer, one in the first layer", [cell(st, "Two identical edges", ("Pink: one in the last", "layer, one in the first."), {p for p in M.PIECES if M.COLOUR[p] == M.COLOUR[red]}, ["UL", w], bottom=w not in ("DF",))])


def icon():
    f = Fig(64, 64, "Redi Barrel"); f.barrel(32, 32, M.start(), r=22.5); f.save("icon")


ALL = [solved, letters, pieces, one_colour, side, moves, story, goal_1a, goal_1b, goal_2a, goal_2b, goal_3, twist, place_, up, bring, out, over, middle_cases, opposite, last, twins, icon]


def one(k): ALL[k]()


if __name__ == "__main__":
    todo = [k for k, a in enumerate(ALL) if not sys.argv[1:] or a.__name__ in sys.argv[1:]]
    with concurrent.futures.ProcessPoolExecutor() as pool: list(pool.map(one, todo))
