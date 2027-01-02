"""One picture for a talk about the leaflet's method: the realistic barrel with the blue edge in front put in the two possible ways,
seen from the front and from the side. Needs what real3d_guide.py needs; half a minute.

    python3 -B tools/redi-barrel/flat_real_picture.py OUT.svg
"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
TARGET = sys.argv[1]; sys.argv[1:] = []
import real3d_guide as RG  # noqa: E402
from leaflet_two_swapped import twin  # noqa: E402

G, M, B = RG.G, RG.M, RG.B
RG.LIGHT = {}                                                            # one plastic for the whole piece, as on the real barrel
UF = M.place("UF")


def shown(st):
    st = M.run("flip", st)
    while M.COLOUR[M.at(st, UF)] != "blue": st = M.run("y", st)
    return st


def main():
    G.Fig.barrel = RG.barrel
    f = G.Fig(620, 870, "The blue edge in front, put in the two ways"); f.p.append('<rect width="620" height="870" fill="#fff"/>')
    f.text(310, 34, "The same place, the same colour", 24, True, "ink")
    for cx, st, flat, word in ((160, M.start(), True, "Flat part on TOP"), (460, twin("blue"), False, "Flat part in FRONT")):
        st = shown(st); edge = M.at(st, UF); assert (M.flat_end(st, edge) == M.UP) == flat and M.COLOUR[edge] == "blue"
        label = f'<text x="{cx}" y="{188 + 70 * (not flat) + 6}" font-size="22" font-weight="700" fill="#fff" text-anchor="middle">flat</text>'
        hide = lambda p, st=st: None if M.app(st[p], p)[1] == 1 else "grey"
        for cy, view in ((258, G.VIEW), (630, B.View(75, 12))): f.barrel(cx, cy, st, hide, 125, {}, view=view)
        f.p.append(label); f.text(cx, 76, word, 21, True, "ink"); f.text(cx, 818, "it fits" if flat else "it doesn't fit", 21, True, "ink")
    f.text(310, 446, "from the front", 18, cls="ink"); f.text(310, 784, "from the side", 18, cls="ink")
    f.text(310, 852, "The blue edge is the piece in the middle, between red and blue.", 18, cls="ink")
    keys = [e[0] for e in f.p if not isinstance(e, str)]; os.makedirs(RG.STORE, exist_ok=True)
    RG.blender([k for k in keys if not os.path.exists(RG.file_of(k))])
    RG.OUT = os.path.dirname(os.path.abspath(TARGET))      # finish() writes OUT/NAME.svg
    RG.finish(os.path.splitext(os.path.basename(TARGET))[0], f)


main()
