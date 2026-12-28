"""Does the shared photo reader find the face in Boaz's photos of the real Skewb (tools/skewb/photos)?
    python3 tools/skewb/read-real.py SHARED OUT.png      SHARED: the folder apps/shared of the reader to try; OUT.png: the photos with what it found
Prints for each photo: sure or not, and the colours it read in the five fields (centre, then clockwise from the top left). All photos called solved-* have one colour in all five.
The places of the fields are those of apps/shared/test/fields.mjs."""
import glob, json, os, re, subprocess, sys, tempfile  # noqa: E401
from PIL import Image, ImageDraw
shared, out = os.path.abspath(sys.argv[1]), sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
fields = open(os.path.join(shared, "test", "fields.mjs")).read()
setup = "\n".join(l for l in fields.split("\n") if re.match(r"const FIELDS|for \(const \[k, x, y\]|DARK\.push|const \{ findFace", l))
names, pics, jobs = sorted(glob.glob(os.path.join(here, "photos", "*.jpg")) or sys.exit("no photos: they are on main")), [], []
with tempfile.TemporaryDirectory() as tmp:
    for i, n in enumerate(names):
        im = Image.open(n).convert("RGBA"); im.thumbnail((640, 640)); pics.append(im)
        raw = os.path.join(tmp, f"{i}.raw"); open(raw, "wb").write(im.tobytes()); jobs.append([raw, *im.size])
    js = f"""import {{ reader }} from '{shared}/net.js'; import fs from 'node:fs';
    {setup}
    console.log(JSON.stringify({json.dumps(jobs)}.map(([f, w, h]) => {{ const img = {{ data: new Uint8ClampedArray(fs.readFileSync(f)), w, h }}; try {{ const g = findFace(img); return {{ ...g, squares: g.q && readFace(img, g.q).squares }}; }} catch (e) {{ return {{ error: e.message }}; }} }})));"""
    got = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout)
sheet = Image.new("RGB", (4 * 490, 3 * 650), "white")
for i, (n, im, g) in enumerate(zip(names, pics, got)):
    im = im.convert("RGB"); d = ImageDraw.Draw(im)
    if g.get("q"):
        q = [tuple(p) for p in g["q"]]; d.line(q + q[:1], fill="cyan" if g["sure"] else "red", width=5)
    d.text((6, 6), os.path.basename(n), fill="black"); sheet.paste(im, (i % 4 * 490, i // 4 * 650))
    print(f"{os.path.basename(n):42}", "sure  " if g.get("sure") else "UNSURE", g.get("error") or [[round(v) for v in s] for s in g["squares"] or []])
sheet.save(out)
