"""Puts the pictures of guide_look.cjs side by side, for the eye:   python3 test/sheet.py OUTDIR [how many in a row]   writes OUTDIR/sheet0.jpg ..."""
import glob, os, sys
from PIL import Image
folder, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5
pics = [Image.open(f).convert('RGB') for f in sorted(glob.glob(os.path.join(folder, '*.png')))]
w, h = max(p.width for p in pics), min(760, max(p.height for p in pics))
for k in range(0, len(pics), n):
    sheet = Image.new('RGB', (w * n, h), 'white')
    for i, p in enumerate(pics[k:k + n]): sheet.paste(p.crop((0, 0, w, min(h, p.height))), (i * w, 0))
    sheet.save(os.path.join(folder, f'sheet{k // n}.jpg'), quality=88)
print(len(pics), 'pictures')
