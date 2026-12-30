"""The whole guide as it looks on an iPhone (390 wide), cut into sheets of 5 columns, to read it all at once before a push.
Run: python3 phone_page.py OUTDIR     writes OUTDIR/ph0.png, ph1.png ...; prints the height, and the width if it is wider than the phone
"""
import os
import subprocess
import sys

from PIL import Image

PAGE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/polaris-cube/index.html"))
H, COLUMNS = 1900, 5


SHOT = """const { chromium } = require('playwright'); (async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + process.argv[1]);
  const missing = await p.evaluate(async () => { const all = [...document.images];
    await Promise.all(all.map(i => { i.loading = 'eager'; return i.decode().catch(() => 0); }));
    return all.filter(i => !i.naturalWidth).map(i => i.getAttribute('src')); });
  console.log('wide:', await p.evaluate(() => document.documentElement.scrollWidth), ' missing pictures:', missing.join(' ') || 'none');
  await p.screenshot({ path: process.argv[2], fullPage: true }); await b.close(); })()"""


def main(out):
    shot = os.path.join(out, "phone.png")
    subprocess.run(["node", "-e", SHOT, PAGE, shot], check=True)
    im = Image.open(shot)
    parts = range(0, im.height, H)
    for n in range(0, len(parts), COLUMNS):
        sheet = Image.new("RGB", (COLUMNS * 400, H), "white")
        for k, y in enumerate(parts[n:n + COLUMNS]):
            sheet.paste(im.crop((0, y, 390, min(y + H, im.height))), (k * 400, 0))
        sheet.save(os.path.join(out, f"ph{n // COLUMNS}.png"))
    print(im.height, "high,", len(parts), "columns")


if __name__ == "__main__":
    Image.MAX_IMAGE_PIXELS = None
    main(sys.argv[1])
