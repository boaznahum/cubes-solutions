"""What the page reads on the photos of test/hard_photos.py (nine colours and twelve lines for each face), into one file: then a change in src/assemble.js is tried in seconds with shine.mjs.
    python3 build/measure/hard_faces.py OUT.json TIMES SEED [KIND ...]"""
import json, os, subprocess, sys, tempfile, random
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../test"))
from PIL import Image, ImageOps
from hard_photos import KINDS
from photos import MIDDLES, TOOLS, raw
def one(job):
    k, p, i, seed = job; rnd = random.Random(seed * 1000 + i)
    with tempfile.TemporaryDirectory() as d:
        out = []
        for m in MIDDLES: out.append(os.path.join(d, m)); raw(KINDS[k](ImageOps.exif_transpose(Image.open(os.path.join(TOOLS, "photos", f"{p}-{m}.jpg"))).convert("RGB"), rnd), out[-1])
        return {"kind": k, "cube": p, "i": i, "faces": json.loads(subprocess.run(["node", os.path.join(HERE, "faces.mjs"), *out], capture_output=True, text=True, check=True).stdout)}
if __name__ == "__main__":
    times, seed, kinds = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:] or list(KINDS)
    with ThreadPoolExecutor(4) as pool: json.dump(list(pool.map(one, [(k, p, i, seed) for k in kinds for p in ("scrambled", "solved") for i in range(times)])), open(sys.argv[1], "w"))
