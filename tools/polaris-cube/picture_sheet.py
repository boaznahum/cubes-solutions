"""Pictures of the Polaris guide side by side on one sheet, with their names, to look at many at once after a new layout.

    python3 tools/polaris-cube/picture_sheet.py OUT.png COLUMNS WIDTH NAME ...      NAME: m-right, s1-ex-1 ... (img/NAME.webp)
"""
import os
import sys

from PIL import Image, ImageDraw

IMG = os.environ.get("IMG") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube", "img")      # IMG=DIR: drafts in another folder


def main():
    out, cols, w, *names = sys.argv[1:]
    cols, w, cells = int(cols), int(w), []
    for n in names:
        im = Image.open(os.path.join(IMG, n + ".webp")).convert("RGBA")
        im = im.resize((w, round(im.height * w / im.width)))
        cell = Image.new("RGB", (w + 10, im.height + 24), "white")
        cell.paste(im, (5, 22), im)
        ImageDraw.Draw(cell).text((6, 4), n, fill="black")
        cells.append(cell)
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    sheet, y = Image.new("RGB", (cols * (w + 10), sum(max(c.height for c in r) for r in rows)), "white"), 0
    for r in rows:
        for k, c in enumerate(r):
            sheet.paste(c, (k * (w + 10), y))
        y += max(c.height for c in r)
    sheet.save(out)


if __name__ == "__main__":
    main()
