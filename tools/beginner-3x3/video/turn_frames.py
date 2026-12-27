"""Some frames of one turn with a floating face, the realistic cube, in one row: to compare two ways of drawing it.

    python3 turn_frames.py OUT.png CUBES_DIR                          # as the scripts beside this file draw it
    python3 turn_frames.py OUT.png CUBES_DIR OTHER/tools/beginner-3x3/video     # as another checkout draws it (git worktree)

The turn: F' undone by F with the left face floating ("On the left, white on the side" in part2-step1-v2.txt).
"""
import os
import sys

out, folder = map(os.path.abspath, sys.argv[1:3])
where = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, where)
os.chdir(where)
import make as K  # noqa: E402
import realistic  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

PARTS, W, H = (0.1, 0.3, 0.5, 0.7, 0.9), 500, 460
K.SOLVE[0] = "solve-v2.txt"
st, new = K.start("solve_step1 F'"), K.outlined("white orange")
os.makedirs(folder, exist_ok=True)
keys = [K.cube_key(st, "all", "F", t, new, ("left",), K.FAR) for t in PARTS]
realistic.draw_all(folder, [k for k in keys if not os.path.exists(realistic.file_of(folder, k))], K)
sheet, K.Real.folder = Image.new("RGB", (W * len(PARTS), H)), folder
for i, t in enumerate(PARTS):
    im = realistic.background(W * K.SS, H * K.SS).copy()
    K.draw_cube(im, ImageDraw.Draw(im), st, "all", "F", t, new, (300, 260, 54), faces=("left",))
    sheet.paste(im.resize((W, H), Image.LANCZOS), (W * i, 0))
sheet.save(out)
