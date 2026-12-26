"""Phone pictures of the changed parts of the guide, for a yes before they go live: PNG files on the session's own branch
(the QA, 2026-12-26: no artifact, publishing one can wait for a click and hold the session).

    WIDTH=390 SCALE=2 NODE_PATH=$(npm root -g) node tools/bandaged-5x5/page-cuts.js guides/bandaged-5x5/index.html SHOTS "#step3" "#step4" ...
    python3 tools/bandaged-5x5/preview_parts.py SHOTS OUTDIR "part1.png|0-752|1-step3-goal.png" "part3.png||2-step6.png" ...

Each part: the screenshot that page-cuts.js made in SHOTS, from-to in the page's pixels from its top (empty = all), the new file's name.
Commit OUTDIR (previews/...) alone, so that it never goes to main with the work."""
import os
import sys

from PIL import Image

shots, out, *parts = sys.argv[1:]
os.makedirs(out, exist_ok=True)
for part in parts:
    name, cut, new = part.split("|")
    im = Image.open(os.path.join(shots, name)).convert("RGB")
    if cut:
        top, end = (2 * int(x) for x in cut.split("-"))
        im = im.crop((0, top, im.width, min(im.height, end)))
    im.quantize(256).save(os.path.join(out, new), optimize=True)
    print(os.path.join(out, new), im.size, os.path.getsize(os.path.join(out, new)) // 1024, "KB")
