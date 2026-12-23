"""Does the realistic cube turn the same way as the drawn one? Every kind of turn, stopped at a fifth of the way.

    python3 realistic_turns.py OUTDIR       # OUTDIR/turns.png: the realistic cube above, the drawn one below (about 1 minute)

Look at each pair: same layer, same direction. Until 2026-12-22 half turns such as F2 and y2 went the other way.
"""
import os
import sys

OUT = os.path.abspath(sys.argv[1])
sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", "240", "6"]
import realistic as Q  # noqa: E402

Q.SIZE, Q.SAMPLES = 240, 6
import real3d as R  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

MOVES = ("U2 F2 r2 f2 Uw2 Fw2 Rw2 y2 z2 x2 D2 Dw2 l2 Lw2 E2 "
         "Uw Uw' Fw Fw' Rw Rw' Lw Lw' Dw Dw' d r' l f M").split()
state = R.K.start("solve")
keys = [Q.cube_key(R.K, state, "all", m, .2) for m in MOVES]
os.makedirs(OUT, exist_ok=True)
Q.draw_missing(R, OUT, [k for k in keys if not os.path.exists(Q.file_of(OUT, k))])
sheet = Image.new("RGB", (15 * 160, 4 * 180), (200, 204, 210))
pen = ImageDraw.Draw(sheet)
for i, (m, k) in enumerate(zip(MOVES, keys)):
    x, y = i % 15 * 160, i // 15 * 360
    im = Image.open(Q.file_of(OUT, k)).convert("RGBA").resize((160, 160))
    sheet.paste(im, (x, y + 18), im)
    big = Image.new("RGB", (200 * R.K.SS, 200 * R.K.SS), "white")
    R.K.draw_cube(ImageDraw.Draw(big), state, "all", m, .2, (), (100, 100, 17))
    sheet.paste(big.resize((160, 160)), (x, y + 190))
    pen.text((x + 4, y + 2), m, font=R.K.font(8), fill="black")
sheet.save(os.path.join(OUT, "turns.png"))
