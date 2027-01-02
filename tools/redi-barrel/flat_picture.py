"""One picture for a talk about the leaflet's method: the same place with a flat edge, and with the other edge of its colour, not flat.

    python3 tools/redi-barrel/flat_picture.py OUT.svg
"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "redi-barrel")]
import figures as G  # noqa: E402
import model as M  # noqa: E402
from leaflet_two_swapped import twin  # noqa: E402

UF = M.place("UF")


def main(out):
    f = G.Fig(620, 430, "A flat edge and one that is not flat"); f.p.append('<rect width="620" height="430" fill="#fff"/>')
    f.text(310, 34, "The blue edge in front: is it flat?", 24, True, "ink")
    for cx, st, flat, word, line in ((160, M.start(), True, "FLAT", "level with the top"), (460, twin("blue"), False, "NOT FLAT", "its flat side is in front")):
        st = M.run("flip", st)                                          # the layer with only this one edge exchanged comes to the top
        while M.COLOUR[M.at(st, UF)] != "blue": st = M.run("y", st)
        edge = M.at(st, UF); assert sum(M.flat_end(st, M.at(st, M.place(n))) != M.UP for n in ("UF", "UR", "UB", "UL")) == (not flat)
        assert M.COLOUR[edge] == "blue" and (M.flat_end(st, edge) == M.UP) == flat
        grey = lambda p, st=st: None if M.app(st[p], p)[1] == 1 else "grey"
        f.barrel(cx, 200, st, grey, 105, {edge: G.PINK})
        f.text(cx, 374, word, 26, True, "ink"); f.text(cx, 402, line, 18, cls="ink")
    with open(out, "w") as file:
        file.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f.w} {f.h}">{G.STYLE.split("@media")[0]}</style>' + "\n".join(f.p) + "</svg>\n")


if __name__ == "__main__":
    main(sys.argv[1])
