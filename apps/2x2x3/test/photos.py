"""The photo reader on photos.   python3 test/photos.py DIR [shapes | uneven | mixed] [FIRST LAST]   (from test/make_photos.py: the truth is known; also in other light)
                              python3 test/photos.py DIR shapes  (the same photos turned, smaller, from further away, blurred)
                              python3 test/photos.py DIR uneven  (each of the six photos in another light, three mixes)
                              python3 test/photos.py DIR mixed   (five photos of one cube and one of another: is that noticed?)
                              python3 test/photos.py six photos  (JPG, PNG or HEIC: prints what it read; look if it is right)
right: the true cube is among those that the page shows. asked: the page says that something is wrong. WRONG: another cube, and the page doesn't notice.
Red (exit 1): a WRONG one in any kind; in ordinary light also a set that asks again and isn't in ASKS."""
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


def names(cubes):
    js = f"import {{ oneName }} from '{HERE}/../src/assemble.js'; import fs from 'node:fs'; console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(oneName)));"
    return json.loads(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(cubes), capture_output=True, text=True, check=True).stdout)


def told(r, truth):
    """A cube that is read wrong: is every wrong square among those with a pink frame, "hard to read, compare them well"? The fewest differences of all ways to hold the true cube."""
    js = f"import {{ Cube }} from '{HERE}/../src/cube.js'; import fs from 'node:fs'; const [r, t] = JSON.parse(fs.readFileSync(0)); const all = []; for (const z of [[], ['z2']]) for (let y = 0; y < 4; y++) all.push(new Cube(t).turn([...z, ...Array(y).fill('y')].join(' ')).colours); console.log(JSON.stringify(all.map(c => Object.keys(c).filter(k => c[k] !== r[k])).sort((a, b) => a.length - b.length)[0]));"
    diff = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps([r["cubes"][0], truth]), capture_output=True, text=True, check=True).stdout)
    return diff, set(diff) <= set(r.get("unsure") or [])


def one(a):
    there, truth, name = a
    t, r = json.load(open(f"{there}/truth.json")), read([f"{there}/{k}.jpg" for k in range(1, 7)], {**LIGHTS, **UNEVEN}.get(name, LIGHTS["as it is"]), SHAPES.get(name, lambda im: im))
    how = "right" if truth in (r.get("names") or []) else "asked" if r.get("error") or r.get("solvable") is False or not all(r["sure"]) else "WRONG"
    if how == "WRONG" and len(r["cubes"]) == 1:
        diff, framed = told(r, t["squares"])
        how = f"{'framed' if framed else 'WRONG'} (wrong squares {' '.join(diff)}, framed {' '.join(r.get('unsure') or [])})"
    note = "" if how == "right" and all(r["sure"]) else json.dumps({k: r.get(k) for k in ("error", "photos", "sure", "kind", "fit", "seen", "solvable")})
    return how, r, f"{how}  cube {os.path.basename(there)} ({t['light']}), {name}: {len(r.get('names') or [])} fit, cost {r.get('cost')}, bend {r.get('bend')}, gap {r.get('gap')}, {len(r.get('unsure') or [])} hard to read{', with shine' if r.get('shine') else ''}, {r.get('ms')} ms {note}"


def mixed(a):
    """Five photos of one cube, and one of another."""
    there, other, k = a
    r = read([f"{there}/{n}.jpg" for n in range(1, 7) if n != k] + [f"{other}/{k}.jpg"])
    # five sides say what the sixth must be: the true cube may come out in spite of the strange photo, alone or in "Which one is your cube?", and that harms nobody
    how = "noticed" if r.get("error") or not r.get("solvable") else "true cube" if names([json.load(open(f"{there}/truth.json"))["squares"]])[0] in r["names"] else "NOT NOTICED"
    return how, r, f"{how}  cube {os.path.basename(there)} with a photo of {os.path.basename(other)}: {r.get('error')}, bend {r.get('bend')}, cost {r.get('cost')}"


# The made-up cubes of make_photos.py that ask for new photos in the light of LIGHTS, in version 1.2: {cube: lights}. All have strong shine, but 21: a plain cube, one face isn't found. Another one is a step back (#304, #311).
ASKS = {(cube, light) for cube, lights in {"12": "warmer brighter flat", "21": "flat", "103": "colder", "250": "colder darker", "271": "brighter", "390": "brighter", "341": "brighter", "411": "brighter", "404": "colder", "572": "brighter", "600": "colder", "607": "colder", "747": "darker", "761": "colder", "789": "brighter", "796": "brighter", "803": "warmer colder darker", "817": "colder darker brighter"}.items() for light in lights.split()}


if __name__ == "__main__":
    if not os.path.isdir(sys.argv[1]):
        print(json.dumps(read(sys.argv[1:7]), indent=1))
        sys.exit(0)
    dirs = sorted((os.path.join(sys.argv[1], d) for d in os.listdir(sys.argv[1]) if os.path.exists(os.path.join(sys.argv[1], d, "truth.json"))), key=lambda d: (len(os.path.basename(d)), d))
    rest, kind = sys.argv[2:], ""
    if rest and not rest[0].isdigit():
        kind = rest.pop(0)
    all_dirs, dirs = dirs, dirs[int(rest[0]):int(rest[1]) + 1] if rest else dirs
    true = names([json.load(open(f"{d}/truth.json"))["squares"] for d in dirs])
    jobs = [(d, all_dirs[(all_dirs.index(d) + 1) % len(all_dirs)], 1 + i % 6) for i, d in enumerate(dirs)] if kind == "mixed" else [(d, n, x) for d, n in zip(dirs, true) for x in {"shapes": SHAPES, "uneven": UNEVEN}.get(kind, LIGHTS)]
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        got, free, sides, each, more = [], 0, 0, {}, []
        for job, g in zip(jobs, pool.map(mixed if kind == "mixed" else one, jobs)):
            got.append(g[0].split(" (")[0])
            unsure = (g[1].get("sure") or [False] * 6).count(False)
            free, sides = free + (g[0] == "right" and not unsure), sides + unsure
            print(g[2], flush=True)
            if kind != "mixed":
                each.setdefault(job[2], []).append(got[-1])
            if not kind:
                cube = (os.path.basename(job[0]), job[2])
                if got[-1] == "asked" and cube not in ASKS:
                    more.append(cube)
                elif got[-1] == "right" and cube in ASKS:
                    print(f"  cube {cube[0]}, {cube[1]}: right now, take it out of ASKS")
    for k, l in each.items():      # each kind of photo by itself (#304)
        print(f"  {k}: " + ", ".join(f"{l.count(h)} {h}" for h in dict.fromkeys(l)) + f" of {len(l)}")
    print(", ".join(f"{got.count(h)} {h}" for h in dict.fromkeys(got)), f"of {len(got)}" + ("" if kind == "mixed" else f"; {free} without any question; corners asked for {sides} of {6 * len(got)} sides"))
    for cube, light in more:
        print(f"RED: cube {cube}, {light}: it asks for new photos, and it didn't before")
    sys.exit(1 if "WRONG" in got or "NOT NOTICED" in got or more else 0)
