"""The photo reader on photos.   python3 test/photos.py DIR sets   (AFTER EVERY CHANGE of the reader: all sets, DIR/black/N, DIR/plain/N, DIR/real/NAME; each cube must still be read)
                              python3 test/photos.py DIR [FIRST LAST]  (from test/make_photos.py: the truth is known; also in other light)
                              python3 test/photos.py DIR mixed  (five photos of one cube and one of another: is that noticed?)
                              python3 test/photos.py DIR uneven (each of the six photos in another light, three mixes; DIR: a folder of sets, as DIR/real)
                              python3 test/photos.py DIR shapes (the same photos turned, smaller, from further away, blurred)
                              python3 test/photos.py DIR faces > FACES.json   (the colours of all squares of all sets, in all lights: for test/stickers.mjs)
                              python3 test/photos.py DIR faces made-up > test/faces.json   (only the made-up sets, short: test/qa.py gives it to shine, uneven and turned.mjs)
                              python3 test/photos.py DIR/black uneven faces > test/uneven.json   (the colours read in uneven light, made-up cubes only: for issue 108 in test/comments.cjs)
                              python3 test/photos.py six photos  (JPG, PNG or HEIC: prints what it read; look if it is right)
Every set of Boaz's that was once read wrong is in test/sets/NAME (Boaz, 2026-12-26), and `sets` always reads those too. The first real photos are in Drive, "Photos of the cubes" (My-Videos-ai/3x3), a folder for each set, with its truth.json: "seen": what each
photo shows, row by row, read by eye; "fits": false if the six are not one cube: then the page must say so; "cubes": how many real cubes fit them, if more than one: then the page must ask."""
import glob, json, os, subprocess, sys, tempfile  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageFilter, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
# the same photos as another phone or lamp would show them: the strength of red, green, blue, and a curve
LIGHTS = {"as it is": (1, 1, 1, 1), "warmer": (1.12, 1, .78, 1), "colder": (.86, 1, 1.12, 1), "darker": (.55, .55, .55, 1), "brighter": (1.3, 1.3, 1.3, 1), "flat": (1, 1, 1, .75)}
UNEVEN = {f"uneven {k + 1}": [list(LIGHTS.values())[(n * (1, 5, 1)[k] + (0, 2, 3)[k]) % 6] for n in range(6)] for k in range(3)}      # one light for each photo: a window here, a lamp there


def turned(a):
    return lambda im: im.rotate(a, fillcolor=im.getpixel((5, 5)), resample=Image.BICUBIC)


def away(k):
    def f(im):
        a, back = im.resize((round(im.width * k), round(im.height * k))), ImageOps.mirror(im).filter(ImageFilter.GaussianBlur(40))
        back.paste(a, ((im.width - a.width) // 2, (im.height - a.height) // 2))
        return back
    return f


SHAPES = {"turned 12": turned(12), "turned 45": turned(45), "turned 77": turned(77), "small": lambda im: im.resize((im.width // 2, im.height // 2)), "blurred": lambda im: im.filter(ImageFilter.GaussianBlur(3)), "far": away(.7), "very far": away(.5)}


def opened(f):
    if f.lower().endswith("heic"):
        import pillow_heif
        pillow_heif.register_heif_opener()
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    k = min(1, 900 / min(im.size))
    return im.resize((round(im.width * k), round(im.height * k)))


def read(files, light=(1, 1, 1, 1), shape=lambda im: im):
    ims = [shape(opened(f)) for f in files]
    w, h = max(i.width for i in ims), max(i.height for i in ims)
    with tempfile.TemporaryDirectory() as d:
        for n, im in enumerate(ims):
            a = np.zeros((h, w, 3))
            a[:im.height, :im.width] = np.asarray(im)
            one = light[n] if isinstance(light, list) else light
            a = 255 * np.clip(np.clip(a / 255 * one[:3], 0, 1) ** one[3], 0, 1)
            a.astype(np.uint8).tofile(f"{d}/{n}.raw")
        out = subprocess.run(["node", os.path.join(HERE, "read.mjs"), str(w), str(h), *[f"{d}/{n}.raw" for n in range(len(ims))]], capture_output=True, text=True)
    return json.loads(out.stdout) if out.returncode == 0 else {"error": out.stderr[-400:]}


def ways(s):
    for _ in range(4):
        yield s
        s = "".join(s[(2 - i % 3) * 3 + i // 3] for i in range(9))


def one(a):
    there, name = a
    t = json.load(open(f"{there}/truth.json"))
    r = read([f"{there}/{k}.jpg" for k in range(1, 7)], {**LIGHTS, **UNEVEN}.get(name, LIGHTS["as it is"]), SHAPES.get(name, lambda im: im))
    if "seen" in t:                                                    # real photos: each may be read any way round
        same = [any(a == b for b in ways(s)) for a, s in zip(t["seen"], r.get("seen") or ["?" * 9] * 6)]
        right = all(same) and (len(r.get("cubes") or []) == t.get("cubes", 1) and r["solvable"] if t["fits"] else r.get("error") == "moved")
        if r.get("cubes") and t["fits"]:                               # the page takes the nearest real cube: that one counts, not each square
            c = r["cubes"][0]
            right = all(any(a == b for b in ways("".join(c[f"{f}{i}{j}"] for i in (1, 2, 3) for j in (1, 2, 3)))) for a in t["seen"] for f in "UDFBRL" if c[f + "22"] == a[4]) and len(r["cubes"]) == t.get("cubes", 1)
        t["light"] = "real" if all(same) else f"real, {same.count(False)} photos with a square misread"
    else:
        right = bool(r.get("cubes")) and t["squares"] in r["cubes"]
    note = "" if right and all(r["sure"]) and len(r.get("cubes") or [1]) == t.get("cubes", 1) else json.dumps({k: r.get(k) for k in ("sure", "fit", "photos", "error", "twice", "missing", "cost", "unsure", "why")})
    how = "right" if right else "asked" if r.get("error") in ("misfit", "twice") or r.get("solvable") is False and not r.get("moved") else "WRONG"          # asked: the page says that this is no real cube, and what to look at
    return right, how != "WRONG", f"{how}  cube {os.path.basename(there)} ({t['light']}), {name}: {len(r.get('unsure') or [])} squares hard to read, cost {r.get('cost')}, strain {r.get('strain')}, {r.get('ms')} ms {note}"


def mixed(a):
    """Five photos of one cube, and the face that is missing from another cube."""
    there, other, k = a
    t, o = (json.load(open(f"{d}/truth.json"))["faces"] for d in (there, other))
    r = read([f"{there}/{n}.jpg" for n in range(1, 7) if n != k] + [f"{other}/{o.index(t[k - 1]) + 1}.jpg"])
    return bool(r.get("error") or not r.get("solvable")), f"cube {os.path.basename(there)} with one face of {os.path.basename(other)}: error {r.get('error')} photos {r.get('photos')} (odd one: 6), solvable {r.get('solvable')}, {len(r.get('unsure') or [])} hard to read, strain {r.get('strain')}"


if __name__ == "__main__":
    if os.path.isdir(sys.argv[1]):
        dirs = sorted((os.path.join(sys.argv[1], d) for d in os.listdir(sys.argv[1]) if os.path.exists(os.path.join(sys.argv[1], d, "truth.json"))), key=lambda d: (len(os.path.basename(d)), d))
        names = {"shapes": SHAPES, "uneven": UNEVEN}.get(sys.argv[2] if len(sys.argv) == 3 else "", LIGHTS)
        if sys.argv[2:] == ["sets"]:                                   # nothing may be missing, or "all right" would mean nothing
            sets = {k: sorted(glob.glob(os.path.join(sys.argv[1], k, "*", "truth.json"))) for k in ("black", "plain", "real")}
            sets["in the repository"] = sorted(glob.glob(os.path.join(HERE, "sets", "*", "truth.json")))
            if not all(sets.values()):
                sys.exit("missing: " + ", ".join(k for k, v in sets.items() if not v) + ". How to get them: README.md, the sets of photos")
            dirs, names = [os.path.dirname(f) for v in sets.values() for f in v], ["as it is"]
        if sys.argv[2:] == ["uneven", "faces"]:
            os.environ["FACES"] = "1"
            with ThreadPoolExecutor(os.cpu_count()) as pool:
                got = list(pool.map(lambda a: (json.load(open(f"{a[0]}/truth.json")), a, read([f"{a[0]}/{k}.jpg" for k in range(1, 7)], UNEVEN[a[1]])), [(d, n) for d in dirs for n in UNEVEN]))
            print("[" + ",\n".join(json.dumps({"cube": int(os.path.basename(a[0])), "room": t["light"], "light": a[1], "truth": "".join(t["squares"][f"{f}{i}{j}"] for f in "UDFBRL" for i in (1, 2, 3) for j in (1, 2, 3)), "faces": [[[round(v) for v in q] for q in g] for g in r["faces"]]}, separators=(",", ":")) for t, a, r in got) + "]")
            sys.exit(0)
        if sys.argv[2:] == ["faces", "made-up"]:                       # never the real ones: the file is in git
            os.environ["FACES"] = "1"
            dirs = sorted(os.path.dirname(f) for k in ("black", "plain") for f in glob.glob(os.path.join(sys.argv[1], k, "*", "truth.json")))
            if len(dirs) != 14:
                sys.exit(f"{len(dirs)} made-up sets, not 14 (black 0 to 9, plain 0 to 3): README.md, the sets of photos")
            with ThreadPoolExecutor(os.cpu_count()) as pool:
                got = list(pool.map(lambda a: (a, json.load(open(f"{a[0]}/truth.json")), read([f"{a[0]}/{k}.jpg" for k in range(1, 7)], LIGHTS[a[1]])), [(d, n) for d in dirs for n in LIGHTS]))
            print("[" + ",\n".join(json.dumps({"set": os.path.relpath(a[0], sys.argv[1]), "light": a[1], "truth": t, "read": {"faces": [[[round(v) for v in q] for q in g] for g in r["faces"]], "deep": r["deep"], "seen": r.get("seen")}}, separators=(",", ":")) for a, t, r in got) + "]")
            sys.exit(0)
        if len(sys.argv) == 4:
            dirs = dirs[int(sys.argv[2]):int(sys.argv[3]) + 1]
        if sys.argv[2:] == ["mixed"]:
            with ThreadPoolExecutor(os.cpu_count()) as pool:
                got = list(pool.map(mixed, [(d, dirs[(i + 1) % len(dirs)], 1 + i % 6) for i, d in enumerate(dirs)]))
            print("\n".join(g[1] for g in got))
            sys.exit(0 if all(g[0] for g in got) else 1)
        if sys.argv[2:] == ["faces"]:
            os.environ["FACES"] = "1"
            dirs = sorted(os.path.dirname(f) for f in glob.glob(os.path.join(sys.argv[1], "*", "*", "truth.json")))
            with ThreadPoolExecutor(os.cpu_count()) as pool:
                got = list(pool.map(lambda a: {"set": os.path.relpath(a[0], sys.argv[1]), "light": a[1], "truth": json.load(open(f"{a[0]}/truth.json")), "read": read([f"{a[0]}/{k}.jpg" for k in range(1, 7)], LIGHTS[a[1]])}, [(d, n) for d in dirs for n in LIGHTS]))
            print(json.dumps(got))
            sys.exit(0)
        with ThreadPoolExecutor(os.cpu_count()) as pool:
            got = []
            for g in pool.map(one, [(d, n) for d in dirs for n in names]):
                got.append(g)
                print(g[2], flush=True)
        print(f"{sum(g[0] for g in got)} of {len(got)} cubes right, {sum(not g[1] for g in got)} wrong without the page noticing")
        if sys.argv[2:] == ["sets"]:                                   # "bright": made-up photos with the colours burnt out, there the page may ask
            lost = [g[2] for g in got if not g[0] and not ("(bright)" in g[2] and g[1])]
            print("ALL SETS ARE READ" if not lost else "NO LONGER READ:\n" + "\n".join(lost))
            sys.exit(1 if lost else 0)
        sys.exit(0 if all(g[1] for g in got) else 1)
    print(json.dumps(read(sys.argv[1:7]), indent=1))
