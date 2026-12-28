"""The picture for the question "how do you bring the corners to their places?": mixed corners, and all 8 in place.

    python3 corners_question.py OUT.png        # needs bpy, pillow, numpy; about 20 seconds

Stars and leaves are grey. The right one comes from the left one by model.py's step1(). Some corners are still twisted
where they sit: around every face the 4 corners have one colour in common, but don't all show it. Needs real3d.py and
the step1() of model.py (both came from the guide's branch, 2026-12-26).
"""
import os
import random
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real3d as P  # noqa: E402
import model as M  # noqa: E402  (real3d.py puts the guide's folder on the path)

rng, mixed = random.Random(12), M.START
for _ in range(40):
    mixed = M.run(M.cname(rng.choice(M.CORNERS)) + rng.choice(("", "'")), mixed)
    if rng.random() < 0.4:
        mixed = M.run(M.cname(rng.choice(M.CORNERS)).lower() + rng.choice(("", "'")), mixed)
placed = M.step1(mixed, [])
assert not M.corners_placed(mixed) and M.corners_placed(placed)

sheet = Image.new("RGB", (1600, 860), "#F4F3F0")
draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(44)
with tempfile.TemporaryDirectory() as folder:
    for i, (state, title) in enumerate(((mixed, "Mixed corners"), (placed, "In place, some still twisted"))):
        path = os.path.join(folder, f"{i}.png")
        P.picture(state, path, cube=True, grey=[q for q in P.OUTLINES if q[0] != "corner"], yaw=20, pitch=22, px=780, samples=48, scale=3.6)
        cube = Image.open(path)
        sheet.paste(cube, (10 + i * 800, 70), cube)
        draw.text((400 + i * 800, 70), title, font=font, fill="#2b2b2b", anchor="mm")
sheet.save(sys.argv[1])
