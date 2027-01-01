"""Take the background out of a photo of a puzzle, for the top of a guide (how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, section 4).

    pip install rembg onnxruntime pillow
    python3 tools/photo-cutout.py PHOTO.jpg OUT.png        # cropped, at most 800 px; the first run loads 170 MB
    python3 tools/photo-cutout.py PHOTO.jpg OUT.png --look LOOK.png     # also on white and on dark, side by side
    python3 tools/photo-cutout.py PHOTO.jpg OUT.webp --size 900         # another size (3 points for each one shown on a phone); webp is lighter

Look at the result. A box round it, or a part of the puzzle gone: ask for a new photo, don't patch it.
"""
import sys

from PIL import Image
from rembg import new_session, remove

args = sys.argv[1:]
look = args[args.index("--look") + 1] if "--look" in args else None
size = int(args[args.index("--size") + 1]) if "--size" in args else 800
if len(args) != 2 + 2 * bool(look) + 2 * ("--size" in args):
    sys.exit(__doc__)
im = remove(Image.open(args[0]).convert("RGB"), session=new_session("isnet-general-use"))
im = im.crop(im.getchannel("A").point(lambda a: 255 * (a > 40)).getbbox())
im.thumbnail((size, size))          # only ever smaller, never blown up
im.save(args[1], optimize=True, quality=90)
if look:
    both = Image.new("RGB", (2 * im.width + 80, im.height + 40), "#fcfbf7")
    both.paste("#1b1c1a", (im.width + 40, 0, both.width, both.height))
    for x in (20, im.width + 60):
        both.paste(im, (x, 20), im)
    both.save(look)
print(args[1], im.size)
