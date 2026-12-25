"""Boaz's own photos of the cube -> a set that the tests can use.   python3 test/real_set.py FOLDER DIR
FOLDER: his photos as they are in Drive, "Photos of the cube" (HEIC: pip install pillow-heif). Never in git, never public.
Makes DIR/real/NAME/1.jpg ... 6.jpg and truth.json. What each photo shows was read by eye, row by row; joined: the squares (0 to 24) that are one long tile.
A new set of photos: add it to SETS."""
import glob
import json
import os
import sys

from PIL import Image, ImageOps
try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass
LOW = [[15, 20], [16, 21], [17, 22], [18, 23], [19, 24]]
SETS = {"2026-12-22": [
    ("IMG_4683", "YYYYY YWYYW YYYYY YWOOY YYYYY", []),
    ("IMG_4684", "GRGGG GRGGG GYGOG OBWYG GWGYG", [[0, 5], [1, 6], [2, 7], [3, 8], [4, 9]]),
    ("IMG_4685", "WGWRW RRWRB WRWWW RORGO WRWWW", [[3, 8]]),
    ("IMG_4686", "BGBOB BWRYW BWBBB BBBBB BBBBB", LOW),
    ("IMG_4687", "RWRWR WGBBR RGRGR ROROR ROROR", LOW),
    ("IMG_4688", "OBOWO GWOYO OBOGO OROGO OBOGO", [LOW[0], LOW[2], LOW[3], LOW[4]])]}
if __name__ == "__main__":
    have = {os.path.basename(f).split(".")[0].upper(): f for f in glob.glob(os.path.join(sys.argv[1], "*.*"))}
    for name, photos in SETS.items():
        out = os.path.join(sys.argv[2], "real", name)
        os.makedirs(out, exist_ok=True)
        for n, (f, _, _) in enumerate(photos, 1):
            im = ImageOps.exif_transpose(Image.open(have[f])).convert("RGB")
            im.thumbnail((2016, 2016))
            im.save(os.path.join(out, f"{n}.jpg"), quality=92)
        json.dump({"seen": [s.replace(" ", "") for _, s, _ in photos], "joined": [j for _, _, j in photos]}, open(os.path.join(out, "truth.json"), "w"))
        print("made", out)
