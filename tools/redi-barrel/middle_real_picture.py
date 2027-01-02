"""One picture for a talk about the leaflet's method: the realistic barrel, the blue middle place with its own edge and with another blue edge.
Needs what real3d_guide.py needs; half a minute.

    python3 -B tools/redi-barrel/middle_real_picture.py OUT.svg
"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
TARGET = sys.argv[1]; sys.argv[1:] = []
import real3d_guide as RG  # noqa: E402

G, M, B = RG.G, RG.M, RG.B
RG.LIGHT = {}                                                            # one plastic for the whole piece, as on the real barrel
FR = M.place("FR")


def main():
    G.Fig.barrel = RG.barrel
    f = G.Fig(620, 430, "The blue middle place, with its own edge and with another blue edge"); f.p.append('<rect width="620" height="430" fill="#fff"/>')
    f.text(310, 34, "The place in the middle, between two blue corners", 22, True, "ink")
    for cx, seq, kind, word, line in ((160, "y", "long edge", "CORRECT", "the middle edge"), (460, "y 2 1 2i 1i", "end edge", "WRONG", "a blue edge of the last layer")):
        st = M.run(seq); edge = M.at(st, FR); assert M.kind(edge) == kind and M.COLOUR[edge] == "blue"
        show = {edge, M.at(st, M.place("UFR")), M.at(st, M.place("DFR"))}; assert {M.COLOUR[p] for p in show} == {"blue"}
        f.barrel(cx, 205, st, lambda p, show=show: None if p in show else "grey", 125, {}, view=B.View(45, 14))
        f.text(cx, 388, word, 24, True, "ink"); f.text(cx, 414, line, 18, cls="ink")
    keys = [e[0] for e in f.p if not isinstance(e, str)]; os.makedirs(RG.STORE, exist_ok=True)
    RG.blender([k for k in keys if not os.path.exists(RG.file_of(k))])
    RG.OUT = os.path.dirname(os.path.abspath(TARGET)); RG.finish(os.path.splitext(os.path.basename(TARGET))[0], f)      # writes OUT/NAME.svg


main()
