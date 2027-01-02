"""Boaz's photos (HEIC, from Drive, in a folder outside the repository) as JPEG, upright and without the data in the file.

    pip install pillow-heif && python3 -I tools/redi-barrel/heic_to_jpg.py FOLDER      # NAME.heic -> NAME.jpg, and NAMEs.jpg, small
"""
import pathlib, sys
import pillow_heif
from PIL import Image, ImageOps
pillow_heif.register_heif_opener()
for f in sorted(p for p in pathlib.Path(sys.argv[1]).iterdir() if p.suffix.lower() == '.heic'):
    im = ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    clean = Image.new('RGB', im.size); clean.paste(im)
    clean.save(f.with_suffix('.jpg'), quality=95)
    clean.thumbnail((1500, 1500)); clean.save(f.with_name(f.stem + 's.jpg'), quality=88)
    print(f.name, im.size)
