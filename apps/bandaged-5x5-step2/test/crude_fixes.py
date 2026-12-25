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
END = "  if (!steps[steps.length - 1].done) step({ title: `Step ${to} is done`"
# the end of the solution is a solved cube, by magic
SOLVED = """  { const C = { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }; for (const id of Object.keys(cube.colours)) cube.colours[id] = C[id[0]]; }
"""
FIX = {
    14: [("src/app.js", "  drawing.show(cube, drawn);\n  // a sentence", """  drawing.show(cube, drawn);
  if (s.turn.length) { const g = drawing.g; g.strokeStyle = '#7a00ff'; g.lineWidth = 14; g.beginPath(); g.moveTo(200, 300); g.lineTo(500, 300); g.stroke(); }
  // a sentence""")],
    15: [("src/app.js", "function look() {", "function look() { setTimeout(() => { if (read && read.bad && !$('check').hidden) $('warn').textContent = 'Some stickers are in wrong places.'; }, 100);")],
    17: [],
    19: [("src/photos.js", "  return { squares, joins };", """  const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055), table = [168, 154, 134];
  for (const s of squares) for (let k = 0; k < 3; k++) s[k] = back(lin(s[k]) * lin(table[k]) / lin(data[(5 * w + 5) * 4 + k]));      // the made-up photos lie on a table of a known colour
  return { squares, joins };""")],
    22: [("src/app.js", "$('yes').hidden = $('save').hidden = open1", "$('yes').hidden = false"), ("src/guide.js", "  while (downOf(cube).length) {", SOLVED + "  steps.push({ round: 0, lines: [], marks: [], acts: ['Solved.'], turn: [], cube: cube.copy(), after: cube.copy(), title: 'Solved', end: true }); return steps;\n  while (!start.blocked && downOf(cube).length) {")],
}
WHICH = """  const l = [read.cube]; for (let c = read.cube; l.length < 4;) { c = turnable(c).U; if (!c || l.some(x => JSON.stringify(x.colours) === JSON.stringify(c.colours))) break; l.push(c); }
  if (l.length > 1) { screen('which'); $('cubes').replaceChildren(...l.map(c => { const b = document.createElement('button'), e = document.createElement('canvas'); e.className = 'cube'; b.append(e); b.onclick = () => check(c); return b; })); [...$('cubes').querySelectorAll('canvas')].forEach((e, i) => new Drawing(e).show(l[i])); return; }
  check(read.cube);
}"""
ASK = [("src/app.js", "import { assemble, judge, NAMES, yellowDone } from './assemble.js';", "import { turnable, assemble, judge, NAMES, yellowDone } from './assemble.js';"), ("index.html", '  <section id="check" hidden>', '  <section id="which" hidden><h2>Which one is your cube?</h2><div id="cubes"></div></section>\n  <section id="check" hidden>'), ("src/app.js", "'corners', 'check'", "'corners', 'which', 'check'"), ("src/app.js", "  check(read.cube);\n}", WHICH)]
FIX[53] = ASK
WAY = "const r = steps[at].round; way = changed(way, r, b.dataset.way); steps = script(start, cases, way, from, later); jumped = -1; go(steps.findIndex(s => s.round === r));"
FIX[56] = [("src/app.js", WAY, "const r = steps[at].round, first = steps.findIndex(s => s.round === r), mid = steps.slice(first, at + 1).some(s => s.turn.length); way = changed(way, mid ? r + 1 : r, b.dataset.way); steps = script(start, cases, way, from, later); jumped = -1; go(mid ? at : first);")]
FIX[26] = FIX[22]

# Changed in a wrong way: the test must still say OPEN
GO = "if (to) { jumped = to.i; go(to.i); }"
ROUGH = {
    "49, all of it again in the other way": [("src/app.js", WAY, WAY.replace("changed(way, r, b.dataset.way)", "b.dataset.way"))],
    "53, the right cube is not always there": [*ASK[:3], ("src/app.js", ASK[3][1], WHICH.replace("  if (l.length > 1)", "  if (l.length > 1) l.length = 2; if (l.length > 1)"))],
    "53, the same cube twice": [*ASK[:3], ("src/app.js", ASK[3][1], WHICH.replace("  if (l.length > 1)", "  if (l.length > 1) l.push(l[0]); if (l.length > 1)"))],
    "52, Cancel saves too": [("src/app.js", "name === plain ? undefined : name); back();\n  }, back));", "name === plain ? undefined : name); back();\n  }, () => { mine.call({ colours: chosen().colours, tiles: chosen().tiles, from: 'photos', way: 'learn', at: 0, look: null, sound: true }, 'Other'); back(); }));")],
    "52, only until the page is closed": [("src/app.js", "name === plain ? undefined : name); back();", "name === plain ? undefined : name); addEventListener('pagehide', () => localStorage.removeItem('bandaged-step2-cubes')); back();")],
    "53, the long tiles don't count": [("src/assemble.js", "return pieces(col) + t.bad + strangers(col, t.tiles).length; }", "return pieces(col) + t.bad; }")],
    "35, only to the end of the step": [("src/app.js", "if (on()) go(i + 1, 0, true); return; }", "hurry(false); }")],
    "35, not faster": [("src/app.js", "drawing.rate = on ? 3 : 1;", "drawing.rate = 1;")],
    "37, never the step before": [("src/app.js", "i = start && (again", "i = false && (again")],
    "37, always the step before": [("src/app.js", "(again || (at === start && !turned))", "true")],
    "37, at the wrong end": [("app.css", "#bar button { padding-inline: .3rem; }", "#bar button { padding-inline: .3rem; } #bar #first { order: 9; }")],
    "41, another look": [("index.html", '<button id="choose" ', '<button id="choose" style="background: #26c" ')],
    "41, the row goes down when photos come": [("app.css", "#ways { display: flex; gap: .4rem; }", "#ways { display: flex; gap: .4rem; } #photos:has(#thumbs button) #ways { margin-top: 300px; }")],
    "44, without a question": [("src/app.js", "() => deleting(box, c.k, name)", "() => { mine.remove(c.k); library(); }")],
    "44, only out of the picture": [("src/app.js", "yes.onclick = () => { mine.remove(k); library(); };", "yes.onclick = () => { box.remove(); $('mineNone').hidden = !!$('mineList').children.length; };")],
    "47, an old number": [("index.html", 'href="app.css?v=', 'href="app.css?v=00')],
    "47, only the address": [("index.html", ' width="26" height="26" fill="currentColor"', "")],
    "48, all but those from a link": [("src/mine.js", "  let few = 0;", "  if (!old && window.linked) return; let few = 0;"), ("src/app.js", "const given = location.hash;", "const given = location.hash; window.linked = given.startsWith('#cube=');")],
    "30, inside the step": [("src/app.js", GO, "if (to) go(to.i + 1);")],
    "30, the next case": [("src/app.js", GO, "go(Math.max(at, steps.findIndex(s => s.round > steps[at].round)));")],
}


def test(key):
    n = int(str(key).split(",")[0])
    with tempfile.TemporaryDirectory() as d:
        for f in (APP, "guides/bandaged-5x5", "guides/beginner-3x3", "guides/assets"):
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


asked = [int(a) for a in sys.argv[1:]] or [*FIX, 30, 35, 37, 41, 44, 47, 48, 49, 52]
with ThreadPoolExecutor(3) as pool:
    got = list(pool.map(test, [n for n in asked if n in FIX] + [k for k in ROUGH if int(k.split(",")[0]) in asked]))
bad = 0
for key, line in got:
    ok = line.startswith("OPEN" if key in ROUGH else "FIXED") and "THE TEST ITSELF" not in line
    bad += not ok
    print("ok   " if ok else "WRONG", f"[{key}]" if key in ROUGH else "", line)
sys.exit(1 if bad else 0)
