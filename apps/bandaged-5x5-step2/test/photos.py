"""Reads whole cubes from photos with the app's own code.
    python3 test/photos.py DIR                   # photos of tools/bandaged-5x5/video/tap_page_photos.py: checked against its answers
    python3 test/photos.py A.jpg ... F.jpg       # six real photos (JPG, PNG; HEIC with `pip install pillow-heif`): prints the cube"""
import json, os, subprocess, sys, tempfile  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps
try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass
HERE = os.path.dirname(os.path.abspath(__file__))
JS = """import { findFace, readFace } from '%s/../src/photos.js'; import { assemble } from '%s/../src/assemble.js'; import fs from 'node:fs';
const got = process.argv.slice(1).map(f => { const b = fs.readFileSync(f), w = b.readUInt32LE(0), h = b.readUInt32LE(4), im = { data: b.subarray(8), w, h }, a = findFace(im); return [a.sure, readFace(im, a.q)]; });
const r = assemble(got.map(x => x[1])); console.log(JSON.stringify({ sure: got.map(x => x[0]), error: r.error, bad: r.bad, badTiles: r.badTiles, yellow: r.yellow, tiles: r.tiles, wing: r.cube && r.tiles.map(t => [t.split(' ')[0], r.cube.colours[t.split(' ')[0]]]) }));""" % (HERE, HERE)


def read(files):
    with tempfile.TemporaryDirectory() as d:
        raw = []
        for i, f in enumerate(files):
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGBA")
            k = min(1, 900 / min(im.size))
            im = im.resize((round(im.width * k), round(im.height * k)))
            raw.append(os.path.join(d, str(i)))
            open(raw[-1], "wb").write(im.width.to_bytes(4, "little") + im.height.to_bytes(4, "little") + im.tobytes())
        return json.loads(subprocess.run(["node", "--input-type=module", "-e", JS, *raw], capture_output=True, text=True, check=True).stdout)


if len(sys.argv) == 2:
    d, right, silent = sys.argv[1], 0, 0
    cubes = json.load(open(os.path.join(d, "cubes.json")))
    good = [n for n, c in enumerate(cubes) if not c["wrong"]]
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        for n, r in zip(good, pool.map(lambda n: read([os.path.join(d, f"{n}-{i}.jpg") for i in range(6)]), good)):
            ok = sorted(r.get("wing") or []) == sorted(cubes[n]["answer"])
            right += ok
            if not ok:
                told = not all(r["sure"]) or r.get("error") or r.get("badTiles")       # does the page tell the reader?
                silent += not told
                print("cube", n, "the page asks for help" if told else "WRONG AND NOT NOTICED", {k: r.get(k) for k in ("sure", "error", "bad", "badTiles")})
    print(f"{right} of {len(good)} cubes read right, {silent} wrong without the page noticing")
    sys.exit(1 if silent else 0)
print(json.dumps({k: v for k, v in read(sys.argv[1:]).items() if k != "wing"}, indent=1))
