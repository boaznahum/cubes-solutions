"""Reads whole cubes from photos with the app's own code.
    python3 test/photos.py DIR                   # photos of tools/bandaged-5x5/video/tap_page_photos.py: checked against its answers
    python3 test/photos.py DIR sets              # AFTER EVERY CHANGE of the photo reader: all sets of photos, DIR/drawn and DIR/real, the real ones in other light too; writes DIR/faces.json as well
    python3 test/photos.py DIR shine             # the lamp's reflection on the stickers, an orange nearly red (#139): how many are read right; about 3 minutes
    python3 test/photos.py DIR faces > F.json    # what the reader sees in every photo of the sets, for test/stickers.mjs
    python3 test/photos.py A.jpg ... F.jpg       # six real photos (JPG, PNG; HEIC with `pip install pillow-heif`): prints the cube"""
import glob, json, os, subprocess, sys, tempfile  # noqa: E401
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
if (process.env.FACES) { console.log(JSON.stringify(got.map(x => x[1]))); process.exit(); }
const r = assemble(got.map(x => x[1])); console.log(JSON.stringify({ sure: got.map(x => x[0]), error: r.error, bad: r.bad, badTiles: r.badTiles, yellow: r.yellow, tiles: r.tiles, colours: r.cube && r.cube.colours, faces: got.map(x => x[1]), wing: r.cube && r.tiles.map(t => [t.split(' ')[0], r.cube.colours[t.split(' ')[0]]]) }));""" % (HERE, HERE)


def read(files, faces=False, light=False):
    """The cube; or only what is seen in each photo; or what test/light.mjs says about these photos: (exit, words)"""
    with tempfile.TemporaryDirectory() as d:
        raw = []
        for i, f in enumerate(files):
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGBA")
            k = min(1, 900 / min(im.size))
            im = im.resize((round(im.width * k), round(im.height * k)))
            raw.append(os.path.join(d, str(i)))
            open(raw[-1], "wb").write(im.width.to_bytes(4, "little") + im.height.to_bytes(4, "little") + im.tobytes())
        if light:
            four = [subprocess.Popen(["node", os.path.join(HERE, "light.mjs"), *raw], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env={**os.environ, "PART": str(k)}) for k in range(4)]
            out = [p.communicate()[0] for p in four]
            return max(p.returncode for p in four), "\n".join(dict.fromkeys(x for o in out for x in o.strip().split("\n")))
        return json.loads(subprocess.run(["node", "--input-type=module", "-e", JS, *raw], capture_output=True, text=True, check=True, env={**os.environ, **({"FACES": "1"} if faces else {})}).stdout)


def drawn(d):
    """The made-up sets (tools/bandaged-5x5/video/tap_page_photos.py), without those that show one face twice: [(name, six photos, answer)]"""
    f = os.path.join(d, "cubes.json")
    return [(f"drawn/{n}", [os.path.join(d, f"{n}-{i}.jpg") for i in range(6)], c["answer"]) for n, c in enumerate(json.load(open(f)) if os.path.exists(f) else []) if not c["wrong"]]


def real(d):
    return [("real/" + os.path.basename(p), [os.path.join(p, f"{i}.jpg") for i in range(1, 7)], json.load(open(os.path.join(p, "truth.json")))) for p in sorted(glob.glob(os.path.join(d, "real", "*")))]


def as_seen(r, truth):
    """The faces of the cube that was read, against what a person sees in the photos, any way round. Returns the faces that differ."""
    off = []
    for want in truth["seen"]:
        f = next(k[0] for k, v in (r.get("colours") or {}).items() if k[1:] == "33" and v == want[12]) if r.get("colours") else "?"
        got = "".join(r["colours"][f"{f}{y}{x}"] for y in range(1, 6) for x in range(1, 6)) if f != "?" else ""
        ways = [want]
        for _ in range(3):
            ways.append("".join(ways[-1][(4 - i % 5) * 5 + i // 5] for i in range(25)))
        if got not in ways:
            off.append(want[12])
    return off


if len(sys.argv) == 3 and sys.argv[2] == "shine":
    d, bad, count = sys.argv[1], 0, {}
    chosen = real(d) + drawn(os.path.join(d, "drawn"))[:2]
    for name, files, _ in chosen:
        with tempfile.TemporaryDirectory() as t:
            raw = []
            for i, f in enumerate(files):
                im = ImageOps.exif_transpose(Image.open(f)).convert("RGBA")
                k = min(1, 900 / min(im.size))
                im = im.resize((round(im.width * k), round(im.height * k)))
                raw.append(os.path.join(t, str(i)))
                open(raw[-1], "wb").write(im.width.to_bytes(4, "little") + im.height.to_bytes(4, "little") + im.tobytes())
            four = [subprocess.Popen(["node", os.path.join(HERE, "shine.mjs"), *raw], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env={**os.environ, "PART": str(k)}) for k in range(4)]
            out = [p.communicate()[0] for p in four]
            if any(p.returncode for p in four):
                bad += 1
                print(f"WRONG: {name}: {out[0].strip()[-200:]}")
                continue
        rows = [x.split("\t") for o in out for x in o.strip().split("\n")]
        print(f"{name}: {len(rows)} cases")
        for kind, colour, what, *_ in rows:
            count.setdefault(kind, {}).setdefault(what, []).append(colour)
    print(f"{'':36}right  wrong, the page says so  wrong in silence")
    for kind in sorted(count):
        c = count[kind]
        print(f"{kind:36}{len(c.get('right', [])):5}{len(c.get('noticed', [])):26}{len(c.get('SILENT', [])):18}   {', '.join(sorted(set(c.get('SILENT', []))))}")
    sys.exit(1 if bad or not chosen else 0)
if len(sys.argv) == 3 and sys.argv[2] in ("sets", "faces"):
    d = sys.argv[1]
    made, own = drawn(os.path.join(d, "drawn")), real(d)
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        if sys.argv[2] == "faces":
            sets = made + own
            print(json.dumps([{"set": n, "faces": f} for (n, _, _), f in zip(sets, pool.map(lambda s: read(s[1], faces=True), sets))]))
            sys.exit(0)
        bad = 0 if made and own else 1
        if bad:
            print("WRONG: no photos in", " or ".join(p for p, s in ((d + "/drawn", made), (d + "/real", own)) if not s))
        cubes = list(pool.map(lambda s: read(s[1]), made + own))
        json.dump([{"set": n, "faces": r["faces"]} for (n, _, _), r in zip(made + own, cubes)], open(os.path.join(d, "faces.json"), "w"))
        for (n, _, answer), r in zip(made + own, cubes):
            off = as_seen(r, answer) if n.startswith("real") else [] if sorted(r.get("wing") or []) == sorted(answer) else ["the long tiles"]
            what = [f"read wrong: {', '.join(off)}"] if off else []
            what += ["a face was not found"] if not all(r["sure"]) else []
            what += [r["error"]] if r.get("error") else [f"{r['bad']} pieces don't exist"] if r.get("bad") else []
            bad += bool(what)
            print(f"{'WRONG' if what else 'ok'}: {n}: {'; '.join(what) or 'the right cube'}")
        for n, f, _ in own:
            code, words = read(f, light=True)
            bad += bool(code)
            print(f"{'WRONG' if code else 'ok'}: {n} in other light:\n{words.strip()}")
    sys.exit(1 if bad else 0)


if len(sys.argv) == 2:
    d, right, silent = sys.argv[1], 0, 0
    cubes = json.load(open(os.path.join(d, "cubes.json")))
    good = [n for n, c in enumerate(cubes) if not c["wrong"]]
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        for n, r in zip(good, pool.map(lambda n: read([os.path.join(d, f"{n}-{i}.jpg") for i in range(6)]), good)):
            ok = sorted(r.get("wing") or []) == sorted(cubes[n]["answer"]) and cubes[n].get("colours", r.get("colours")) == r.get("colours")      # (colours: a full scramble, where every square matters)
            right += ok
            if not ok:
                told = not all(r["sure"]) or r.get("error") or r.get("badTiles") or "colours" in cubes[n] and r.get("bad")       # does the page tell the reader?
                silent += not told
                print("cube", n, "the page asks for help" if told else "WRONG AND NOT NOTICED", {k: r.get(k) for k in ("sure", "error", "bad", "badTiles")})
    print(f"{right} of {len(good)} cubes read right, {silent} wrong without the page noticing")
    sys.exit(1 if silent else 0)
print(json.dumps({k: v for k, v in read(sys.argv[1:]).items() if k not in ("wing", "colours", "faces")}, indent=1))
