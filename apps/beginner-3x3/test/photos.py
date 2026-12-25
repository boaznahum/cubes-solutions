"""The photo reader on photos.   python3 test/photos.py DIR [FIRST LAST]  (from test/make_photos.py: the truth is known; also in other light)
                              python3 test/photos.py DIR mixed  (five photos of one cube and one of another: is that noticed?)
                              python3 test/photos.py six photos  (JPG, PNG or HEIC: prints what it read; look if it is right)
Real photos stay out of git."""
import json, os, subprocess, sys, tempfile  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
# the same photos as another phone or lamp would show them: the strength of red, green, blue, and a curve
LIGHTS = {"as it is": (1, 1, 1, 1), "warmer": (1.12, 1, .78, 1), "colder": (.86, 1, 1.12, 1), "darker": (.55, .55, .55, 1), "brighter": (1.3, 1.3, 1.3, 1), "flat": (1, 1, 1, .75)}


def opened(f):
    if f.lower().endswith("heic"):
        import pillow_heif
        pillow_heif.register_heif_opener()
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    k = min(1, 900 / min(im.size))
    return im.resize((round(im.width * k), round(im.height * k)))


def read(files, light=(1, 1, 1, 1)):
    ims = [opened(f) for f in files]
    w, h = max(i.width for i in ims), max(i.height for i in ims)
    with tempfile.TemporaryDirectory() as d:
        for n, im in enumerate(ims):
            a = np.zeros((h, w, 3))
            a[:im.height, :im.width] = np.asarray(im)
            a = 255 * np.clip(np.clip(a / 255 * light[:3], 0, 1) ** light[3], 0, 1)
            a.astype(np.uint8).tofile(f"{d}/{n}.raw")
        out = subprocess.run(["node", os.path.join(HERE, "read.mjs"), str(w), str(h), *[f"{d}/{n}.raw" for n in range(len(ims))]], capture_output=True, text=True)
    return json.loads(out.stdout) if out.returncode == 0 else {"error": out.stderr[-400:]}


def one(a):
    there, name = a
    t = json.load(open(f"{there}/truth.json"))
    r = read([f"{there}/{k}.jpg" for k in range(1, 7)], LIGHTS[name])
    right = bool(r.get("cubes")) and t["squares"] in r["cubes"]
    note = "" if right and all(r["sure"]) and len(r["cubes"]) == 1 else json.dumps({k: r.get(k) for k in ("sure", "fit", "photos", "error", "twice", "missing", "cost", "unsure", "why")})
    how = "right" if right else "asked" if r.get("error") in ("misfit", "twice") else "WRONG"          # asked: the page says which photos to take again
    return right, how != "WRONG", f"{how}  cube {os.path.basename(there)} ({t['light']}), {name}: {len(r.get('unsure') or [])} squares hard to read, cost {r.get('cost')}, strain {r.get('strain')}, {r.get('ms')} ms {note}"


def mixed(a):
    """Five photos of one cube, and the face that is missing from another cube."""
    there, other, k = a
    t, o = (json.load(open(f"{d}/truth.json"))["faces"] for d in (there, other))
    r = read([f"{there}/{n}.jpg" for n in range(1, 7) if n != k] + [f"{other}/{o.index(t[k - 1]) + 1}.jpg"])
    return bool(r.get("error") or not r.get("solvable")), f"cube {os.path.basename(there)} with one face of {os.path.basename(other)}: error {r.get('error')} photos {r.get('photos')} (odd one: 6), solvable {r.get('solvable')}, {len(r.get('unsure') or [])} hard to read, strain {r.get('strain')}"


if __name__ == "__main__":
    if os.path.isdir(sys.argv[1]):
        dirs = sorted((os.path.join(sys.argv[1], d) for d in os.listdir(sys.argv[1]) if os.path.exists(os.path.join(sys.argv[1], d, "truth.json"))), key=lambda d: int(os.path.basename(d)))
        if len(sys.argv) == 4:
            dirs = dirs[int(sys.argv[2]):int(sys.argv[3]) + 1]
        if sys.argv[2:] == ["mixed"]:
            with ThreadPoolExecutor(os.cpu_count()) as pool:
                got = list(pool.map(mixed, [(d, dirs[(i + 1) % len(dirs)], 1 + i % 6) for i, d in enumerate(dirs)]))
            print("\n".join(g[1] for g in got))
            sys.exit(0 if all(g[0] for g in got) else 1)
        with ThreadPoolExecutor(os.cpu_count()) as pool:
            got = []
            for g in pool.map(one, [(d, n) for d in dirs for n in LIGHTS]):
                got.append(g)
                print(g[2], flush=True)
        print(f"{sum(g[0] for g in got)} of {len(got)} cubes right, {sum(not g[1] for g in got)} wrong without the page noticing")
        sys.exit(0 if all(g[1] for g in got) else 1)
    print(json.dumps(read(sys.argv[1:7]), indent=1))
