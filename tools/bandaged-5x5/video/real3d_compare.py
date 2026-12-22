"""Check real3d.py's picture against the video's own drawing: both side by side, same state and turn.

    python3 real3d_compare.py REAL.png OUT.png solved Rw 0.4      # the same words as for real3d.py
"""
import os
import sys

REAL, OUT, WHAT, TURN, PART = (sys.argv[1:] + ["-", "0"])[:5]
sys.argv = ["make.py", os.devnull, "--check"]
import make as K  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

real = Image.open(REAL).convert("RGB")
flat = Image.new("RGB", (real.height * K.SS, real.height * K.SS), "white")
state = K.M.SOLVED if WHAT == "solved" else K.start(WHAT) if WHAT == "solve" else K.M.run(WHAT, check=True)
s = real.height / 11.5
K.draw_cube(ImageDraw.Draw(flat), state, "all", None if TURN == "-" else TURN, float(PART),
            place=(real.height / 2, real.height / 2, s))
out = Image.new("RGB", (real.width + real.height, real.height))
out.paste(flat.resize((real.height, real.height)), (0, 0))
out.paste(real, (real.height, 0))
out.save(OUT)
