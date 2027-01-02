"""The pictures of the big cubes guide with the realistic cube (#339): figures.py draws each picture, this only puts a Blender drawing
of the same cube (cube3d.py, guides/big-cubes/look.json) where figures.py has a flat one. Outlines, arrows and words stay where they are.

    pip install bpy pillow numpy scikit-image
    python3 -B tools/big-cubes/real3d_guide.py [--out FOLDER] [--store FOLDER] [--samples N]

Run it instead of figures.py before a push. --store keeps every drawn cube (default: a folder in the system's own for temporary files),
so after a change of words or arrows nothing is drawn again; a change of the look, of cube3d.py or of N draws all. Two drawings at a time."""
import argparse
import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "big-cubes")
sys.path[:0] = [HERE, GUIDE]
import figures as G  # noqa: E402

OPT = argparse.ArgumentParser()
OPT.add_argument("--out", default=os.path.join(GUIDE, "img"))
OPT.add_argument("--store", default=os.path.join(tempfile.gettempdir(), "big-cubes-drawn"))
OPT.add_argument("--samples", type=int, default=32)
OPT.add_argument("--part", help="for the script itself: K/N, draw only these cubes")
OPT = OPT.parse_args()
WIDE, HIGH = 1.5, 1.7                                           # the picture of a cube, in sides of the cube
PIXELS = (780, 884)                                             # 3 for each point of the biggest cube on a phone, with a side of 170
LOOK = b"".join(open(os.path.join(*p), "rb").read() for p in ((GUIDE, "look.json"), (HERE, "cube3d.py")))


def key(cell):
    what = json.dumps([cell.n, sorted([p, sorted([w, c] for w, c in sides.items())] for p, sides in cell.pieces().items())])
    return hashlib.sha1(LOOK + what.encode() + str((OPT.samples, PIXELS)).encode()).hexdigest()[:16]


def stored(cell): return os.path.join(OPT.store, key(cell) + ".webp")


def shoot(cell):
    import cube3d as C
    sc = C.scene(OPT.samples)
    C.cube(cell.n, cell.pieces())
    C.B.guide_view(sc, cell.n * HIGH, *PIXELS)
    img = C.B.rim(C.B.render(sc))
    img.save(stored(cell) + ".part", "WEBP", quality=80, method=6)
    os.replace(stored(cell) + ".part", stored(cell))


def body(cell, x, y, s):
    data = base64.b64encode(open(stored(cell), "rb").read()).decode()
    return f'<image x="{x - WIDE / 2 * s:.1f}" y="{y - HIGH / 2 * s:.1f}" width="{WIDE * s:.1f}" height="{HIGH * s:.1f}" href="data:image/webp;base64,{data}"/>'


def main():
    os.makedirs(OPT.store, exist_ok=True)
    cells = {}
    G.body = lambda c, *at: cells.setdefault(key(c), c) and ""
    for f in G.PICTURES: f()
    todo = [c for _, c in sorted(cells.items()) if not os.path.exists(stored(c))]
    if OPT.part:                                                # a part of the work, in a process of its own
        k, n = map(int, OPT.part.split("/"))
        for c in [c for i, c in enumerate(sorted(cells)) if i % n == k]:
            if not os.path.exists(stored(cells[c])): shoot(cells[c])
        return
    print(len(cells), "different cubes,", len(todo), "to draw")
    if todo:
        jobs = [subprocess.Popen([sys.executable, "-B", __file__, "--store", OPT.store, "--samples", str(OPT.samples), "--part", f"{k}/2"], stdout=subprocess.DEVNULL) for k in range(2)]
        if any([j.wait() for j in jobs]): sys.exit("a drawing failed")
    G.body = body
    G.FILES.clear()
    G.main(OPT.out)


if __name__ == "__main__":
    main()
