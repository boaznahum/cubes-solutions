"""Puts pictures of figures_look.cjs on one sheet, to look at many at once.

Run:  python3 tools/polaris-cube/figures_sheet.py FOLDER NAME WIDTH COLUMNS OUT.png NUMBER ...
      (NAME: phone, dark or desk; WIDTH: of each picture; NUMBER: of the figure)
"""
import sys

from PIL import Image

if len(sys.argv) < 7:
    sys.exit(__doc__)
folder, name, width, columns, out = sys.argv[1:6]
width, columns, gap = int(width), int(columns), 16
ims = [Image.open(f"{folder}/{name}-{int(n):02d}.png").convert("RGB") for n in sys.argv[6:]]
ims = [i.resize((width, i.height * width // i.width)) for i in ims]
rows = [ims[k:k + columns] for k in range(0, len(ims), columns)]
size = (columns * (width + gap), sum(max(i.height for i in r) + gap for r in rows))
sheet = Image.new("RGB", size, (200, 0, 200))
y = 0
for r in rows:
    for k, i in enumerate(r):
        sheet.paste(i, (k * (width + gap), y))
    y += max(i.height for i in r) + gap
sheet.save(out)
