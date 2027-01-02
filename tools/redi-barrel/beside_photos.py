"""The solved barrel as drawn, beside Boaz's photos, each from the photo's side; below, one turn in its middle (no photo of it yet).

    python3 tools/redi-barrel/heic_to_jpg.py PHOTOS        # once: the six photos from Drive, in a folder outside the repository
    python3 tools/redi-barrel/beside_photos.py PHOTOS OUT.svg
    NODE_PATH=$(npm root -g) COLS=1 node tools/svg-preview.js OUT.png OUT.svg

The photos are private: PHOTOS and OUT must lie outside the repository, and the tool refuses anything else.
"""
import base64, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "guides/redi-barrel"))
import barrel as B, figures as F, model as M

photos, out = (pathlib.Path(a).resolve() for a in sys.argv[1:3])
assert ROOT not in out.parents and ROOT not in photos.parents and photos != ROOT, "the photos never go in the repository"
# photo, the eye (round to the right, up), the picture rolled clockwise
SIDES = [("5013", 0, 89.99, 110), ("5014", 0, -89.99, -100), ("5015", 0, 0, -90), ("5016", -90, 0, -90), ("5017", 90, 0, -90)]
f = F.Fig(300 * len(SIDES), 1000, "The drawing beside the photos")
for k, (photo, yaw, pitch, roll) in enumerate(SIDES):
    x = 300 * k
    data = base64.b64encode((photos / f"IMG_{photo}s.jpg").read_bytes()).decode()
    f.p.append(f'<image x="{x + 5}" y="5" width="290" height="387" href="data:image/jpeg;base64,{data}"/>')
    f.barrel(x + 150, 520, M.start(), view=B.View(yaw, pitch), roll=roll); f.text(x + 150, 650, photo)
for x, deg in ((300, 0), (750, 60), (1200, 120)):
    f.barrel(x, 810, F.part_turn(M.start(), M.NUMBER["1"], deg)); f.text(x, 980, f"corner 1, {deg} degrees")
out.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f.w} {f.h}">{F.STYLE}' + "\n".join(f.p) + "</svg>")
