"""Where is this cube, and what does the guide say next? Six photos in, the app's reader and solver, words out.

    python3 tools/bandaged-5x5/cube_from_photos.py A.jpg ... F.jpg [GWR/YYO/YGG] [STEP]

Once the yellow layer is done, nothing on the cube tells which way round the inside of the yellow face is (the app asks
"Which one is your cube?"). The third argument gives it: its 3x3 inside as seen with blue in front, back row first.
STEP: up to which step of the guide the moves are printed (4 if left out)."""
import os, struct, subprocess, sys, tempfile  # noqa: E401
from PIL import Image, ImageOps

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../apps/bandaged-5x5-step2/")
JS = """
import fs from 'node:fs'; const [A, inner, upto, ...raw] = process.argv.slice(1), G = A + '../../guides/', get = f => import(A + 'src/' + f);
const { findFace, readFace } = await get('photos.js'), { assemble, fits } = await get('assemble.js'), { readPage, readLater } = await get('page.js'), { script } = await get('guide.js');
const rd = f => fs.readFileSync(G + f, 'utf8'), page = rd('bandaged-5x5/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(rd('bandaged-5x5/algs.json')), rd('beginner-3x3/index.html'));
const r = assemble(raw.map(f => { const b = fs.readFileSync(f), im = { data: b.subarray(8), w: b.readUInt32LE(0), h: b.readUInt32LE(4) }; return readFace(im, findFace(im).q); }));
if (!r.cube || r.error || r.bad || r.badTiles) { console.log('NOT READ RIGHT', r.error, r.bad, r.badTiles); process.exit(1); }
const top = c => [2, 3, 4].map(y => [2, 3, 4].map(x => c.colours[`U${y}${x}`]).join('')).join('/'), all = fits(r.cube), cube = inner ? all.find(c => top(c) === inner) : all[0];
console.log(`${all.length} cube(s) fit the photos; inside the yellow face: ${all.map(top).join('  ')}`); if (!cube) { console.log('none of them is', inner); process.exit(1); }
for (const f of 'UFRBLD') console.log(f, [1, 2, 3, 4, 5].map(y => [1, 2, 3, 4, 5].map(x => cube.colours[`${f}${y}${x}`]).join('')).join(' '));
console.log('yellow, not on top:', Object.keys(cube.colours).filter(k => k[0] !== 'U' && cube.colours[k] === 'Y').join(' ') || 'none');
const l = script(cube, cases, 'quick', 'photos', later); console.log('the guide solves it to the end:', !!l[l.length - 1].done);
for (const s of l) if (!(s.part > +upto)) console.log(`${s.title}${s.turn && s.turn.length && !s.title.includes(s.turn.join(' ')) ? ' | ' + s.turn.join(' ') : ''}   [top ${top(s.after || s.cube || cube)}]`);
"""
args = sys.argv[1:]
photos, rest = args[:6], args[6:]
with tempfile.TemporaryDirectory() as d:
    raw = []
    for n, p in enumerate(photos):
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGBA")
        im.thumbnail((1000, 1000))
        raw.append(os.path.join(d, f"{n}.raw"))
        open(raw[-1], "wb").write(struct.pack("<II", *im.size) + im.tobytes())
    inner = next((a for a in rest if "/" in a), "")
    upto = next((a for a in rest if a.isdigit()), "4")
    sys.exit(subprocess.run(["node", "--input-type=module", "-e", JS, os.path.abspath(APP) + "/", inner, upto, *raw]).returncode)
