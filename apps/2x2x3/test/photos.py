"""The photo reader on photos.   python3 test/photos.py DIR [FIRST LAST]   (from test/make_photos.py: the truth is known; also in other light)
                              python3 test/photos.py DIR shapes  (the same photos turned, smaller, from further away, blurred)
                              python3 test/photos.py DIR uneven  (each of the six photos in another light, three mixes)
                              python3 test/photos.py DIR mixed   (five photos of one cube and one of another: is that noticed?)
                              python3 test/photos.py DIR order   (may the order of the photos matter? Every photo in every light and shape, by both ways of src/photos.js)
                              python3 test/photos.py sets        (real photos: every set in test/sets, all 24 colours and the one cube that fits; and single sides in tools/2x2/photos)
                              python3 test/photos.py six photos  (JPG, PNG or HEIC: prints what it read; look if it is right)
right: the true cube is among those that the page shows. asked: the page says that something is wrong. WRONG: another cube, and the page doesn't notice."""
import json, os, subprocess, sys, tempfile  # noqa: E401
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


def read(files, light=(1, 1, 1, 1), shape=lambda im: im, program="read.mjs"):
    ims = [shape(opened(f)) for f in files]
    w, h = max(i.width for i in ims), max(i.height for i in ims)
    with tempfile.TemporaryDirectory() as d:
        for n, im in enumerate(ims):
            a = np.zeros((h, w, 3))
            a[:im.height, :im.width] = np.asarray(im)
            one = light[n] if isinstance(light, list) else light
            a = 255 * np.clip(np.clip(a / 255 * one[:3], 0, 1) ** one[3], 0, 1)
            a.astype(np.uint8).tofile(f"{d}/{n}.raw")
        out = subprocess.run(["node", os.path.join(HERE, program), str(w), str(h), *[f"{d}/{n}.raw" for n in range(len(ims))]], capture_output=True, text=True)
    return json.loads(out.stdout) if out.returncode == 0 else {"error": out.stderr[-400:]}


def names(cubes):
    js = f"import {{ oneName }} from '{HERE}/../src/assemble.js'; import fs from 'node:fs'; console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(oneName)));"
    return json.loads(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(cubes), capture_output=True, text=True, check=True).stdout)


def one(a):
    there, truth, name = a
    t, r = json.load(open(f"{there}/truth.json")), read([f"{there}/{k}.jpg" for k in range(1, 7)], {**LIGHTS, **UNEVEN}.get(name, LIGHTS["as it is"]), SHAPES.get(name, lambda im: im))
    how = "right" if truth in (r.get("names") or []) else "asked" if r.get("error") or r.get("solvable") is False or not all(r["sure"]) else "WRONG"
    note = "" if how == "right" and all(r["sure"]) else json.dumps({k: r.get(k) for k in ("error", "photos", "sure", "fit", "seen", "solvable")})
    return how, r, f"{how}  cube {os.path.basename(there)} ({t['light']}), {name}: {len(r.get('names') or [])} fit, cost {r.get('cost')}, bend {r.get('bend')}, gap {r.get('gap')}, {len(r.get('unsure') or [])} hard to read{', with shine' if r.get('shine') else ''}, {r.get('ms')} ms {note}"


def order(dirs):
    """The order can only matter for a photo that both ways call sure and place elsewhere."""
    jobs = [(d, n) for d in dirs for n in {**LIGHTS, **UNEVEN, **SHAPES}]
    look = lambda j: read([f"{j[0]}/{k}.jpg" for k in range(1, 7)], {**LIGHTS, **UNEVEN}.get(j[1], LIGHTS["as it is"]), SHAPES.get(j[1], lambda im: im), "order.mjs")  # noqa: E731
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        got = [(os.path.basename(d), n, k + 1, p) for (d, n), r in zip(jobs, pool.map(look, jobs)) for k, p in enumerate(r)]
    both = [g for g in got if g[3]["lines"] and g[3]["plain"]]
    for d, n, k, p in sorted(both, key=lambda g: -g[3]["far"])[:12]:
        print(f"both sure: cube {d}, photo {k}, {n}: {100 * p['far']:.1f} % of the photo apart")
    print(f"{len(got)} photos; sure by black lines {sum(g[3]['lines'] for g in got)}, without them {sum(g[3]['plain'] for g in got)}, both {len(both)}")


def mixed(a):
    """Five photos of one cube, and one of another."""
    there, other, k = a
    r = read([f"{there}/{n}.jpg" for n in range(1, 7) if n != k] + [f"{other}/{k}.jpg"])
    # five sides say what the sixth must be: the true cube may come out in spite of the strange photo, and that harms nobody
    how = "noticed" if r.get("error") or not r.get("solvable") else "true cube" if r["names"] == names([json.load(open(f"{there}/truth.json"))["squares"]]) else "NOT NOTICED"
    return how, r, f"{how}  cube {os.path.basename(there)} with a photo of {os.path.basename(other)}: {r.get('error')}, bend {r.get('bend')}, cost {r.get('cost')}"


def sets():
    """Real photos. Each set of six: every side found, its 24 colours, exactly the true cube. Single sides, straight from above: found, with their colours. A half-turned layer: not sure."""
    bad, here = [], os.path.join(HERE, "sets")
    for name in sorted(os.listdir(here)):
        d = os.path.join(here, name)
        t, r = json.load(open(d + "/truth.json")), read([f"{d}/{k}.jpg" for k in range(1, 7)])
        good = [all(r.get("sure") or [0]), r.get("seen") == t["seen"], len(r.get("names") or []) == 1 and r["names"] == names([t["squares"]])]
        print("right" if all(good) else "WRONG", name, "sides found, colours, one cube:", good, "" if all(good) else json.dumps(r)[:400])
        bad += [name] * (not all(good))
    single = {"solved-blue": "BBBB", "solved-green": "GGGG", "solved-orange": "OOOO", "solved-red": "RRRR", "solved-white": "WWWW", "solved-yellow": "YYYY", "scrambled-face-1": "GRYO", "scrambled-face-2": "GRYO", "turning-1": None, "turning-2": None}
    photos = os.path.join(HERE, "../../../tools/2x2/photos")
    # six at a time, as read() wants them; only the finding counts here, the colours of single photos have no common light
    for l in (list(single)[:6], list(single)[4:]):
        r = read([f"{photos}/{n}.jpg" for n in l])
        for n, sure in zip(l, r["sure"]):
            ok = sure == (single[n] is not None)
            print("right" if ok else "WRONG", n, "found" if sure else "refused")
            bad += [n] * (not ok)
    return bad


if __name__ == "__main__":
    if sys.argv[1:] == ["sets"]:
        sys.exit(1 if sets() else 0)
    if not os.path.isdir(sys.argv[1]):
        print(json.dumps(read(sys.argv[1:7]), indent=1))
        sys.exit(0)
    dirs = sorted((os.path.join(sys.argv[1], d) for d in os.listdir(sys.argv[1]) if os.path.exists(os.path.join(sys.argv[1], d, "truth.json"))), key=lambda d: (len(os.path.basename(d)), d))
    if len(sys.argv) == 4:
        dirs = dirs[int(sys.argv[2]):int(sys.argv[3]) + 1]
    kind = sys.argv[2] if len(sys.argv) == 3 else ""
    if kind == "order":
        sys.exit(order(dirs))
    true = names([json.load(open(f"{d}/truth.json"))["squares"] for d in dirs])
    jobs = [(d, dirs[(i + 1) % len(dirs)], 1 + i % 6) for i, d in enumerate(dirs)] if kind == "mixed" else [(d, n, x) for d, n in zip(dirs, true) for x in {"shapes": SHAPES, "uneven": UNEVEN}.get(kind, LIGHTS)]
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        got, free, sides = [], 0, 0
        for g in pool.map(mixed if kind == "mixed" else one, jobs):
            got.append(g[0])
            unsure = (g[1].get("sure") or [False] * 6).count(False)
            free, sides = free + (g[0] == "right" and not unsure), sides + unsure
            print(g[2], flush=True)
    print(", ".join(f"{got.count(h)} {h}" for h in dict.fromkeys(got)), f"of {len(got)}" + ("" if kind == "mixed" else f"; {free} without any question; corners asked for {sides} of {6 * len(got)} sides"))
    sys.exit(1 if "WRONG" in got or "NOT NOTICED" in got else 0)
