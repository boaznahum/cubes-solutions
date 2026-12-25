"""Can the tests in comments.cjs say FIXED? Each open issue is "fixed" in a crude way in a copy of the app, and its test must say so; in the app as it is it says OPEN.
    NODE_PATH=$(npm root -g) python3 test/crude_fixes.py [NUMBER ...]        # about a minute
ROUGH: changed in a wrong way, and the test must not be taken in.
Nothing here is meant for the app. When an issue is really fixed, take its lines out."""
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

APP = "apps/bandaged-5x5-step2"
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
END = "  if (!steps[steps.length - 1].done) step({ title: 'Step 4 is done'"
# the end of the solution is a solved cube, by magic
SOLVED = """  { const C = { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }; for (const id of Object.keys(cube.colours)) cube.colours[id] = C[id[0]]; }
"""
FIX = {
    14: [("src/app.js", "  drawing.show(cube, drawn);\n  // a sentence", """  drawing.show(cube, drawn);
  if (s.turn.length) { const g = drawing.g; g.strokeStyle = '#7a00ff'; g.lineWidth = 14; g.beginPath(); g.moveTo(200, 300); g.lineTo(500, 300); g.stroke(); }
  // a sentence""")],
    15: [("src/app.js", "function look() {", "function look() { setTimeout(() => { if (read && read.bad && !$('check').hidden) $('warn').textContent = 'Some stickers are in wrong places.'; }, 100);")],
    16: [("src/app.js", "$('no').onclick", """$('checkCube').onclick = async e => {
  const { PLACE, SPIN } = await import('./cube.js'), c = $('checkCube'), r = c.getBoundingClientRect(), d = new Drawing(c), x = (e.clientX - r.left) * c.width / r.width, y = (e.clientY - r.top) * c.height / r.height; d.size();
  const id = Object.keys(PLACE).filter(k => 'FRU'.includes(k[0])).map(k => { const q = d.at(PLACE[k].map((v, i) => v + SPIN[k][i] * .5)); return [Math.hypot(q[0] - x, q[1] - y), k]; }).sort((a, b) => a[0] - b[0])[0][1], both = [id, ...read.cube.tiles.filter(t => t.includes(id)).flat()];
  const box = document.createElement('div'); for (const [l, n] of Object.entries(NAMES)) { const b = document.createElement('button'); b.textContent = n; b.onclick = () => { for (const k of both) read.cube.colours[k] = l; box.remove(); d.show(read.cube); }; box.append(b); } $('check').append(box);
};
$('no').onclick""")],
    17: [],
    19: [("src/photos.js", "  return { squares, joins };", """  const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055), table = [168, 154, 134];
  for (const s of squares) for (let k = 0; k < 3; k++) s[k] = back(lin(s[k]) * lin(table[k]) / lin(data[(5 * w + 5) * 4 + k]));      // the made-up photos lie on a table of a known colour
  return { squares, joins };""")],
    20: [("index.html", '<button id="choose">', '<button id="mine">My cubes</button><div id="mineList"></div><button id="choose">'),
         ("src/app.js", "$('no').onclick", """const mine = () => JSON.parse(localStorage.getItem('mine') || '[]');
$('mine').onclick = () => { const l = mine(); $('mineList').textContent = l.length ? '' : 'No cubes yet'; l.forEach(([c, t], i) => { const b = document.createElement('button'); b.append(document.createElement('canvas'), 'Cube ' + (i + 1)); b.onclick = () => begin(new Cube(c, t)); $('mineList').append(b); }); };
$('no').onclick"""),
         ("src/app.js", "$('yes').onclick = () => ", "$('yes').onclick = () => { localStorage.setItem('mine', JSON.stringify([...mine(), [read.cube.colours, read.cube.tiles]])); return yes(); }; const yes = () => ")],
    27: [("src/app.js", "function look() {", "function look() { setTimeout(() => { if (read && read.counts && Object.values(read.counts).some(v => v !== 25)) $('warn').textContent = 'Some small squares were hard to read.'; }, 100);")],
    28: [("src/app.js", "`Step ${p.part}: ${p.name}`", "`Step ${p.part}`")],
    22: [("src/app.js", "$('yes').hidden = open1", "$('yes').hidden = false"), ("src/guide.js", "  while (downOf(cube).length) {", SOLVED + "  steps.push({ round: 0, lines: [], marks: [], acts: ['Solved.'], turn: [], cube: cube.copy(), after: cube.copy(), title: 'Solved', end: true }); return steps;\n  while (!start.blocked && downOf(cube).length) {")],
    24: [("src/guide.js", END, SOLVED + "  steps[steps.length - 1].after = cube.copy();\n" + END)],
}


def jump(to):
    """A button to the next step; to: the number of the screen it goes to (part(s): the step of a screen)."""
    return [("index.html", '<p id="where"></p>', '<p id="where"></p><button id="jump">Next step</button>'),
            ("src/app.js", "$('back').onclick", "const part = s => s.part || s.place?.part || 2; $('jump').onclick = () => { const last = steps.length - 1, i = " + to + "; go(i < 0 ? last : Math.min(i, last)); };\n$('back').onclick")]


FIX[30] = jump("steps.findIndex(s => part(s) > part(steps[at]))")
FIX[25] = FIX[24]
FIX[26] = FIX[22]

# Changed in a wrong way: the test must still say OPEN
ROUGH = {
    "30, inside the step": jump("1 + steps.findIndex(s => part(s) > part(steps[at]))"),
    "30, the next case": jump("steps.findIndex(s => s.round > steps[at].round)"),
}


def test(key):
    n = int(str(key).split(",")[0])
    with tempfile.TemporaryDirectory() as d:
        for f in (APP, "guides/bandaged-5x5", "guides/assets"):
            shutil.copytree(os.path.join(ROOT, f), os.path.join(d, f), ignore=shutil.ignore_patterns("test", "build", "*.png", "*.jpg"))
        for f, a, b in {**FIX, **ROUGH}[key]:
            p = os.path.join(d, APP, f)
            t = open(p).read()
            if t.count(a) != 1:
                return key, f"{t.count(a)} times in {f}: {a[:50]}"
            open(p, "w").write(t.replace(a, b))
        if n == 17:      # a list of Hebrew clips, with the English sounds
            os.makedirs(os.path.join(d, APP, "voice/he"), exist_ok=True)
            js = "import { hebrew } from '%s/src/words.js'; import fs from 'node:fs'; const p = '%s/voice/', l = JSON.parse(fs.readFileSync(p + 'index.json')); fs.writeFileSync(p + 'he/index.json', JSON.stringify(Object.fromEntries(Object.entries(l).map(([t, f]) => { fs.copyFileSync(p + f, p + 'he/' + f); return [hebrew(t), f]; }))));" % ((os.path.join(d, APP),) * 2)
            subprocess.run(["node", "--input-type=module", "-e", js], check=True)
        r = subprocess.run(["node", "comments.cjs", str(n)], cwd=os.path.join(ROOT, APP, "test"), env={**os.environ, "ROOT": d}, capture_output=True, text=True)
        return key, next((x for x in r.stdout.split("\n") if x.startswith(("FIXED", "OPEN"))), r.stdout + r.stderr)


asked = [int(a) for a in sys.argv[1:]] or list(FIX)
with ThreadPoolExecutor(3) as pool:
    got = list(pool.map(test, asked + [k for k in ROUGH if int(k.split(",")[0]) in asked]))
bad = 0
for key, line in got:
    ok = line.startswith("OPEN" if key in ROUGH else "FIXED") and "THE TEST ITSELF" not in line
    bad += not ok
    print("ok   " if ok else "WRONG", f"[{key}]" if key in ROUGH else "", line)
sys.exit(1 if bad else 0)
