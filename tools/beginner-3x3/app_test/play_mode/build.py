"""Puts the pictures into page.html, the suggestion of a play mode (#211); the result is published as a private page, not on the site.
    python3 tools/beginner-3x3/app_test/play_mode/build.py CAP PLACES OUT.html      (CAP: from pictures.cjs, also with "solved"; PLACES: from places.cjs)"""
import base64, io, json, os, sys  # noqa: E401
from PIL import Image
cap, places, out = sys.argv[1:4]


def data(f, width, q):
    im = Image.open(f).convert("RGB")
    b = io.BytesIO()
    im.resize((width, round(im.height * width / im.width)), Image.LANCZOS).save(b, "WEBP", quality=q)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


names = [f"{n}{k}" for n in (1, 2, 3, 4, 5, 6, 7, "step2", "solved") for k in "ab"]
apps = [("3x3", "beginner-3x3-320"), ("Bandaged 5x5", "bandaged-5x5-step2-320"), ("Skewb", "skewb-320"), ("2x2, Hebrew", "2x2-360-he"), ("Polaris", "polaris-cube-320")]
page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page.html")).read()
for mark, value in (("/*IMAGES*/{}", {n: data(f"{cap}/{n}.png", 716, 82) for n in names}), ("/*PLACES*/[]", [[w, data(f"{places}/{f}.png", 440, 80)] for w, f in apps])):
    assert page.count(mark) == 1, mark
    page = page.replace(mark, json.dumps(value, ensure_ascii=False))
open(out, "w").write(page)
print(out, len(page) // 1024, "KB")
