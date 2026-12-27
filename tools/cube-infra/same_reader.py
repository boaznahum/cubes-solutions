"""Does the photo reader of an app still give exactly the same as another version of it, number by number? For a step that only moves code (#140).
    git worktree add --detach OLD origin/main        # the other version
    python3 tools/cube-infra/same_reader.py OLD APP FOLDER ...        # FOLDER: folders with the photos of one cube each (1.jpg to 6.jpg), or one with N-0.jpg to N-5.jpg
Each set as it is, warm, cold and dark: where is each face, what colour has each square, which cube is it. Then 12 times (TIMES=40: more) the same colours with shine on some squares, or each photo in another light: which cube.
Exit 1: something differs. --cubes: only the cubes must be the same, not the numbers."""
import glob, json, os, re, subprocess, sys, tempfile  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if a != "--cubes"]
OLD, APP, NEW = os.path.abspath(args[0]), args[1], os.path.abspath(os.path.join(HERE, "../.."))


def sets():
    for d in args[2:]:
        if os.path.exists(os.path.join(d, "1.jpg")):
            yield d, [os.path.join(d, f"{k}.jpg") for k in range(1, 7)]
        for n in sorted({re.match(r"(\d+)-", os.path.basename(f)).group(1) for f in glob.glob(os.path.join(d, "*-0.jpg"))}, key=int):
            yield f"{d}/{n}", [os.path.join(d, f"{n}-{k}.jpg") for k in range(6)]


def one(s):
    name, files = s
    with tempfile.TemporaryDirectory() as t:
        raw = []
        for i, f in enumerate(files):
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGBA")
            k = min(1, 900 / min(im.size))
            im = im.resize((round(im.width * k), round(im.height * k)))
            raw.append(os.path.join(t, str(i)))
            open(raw[-1], "wb").write(im.width.to_bytes(4, "little") + im.height.to_bytes(4, "little") + im.tobytes())
        r = subprocess.run(["node", os.path.join(HERE, "same_reader.mjs"), os.path.join(OLD, "apps", APP), os.path.join(NEW, "apps", APP), *raw], capture_output=True, text=True)
        return name, json.loads(r.stdout) if not r.returncode else {"error": r.stderr[-400:]}


bad, all_sets = 0, list(sets())
with ThreadPoolExecutor(os.cpu_count()) as pool:
    for name, r in pool.map(one, all_sets):
        wrong = bool(r.get("error")) or bool(r["cubes"]) or bool(r["numbers"]) and "--cubes" not in sys.argv
        bad += wrong
        print(f"{'WRONG' if wrong else 'same'}: {name}: " + (r.get("error") or f"{r['tried']} readings, another cube in {len(r['cubes'])}, other numbers in {len(r['numbers'])} {'; '.join((r['cubes'] + r['numbers'])[:4])}; one reading {r['ms'][0]} ms before, {r['ms'][1]} ms now"))
print(f"{len(all_sets)} sets, {bad} differ")
sys.exit(1 if bad or not all_sets else 0)
