"""The guide's pictures with Boaz's real cube (#245): shape and colours from guides/bandaged-3x3-tiles/look.json, drawn by
cube3d.py. figures.py draws every picture; this only swaps the cube itself. The hidden sides beside it stay flat.

    pip install bpy pillow numpy                     # Blender as a Python package
    python3 -B tools/bandaged-3x3-tiles/real3d_guide.py [--store DIR] [--out DIR] [--samples N] [--count] [part of a name ...]

Run it in place of figures.py, after every change there or in look.json; then page.py. With names: only those pictures.
--store: a folder that keeps every drawn cube: a change of arrows or words only then takes seconds. --count: only say how
many cubes there are to draw. --out: another folder than the guide's img/.
"""
import argparse
import base64
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles")
sys.path[:0] = [HERE, GUIDE]
opt = argparse.ArgumentParser()
opt.add_argument("names", nargs="*")
opt.add_argument("--out", default=os.path.join(GUIDE, "img"))
opt.add_argument("--store")
opt.add_argument("--samples", type=int, default=16)
opt.add_argument("--count", action="store_true")
opt.add_argument("--render", help="for the script itself: draw the cubes of this list into the store")
opt = opt.parse_args()
PARTS = 4                       # Blender uses all processors already; more at once only fills the pauses between two cubes
UNIT, HALF = 114, (2.72, 3.12)  # pixels for one piece's side: three for each point on a phone; half the picture, in s
FLAT = {"white": "#f4f4ef", "yellow": "#e9e93a", "blue": "#3768b4", "green": "#43a543", "red": "#cf3d3d", "orange": "#f5743c", "grey": "#a9a9a7"}
#                               the hidden sides: the colours that the drawn cube comes out in
LIFT = .055                     # how far a real tile stands out from the flat cube
PLACE = re.compile(r'<image data-cube="([^"]*)"')


def cube(sh, p, ox, oy, s):
    """In place of figures.cube: only a mark that says which cube comes here."""
    import figures as F
    if F.BW:                                            # the black-and-white sheet stays flat, with its letters
        return FLAT_CUBE(sh, p, ox, oy, s)
    k = "/".join(f'{F.colour_of(p, c, b)}:{"".join(map(str, n))}:{"_".join("".join(map(str, q)) for q in ps)}' for c, n, ps, b in p.tiles if n in F.VIEW)
    w, h = (x * s for x in HALF)
    sh.p.append(f'<image data-cube="{k}" x="{ox - w:.1f}" y="{oy - h:.1f}" width="{2 * w:.1f}" height="{2 * h:.1f}"/>')


def key_tiles(key):
    trio = lambda t: tuple(int(x) for x in re.findall(r"-?\d", t))
    return [(c, trio(n), tuple(trio(q) for q in ps.split("_"))) for c, n, ps in (t.split(":") for t in key.split("/"))]


def file_of(key, store):
    """Its name knows the cube, the look, the samples and the drawing code."""
    code = "".join(open(os.path.join(HERE, f)).read() for f in ("cube3d.py", "../2x2/cube3d.py", "../../guides/bandaged-3x3-tiles/look.json"))
    return os.path.join(store, hashlib.sha1(repr((key, opt.samples, UNIT, HALF, code)).encode()).hexdigest()[:16] + ".webp")


def render(listed):
    """Draw the cubes of a list; one process of several."""
    import cube3d as C
    w, h = (round(2 * x * UNIT) for x in HALF)
    for key in json.load(open(listed)):
        sc = C.B.scene(opt.samples)
        C.cube(key_tiles(key))
        C.B.guide_view(sc, 2 * max(HALF) / math.sqrt(1.5), w, h)
        path = file_of(key, opt.store)
        C.B.rim(C.B.render(sc)).save(path + ".part", "WEBP", quality=88, method=6)
        os.replace(path + ".part", path)


def main():
    import figures as F
    start, tmp = time.time(), tempfile.mkdtemp()
    store = os.path.abspath(opt.store or os.path.join(tmp, "store"))
    os.makedirs(store, exist_ok=True)
    global FLAT_CUBE
    FLAT_CUBE = F.cube
    F.cube, F.OUT = cube, os.path.join(tmp, "img")
    F.HEX.update(FLAT)
    ring = F.ring
    F.ring = lambda ps, n, inset, out=0.0: ring(ps, n, inset, out or (0 if F.BW else LIFT))          # outlines lie on the raised tiles
    sys.argv[1:] = opt.names
    F.draw_all()
    names = [n for n in sorted(F.DRAWN) if n != "icon.svg"]                # the icon stays flat
    text = {n: open(os.path.join(F.OUT, n), encoding="utf-8").read() for n in names}
    keys = sorted({k for t in text.values() for k in PLACE.findall(t)})
    todo = [k for k in keys if not os.path.exists(file_of(k, store))]
    print(f"{len(names)} pictures, {len(keys)} different cubes, {len(todo)} to draw", flush=True)
    if opt.count:
        return
    runs = []
    for i in range(min(PARTS, len(todo))):
        listed = os.path.join(tmp, f"{i}.json")
        json.dump(todo[i::PARTS], open(listed, "w"))
        runs.append(subprocess.Popen([sys.executable, "-B", __file__, "--render", listed, "--store", store, "--samples", str(opt.samples)], stdout=subprocess.DEVNULL))
    while any(r.poll() is None for r in runs):
        time.sleep(1)
    assert not any(r.returncode for r in runs), "a cube wasn't drawn"
    data = {k: base64.b64encode(open(file_of(k, store), "rb").read()).decode() for k in keys}
    os.makedirs(opt.out, exist_ok=True)
    for n, t in text.items():
        t = PLACE.sub(lambda m: f'<image href="data:image/webp;base64,{data[m[1]]}"', t)
        with open(os.path.join(opt.out, n), "w", encoding="utf-8") as f:
            f.write(t)
    if not opt.names:
        for old in {x for x in os.listdir(opt.out) if x.endswith(".svg")} - set(names) - {"icon.svg"}:
            os.remove(os.path.join(opt.out, old))
            print("gone:", old)
    shutil.rmtree(tmp)
    print(f"wrote {len(names)} pictures in {time.time() - start:.0f} s", flush=True)


if __name__ == "__main__":
    render(opt.render) if opt.render else main()
