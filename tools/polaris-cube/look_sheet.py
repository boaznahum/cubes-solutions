"""Some pictures of the guide on one sheet, as on its light page. Run: python3 look_sheet.py OUT.png WIDTH_OF_EACH FILE..."""
import sys

from PIL import Image

out, w, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = [Image.open(f).convert("RGBA") for f in files]
ims = [im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) for im in ims]
sheet = Image.new("RGB", (sum(im.width + 20 for im in ims), max(im.height for im in ims)), (251, 250, 247))
x = 0
for im in ims:
    sheet.paste(im, (x, 0), im)
    x += im.width + 20
sheet.save(out)
