"""One picture for a talk about the leaflet's method: every case of the last layer by colours alone (side RIGHT), with its recipe.
Each recipe is tried on the colours before it is drawn.

    python3 tools/redi-barrel/last_layer_picture.py OUT.svg
"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "redi-barrel")]
import figures as G  # noqa: E402
import model as M  # noqa: E402

LETTER = {"R": "1", "L": "2", "D": "3"}
GOOD = {n: M.COLOUR[M.place(n)] for n in ("UF", "UL", "UB", "UR")}


def after(colours, recipe):
    """The colours of the four top places after a recipe in letters; nothing else may look different."""
    moves = " ".join(LETTER[m[0]] + ("i" if m.endswith("'") else "") for m in recipe.split())
    now = {p: M.COLOUR[p] for p in M.EDGES}; now.update({M.place(n): c for n, c in colours.items()}); st = M.run(moves)
    new = {M.app(st[p], p): now[p] for p in M.EDGES}
    assert all(st[c] == M.ID for c in M.CORNERS) and all(new[p] == M.COLOUR[p] for p in M.EDGES if p[1] != 1)
    return {n: new[M.place(n)] for n in GOOD}


ONE, TWO, SWAP = "L R' L' R", "R' L R L'", "D' R L R' L' D"
CASES = [  # title, colours at the top, arrows, recipe, what it becomes, lines below
    ("3 wrong, front goes RIGHT", dict(UF="green", UR="blue", UL="red"), [("UF", "UR"), ("UR", "UL"), ("UL", "UF")], ONE, None, ["the correct one is at the back"]),
    ("3 wrong, front goes LEFT", dict(UF="blue", UL="green", UR="red"), [("UF", "UL"), ("UL", "UR"), ("UR", "UF")], TWO, None, ["the correct one is at the back"]),
    ("4 wrong", dict(UF="yellow", UB="red", UL="green", UR="blue"), [], ONE, 3, ["then 3 are wrong"]),
    ("2 swapped, neighbours", dict(UF="blue", UL="red"), [("UF", "UL")], SWAP, None, ["hold them front and left"]),
    ("2 swapped, opposite", dict(UL="green", UR="blue"), [("UL", "UR")], TWO, 3, ["hold them left and right;", "then they are neighbours"]),
]


def main(out):
    w, h = 620, 1150
    f = G.Fig(w, h, "The cases of the last layer"); f.p.append(f'<rect width="{w}" height="{h}" fill="#fff"/>')
    f.text(310, 32, "Last layer at the top: all the cases", 24, True, "ink")
    for k in range(6):
        cx, y = 160 + 300 * (k % 2), 70 + 365 * (k // 2); cy = y + 135
        if k == 0:
            f.text(cx, y, "The letters", 20, True, "ink"); f.barrel(cx, cy, M.start(), r=88)
            for letter, where in (("R", "UFR"), ("L", "UFL"), ("D", "DFR")):
                px, py = f.at(cx, cy, G.middle(where), 88)
                f.p.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="15" fill="#fff" stroke="{G.LINE}" stroke-width="2"/><text x="{px:.1f}" y="{py + 7:.1f}" font-size="20" font-weight="700" fill="{G.LINE}" text-anchor="middle">{letter}</text>')
            f.text(cx, y + 274, "solved: each edge = the corner", 16, cls="ink"); f.text(cx, y + 296, "on its RIGHT", 16, True, "ink")
            continue
        title, top, arrows, recipe, left, lines = CASES[k - 1]
        now = {**GOOD, **top}; end = after(now, recipe); wrong = [n for n in GOOD if end[n] != GOOD[n]]
        if title == "2 swapped, opposite": assert end == {**GOOD, **CASES[3][1]}
        elif title == "4 wrong": assert len(wrong) == 3
        else: assert not wrong
        if k == 3: assert len([n for n in GOOD if now[n] != GOOD[n]]) == 4
        st = M.start(); paint = {M.place(n): c for n, c in now.items()}
        f.text(cx, y, title, 20, True, "ink")
        f.barrel(cx, cy, st, lambda p, paint=paint: paint.get(p), 88, {M.place(n): G.PINK for n in GOOD if now[n] != GOOD[n]})
        for a, b in arrows: f.goes(cx, cy, a, b, 88, both=title.startswith("2"))
        f.text(cx, y + 276, recipe, 25, True, "ink")
        for i, t in enumerate(lines): f.text(cx, y + 301 + 21 * i, t, 16, cls="ink")
    with open(out, "w") as file:
        file.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{G.STYLE.split("@media")[0]}</style>' + "\n".join(f.p) + "</svg>\n")


if __name__ == "__main__":
    main(sys.argv[1])
