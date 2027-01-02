"""The drawing of the Polaris app before and after a change, side by side, for the eye (#140).

python3 tools/polaris-cube/drawing_look.py BEFORE_ROOT AFTER_ROOT OUTDIR
ROOT: a checkout of this repository. OUTDIR gets pairs.png sheets and prints how many pixels differ.
Pictures: the arrows of every movement (dark), guiding pages with outlines, the live cube, and a page
whose picture was emptied and came back."""
import os
import subprocess
import sys

from PIL import Image, ImageChops, ImageDraw

before, after, out = (os.path.abspath(a) for a in sys.argv[1:4])
HERE = os.path.dirname(os.path.abspath(__file__))
env = {**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()}


def run(*cmd):
    r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=600)
    print(cmd[1], r.stdout.strip()[-300:], r.stderr.strip()[-300:])


for name, root in (("before", before), ("after", after)):
    d = os.path.join(out, name)
    os.makedirs(d, exist_ok=True)
    run("node", os.path.join(root, "apps/polaris-cube/test/arrow_look.cjs"), d)
    for page in (2, 3, 4, 6, 9, 14):
        run("node", os.path.join(HERE, "../cube-infra/polaris_page.cjs"), f"{d}/page-{page:02}.png", str(page), root)
    run("node", os.path.join(HERE, "drawing_back.cjs"), root, d)

names = sorted(f for f in os.listdir(f"{out}/after") if f.endswith(".png"))
pairs = []
for f in names:
    if not os.path.exists(f"{out}/before/{f}"):
        print("only after:", f)
        continue
    a, b = (Image.open(f"{out}/{n}/{f}").convert("RGB") for n in ("before", "after"))
    diff = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0) if a.size == b.size else None
    n = diff.histogram()[255] if diff else "other size"
    print(f, "pixels that differ:", n)
    w = 390
    a, b = (i.resize((w, i.height * w // i.width)) for i in (a, b))
    pair = Image.new("RGB", (2 * w + 10, a.height + 20), "red")
    pair.paste(a, (0, 20))
    pair.paste(b, (w + 10, 20))
    ImageDraw.Draw(pair).text((4, 4), f"{f}: before | after", fill="white")
    pairs.append(pair)
for k in range(0, len(pairs), 4):
    group = pairs[k:k + 4]
    sheet = Image.new("RGB", (sum(p.width for p in group) + 20 * len(group), max(p.height for p in group)), "gray")
    x = 0
    for p in group:
        sheet.paste(p, (x, 0))
        x += p.width + 20
    sheet.save(f"{out}/pairs-{k // 4}.png")
    print(f"{out}/pairs-{k // 4}.png")
