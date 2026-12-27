#!/usr/bin/env python3
"""Pictures of test/look.cjs side by side, to look at in one go.   python3 test/sheet.py DIR OUT.png [ACROSS] [part of the names ...]"""
import glob, os, sys
from PIL import Image
d, out, across, *want = sys.argv[1:] + (['5'] if len(sys.argv) < 4 else [])
ims = [Image.open(f).convert('RGB') for f in sorted(glob.glob(os.path.join(d, '*.png'))) if not want or any(w in f for w in want)]; n = int(across); w = max(i.width for i in ims) + 6; h = max(i.height for i in ims) + 6
m = Image.new('RGB', (w * min(n, len(ims)), h * -(-len(ims) // n)), '#888')
for k, i in enumerate(ims): m.paste(i, (k % n * w, k // n * h))
m.save(out); print(len(ims), m.size)
