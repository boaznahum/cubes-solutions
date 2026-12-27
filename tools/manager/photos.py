"""Pass Boaz's photos on to the sessions of a cube, without looking at them.

    python3 tools/manager/photos.py 2x2 /path/one.jpg /path/two.jpg ...

Saves them as tools/<guide>/photos/new-DATE-1.jpg, ... at most 1600 pixels, without place data (EXIF).
The Guide or App session looks at them, gives them names and writes the README.
"""
import sys, time
from pathlib import Path
from PIL import Image, ImageOps

folder = Path(__file__).resolve().parents[1] / sys.argv[1]
if not folder.is_dir():
    sys.exit(f"no folder {folder}")
(folder / "photos").mkdir(exist_ok=True)
stamp = time.strftime("new-%Y-%m-%d-%H%M")
first = 1  # goes on after photos of the same minute, never over them
while (folder / "photos" / f"{stamp}-{first}.jpg").exists():
    first += 1
for number, path in enumerate(sys.argv[2:], first):
    photo = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    clean = Image.new("RGB", photo.size)
    clean.paste(photo)
    clean.thumbnail((1600, 1600))
    out = folder / "photos" / f"{stamp}-{number}.jpg"
    if out.exists():
        sys.exit(f"{out} is there already")
    clean.save(out, quality=88)
    print(out.relative_to(folder.parents[1]))
