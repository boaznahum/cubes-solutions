"""Pictures side by side in one, to look at several screens of an app at once.   python3 tools/cube-infra/side_by_side.py OUT.png PICTURE..."""
import sys

from PIL import Image

out, *files = sys.argv[1:]
pictures = [Image.open(f).convert("RGB") for f in files]
sheet, x = Image.new("RGB", (sum(p.width + 20 for p in pictures), max(p.height for p in pictures)), (200, 120, 60)), 0
for p in pictures:
    sheet.paste(p, (x, 0))
    x += p.width + 20
sheet.save(out)
