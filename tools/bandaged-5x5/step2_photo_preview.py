"""Preview (Boaz 2026-12-21): his cube (step2_photo_cube.TILES) after Dw', the flat-on-white
picture's moves Fw' d' Fw, with red outlines on all six faces: front, right and top as usual,
left, back and bottom as shadow faces floating outside the cube.
Usage: python3 step2_photo_preview.py OUT.svg
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1])
sys.argv = sys.argv[:1]
sys.path.insert(0, HERE)
import step2_photo_cube as P            # chdirs to the guide folder
import figures as G
M = P.M

st = M.run("Dw'", P.build(P.TILES))
loc = M.where(st)
inv = {v: k for k, v in loc.items()}
own = next(t for t in M.EDGE_TILES if {loc[t[0]], loc[t[1]]} == {P.pos("D12"), P.pos("D22")})
seq = "Fw' d' Fw"
blk = M.step2_blockers(st, seq, own_tile=own)
show = lambda hp: hp in G.STEP2_SHOW
s = 15
w, h = 640, 400
ox, oy = 330, 165
f = G.Fig(w, h, "Your cube after Dw': red outlines where a tile blocks Fw' d' Fw, hidden faces as shadows")
f.text(w / 2, 22, "Your cube after Dw': can I do Fw' d' Fw?", 17, True)
G.cube(f, st, ox, oy, s, track=[loc[x] for x in own], show=show, blk=blk, shadows=True)
f.text(w / 2, h - 12, "Red outline: a tile lying so blocks the moves. Left, back and bottom float outside, seen through the cube.", 12, cls="muted")
with open(OUT, "w") as fh:
    fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{f.label}">{G.STYLE}'
             + "\n".join(f.p) + "</svg>\n")
print("legal:", M.legal(seq, st, M.BARS), " blockers:", len(blk))
