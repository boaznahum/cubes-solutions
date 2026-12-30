"""One picture for the eye: the guide's drawing and the app's, side by side, with their names.   python3 beside.py STILLS_DIR APP_DIR OUT.png NAME ...      (stills.py; look.cjs with APP_DIR)"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

stills, app, out, *names = sys.argv[1:]
N, HEAD = 760, 90
sheet = Image.new("RGB", (2 * N, HEAD + N * len(names)), (244, 243, 240))
d = ImageDraw.Draw(sheet)
font = ImageFont.load_default(48)
for i, (title, folder) in enumerate((("Guide", stills), ("App", app))):
    d.text(((i + .5) * N, HEAD / 2 + 8), title, fill=(30, 30, 30), font=font, anchor="mm")
    for k, name in enumerate(names):
        im = Image.open(os.path.join(folder, name + ".png")).convert("RGBA")
        w = im.width
        im = im.crop((int(.14 * w), int(.14 * w), int(.86 * w), int(.86 * w))).resize((N - 30, N - 30), Image.LANCZOS)
        sheet.paste(im, (i * N + 15, HEAD + k * N + 5), im)
sheet.save(out)
