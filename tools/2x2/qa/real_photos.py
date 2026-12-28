"""The photo reader on the six real photos (#174), each set spoiled at random as another hand, phone or room would: turned any way, seen a little from the side, nearer or
farther, a shadow over one part, another light for each photo, noise, strong JPEG. The App's own tests change one thing at a time; this one changes all at once.
    python3 tools/2x2/qa/real_photos.py [APP_ROOT] [SETS, 40] [FIRST SEED, 1]
right: the true cube is among those that the page shows; asked: the page says that something is wrong; WRONG: another cube, unnoticed.
Then sets in which one photo is of the same cube when it was solved: that must be noticed, or the answer must still be the true cube."""
import json, os, random, subprocess, sys, tempfile  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageFilter, ImageOps
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "../../.."))
SETS, FIRST = [int(a) for a in sys.argv[2:4]] + [40, 1][len(sys.argv[2:4]):]
TEST = os.path.join(ROOT, "apps/2x2/test")
W, H = 900, 1200


def opened(f):
    return ImageOps.fit(ImageOps.exif_transpose(Image.open(f)).convert("RGB"), (W, H))


def spoiled(im, r, hard):
    im = im.rotate(r.uniform(0, 360), resample=Image.BICUBIC, fillcolor=im.getpixel((8, 8)))
    s, m = r.uniform(.6, 1.05), .05 * hard
    c = [(W / 2 + a * W / 2 / s * r.uniform(1 - m, 1 + m), H / 2 + b * H / 2 / s * r.uniform(1 - m, 1 + m)) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    im = im.transform((W, H), Image.QUAD, [v for p in c for v in p], Image.BICUBIC, fillcolor=im.getpixel((8, 8)))
    a = np.asarray(im).astype(float) * [r.uniform(1 - .13 * hard, 1 + .13 * hard) for _ in range(3)] * r.uniform(1 - .4 * hard, 1 + .15 * hard)
    y, x = np.mgrid[0:H, 0:W]
    w = r.uniform(0, 6.3)
    d = (x - W / 2 - r.uniform(-200, 200)) * np.cos(w) + (y - H / 2) * np.sin(w)
    a *= (1 - .35 * hard * r.random() / (1 + np.exp(-d / r.uniform(20, 120))))[..., None]            # a shadow with a soft edge
    a += np.random.default_rng(r.randrange(10 ** 6)).normal(0, 7 * hard * r.random(), a.shape)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5 * hard * r.random()))
    f = tempfile.TemporaryFile()
    im.save(f, "JPEG", quality=r.randint(45, 90))
    return Image.open(f).convert("RGB")


SIX = [opened(f"{TEST}/sets/plain-table/{k}.jpg") for k in range(1, 7)]
SOLVED = {c: opened(f"{ROOT}/tools/2x2/photos/solved-{c}.jpg") for c in ("blue", "green", "orange", "red", "white", "yellow")}
TRUE = json.load(open(f"{TEST}/sets/plain-table/truth.json"))["squares"]


JS = f"import {{oneName}} from '{ROOT}/apps/2x2/src/assemble.js';console.log(oneName(JSON.parse(process.argv[1])))"
NAME = subprocess.run(["node", "--input-type=module", "-e", JS, json.dumps(TRUE)], capture_output=True, text=True, check=True).stdout.strip()


def one(a):
    seed, hard, other = a
    r, six = random.Random(seed), list(SIX)
    r.shuffle(six)
    if other:
        six[r.randrange(6)] = SOLVED[other]
    with tempfile.TemporaryDirectory() as d:
        for k, im in enumerate(six):
            np.asarray(spoiled(im, r, hard)).tofile(f"{d}/{k}.raw")
        p = subprocess.run(["node", f"{TEST}/read.mjs", str(W), str(H), *[f"{d}/{k}.raw" for k in range(6)]], capture_output=True, text=True, check=True)
    o = json.loads(p.stdout)
    unsure = o["sure"].count(False)
    return "right" if NAME in (o.get("names") or []) else "asked" if o.get("error") or o.get("solvable") is False or unsure else "WRONG", unsure


bad = 0
jobs = {"a careful hand": [(s, .5, None) for s in range(FIRST, FIRST + SETS)], "a careless hand": [(s, 1, None) for s in range(FIRST, FIRST + SETS)],
        "one photo of the solved cube": [(s, .3, c) for s, c in enumerate(list(SOLVED) * 2, FIRST)]}
with ThreadPoolExecutor(os.cpu_count()) as pool:
    for name, l in jobs.items():
        res = list(pool.map(one, l))
        n = {k: sum(x == k for x, _ in res) for k in ("right", "asked", "WRONG")}
        bad += n["WRONG"]
        print(f"{name}: {len(l)} sets, {n}, without any question {sum(x == 'right' and not u for x, u in res)}, sides not found {sum(u for _, u in res)} of {6 * len(l)}", [s[0] for s, x in zip(l, res) if x[0] == "WRONG"] or "", flush=True)
sys.exit(1 if bad else 0)
