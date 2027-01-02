"""One picture for a talk about the leaflet's method: the corners R, L and D and their turns.

    python3 tools/redi-barrel/letters_picture.py OUT.svg
"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "redi-barrel")]
import barrel as B  # noqa: E402
import figures as G  # noqa: E402
import model as M  # noqa: E402

ROWS = [("R", "1", "top right corner"), ("L", "2", "top left corner"), ("D", "3", "bottom right corner")]


def main(out):
    w, h = 620, 1060
    f = G.Fig(w, h, "The corners R, L and D and their turns"); f.p.append(f'<rect width="{w}" height="{h}" fill="#fff"/>')
    for k, (letter, number, words) in enumerate(ROWS):
        y = 34 + 345 * k; f.text(310, y, f"{letter} = {words}", 22, True, "ink")
        corner = M.NUMBER[number]; view = G.VIEW = B.View(0, -12 if letter == "D" else 32)      # the turn of a bottom corner: seen from a little below
        f.at = lambda cx, cy, p, r=G.R, v=view: (cx + r * v.flat(p)[0], cy - r * v.flat(p)[1])
        if letter == "D": f.text(310, y + 24, "(seen from a little below)", 16, cls="ink")
        for cx, sign, way in ((160, "", "clockwise"), (460, "'", "anticlockwise")):
            f.barrel(cx, y + 138, M.start(), lambda p: M.COLOUR[corner] if p == corner else "grey", 85, view=view)
            f.turn(cx, y + 138, number + ("i" if sign else ""), 85)
            f.text(cx, y + 290, letter + sign, 30, True, "ink"); f.text(cx, y + 312, way, 17, cls="ink")
    with open(out, "w") as file:
        file.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{G.STYLE.split("@media")[0]}</style>' + "\n".join(f.p) + "</svg>\n")


if __name__ == "__main__":
    main(sys.argv[1])
