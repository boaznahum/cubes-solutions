"""For photo_drawn.py: where the photo shows only one side of a leaf enough to read its colour, two leaves are possible.
This makes one sheet: every other side of such leaves that the drawing shows at all, photo (left) and the number of the
surface (right), four times as large, to choose a pixel of it for SPOTS in photo_drawn.py.

    python3 -B tools/polaris-cube/photo_unsettled.py SHEET.png name ...        # all photos of one example
"""
import sys

SHEET, NAMES = sys.argv[1], sys.argv[2:]
sys.argv = [sys.argv[0], "--fit", *NAMES]
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
import photo_drawn as P  # noqa: E402

P.R.build()
P.mixed(P.PHOTOS[NAMES[0]][2].split(":")[0])
tiles = []
for name in NAMES:
    im, x, base, found = P.SEEN[name]
    after = P.run(P.PHOTOS[name][2].split(":")[1])
    ident = P.IDENT[name]
    for n, (q, i) in enumerate(P.SIDES):
        if q[0] != "leaf" or after[q][5:] not in P.UNSETTLED or n in found:
            continue
        ys, xs = np.nonzero(ident == n + 1)
        if len(ys) < 40:
            continue
        cx, cy = int(np.median(xs)), int(np.median(ys))
        box = (cx - 40, cy - 40, cx + 40, cy + 40)
        a = im.crop(box).resize((320, 320), Image.LANCZOS)
        b = im.copy()
        px = np.asarray(b).copy()
        px[ident == n + 1] = (255, 0, 255)
        b = Image.fromarray(px).crop(box).resize((320, 320), Image.NEAREST)
        t = Image.new("RGB", (650, 345), "white")
        t.paste(a, (0, 25)), t.paste(b, (325, 25))
        ImageDraw.Draw(t).text((4, 4), f"{name}: {P.side_name(n)}  first photo's place {after[q][5:]}: "
                               f"{' or '.join(P.UNSETTLED[after[q][5:]][:3])}, {len(ys)} px, middle {cx},{cy}", fill="black")
        tiles.append(t)
        print(name, P.side_name(n), "=", after[q][5:], P.UNSETTLED[after[q][5:]], len(ys), "px at", cx, cy)
sheet = Image.new("RGB", (1960, 350 * max(1, -(-len(tiles) // 3))), "white")
for k, t in enumerate(tiles):
    sheet.paste(t, (k % 3 * 655, k // 3 * 350))
sheet.save(SHEET)
