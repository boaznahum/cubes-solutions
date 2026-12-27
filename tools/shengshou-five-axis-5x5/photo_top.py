"""The photo at the top of the page: Boaz's own puzzle with the background taken away.

    pip install rembg onnxruntime pillow
    python3 -B tools/shengshou-five-axis-5x5/photo_top.py [photo.jpg]     # writes the guide's img/photo.png
"""
import os
import sys

from PIL import Image
from rembg import new_session, remove

HERE = os.path.dirname(os.path.abspath(__file__))
photo = sys.argv[1] if len(sys.argv) > 1 else "solved-white-top-blue-red.jpg"
im = remove(Image.open(os.path.join(HERE, "photos", photo)).convert("RGB"), session=new_session("isnet-general-use"))
im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox())
im.thumbnail((800, 800))
im.save(os.path.join(HERE, "../../guides/shengshou-five-axis-5x5/img/photo.png"), optimize=True)
print(im.size)
