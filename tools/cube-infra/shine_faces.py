"""The shine cases of the bandaged app's test/shine.mjs (#139) as readings, so that a change of src/assemble.js is measured in seconds. The photo reader itself (net.js) must be tested with test/photos.py DIR shine.
    python3 tools/cube-infra/shine_faces.py FOLDER OUT.json [SETS]       # FOLDER: photos N-0.jpg to N-5.jpg; SETS: which N, as 0,1 (all); about a minute for one set
    node tools/cube-infra/shine_try.mjs OUT.json [APP_FOLDER]            # the table of #139"""
import glob, json, os, re, subprocess, sys, tempfile  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
APP = os.path.join(ROOT, "apps/bandaged-5x5-step2")
folder, out = sys.argv[1:3]
sets = sys.argv[3].split(",") if len(sys.argv) > 3 else sorted({re.match(r"(\d+)-", os.path.basename(f)).group(1) for f in glob.glob(os.path.join(folder, "*-0.jpg"))}, key=int)
code = open(os.path.join(APP, "test/shine.mjs")).read().replace("'../src/", f"'{APP}/src/")
mark = "  const off = r.cube ?"
assert code.count(mark) == 1, "test/shine.mjs has changed: adapt this tool"
code = code.replace(mark, "  console.log('FACES' + JSON.stringify({ kind: c.kind, col: c.col, got, lost, right: right.cube.colours, look: right.cube.look().sort() }));\n" + mark)

with tempfile.TemporaryDirectory() as t:
    open(os.path.join(t, "shine.mjs"), "w").write(code)
    jobs = []
    for n in sets:
        raw = []
        for i in range(6):
            im = Image.open(os.path.join(folder, f"{n}-{i}.jpg")).convert("RGBA")
            k = min(1, 900 / min(im.size))
            im = im.resize((round(im.width * k), round(im.height * k)))
            raw.append(os.path.join(t, f"{n}-{i}"))
            open(raw[-1], "wb").write(im.width.to_bytes(4, "little") + im.height.to_bytes(4, "little") + im.tobytes())
        jobs += [(n, part, raw) for part in range(4)]

    def run(job):
        n, part, raw = job
        r = subprocess.run(["node", os.path.join(t, "shine.mjs"), *raw], capture_output=True, text=True, env={**os.environ, "PART": str(part)})
        assert not r.returncode, f"set {n}: {r.stdout[-200:]} {r.stderr[-300:]}"
        return [{"set": n, **json.loads(x[5:])} for x in r.stdout.split("\n") if x.startswith("FACES")]

    with ThreadPoolExecutor(os.cpu_count()) as pool:
        cases = [c for l in pool.map(run, jobs) for c in l]
json.dump(cases, open(out, "w"))
print(len(cases), "cases")
