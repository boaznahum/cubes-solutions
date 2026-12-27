"""Boaz's photos of his Five Axis 5x5 (2026-12-27) into photos/: at most 1600 px, no place data (EXIF), with names.

    python3 tools/shengshou-five-axis-5x5/photos_in.py FOLDER      # FOLDER: the uploads, named HASH-image.jpg
"""
import os
import sys

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {"028a4a89": "solved-white-top-blue-red", "b7f7cbfc": "solved-white-top-red-green",
         "3c941bbc": "solved-white-top-green-blue", "91950c85": "mixed-1", "2f686af5": "mixed-2", "c1c311d4": "mixed-3",
         "54d100dd": "layers-half-turned", "e7f036b3": "solved-red-face", "fb5e3195": "solved-blue-face",
         "2b63745a": "solved-green-face", "b619229c": "solved-yellow-from-above", "bb158fe8": "solved-white-from-above"}
for key, name in NAMES.items():
    photo = ImageOps.exif_transpose(Image.open(os.path.join(sys.argv[1], key + "-image.jpg"))).convert("RGB")
    clean = Image.new("RGB", photo.size)
    clean.paste(photo)
    clean.thumbnail((1600, 1600))
    clean.save(os.path.join(HERE, "photos", name + ".jpg"), quality=88)
    print(name, photo.size, clean.size)
