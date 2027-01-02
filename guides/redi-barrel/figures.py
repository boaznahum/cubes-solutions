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

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "img")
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
            fill = ("#111111" if INK else "#17171a") if p is None else SHADES[(colour and colour(p)) or M.COLOUR[p]][l % 4]
            if far and p is not None: fill = SHADES[(colour and colour(p)) or M.COLOUR[p]][B.END if l % 4 != B.WALL else B.WALL]      # flat and plain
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
            if room > 6: s.p.append(f'<text x="{x:.1f}" y="{y + 5.5:.1f}" font-size="16" font-weight="700" fill="{LINE}" stroke="#fff" stroke-width="3" paint-order="stroke" text-anchor="middle">{M.COLOUR[p][0].upper()}</text>')
    def at(s, cx, cy, p, r=R, view=VIEW):
        x, y = view.flat(p); return cx + r * x, cy - r * y

    def number(s, cx, cy, n, r=R):
        """The number of a corner, on it."""
        x, y = s.at(cx, cy, middle({"1": "UFR", "2": "UFL", "3": "DFR", "4": "DFL"}[n]), r)
        s.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{13 * min(1, r / 85):.1f}" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
                   f'<text x="{x:.1f}" y="{y + 6.3 * min(1, r / 85):.1f}" font-size="{18 * min(1, r / 85):.0f}" font-weight="700" fill="#1f1f1c" text-anchor="middle">{n}</text>')

    def turn(s, cx, cy, move, r=R):
        """The arrow of one turn, round its corner."""
        a = np.array(M.NUMBER[move[0]]) / 3 ** .5
        u = np.cross(a, VIEW.eye); u /= np.linalg.norm(u); v = np.cross(a, u)
        way = 1 if move.endswith("i") else -1                            # seen from outside, u to v is anticlockwise
        pts = [a * 1.02 + .62 * (math.cos(t) * u + math.sin(t) * v) for t in (way * (math.radians(-30) + math.radians(k * 10)) + (math.pi if way < 0 else 0) for k in range(25))]
        s.arrow([s.at(cx, cy, p, r) for p in pts])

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
def cell(st, title="", lines=(), only=None, pink=(), cyan=(), goes=(), turn=None, numbers="", bottom=False, view=VIEW, both=False, tick=None, flat=()):
    """only: the homes of the pieces in colour, None = all. pink, cyan: places. goes: (from, to) places."""
    return dict(st=st, title=title, lines=lines, only=only, pink=pink, cyan=cyan, goes=goes, turn=turn, numbers=numbers, bottom=bottom, view=view, both=both, tick=tick, flat=flat)


def draw(f, c, cx, cy, r):
    st, only = c["st"], c["only"]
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
                      {M.at(st, M.place(w)) for w in [{"1": "UFR", "2": "UFL", "3": "DFR", "4": "DFL"}[n] for n in c["numbers"]] + [c["tick"]] * bool(c["tick"])})


SHEET = {"bring-1": "bring", "lift": "lift", "twist": "twist", "out": "out", **{f"long-{k}": f"long-{k}" for k in "1234"}, "last-1": "last-1", "last-2": "last-2"}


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
H = {n: M.place(n) for n in ("UF", "UR", "UB", "UL", "DF", "DR", "DB", "DL", "FR", "FL", "BR", "BL")}
LIFT = "4i 2i 4 2"
where = lambda st, p: M.name(M.app(st[p], p))


def first_end_done():
    """Blue and red in front, the end at the top done, all else mixed. The recipes start from a calmer one, see ready()."""
    rnd, st = random.Random(5), M.start()
    for _ in range(30): st = M.turn(st, rnd.choice([c for c in M.CORNERS if c[1] == -1]), rnd.choice((1, 2)))
    return st


def way(p, place):
    """How edge p lies in a place."""
    ways, todo = {p: M.ID}, [p]
    while todo:
        q = todo.pop()
        for a in M.CORNERS:
            if M.dot(a, q) == 2:
                m = M.mul(M.third(a), ways[q]); v = M.app(m, p)
                if v not in ways: ways[v] = m; todo.append(v)
    return ways[place]


def to(st, p, corner, goal):
    """One turn of `corner` that brings piece p to the place `goal`: (the sign, the state)."""
    for n, i in ((1, ""), (2, "i")):
        new = M.turn(st, M.place(corner), n)
        if where(new, p) == goal: return i, new
    raise AssertionError((where(st, p), goal))


BLUE, THREE = H["UL"], {H["UF"], H["UR"], H["UB"]}
def ready(): return M.run(M.inverse(LIFT))            # the blue edge waits at the front left
SEEN1 = TOPC | THREE | {BLUE}
def second(top=""): return M.run("flip " + top)                         # the finished end is down; red at the front left, blue at the front right
SEEN2 = set(M.CORNERS) | ENDS(1) | LONG


# ---- the pictures --------------------------------------------------------------------------------
def solved():
    f = Fig(260, 320, "A solved Redi Barrel"); f.barrel(130, 150, M.start()); f.front(130, 150); f.save("solved")


def numbers():
    f = Fig(260, 320, "The front: corner 1 top right, 2 top left, 3 bottom right, 4 bottom left"); f.barrel(130, 150, M.start())
    for n in "1234": f.number(130, 150, n)
    f.front(130, 150); f.save("numbers"); sheet("numbers", cell(M.start(), "The numbers of the corners", numbers="1234"))


def pieces():
    st = M.start()
    chain("pieces", "The three kinds of pieces, each in colour, the others grey", [
        cell(st, "8 corners", ("They only twist. They", "never change places."), set(M.CORNERS)),
        cell(st, "4 long edges", ("On the side, one of", "each colour."), LONG),
        cell(st, "8 end edges", ("Half on a flat end, half", "on the side. Two of", "each colour."), {p for p in M.EDGES if p[1]})])


def one_colour():
    chain("one-colour", "The five blue pieces of a solved barrel", [cell(M.start(), "The five blue pieces", ("Two corners, the long", "edge between them, an", "end edge at each end."), {p for p in M.PIECES if M.COLOUR[p] == "blue"})])


def flat():
    chain("flat", "A corner that lies flat and a corner that is twisted", [
        cell(M.start(), "It lies flat", ("The light side of corner 1", "is part of the flat end."), {M.NUMBER["1"]}, numbers="1"),
        cell(M.run("1"), "It is twisted", ("Its light side looks to", "the side now."), {M.NUMBER["1"]}, numbers="1")])


def moves():
    rows = [(m, {p for p in M.PIECES if p == M.NUMBER[m[0]] or M.kind(p) != "corner" and M.dot(M.NUMBER[m[0]], p) == 2}) for m in ("1", "1i", "2", "2i", "4", "4i")]
    label = "Six turns, each before and after: " + ", ".join(m for m, _ in rows)
    for name_, cols in (("moves", 1), ("moves-wide", 2)):
        f = Fig(390 * cols, 176 * 6 // cols + 4, label)
        for k, (m, own) in enumerate(rows):
            x, y = (k // (6 // cols)) * 390, (k % (6 // cols)) * 176; grey = lambda p: None if p in own else "grey"; cy = y + 82; r = 54
            f.text(x + 28, cy + 8, m, 24, True, "ink")
            f.barrel(x + 120, cy, M.start(), grey, r); f.turn(x + 120, cy, m, r); f.front(x + 120, cy, r)
            f.arrow([(x + 196, cy), (x + 210, cy), (x + 232, cy)], "#1f62c8", 4)
            f.barrel(x + 312, cy, M.run(m), grey, r); f.front(x + 312, cy, r)
        f.save(name_)


def story():
    chain("story", "The three goals", [
        cell(first_end_done(), "1. The first end", ("Four corners and four", "end edges."), ENDS(1)),
        cell(second("2 1i 2i 1"), "2. The long edges", ("The barrel is turned", "over. All but four", "edges are correct."), SEEN2),
        cell(second(), "3. The last end", ("Solved.",))])


def goal_1a(): chain("goal-1a", "The goal of 1a: the four corners of the top lie flat", [cell(ready(), "The goal of 1a", ("Four corners lie flat.", "Edges: not yet."), TOPC)])
def goal_1b(): chain("goal-1b", "The goal of 1b: the end at the top is done", [cell(first_end_done(), "The goal", ("The first end is done:", "corners and end edges."), ENDS(1))])
def goal_2a(): chain("goal-2a", "The goal of 2a: the corners of the top lie flat, the first end is down", [cell(M.run("2i 1i 2 1 y 2i 1i 2 1 y y y", second()), "The goal of 2a", ("All 8 corners are done.", "The first end is down."), set(M.CORNERS) | ENDS(1))])
def goal_2b(): chain("goal-2b", "The goal of 2b: every long edge is between the two corners of its colour", [cell(second("2 1i 2i 1"), "The goal of 2b", ("Each long edge between", "the corners of its", "colour."), SEEN2)])
def goal_3(): chain("goal-3", "The goal of Step 3: solved", [cell(second(), "The goal", ("Solved.",))])


def twist():
    st = M.turn(ready(), M.NUMBER["1"], 1)
    chain("twist", "A twisted corner, turned twice until it lies flat", [
        cell(st, "Corner 1 is twisted", ("Its light side looks to", "the side."), TOPC, numbers="1", turn="1"),
        cell(M.run("1", st), "Not flat yet", ("Once more.",), TOPC, numbers="1", turn="1"),
        cell(M.run("1 1", st), "It lies flat", ("Its light side is on top.",), TOPC, numbers="1")], ["1", "1"])


def place_():
    chain("place", "The place at the top left and its corner", [cell(ready(), "The place to fill", ("Cyan: top left.", "Its colour is that of the", "corner at the front left:", "blue here."), TOPC | THREE, cyan=["UL"], goes=[("UFL", "UL")])])


def lift():
    st = ready(); cells, steps = [], []
    words = ["In the launch position", "after 4i", "after 2i", "after 4", "It is in its place"]
    for k in range(5):
        now = M.run(" ".join(LIFT.split()[:k]), st); w = where(now, BLUE)
        cells.append(cell(now, words[k], ("Pink: the blue edge.", "Cyan: its place.") if k == 0 else ("The rest of this end is", "as it was.") if k == 4 else (), SEEN1,
                          [w], ["UL"] if k == 0 else [], [("FL", "UL")] if k == 0 else [], bottom=k in (1, 2)))
        if k < 4: steps.append(LIFT.split()[k])
    chain("lift", "The blue edge goes from the front left up to the top left: 4i, 2i, 4, 2", cells, steps)


def looks():
    """The two blue end edges in the same place, from a little to the left, so that both flat ends are seen."""
    left = ready(); other = H["DF"]; eye = B.View(-38, 32)
    _, st = to(left, BLUE, "DFL", "DL"); assert where(st, other) == "UL"   # the blue edge aside, and the other one out of the top
    _, st = to(M.run(LIFT, st), other, "DFL", "FL"); assert where(st, BLUE) != "UL"
    assert M.flat_end(left, BLUE) == (-1, 0, 0) and M.flat_end(st, other) == (0, 0, 1)
    for name, s_, p in (("right", left, BLUE), ("wrong", st, other)):
        sheet("looks-" + name, cell(s_, "Flat side " + ("to the left" if p == BLUE else "to the front"), (), TOPC | THREE | {p}, ["FL"], view=eye, flat=["FL"]))
    chain("looks", "The two blue end edges in the launch position, seen from a little to the left", [
        cell(left, "Light side to the left", ("This one fits.",), TOPC | THREE | {BLUE}, ["FL"], view=eye),
        cell(st, "Light side to the front", ("The wrong one. Take the", "other blue end edge."), TOPC | THREE | {other}, ["FL"], view=eye)])


def bring():
    st = ready()
    _, near = to(st, BLUE, "DFL", "DF"); i, _ = to(near, BLUE, "DFL", "FL")
    chain("bring-1", "The blue edge is at the bottom in front; corner 4 brings it to the launch position", [
        cell(near, "It touches corner 4", ("Turn corner 4.",), SEEN1, ["DF"], ["FL"], [("DF", "FL")], numbers="4"),
        cell(st, "In the launch position", ("Now the four turns.",), SEEN1, ["FL"], numbers="4")], ["4" + i])
    _, far = to(near, BLUE, "DFR", "DR"); j, _ = to(far, BLUE, "DFR", "DF")
    chain("bring-2", "The blue edge is at the bottom on the right; corner 3, then corner 4", [
        cell(far, "Bottom, on the right", ("It touches corner 3,", "not corner 4."), SEEN1, ["DR"], numbers="3", bottom=True),
        cell(near, "It touches corner 4", ("Now corner 4.",), SEEN1, ["DF"], ["FL"], [("DF", "FL")], numbers="4"),
        cell(st, "In the launch position", ("Now the four turns.",), SEEN1, ["FL"], numbers="4")], ["3" + j, "4" + i])
    _, low = to(st, BLUE, "DFL", "DL"); i, _ = to(low, BLUE, "DFL", "FL"); _, back = to(low, BLUE, "DBL", "DB")
    chain("bring-3", "The blue edge is at the bottom at the back; the back left corner, then corner 4", [
        cell(back, "Bottom, at the back", ("Turn the corner at the", "bottom, back left."), SEEN1, ["DB"], bottom=True),
        cell(low, "It touches corner 4", ("It is on the left of the", "bottom. Now corner 4."), SEEN1, ["DL"], numbers="4", bottom=True),
        cell(st, "In the launch position", ("Now the four turns.",), SEEN1, ["FL"], numbers="4")], ["back left", "4" + i])


def out():
    st = M.run("2 1i 2i 1"); assert where(st, BLUE) == "UF"
    held = M.run("y y y", st); done = M.run(LIFT, held); seen = TOPC | {BLUE, H["UB"]}
    chain("out", "The blue edge is in a wrong place of the first end; the four turns take it out", [
        cell(st, "In a wrong place", ("Pink: the blue edge.", "Cyan: its place."), seen, ["UF"], ["UL"]),
        cell(held, "Held at the top left", ("The same four turns.",), seen, ["UL"]),
        cell(done, "It is out", ("At the bottom in front.", "Bring it as above."), seen, [where(done, BLUE)])], ["turn it round", LIFT])


def over():
    chain("over", "The barrel is turned over: the finished end goes down", [
        cell(first_end_done(), "The first end is done", ("Blue left, red right.",), ENDS(1)),
        cell(M.run("flip", first_end_done()), "Turned over", ("It is down now. Red is", "left, blue right."), ENDS(1))], ["over"])


def cases_2b():
    for name_, seq, goal, start, words in (("long-1", "2i 1i 2 1", "FL", "UR", "top right"), ("long-2", "1i 2i 1 2", "FL", "UF", "top, in front"),
                                           ("long-3", "1 2 1i 2i", "FR", "UL", "top left"), ("long-4", "2 1 2i 1i", "FR", "UF", "top, in front")):
        end = second("2 1i 2i 1 y 2 1i 2i 1 y y y"); st = M.run(M.inverse(seq), end); colour = {"FL": "red", "FR": "blue"}[goal]
        p = M.at(end, M.place(goal)); assert where(st, p) == start and M.COLOUR[p] == colour and M.kind(p) == "long edge"
        chain(name_, f"The {colour} long edge is at the {words}; it goes to the front {'left' if goal == 'FL' else 'right'}", [
            cell(st, words[0].upper() + words[1:], (f"Pink: the {colour} long edge.", "Cyan: its place."), SEEN2, [start], [goal], [(start, goal)]),
            cell(end, "In its place", ("The first end and the", "corners are as before."), SEEN2, [goal])], [seq])


def long_out():
    a, b = second(), None                                                # a barrel where only long edges are wrong: looked for, two recipes deep
    seqs = [s for _, s, _ in M.CHECKS[1:]]; todo, seen = [a], {tuple(sorted(a.items()))}
    while b is None:
        s = todo.pop(0)
        for q in seqs:
            for k in range(4):
                n = M.run(" ".join(["y"] * k + [q] + ["y"] * (-k % 4)), s); key = tuple(sorted(n.items()))
                if key in seen: continue
                seen.add(key); todo.append(n)
                wrong = [w for w in ("FL", "FR", "BR", "BL") if M.COLOUR[M.at(n, M.place(w))] != M.COLOUR[M.at(n, M.place("U" + w))] or M.kind(M.at(n, M.place(w))) != "long edge"]
                if "FL" in wrong and "FR" in wrong and all(M.kind(M.at(n, M.place(w))) == "long edge" for w in ("FL", "FR", "BR", "BL")): b = n; break
            if b: break
    end = M.run("2i 1i 2 1", b); p = M.at(b, M.place("FL"))
    chain("long-out", "No long edge is at the top, one at the front left is wrong; the recipe takes it out", [
        cell(b, "Wrong, and none on top", ("Pink: a long edge in a", "wrong place. Hold it at", "the front left."), SEEN2, ["FL"]),
        cell(end, "It is at the top", ("Now it is one of the", "four cases."), SEEN2, [where(end, p)])], ["2i 1i 2 1"])


def last():
    for name_, seq, way_ in (("last-1", "2 1i 2i 1", [("UF", "UR"), ("UR", "UL"), ("UL", "UF")]), ("last-2", "1i 2 1 2i", [("UF", "UL"), ("UL", "UR"), ("UR", "UF")])):
        st = M.run(M.inverse(seq), second())
        chain(name_, "Three end edges of the top are wrong; they go round", [
            cell(st, "Three wrong", ("The correct one is at", "the back (the tick)."), None, goes=way_, tick="UB"), cell(second(), "Solved")], [seq])
    step = "2 1i 2i 1"; right = lambda s: [w for w in ("UF", "UL", "UB", "UR") if M.app(M.mul(M.inv(s[M.NUMBER["1"]]), s[M.at(s, M.place(w))]), M.at(s, M.place(w))) == M.at(s, M.place(w))]
    for k in range(64):                                                  # two rounds after each other leave all four wrong
        st = second(" ".join([step] * (1 + k % 2) + ["y"] * (k // 2 % 4) + [step] * (1 + k // 8 % 2)))
        after = M.run(step, st)
        if not right(st) and len(right(after)) == 1: break
    else: raise AssertionError
    turned = after; n = 0
    while right(turned) != ["UB"]: turned = M.run("y", turned); n += 1
    last_ = step if M.solved(M.run(step, turned)) else "1i 2 1 2i"; assert M.solved(M.run(last_, turned))
    w = right(after)[0]
    cells = [cell(st, "All four wrong", ("From any side.",)), cell(after, "Three wrong", ("The tick: this one is", "correct now."), tick=w)]
    steps = [step]
    if n: cells.append(cell(turned, "Correct one at the back", ("Now as above.",), tick="UB")); steps.append("turn it round")
    chain("last-4", "All four end edges of the top are wrong; after the recipe three are", cells + [cell(M.run(last_, turned), "Solved")], steps + [last_], 4)


def two_wrong():
    st = second(); red_up, red_down = M.at(st, M.place("UL")), M.at(st, M.place("DF")); a, b = M.at(st, M.place("UR")), M.at(st, M.place("UB"))
    hold = st[M.NUMBER["1"]]; home = lambda w: M.app(M.inv(hold), M.place(w)); new = dict(st)
    for p, w in ((red_up, "DF"), (red_down, "UL"), (a, "UB"), (b, "UR")): new[p] = M.mul(hold, way(p, home(w)))
    assert M.COLOUR[red_up] == M.COLOUR[red_down] == "red"
    chain("two-wrong", "Two end edges of the top look exchanged, and the two red end edges stand out", [cell(new, "Only two look wrong", ("The arrow: these two.", "Pink: the two red end", "edges have the correct", "colour, but they don't", "lie flat."), None, ["UL", "DF"], goes=[("UR", "UB")], both=True)])


def icon():
    f = Fig(64, 64, "Redi Barrel"); f.barrel(32, 32, M.start(), r=22.5); f.save("icon")


ALL = [solved, numbers, pieces, one_colour, flat, moves, story, goal_1a, goal_1b, goal_2a, goal_2b, goal_3, twist, place_, lift, looks, bring, out, over, cases_2b, long_out,
       last, two_wrong, icon]


def one(k): ALL[k]()


if __name__ == "__main__":
    todo = [k for k, a in enumerate(ALL) if not sys.argv[1:] or a.__name__ in sys.argv[1:]]
    with concurrent.futures.ProcessPoolExecutor() as pool: list(pool.map(one, todo))
