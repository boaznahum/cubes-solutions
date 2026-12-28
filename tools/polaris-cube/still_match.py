"""The two rough stills of the new shape beside the photos: at rest (start-cube-red-blue.jpg) and with all corners
half twisted (start-turning-yellow.jpg). Uses the QA's photo_match.py for the camera.

    python3 still_match.py OUT.jpg
"""
import os
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import photo_match as M  # noqa: E402

P = M.P
# Points read by the QA on start-turning-yellow.jpg (600 x 800), enlarged: three tips of the yellow star (the fourth is
# behind the thumb; a twist moves no star) and the 4 cube corners of the front (on their own diagonals, so a twist
# doesn't move them either). Held front F, top L.
TWISTED = ("start-turning-yellow.jpg", (0, 150, 600, 750), "ULF", 60, None, [
    ("F-L", 342, 278), ("F-U", 515, 500), ("F-D", 92, 480),
    ("ULF", 565, 275), ("DLF", 75, 220), ("DRF", 45, 707), ("URF", 497, 712)])


def main():
    P.build()
    sheet, font = Image.new("RGB", (1640, 1690), "white"), ImageFont.load_default(40)
    pen = ImageDraw.Draw(sheet)
    pen.text((410, 35), "The real puzzle", font=font, fill="#222", anchor="mm")
    pen.text((1230, 35), "NEW 6", font=font, fill="#222", anchor="mm")
    for row, (name, box, view, twist, turning, points) in enumerate((M.REST, TWISTED)):
        photo = Image.open(os.path.join(HERE, "photos", name)).convert("RGB")
        x, e = M.fit(view, None, points, box[2] - box[0])
        print(name, "error in pixels", e.round(1).tolist())
        with tempfile.TemporaryDirectory() as d:
            M.draw(x, view, twist, None, photo.size, os.path.join(d, "x.png"))
            ours = Image.open(os.path.join(d, "x.png")).copy()
        back = Image.new("RGB", photo.size, "#F4F3F0")
        back.paste(ours, (0, 0), ours)
        for col, im in enumerate((photo, back)):
            sheet.paste(im.crop(box).resize((810, 800), Image.LANCZOS), (col * 830, 70 + row * 820))
    sheet.save(sys.argv[1], quality=88)


if __name__ == "__main__":
    main()
