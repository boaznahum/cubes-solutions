#!/usr/bin/env python3
"""Reads whole cubes from photos with the app's own code: Boaz's real ones (tools/bandaged-3x3-tiles/photos), as they are and changed: warm, cold, dark, bright, turned, from the side, small on a wooden table.
    python3 test/photos.py                 # all; about a minute. Exit 1: a cube read wrong, or right but not sure
    python3 test/photos.py A.jpg ... F.jpg # six other photos: prints the cube"""
import json, os, random, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFilter, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.join(HERE, "../../../tools/bandaged-3x3-tiles"); MIDDLES = ("white", "yellow", "red", "orange", "green", "blue")
def light(r, g, b): return lambda im, _: Image.merge("RGB", [c.point([min(255, round(255 * min(1, (v / 255) ** 2.2 * k) ** (1 / 2.2))) for v in range(256)]) for c, k in zip(im.split(), (r, g, b))])
def turned(im, rnd): return im.rotate(rnd.uniform(-40, 40), expand=True, fillcolor=(205, 204, 200), resample=Image.BICUBIC)
def side(im, rnd):
    w, h = im.size; a, b, c = (rnd.uniform(.03, .1) for _ in range(3)); return im.transform((w, h), Image.QUAD, (-a * w, 0, 0, h, w, h * (1 + b), w * (1 + c), -a * h), Image.BICUBIC, fillcolor=(205, 204, 200))
def table(im, rnd):
    W = Image.new("RGB", (im.width * 7 // 4, im.height * 7 // 4), (150, 104, 62)); d = ImageDraw.Draw(W)
    for x in range(0, W.width, 9): d.line((x, 0, x + rnd.randint(-40, 40), W.height), fill=(rnd.randint(120, 170), rnd.randint(80, 118), rnd.randint(45, 75)), width=rnd.randint(2, 7))
    W = W.filter(ImageFilter.GaussianBlur(2)); W.paste(im, (im.width * rnd.randint(1, 5) // 8, im.height * rnd.randint(1, 5) // 8)); return W
KINDS = {"as it is": lambda im, _: im, "warm": light(1.15, .9, .5), "cold": light(.7, .9, 1.25), "dark": light(.2, .2, .2), "bright": light(1.4, 1.4, 1.4), "turned": turned, "from the side": side, "on a table": table}
def raw(im, to):
    im = im.convert("RGBA"); k = min(1, 900 / min(im.size)); im = im.resize((round(im.width * k), round(im.height * k)))
    open(to, "wb").write(im.width.to_bytes(4, "little") + im.height.to_bytes(4, "little") + im.tobytes())
def read(files, change=KINDS["as it is"], seed=1):
    rnd = random.Random(seed)
    with tempfile.TemporaryDirectory() as d:
        out = []
        for i, f in enumerate(files): out.append(os.path.join(d, str(i))); raw(change(ImageOps.exif_transpose(Image.open(f)).convert("RGB"), rnd), out[-1])
        return json.loads(subprocess.run(["node", os.path.join(HERE, "photos.mjs"), *out], capture_output=True, text=True, check=True).stdout)
def grid(cube, f):
    """A face of the cube that was read, as in scramble-*.json: a letter is the colour, equal numbers are one tile; numbers by the first square"""
    long = {a: b for t in cube["tiles"] for a, b in (t, t[::-1])}; return norm([[cube["colours"][f"{f}{r}{c}"] + str(sorted([f"{f}{r}{c}", long.get(f"{f}{r}{c}", f"{f}{r}{c}")])) for c in "123"] for r in "123"])
def norm(g):
    nr = {}; return [[x[0] + str(nr.setdefault(x, len(nr))) for x in r] for r in g]
def same(cube, truth):
    for f, rows in truth.items():
        g, ways = [r.split() for r in rows], []
        for _ in range(4): ways.append(norm(g)); g = [list(r) for r in zip(*g[::-1])]
        if grid(cube, f) not in ways: return False
    return True
if __name__ == "__main__":
    if len(sys.argv) == 7: print(json.dumps(read(sys.argv[1:]))); sys.exit()
    truth = json.load(open(os.path.join(TOOLS, "scramble-2026-12-31.json"))); s = json.loads(subprocess.run([sys.executable, os.path.join(HERE, "solved.py")], capture_output=True, text=True, check=True).stdout)
    solved = {f: [" ".join(r) for r in grid(s, f)] for f in "UDLRFB"}
    jobs = [(p, k) for p in ("scrambled", "scrambled-blurred", "solved") for k in KINDS]
    def one(job):
        p, k = job; r = read([os.path.join(TOOLS, "photos", f"{p}-{m}.jpg") for m in MIDDLES], KINDS[k]); right = len(r["cubes"]) == 1 and same(r["cubes"][0], solved if p == "solved" else truth)
        return p, k, right, r
    bad = 0
    with ThreadPoolExecutor(4) as pool:
        for p, k, right, r in pool.map(one, jobs):
            ok = right and r["sure"]; bad += not ok
            print(f"{'ok   ' if ok else 'WRONG'} {p:18} {k:14} faces found {sum(r['found'])} of 6, bent {r.get('bent') or 0:.0f}{'' if right else ', another cube'}{'' if r.get('sure') else ', and says that it is not sure'}{', framed ' + ' '.join(r['odd']) if r.get('odd') else ''}")
    print(f"{len(jobs) - bad} of {len(jobs)} right and sure"); sys.exit(1 if bad else 0)
