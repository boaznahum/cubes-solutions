"""Draw the pictures of the Redi Barrel guide into img/*.svg, from model.py states and the shape in barrel.py.

Run:  pip install numpy; python3 figures.py [NAME ...]          (names: only these)
One point of view for the whole page: the gap of the front looks straight at the reader, the eye above, so the top end is seen
whole and both columns of the front are equally wide. Grey: doesn't matter now. Pink outline: the piece that is followed; cyan: its place. Purple arrows: where a piece goes,
or how a corner turns. What the eye doesn't see is drawn as shadow pictures, seen through the barrel, each pulled straight out of its
own side: the back to the upper right, the bottom straight down.
"""
import math
import os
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
    return (x * .707, 0, z * .707) if not y else (x * .93, y * .93, z * .93)


class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.p = w, h, label, []

    def text(s, x, y, t, size=16, bold=False, cls="muted", anchor="middle"):
        s.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{" font-weight=" + chr(34) + "600" + chr(34) if bold else ""} class="{cls}" text-anchor="{anchor}">{t}</text>')

    def line(s, pts, colour, width, extra=""):
        s.p.append(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')

    def arrow(s, pts, colour=PURPLE, width=5):
        """A line with a head at its end, on a white border."""
        (x0, y0), (x1, y1) = pts[-3], pts[-1]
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
            fill = "#17171a" if p is None else SHADES[(colour and colour(p)) or M.COLOUR[p]][l % 4]
            if far and p is not None: fill = SHADES[(colour and colour(p)) or M.COLOUR[p]][B.END if l % 4 != B.WALL else B.WALL]      # flat and plain
            d = "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in xy(ring)) + "Z" for ring in scene.rings(l))
            s.p.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd"/>')
        who = lambda l: None if l in (-1, B.BLACK) else l // 4
        for one, two, pts in scene.arcs:
            same = who(one) is not None and who(one) == who(two)
            s.line(xy(pts), LINE, .6 if same else 1.7 * r / R, ' opacity=".55"' if same else "")
        for p, col in rings.items():
            for one, two, pts in scene.arcs:
                if (who(one) == B.ID[p]) != (who(two) == B.ID[p]): s.line(xy(pts), col, 4.5 * r / R)

    def at(s, cx, cy, p, r=R):
        x, y = VIEW.flat(p); return cx + r * x, cy - r * y

    def number(s, cx, cy, n, r=R):
        """The number of a corner, on it."""
        x, y = s.at(cx, cy, middle({"1": "UFR", "2": "UFL", "3": "DFR", "4": "DFL"}[n]), r)
        s.p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
                   f'<text x="{x:.1f}" y="{y + 6.5:.1f}" font-size="18" font-weight="700" fill="#1f1f1c" text-anchor="middle">{n}</text>')

    def turn(s, cx, cy, move, r=R):
        """The arrow of one turn, round its corner."""
        a = np.array(M.NUMBER[move[0]]) / 3 ** .5
        u = np.cross(a, VIEW.eye); u /= np.linalg.norm(u); v = np.cross(a, u)
        way = 1 if move.endswith("i") else -1                            # seen from outside, u to v is anticlockwise
        pts = [a * 1.02 + .62 * (math.cos(t) * u + math.sin(t) * v) for t in (way * (math.radians(-30) + math.radians(k * 10)) + (math.pi if way < 0 else 0) for k in range(25))]
        s.arrow([s.at(cx, cy, p, r) for p in pts])

    def front(s, cx, cy, r=R):
        x, y = s.at(cx, cy, (0, -1, 1), r); s.text(x, y + 24, "front", 15)

    def save(s, name):
        with open(os.path.join(OUT, name + ".svg"), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{s.label}">{STYLE}' + "\n".join(s.p) + "</svg>\n")
        print("wrote img/" + name + ".svg")


def shadows(f, cx, cy, st, colour=None, rings={}, r=R, back=True, bottom=True):
    """The hidden sides, each straight out of its own side, as large as the barrel's own."""
    if back:
        x, y = cx + 2.3 * r, cy - .55 * r; f.barrel(x, y, st, colour, r, rings, True, "back"); f.text(x, y + 1.05 * r, "back, seen through", 15)
    if bottom:
        y = cy + 1.5 * r; f.barrel(cx, y, st, colour, r, rings, True, "bottom"); f.text(cx, y + 1.62 * r, "bottom, seen through", 15)


# ---- the pictures --------------------------------------------------------------------------------
def solved():
    f = Fig(260, 320, "A solved Redi Barrel"); f.barrel(130, 150, M.start()); f.front(130, 150); f.save("solved")


def half_turn():
    f = Fig(300, 320, "Corner 1 in the middle of a turn, with its three edges")
    f.barrel(140, 150, part_turn(M.start(), M.NUMBER["1"], 60)); f.front(140, 150); f.save("half-turn")


def numbers():
    f = Fig(260, 320, "The numbers of the corners: 1 top right, 2 top left, 4 bottom left"); f.barrel(130, 150, M.start())
    for n in "124": f.number(130, 150, n)
    f.front(130, 150); f.save("numbers")


def one_turn():
    f = Fig(620, 320, "The turn 1: before, with the arrow, and after"); own = {p for p in M.PIECES if p == M.NUMBER["1"] or M.kind(p) != "corner" and M.dot(M.NUMBER["1"], p) == 2}
    grey = lambda p: None if p in own else "grey"
    f.barrel(140, 150, M.start(), grey); f.turn(140, 150, "1"); f.number(140, 150, "1"); f.front(140, 150)
    f.arrow([(270, 150), (290, 150), (320, 150)], "#1f62c8", 4); f.text(295, 132, "1", 20, True, "ink")
    f.barrel(460, 150, M.run("1"), grey); f.front(460, 150); f.save("turn-1")


def hidden():
    st = M.run("4i 2i 4 2"); moved = {p: PINK for p in M.EDGES if M.app(st[p], p) != p}
    f = Fig(500, 585, "The barrel with its hidden sides as shadow pictures"); cx, cy = 150, 205
    f.barrel(cx, cy, st, rings=moved); f.front(cx, cy); shadows(f, cx, cy, st, rings=moved); f.save("hidden-sides")


ALL = {"solved": solved, "half-turn": half_turn, "numbers": numbers, "turn-1": one_turn, "hidden-sides": hidden}

if __name__ == "__main__":
    for n in sys.argv[1:] or ALL: ALL[n]()
