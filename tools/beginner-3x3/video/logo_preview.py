"""A preview for Boaz: the logo on finished frames of the 3x3 films and on one thumbnail (#216). No film or thumbnail is made again.

    python3 logo_preview.py FILMS_DIR OUTDIR      # FILMS_DIR: part1-story-v2-real.mp4 ... in 1920 x 1080

OUTDIR gets a-*.png (the whole logo) and b-*.png (only its letter B, without the shelf behind it), for the same pictures.
Needs ffmpeg, Pillow, and node with playwright (the B is drawn from logo.svg).
"""
import io
import os
import re
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "..", "..", "..", "guides", "assets", "logo")
FRAMES = [("video-1-opening", "part1-story-v2-real.mp4", 3), ("video-2-cube", "part1-story-v2-real.mp4", 40),
          ("video-3-two-cubes", "part3-step2-v2-real.mp4", 60)]
VIDEO = (14, 14, 50)                      # left, top, height, on a picture of 1280 x 720
THUMBNAIL = (640, 580, 100)               # middle, top, height: under the arrow
SHOT = """const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 2048, height: 2048 } });
let s = ''; for await (const c of process.stdin) s += c;
await p.setContent('<style>body{margin:0}svg{display:block;width:2048px;height:2048px}</style>' + s);
process.stdout.write(await p.screenshot({ omitBackground: true })); await b.close(); })();"""


def letter():
    svg = open(os.path.join(LOGO, "logo.svg"), encoding="utf-8").read()
    svg = re.sub(r'<rect [^>]*/><image [^>]*/><rect [^>]*/>', "", svg, count=1)       # the shelf, dimmed
    png = subprocess.run(["node", "-e", SHOT], input=svg.encode(), capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    return im.crop(im.getchannel("A").getbbox())


def put(im, logo, x, y, height, middle=False):
    small = logo.resize((round(logo.width * height / logo.height), height), Image.LANCZOS)
    im.paste(small, (x - small.width // 2 if middle else x, y), small)


def main():
    films, out = sys.argv[1:]
    os.makedirs(out, exist_ok=True)
    logos = {"a": Image.open(os.path.join(LOGO, "logo-documents.png")).convert("RGBA"), "b": letter()}
    pictures = {}
    for name, film, at in FRAMES:
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(at), "-i", os.path.join(films, film), "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"],
                             capture_output=True, check=True).stdout
        pictures[name] = Image.open(io.BytesIO(png)).convert("RGB")
    for which, logo in logos.items():
        for name, picture in pictures.items():
            im, k = picture.copy(), picture.width / 1280
            put(im, logo, *(round(v * k) for v in VIDEO))
            im.save(os.path.join(out, f"{which}-{name}.png"), optimize=True)
        im = Image.open(os.path.join(HERE, "thumbnails", "2-step1.png")).convert("RGB")
        put(im, logo, *THUMBNAIL, middle=True)
        im.save(os.path.join(out, f"{which}-thumbnail.png"), optimize=True)


if __name__ == "__main__":
    main()
