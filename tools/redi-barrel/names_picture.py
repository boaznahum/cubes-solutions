"""One picture for a talk about the leaflet's method: the names of the pieces and layers, and the two sides an edge can be on.

    python3 tools/redi-barrel/names_picture.py OUT.svg
"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "redi-barrel")]
import figures as G  # noqa: E402
import model as M  # noqa: E402

INK = "#1f1f1c"


def other_side():
    """The other solved pattern: each end edge in the place above or below its own, lying flat."""
    st = M.start()
    def ways(p):
        todo = [(p, M.ID)]; seen = {p}
        for x, m in todo:
            yield x, m
            for a in M.CORNERS:
                if M.dot(a, x) == 2 and (y := M.app(M.third(a), x)) not in seen: seen.add(y); todo.append((y, M.mul(M.third(a), m)))
    for p in M.EDGES:
        if p[1]: st[p] = next(m for x, m in ways(p) if x == (p[0], -p[1], p[2]))
    assert all(M.flat_end(st, p) == (0, -p[1], 0) for p in M.EDGES if p[1])
    return st


def label(f, x, y, text, to, anchor="start"):
    f.line([(x - 6 if anchor == "start" else x + 6, y - 6), to], INK, 2)
    f.p.append(f'<circle cx="{to[0]:.1f}" cy="{to[1]:.1f}" r="4.5" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    f.text(x, y, text, 19, True, "ink", anchor)


def main(out):
    f = G.Fig(620, 890, "The names of the pieces, and the two sides of an edge"); f.p.append('<rect width="620" height="890" fill="#fff"/>')
    f.text(310, 32, "1. The names", 24, True, "ink")
    cx, cy, r = 310, 190, 105; f.barrel(cx, cy, M.start(), r=r)
    spot = lambda w, dy=0: (f.at(cx, cy, G.middle(w), r)[0], f.at(cx, cy, G.middle(w), r)[1] + dy)
    label(f, 462, 150, "corner", spot("UFR")); label(f, 462, 205, "middle edge", spot("FR"))
    label(f, 158, 90, "edge", spot("UF", 12), "end")
    for y, t in ((150, "first layer"), (228, "middle layer"), (300, "last layer")): f.text(20, y, t, 19, True, "ink", "start")
    f.text(310, 372, "first layer at the top, one hole in front", 17, cls="ink")
    f.line([(20, 400), (600, 400)], "#bfbdb5", 1.5)
    f.text(310, 438, "2. Look at the blue edge in front", 24, True, "ink")
    f.text(310, 466, "On which side is the blue corner?", 18, cls="ink")
    for cx, st, word, corner in ((160, other_side(), "LEFT", "UFL"), (460, M.run("y"), "RIGHT", "UFR")):
        cy = 620; edge, mate = M.at(st, M.place("UF")), M.at(st, M.place(corner)); assert M.COLOUR[edge] == M.COLOUR[mate] == "blue"      # the same colour in both pictures
        grey = lambda p, st=st: None if M.app(st[p], p)[1] == 1 else "grey"
        f.barrel(cx, cy, st, grey, r, {edge: G.PINK, mate: G.PINK})
        f.text(cx, 800, word, 26, True, "ink"); f.text(cx, 826, f"blue corner on the {word.lower()}", 17, cls="ink")
    f.text(310, 868, "Both are good. Use the same side in the first and the last layer.", 18, True, "ink")
    with open(out, "w") as file:
        file.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f.w} {f.h}">{G.STYLE.split("@media")[0]}</style>' + "\n".join(f.p) + "</svg>\n")


if __name__ == "__main__":
    main(sys.argv[1])
