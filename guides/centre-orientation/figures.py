"""Draw the pictures for the centre-orientation page into img/*.svg.

Run:  python3 figures.py
Each SVG carries its own light/dark colours, so it works as a plain <img>.
Stickers carry arrows, like an arrows cube: when solved, every arrow on a face
points the same way.
"""
import math
import os

import model

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.grey{fill:#dcdad3}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ln{stroke:#ecebe6}.ink{fill:#ecebe6}.grey{fill:#8a8983}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
PURPLE, HALO = "#8f35e6", "#ffffff"   # movement arrows: purple with a white edge, as in the apps
COL = {"W": "#f4f4f0", "R": "#d8312c", "O": "#f08236", "G": "#2fa35f", "B": "#2f7fd0"}
C = 54   # sticker pitch


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False):
        b = ' font-weight="600"' if bold else ""
        self.p.append(f'<text x="{x}" y="{y}" font-size="{size}"{b} class="ink" text-anchor="middle">{s}</text>')

    def mark(self, cx, cy, deg, s):
        """Sticker arrow (always dark on a light/coloured sticker)."""
        self.p.append(f'<g transform="translate({cx},{cy}) rotate({deg})"><path d="M0,{-s} L{s*.7:.1f},{-s*.1:.1f} '
                      f'L{s*.25:.1f},{-s*.1:.1f} L{s*.25:.1f},{s} L{-s*.25:.1f},{s} L{-s*.25:.1f},{-s*.1:.1f} '
                      f'L{-s*.7:.1f},{-s*.1:.1f} Z" fill="#1f1f1c"/></g>')

    def face(self, x, y, cells, deg):
        """3x3 face; 'K' = grey (doesn't matter here). Coloured stickers get arrows."""
        for r in range(3):
            for k in range(3):
                c = cells[r][k]
                fill = 'class="grey ln"' if c == "K" else f'fill="{COL[c]}" class="ln"'
                self.p.append(f'<rect x="{x+k*C}" y="{y+r*C}" width="{C-4}" height="{C-4}" rx="6" {fill} stroke-width="2"/>')
                if c != "K":
                    self.mark(x + k*C + 25, y + r*C + 25, deg, 22 if (r, k) == (1, 1) else 14)

    def step(self, x0, x1, y, label):
        self.p.append(f'<path d="M{x0},{y} L{x1-12},{y}" class="arrow" stroke-width="5"/>'
                      f'<path d="M{x1},{y} L{x1-16},{y-10} L{x1-16},{y+10} Z" class="head"/>')
        self.text((x0 + x1) / 2, y - 16, label, 22, True)

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                    f'aria-label="{self.label}">{STYLE}' + "\n".join(self.p) + "</svg>\n")
        print("wrote img/" + name)


def slot(i, n, cols, pitch=300):
    """x offset and row of picture i of n, cols to a row, cells pitch wide. A short last row is centred."""
    row = i // cols
    in_row = min(cols, n - row * cols)
    return pitch * (i % cols) + pitch * (cols - in_row) // 2, row


def rows(n, cols):
    return -(-n // cols)


ORANGE = "#f08236"   # the pieces the reader tracks


def fig_fix_side(cols, name):
    """R face seen from the right: park the UR edge, turn only the R centre, bring it back."""
    f = Fig(300 * cols, 280 * rows(6, cols), "Six R faces: R2 D R D' R2 takes the UR edge off the R face, turns only the R centre, "
                      "and brings the edge back. At the end both arrows point up")
    K = "K"
    steps = [("top", 0, 270, "1. start", "edge right, centre 90° off"),
             ("bottom", 180, 90, "2. R2", "edge goes down to DR"),
             ("away", 0, 90, "3. D", "edge leaves the R face"),
             ("away", 0, 180, "4. R", "turns only the centre; edge is safe"),
             ("bottom", 180, 180, "5. D'", "edge comes back to DR"),
             ("top", 0, 0, "6. R2", "edge home, both arrows up")]
    # which tracked stickers moved in each step: (edge, centre)
    moved = [(False, False), (True, True), (False, False), (False, True), (True, False), (True, True)]
    for i, (edge, earr, carr, title, sub) in enumerate(steps):
        dx, row = slot(i, 6, cols)
        x, y = 70 + dx, 80 + 280 * row
        for r in range(3):
            for k in range(3):
                blue = (r, k) == (1, 1) or (edge == "top" and (r, k) == (0, 1)) or \
                       (edge == "bottom" and (r, k) == (2, 1))
                fill = f'fill="{ORANGE}" class="ln"' if blue else 'class="grey ln"'
                thick = blue and moved[i][0 if (r, k) != (1, 1) else 1]
                f.p.append(f'<rect x="{x+k*C}" y="{y+r*C}" width="{C-4}" height="{C-4}" rx="6" {fill} '
                           f'stroke-width="{5 if thick else 2}"/>')
        f.mark(x + C + 25, y + C + 25, carr, 22)
        if edge == "top":
            f.mark(x + C + 25, y + 25, earr, 14)
        if edge == "bottom":
            f.mark(x + C + 25, y + 2*C + 25, earr, 14)
        f.text(x + 80, y - 40, title, 18, True)
        f.text(x + 80, y - 18, sub, 14)
        if edge == "away":
            f.text(x + 80, y + 3*C + 22, "(edge parked at DB, off this face)", 13)
    f.save(name)


def fig_top():
    """Step 1: the top layer's centre and edges, all arrows the same way; corners not yet."""
    f = Fig(900, 300, "Top face from above. Left: centre and edges in, all arrows point the same way, "
                      "corners grey. Right: wrong, the centre points another way")
    K = "K"
    cells = [[K, "W", K], ["W", "W", "W"], [K, "W", K]]
    f.text(250, 40, "right: all arrows agree", 18, True)
    f.text(250, 62, "centre and four edges, no corners yet", 14)
    f.face(170, 90, cells, 0)
    f.text(650, 40, "not yet: the centre disagrees", 18, True)
    f.text(650, 62, "fix it before going on", 14)
    for r in range(3):
        for k in range(3):
            c = cells[r][k]
            fill = 'class="grey ln"' if c == "K" else f'fill="{COL[c]}" class="ln"'
            f.p.append(f'<rect x="{570+k*C}" y="{90+r*C}" width="{C-4}" height="{C-4}" rx="6" {fill} stroke-width="2"/>')
            if c != "K":
                f.mark(570 + k*C + 25, 90 + r*C + 25, 90 if (r, k) == (1, 1) else 0, 22 if (r, k) == (1, 1) else 14)
    f.save("top.svg")


def fig_last():
    """Step 4: everything solved, the top centre 180 deg off; after the fix all arrows agree."""
    f = Fig(900, 300, "Top face from above. Left: everything solved but the centre points down, 180 degrees off. "
                      "After (U R L U2 R' L') x2 every arrow points up")
    full = [["W"] * 3 for _ in range(3)]
    f.text(200, 40, "before: centre 180° off", 18, True)
    f.text(200, 62, "every other arrow points up", 14)
    for r in range(3):
        for k in range(3):
            f.p.append(f'<rect x="{120+k*C}" y="{90+r*C}" width="{C-4}" height="{C-4}" rx="6" fill="{COL["W"]}" '
                       'class="ln" stroke-width="2"/>')
            f.mark(120 + k*C + 25, 90 + r*C + 25, 180 if (r, k) == (1, 1) else 0, 22 if (r, k) == (1, 1) else 14)
    f.step(360, 540, 170, "(U R L U2 R' L') ×2")
    f.text(700, 40, "after", 18, True)
    f.text(700, 62, "every arrow points up", 14)
    f.face(620, 90, full, 0)
    f.save("last.svg")


# ---- nets of the U, L, F, R faces, drawn from model.py states -----------------
HOME = {"U": (0, 1, 0), "F": (0, 0, 1), "L": (-1, 0, 0), "R": (1, 0, 0)}
# Centre colours by home face: U white, F green, L orange, R red, B blue, D yellow.
STICK = {(0, 1, 0): "W", (0, 0, 1): "G", (-1, 0, 0): "O", (1, 0, 0): "R", (0, 0, -1): "B", (0, -1, 0): "Y"}
REF = {(0, 1, 0): (0, 0, -1), (0, 0, 1): (0, 1, 0), (-1, 0, 0): (0, 1, 0),
       (1, 0, 0): (0, 1, 0), (0, 0, -1): (0, 1, 0), (0, -1, 0): (0, 0, 1)}  # solved arrow, 3D
PAPER = {"U": ((1, 0, 0), (0, 0, -1)), "F": ((1, 0, 0), (0, 1, 0)),   # (right, up) on paper
         "L": ((0, 0, 1), (0, 1, 0)), "R": ((0, 0, -1), (0, 1, 0))}
COL["W"] = "#f4f4f0"
COL["Y"] = "#e3ec1c"


NORMAL = {"U": (0, 1, 0), "F": (0, 0, 1), "L": (-1, 0, 0), "R": (1, 0, 0)}


ORANGE = "#f08236"


def transpose(o):
    return [[o[c][r] for c in range(3)] for r in range(3)]


def thin(f, cx, cy, deg, s=7):
    """A thin arrow for the pieces that aren't the point of the picture."""
    f.p.append(f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({deg})"><path d="M0,{s} L0,{-s+2}" '
               f'stroke="#4a4944" stroke-width="1.3" fill="none"/><path d="M0,{-s} L{s*.45:.1f},{-s*.35:.1f} '
               f'L{-s*.45:.1f},{-s*.35:.1f} Z" fill="#4a4944"/></g>')


def net(f, st, x, y, c=22, moved=(), track=()):
    """U above F, L left, R right. Centres are coloured with a bold arrow; every other
    sticker is grey with a thin arrow, so a centre that disagrees stands out.
    moved: positions whose piece just moved (thick outline). track: home positions of the
    pieces the reader follows (orange outline)."""
    pos = {"U": (1, 0), "L": (0, 1), "F": (1, 1), "R": (2, 1)}
    for face, (gx, gy) in pos.items():
        fx, fy = x + gx * (3 * c + 6), y + gy * (3 * c + 6)
        n = NORMAL[face]
        rt, up = PAPER[face]
        for r in range(3):
            for k in range(3):
                p = tuple(n[i] + (k - 1) * rt[i] + (1 - r) * up[i] for i in range(3))
                home, o = st[p]
                hn = model.app(transpose(o), n)            # which face this sticker belongs to
                v = model.app(o, REF[hn])                  # its arrow now, in 3D
                deg = round(math.degrees(math.atan2(sum(a*b for a, b in zip(v, rt)),
                                                    sum(a*b for a, b in zip(v, up)))))
                cx, cy = fx + k*c + c/2 - 1, fy + r*c + c/2 - 1
                if (r, k) == (1, 1):
                    fill = f'fill="{COL[STICK[home]]}" class="ln"'
                else:
                    fill = 'class="grey ln"'
                f.p.append(f'<rect x="{fx+k*c}" y="{fy+r*c}" width="{c-2}" height="{c-2}" rx="3" {fill} stroke-width="1.5"/>')
                if home in track:
                    f.p.append(f'<rect x="{fx+k*c-1.5}" y="{fy+r*c-1.5}" width="{c+1}" height="{c+1}" rx="4" '
                               f'fill="none" stroke="{ORANGE}" stroke-width="3.5"/>')
                elif p in moved:
                    f.p.append(f'<rect x="{fx+k*c-0.5}" y="{fy+r*c-0.5}" width="{c-1}" height="{c-1}" rx="3" '
                               'fill="none" class="ln" stroke-width="3"/>')
                if (r, k) == (1, 1):
                    f.mark(cx, cy, deg, 8)
                else:
                    thin(f, cx, cy, deg)
        f.p.append(f'<text x="{fx+1.5*c}" y="{fy+3*c+14}" font-size="11" class="ink" text-anchor="middle">{face}</text>')


def inverse(seq):
    inv = {"": "'", "'": "", "2": "2"}
    return " ".join(m[0] + inv[m[1:]] for m in reversed(seq.split()))


CASE2 = "M' U M E M' U' M E'"
CASE3 = CASE2 + " " + " ".join(["L U D L2 U' D'"] * 2)


NET_W = 208   # net() width at c=22: three faces 72 apart, the last 66 wide; its centre is x + 104


def fig_cases(cols, name):
    """cols 3: the wide layout. Fewer cols: cells just wider than a net (titles centred on it),
    so the nets fill the width on a phone."""
    pitch = 300 if cols == 3 else 240
    f = Fig(pitch * cols, 250 * rows(3, cols), "The three cases, as you see them: one centre 180 degrees off; two centres 90 degrees off "
                      "in opposite directions; two centres 90 degrees off in the same direction")
    cases = [("Case 1", "one centre 180° off", model.FIX, [HOME["U"]]),
             ("Case 2", "two centres 90°, opposite ways", CASE2, [HOME["F"], HOME["L"]]),
             ("Case 3", "two centres 90°, same way", CASE3, [HOME["F"], HOME["L"]])]
    for i, (title, sub, seq, hot) in enumerate(cases):
        dx, row = slot(i, 3, cols, pitch)
        if cols == 3:
            x, y, tx = 30 + dx, 250 * row, 30 + dx + 120
        else:
            x, y = dx + (pitch - NET_W) // 2, 250 * row
            tx = x + NET_W // 2
        f.text(tx, y + 36, title, 18, True)
        f.text(tx, y + 58, sub, 14)
        net(f, model.run(inverse(seq)), x, y + 80, track=hot)
    f.save(name)


def fig_case2(cols, name):
    """Case 2 move by move, from the state it fixes to solved.
    cols 3: the wide layout. cols 1 (phones): one net per row, the picture just wider than a net."""
    notes = ["start: F and L off", "M': F centre to the top", "U: turn it", "M: back to the front",
             "E: L centre to the front", "M': it goes to the top", "U': turn it back", "M: back down",
             "E': middle layer home"]
    moves = CASE2.split()
    if cols == 3:
        w, h = 900, 760
    else:
        w, h = NET_W + 40, 200 * rows(9, cols) + 5
    f = Fig(w, h, "Case 2 move by move: (M' U M E)(M' U' M E'). Each centre is lifted to the top, "
                      "turned there, and brought back")
    st = model.run(inverse(CASE2))
    moved = set()
    for i in range(9):
        if i:
            prev = st
            st = model.move(st, moves[i - 1])
            moved = {p for p in st if st[p] != prev[p]}
        if cols == 3:
            dx, row = slot(i, 9, cols)
            x, y, tx = 10 + dx, 60 + 240 * row, 10 + dx + 140
        else:
            x, y = 0, 45 + 200 * i
            tx = 20 + NET_W // 2
        f.text(tx, y - 18, notes[i], 15, True)
        net(f, st, x + 20, y, moved=moved, track=(HOME["F"], HOME["L"]))
    f.save(name)


def fig_notation(cols, out):
    """Front view of each move: the shaded layer turns, the arrow shows where its front stickers go."""
    f = Fig(220 * cols + 20, 270 * rows(4, cols) + 30, "Front views. R: the right column goes up. U: the top row goes left. "
                      "M: the middle column goes down, like L. E: the middle row goes right, like D")
    moves = [("R", "right layer", [(r, 2) for r in range(3)], (2, 2.6, 2, 0.4)),
             ("U", "top layer", [(0, k) for k in range(3)], (2.6, 0, 0.4, 0)),
             ("M", "middle, turns like L", [(r, 1) for r in range(3)], (1, 0.4, 1, 2.6)),
             ("E", "middle, turns like D", [(1, k) for k in range(3)], (0.4, 1, 2.6, 1))]
    c = 46
    for i, (name, sub, cells, (k0, r0, k1, r1)) in enumerate(moves):
        dx, row = slot(i, 4, cols, 220)
        x, y = 40 + dx, 90 + 270 * row
        f.text(x + 1.5 * c, y - 54, name, 24, True)
        f.text(x + 1.5 * c, y - 30, sub, 14)
        for r in range(3):
            for k in range(3):
                on = (r, k) in cells
                fill = f'fill="{COL["B"]}" class="ln"' if on else 'class="grey ln"'
                f.p.append(f'<rect x="{x+k*c}" y="{y+r*c}" width="{c-4}" height="{c-4}" rx="5" {fill} stroke-width="2"/>')
        ax, ay = x + k0 * c + c / 2 - 2, y + r0 * c + c / 2 - 2
        bx, by = x + k1 * c + c / 2 - 2, y + r1 * c + c / 2 - 2
        for col, wide, tip in ((HALO, 10, "hw"), (PURPLE, 5, "hd")):
            f.p.append(f'<path d="M{ax:.0f},{ay:.0f} L{bx:.0f},{by:.0f}" stroke="{col}" stroke-width="{wide}" '
                       f'stroke-linecap="round" marker-end="url(#{tip})"/>')
        f.text(x + 1.5 * c, y + 3 * c + 26, "front view", 12)
    tip = ('<marker id="{}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="18" markerHeight="18" '
           'markerUnits="userSpaceOnUse" overflow="visible" orient="auto"><path d="M0,0 L10,5 L0,10 z" {}/></marker>')
    f.p.insert(0, "<defs>" + tip.format("hd", f'fill="{PURPLE}"')
               + tip.format("hw", f'fill="{HALO}" stroke="{HALO}" stroke-width="2.8" stroke-linejoin="round"') + "</defs>")
    f.save(out)


def fig_icon():
    f = Fig(64, 64, "Centre orientation")
    f.p.append('<rect x="2" y="2" width="60" height="60" rx="10" fill="#1f1f1c"/>')
    for r in range(3):
        for k in range(3):
            f.p.append(f'<rect x="{7+k*17.5}" y="{7+r*17.5}" width="15" height="15" rx="3" fill="#d8312c"/>')
    f.p.append('<g transform="translate(32,32)"><path d="M0,-6.5 L5,-0.5 L1.8,-0.5 L1.8,6.5 L-1.8,6.5 '
               'L-1.8,-0.5 L-5,-0.5 Z" fill="#ffffff"/></g>')
    with open(os.path.join(OUT, "icon.svg"), "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
                 'aria-label="Centre orientation">\n' + "\n".join(f.p) + "\n</svg>\n")
    print("wrote img/icon.svg")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_notation(2, "notation.svg")
    fig_notation(4, "notation-wide.svg")
    fig_top()
    fig_fix_side(2, "fix-side.svg")
    fig_fix_side(3, "fix-side-wide.svg")
    fig_last()
    fig_cases(2, "cases.svg")
    fig_cases(3, "cases-wide.svg")
    fig_case2(1, "case2.svg")
    fig_case2(3, "case2-wide.svg")
    fig_icon()
