"""Do the logo's places fit (#216)? Every thumbnail of the three guides drawn again with the logo, the cubes taken from the finished one, English and Hebrew: only the first line may change,
nothing may touch the logo or leave the picture. And a finished Hebrew one without the logo comes out exactly as it is. Writes nothing into the guides.

    python3 tools/logo_on_test.py OUTDIR           # the new pictures and one sheet of them, to look at
"""
import importlib
import os
import subprocess
import sys
import types

from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import logo_on  # noqa: E402
import thumb_he  # noqa: E402

GUIDES = ("beginner-3x3", "2x2", "bandaged-5x5")
if len(sys.argv) > 2:                                                # one guide, in a program of its own: each has its own make.py
    guide, out = sys.argv[1:]
    folder = os.path.join(HERE, guide, "video")
    os.chdir(folder)
    sys.path.insert(0, folder)
    sys.argv = ["thumb.py", out, out]
    if guide == "bandaged-5x5":                                      # its thumb.py needs Blender and draws at once: only its words and places are taken, with the same font from the 3x3
        sys.path[:0] = [os.path.join(HERE, "beginner-3x3", "video")]
        sys.modules["real3d"] = types.SimpleNamespace(K=importlib.import_module("make"))
        sys.modules["realistic"] = types.SimpleNamespace()
        K = types.SimpleNamespace(__file__=os.path.join(folder, "thumb.py"))
        exec(compile(open("thumb.py", encoding="utf-8").read().split("\nos.makedirs(OUTDIR")[0], "thumb.py", "exec"), K.__dict__)
    else:
        K = importlib.import_module("thumb")
    for n, (name, label, words, *_) in K.LIST.items():
        old, start = Image.open(f"thumbnails/{n}-{name}.png").convert("RGB"), 262

        def put(im, *_):
            im.paste(old.crop((0, start, 1280, 720)), (0, start))
        K.put = put
        if hasattr(K, "T"):
            K.T.put = put
        new = K.thumbnail(label, words, "", "") if guide == "bandaged-5x5" else K.thumbnail(out, label, words, "", "")
        box = ImageChops.difference(old, new).convert("L").point(lambda v: 255 * (v > 40)).getbbox()          # (the arrow is drawn over itself: its edges get a little stronger)
        assert box and box[1] >= 30 and box[3] <= 150 and box[2] < 1250, (guide, name, box)
        assert logo_on.there(new) and not logo_on.there(old), (guide, name)
        new.save(f"{out}/{guide}-{n}.png")
        puzzle, videos = thumb_he.WORDS[guide]
        he = videos[f"{n}-{name}"]
        assert not ImageChops.difference(thumb_he.thumbnail(f"thumbnails/{n}-{name}.png", puzzle, *he), Image.open(f"thumbnails/{n}-{name}-he.png").convert("RGB")).getbbox(), (guide, name, "the finished Hebrew one changes")
        h = thumb_he.thumbnail(f"{out}/{guide}-{n}.png", puzzle, *he)
        x, y, size = logo_on.ON_THUMBNAIL
        assert ImageChops.difference(h.crop((x + size, y, x + size + 10, y + size)).convert("L"), h.crop((2, y, 12, y + size)).convert("L")).getextrema()[1] < 12, (guide, name, "Hebrew words touch the logo")
        h.save(f"{out}/{guide}-{n}-he.png")
    print(f"ok: {guide}: {len(K.LIST)} thumbnails, English and Hebrew")
else:
    out = os.path.abspath(sys.argv[1])
    os.makedirs(out, exist_ok=True)
    codes = [subprocess.run([sys.executable, __file__, g, out]).returncode for g in GUIDES]
    files = sorted(f for f in os.listdir(out) if f.endswith(".png") and f != "sheet.png")
    sheet = Image.new("RGB", (4 * 430, -(-len(files) // 4) * 245), "#888")
    for i, f in enumerate(files):
        sheet.paste(Image.open(os.path.join(out, f)).convert("RGB").resize((420, 236), Image.LANCZOS), (i % 4 * 430, i // 4 * 245))
    sheet.save(os.path.join(out, "sheet.png"))
    sys.exit(any(codes))
