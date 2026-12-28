"""The red side of a "photo beside the drawing" picture of photo_match.py, flattened to a square: photo left, drawing right.

    python3 tools/polaris-cube/red_side_flat.py review/25-rest-NEW.jpg OUT.jpg

The corners of the red side were read by eye on the picture; they hold as long as photo_match.py keeps its view.
"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_measure import square  # noqa: E402

N = 800
PHOTO, DRAWING = [(144, 111), (509, 185), (734, 534), (381, 627)], [(983, 125), (1338, 190), (1562, 520), (1209, 627)]
im = Image.open(sys.argv[1]).convert("RGB")
sheet = Image.new("RGB", (2 * N + 20, N), "white")
for i, quad in enumerate((PHOTO, DRAWING)):
    sheet.paste(square(im, quad, N), (i * (N + 20), 0))
sheet.save(sys.argv[2], quality=88)
