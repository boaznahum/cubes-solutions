"""The cut-out photos of the Polaris guide on one sheet, without rings: is a white piece missing, does a hand show?

Run:  python3 tools/polaris-cube/photos_look.py OUT.png [NUMBER ...]     (0 to 11, the order of PAGE_PHOTOS; none: all)
      --lines: the whole photo with its traced outline instead, to correct the outline in figures.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
import figures as F  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

args = [a for a in sys.argv[1:] if a != "--lines"]
if not args:
    sys.exit(__doc__)
W, tiles = 620, []
for k in [int(x) for x in args[1:]] or range(len(F.PAGE_PHOTOS)):
    out, photo, marks = F.PAGE_PHOTOS[k]
    if "--lines" in sys.argv:
        im = Image.open(os.path.join(F.PHOTOS, photo)).convert("RGBA")
        o = F.OUTLINES[photo]
        ImageDraw.Draw(im).line(o + [o[0]], fill=(255, 0, 255, 255), width=1)
    else:
        im = F.cutout(photo).crop(F.around(photo))
    tiles.append(im.resize((W - 20, im.height * (W - 20) // im.width), Image.LANCZOS))
rows = [tiles[i:i + 3] for i in range(0, len(tiles), 3)]
sheet = Image.new("RGB", (W * 3, sum(max(t.height for t in r) + 10 for r in rows)), (252, 250, 246))
y = 0
for r in rows:
    for n, t in enumerate(r):
        sheet.paste(t, (n * W, y), t)
    y += max(t.height for t in r) + 10
sheet.save(args[0])
