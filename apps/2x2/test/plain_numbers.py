"""How far apart are true sides and false ones, for the finder of src/plain.js (#174)? Every photo in many sizes, turns and lights; for each number the lowest of the photos that must be found, and the highest of those that must be refused.
    python3 test/plain_numbers.py                 the real photos (test/sets, tools/2x2/photos)
    python3 test/plain_numbers.py DIR             drawn ones too (make_photos.py): there the true corners aren't known, look at look_plain.py for doubtful ones"""
import glob, json, os, subprocess, sys, tempfile  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "../../../tools/2x2/photos/")
KEYS = ("fit", "one", "most", "end", "ends", "hole", "cross", "lean")


def ways(im):
    """name -> the photo, as another phone, hand or lamp would show it"""
    back = im.getpixel((5, 5))
    for k in (1, .87, .74, .61):
        yield f"size {k}", im.resize((round(im.width * k), round(im.height * k)))
    for a in (-9, 7, 21, 45):
        yield f"turned {a}", im.rotate(a, fillcolor=back, resample=Image.BICUBIC)
    for n, f in (("warm", (1.12, 1, .78)), ("cold", (.86, 1, 1.12)), ("dark", (.55, .55, .55)), ("bright", (1.3, 1.3, 1.3))):
        yield n, Image.fromarray(np.clip(np.asarray(im) * np.array(f), 0, 255).astype(np.uint8))


def run(a):
    files, d = a
    out = []
    for i, f in enumerate(files):
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        k = min(1, 900 / min(im.size))
        im = im.resize((round(im.width * k), round(im.height * k)))
        l = []
        for j, (n, x) in enumerate(ways(im)):
            raw = f"{d}/{os.getpid()}-{abs(hash(f))}-{j}.raw"
            np.asarray(x).tofile(raw)
            l.append([raw, x.width, x.height, f"{'/'.join(f.split('/')[-2:])} {n}"])
        lst = f"{d}/{abs(hash(f))}.json"
        json.dump(l, open(lst, "w"))
        r = subprocess.run(["node", os.path.join(HERE, "plain_numbers.mjs"), lst], capture_output=True, text=True, check=True)
        out += [json.loads(s) for s in r.stdout.splitlines()]
    return out


def table(title, rows, low):
    print(f"\n{title}: {len(rows)}, sure: {sum(bool(r.get('sure')) for r in rows)}, longest {max(r['ms'] for r in rows)} ms")
    for k in KEYS:
        v = sorted(((r.get(k) if r.get(k) is not None else -1), r["name"]) for r in rows)
        v = v if low != (k == "lean") else v[::-1]
        print(f"  {k:9}", ", ".join(f"{x:.2f}" for x, _ in v[:9]), "|", v[0][1])
    for r in [r for r in rows if bool(r.get("sure")) != low][:40]:
        print("   ", "not found" if low else "FALSE", r["name"], {k: round(r[k], 2) for k in KEYS if r.get(k) is not None})


if __name__ == "__main__":
    true = sorted(glob.glob(HERE + "/sets/*/*.jpg") + glob.glob(P + "solved-*.jpg") + glob.glob(P + "scrambled-face-*.jpg"))
    false = sorted(glob.glob(P + "turning-*.jpg"))
    drawn = sorted(glob.glob(sys.argv[1] + "/*/*.jpg")) if len(sys.argv) > 1 else []
    with tempfile.TemporaryDirectory() as d, ThreadPoolExecutor(3) as pool:
        for title, files, low in (("Real, to be found", true, True), ("Real, a layer half turned, to be refused", false, False), ("Drawn", drawn, True)):
            if files:
                table(title, [r for l in pool.map(run, [([f], d) for f in files]) for r in l], low)
