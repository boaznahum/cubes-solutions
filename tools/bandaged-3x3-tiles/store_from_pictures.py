"""Fill the store of real3d_guide.py with the cubes that are already in the guide's pictures, so that nothing is drawn again.

    python3 -B tools/bandaged-3x3-tiles/store_from_pictures.py STORE     then real3d_guide.py --store STORE

For a new session, whose store is empty. Run it BEFORE you change figures.py, look.json or the drawing code: it takes the
n-th cube of a picture for the n-th cube that figures.py asks for, and stops when the numbers are not the same."""
import base64
import os
import re
import sys
import tempfile

store = os.path.abspath(sys.argv[1])
sys.argv[1:] = ["--store", store]
import real3d_guide as R  # noqa: E402
import figures as F  # noqa: E402

os.makedirs(store, exist_ok=True)
R.FLAT_CUBE, F.cube, F.OUT = F.cube, R.cube, os.path.join(tempfile.mkdtemp(), "img")
sys.argv[1:] = []
F.draw_all()
found = {}
for name in sorted(F.DRAWN):
    if name == "icon.svg":
        continue
    keys = R.PLACE.findall(open(os.path.join(F.OUT, name), encoding="utf-8").read())
    old = re.findall(r'<image href="data:image/webp;base64,([^"]+)"', open(os.path.join(R.GUIDE, "img", name), encoding="utf-8").read())
    assert len(keys) == len(old), f"{name}: {len(keys)} cubes asked for, {len(old)} in the picture"
    for k, data in zip(keys, old):
        assert found.setdefault(k, data) == data, f"{name}: the same cube was drawn in two ways"
for k, data in found.items():
    with open(R.file_of(k, store), "wb") as f:
        f.write(base64.b64decode(data))
print(f"{len(found)} cubes in {store}")
