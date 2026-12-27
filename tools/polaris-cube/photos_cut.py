"""Makes everything in photos/ white outside a box round the cube, so that only the cube, its table and the fingers that
hold it are left. The size stays, because other tools hold points measured on these photos in pixels.

    python3 tools/polaris-cube/photos_cut.py            # all photos of BOXES; a second run changes nothing more
    python3 tools/polaris-cube/photos_cut.py --check    # does each outline and point that a tool measured lie in its box?

A new photo: add its box (left, top, right, bottom), in thousandths of its width."""
import glob
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BOXES = {
    "case13-a-orange-and-blue-stars-yellow-star-on-white-face.jpg": (0, 231, 766, 1014),
    "case13-b-red-star-between-two-yellow-corners.jpg": (138, 317, 828, 972),
    "failed-alg-after-8-turns.jpg": (97, 369, 752, 1048),
    "failed-alg-before-white-top-orange-front.jpg": (190, 186, 828, 807),
    "leaves-10-own-corner-wrong-places-orange-green-yellow.jpg": (190, 379, 966, 1128),
    "leaves-11-0-before-correct-corner.jpg": (105, 272, 952, 1117),
    "leaves-11-2-after-up-twist.jpg": (76, 500, 845, 1331),
    "leaves-11-3-after-down.jpg": (234, 552, 1000, 1283),
    "leaves-11-4-after-second-twist.jpg": (0, 545, 1000, 1331),
    "leaves-11-5-after-up.jpg": (241, 379, 1000, 1276),
    "leaves-11-6-after-third-twist.jpg": (7, 455, 862, 1283),
    "leaves-11-7-after-down-result.jpg": (179, 300, 1000, 1152),
    "leaves-12-own-leaf-in-wrong-place.jpg": (131, 14, 931, 783),
    "leaves-1a-case.jpg": (310, 28, 1000, 766),
    "leaves-1b-case.jpg": (362, 7, 1000, 828),
    "leaves-2-three-corners.jpg": (293, 166, 1000, 855),
    "leaves-3-source-corner-twisted.jpg": (207, 86, 948, 869),
    "leaves-4-target-corner-twisted-blue-in-front.jpg": (52, 14, 910, 807),
    "leaves-5-after-right-up.jpg": (190, 59, 1000, 855),
    "leaves-6-source-corner-twisted-again.jpg": (241, 0, 1000, 724),
    "leaves-7-after-right-down-leaf-home.jpg": (86, 0, 966, 690),
    "leaves-8-second-example-orange-star.jpg": (0, 283, 828, 1245),
    "leaves-9a-example2-start-orange-star.jpg": (17, 397, 628, 1014),
    "leaves-9b-example2-before-turn-blue-star-at-source.jpg": (172, 593, 800, 1197),
    "leaves-9c-example2-after-turn-white-star-at-source.jpg": (234, 621, 707, 1083),
    "leaves-9d-example2-source-twisted.jpg": (293, 621, 745, 1083),
    "leaves-9e-example2-turned-back-leaf-at-target.jpg": (259, 679, 697, 1080),
    "midturn-1-red-star-side.jpg": (110, 203, 931, 1000),
    "midturn-2-yellow-star-front.jpg": (97, 317, 845, 1131),
    "result-1-green-and-orange-star.jpg": (76, 234, 1000, 1166),
    "result-2-orange-star-on-yellow-face.jpg": (28, 517, 793, 1331),
    "result-3-white-star-on-orange-face.jpg": (138, 303, 945, 1145),
    "result-4-yellow-star-on-white-face.jpg": (0, 255, 986, 1328),
    "run2-before-1-orange-star-in-front.jpg": (97, 276, 848, 1021),
    "run2-before-2-hold-white-face-in-front.jpg": (0, 207, 834, 1069),
    "run2-result-stars-solved.jpg": (41, 531, 772, 1262),
    "run2-turning-position-right-and-left-corners.jpg": (10, 428, 772, 1200),
    "start-cube-red-blue.jpg": (0, 283, 917, 1152),
    "start-cube-white-red-green.jpg": (0, 283, 834, 1100),
    "start-turning-blue.jpg": (10, 428, 966, 1324),
    "start-turning-orange.jpg": (0, 228, 707, 1097),
    "start-turning-red.jpg": (0, 334, 883, 1255),
    "start-turning-white.jpg": (0, 345, 759, 1200),
    "start-turning-yellow.jpg": (0, 283, 952, 1200),
}


def box(name, im):
    return tuple(min(m, round(v * im.width / 1000)) for v, m in zip(BOXES[name], (im.width, im.height) * 2))


def cut():
    for name in BOXES:
        path = os.path.join(HERE, "photos", name)
        im = Image.open(path).convert("RGB")
        b, out = box(name, im), Image.new("RGB", im.size, "white")
        out.paste(im.crop(b), b[:2])
        if max(abs(p - q) for p, q in zip(im.resize((60, 80)).tobytes(), out.resize((60, 80)).tobytes())) > 12:
            out.save(path, quality=93)
            print("cut", name)


def check():
    """Reads the tools as text: a photo's name, then the points (x, y) or ("NAME", x, y) up to the next photo."""
    bad = 0
    for tool in glob.glob(os.path.join(HERE, "*.py")) + [os.path.join(HERE, "..", "..", "guides", "polaris-cube", "figures.py")]:
        if os.path.samefile(tool, __file__):
            continue
        parts = re.split(r'"([\w-]+\.jpg)"', open(tool, encoding="utf-8").read())
        for name, text in zip(parts[1::2], parts[2::2]):
            if name not in BOXES:
                continue
            text = text.split("\n\n")[0]
            points = [(int(x), int(y)) for x, y in re.findall(r"\((?:\"[\w-]+\", )?(\d+), (\d+)\)", text)]
            a, b, c, d = box(name, Image.open(os.path.join(HERE, "photos", name)))
            out = [p for p in points if not (a - 2 <= p[0] <= c + 2 and b - 2 <= p[1] <= d + 2)]
            bad += len(out)
            print(f"{os.path.basename(tool)} {name}: {len(points)} points" + (f", OUTSIDE {(a, b, c, d)}: {out}" if out else ""))
    print("WRONG" if bad else "ok: every measured point is in its box")
    return bad


if __name__ == "__main__":
    sys.exit(1 if check() else 0) if "--check" in sys.argv else cut()
