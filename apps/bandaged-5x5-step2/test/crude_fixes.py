"""Can the tests in comments.cjs say FIXED? Each open issue is "fixed" in a crude way in a copy of the app, and its test must say so; in the app as it is it says OPEN.
    NODE_PATH=$(npm root -g) python3 test/crude_fixes.py [NUMBER ...]        # about a minute
ROUGH: changed in a wrong way, and the test must not be taken in.
Nothing here is meant for the app. When an issue is really fixed, take its lines out."""
import hashlib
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
    22: [("src/app.js", "$('yes').hidden = open1", "$('yes').hidden = false"), ("src/guide.js", "  while (downOf(cube).length) {", SOLVED + "  steps.push({ round: 0, lines: [], marks: [], acts: ['Solved.'], turn: [], cube: cube.copy(), after: cube.copy(), title: 'Solved', end: true }); return steps;\n  while (!start.blocked && downOf(cube).length) {")],
    25: [("src/guide.js", END, SOLVED + "  steps[steps.length - 1].after = cube.copy();\n" + END)],
}
FIX[35] = [("src/draw.js", "ms = k === 2 ? 1300 : 850;", "ms = (k === 2 ? 1300 : 850) / (window.fast ? 3 : 1);"),
           ("src/app.js", "for (const t of list) while (true) { await gate;", "for (const t of list) while (true) { if (window.fast) return on(); await gate;"), ("src/app.js", "if (ok) break;", "if (ok || window.fast) break;"),
           ("src/app.js", "n.classList.toggle('calls', on && !paused); }", """n.classList.toggle('calls', on && !paused);
  const q = !on && !steps[at].end && steps[at].sequence && !window.fast; n.dataset.fast = q ? 1 : ''; n.textContent = q ? '»' : 'Next'; n.setAttribute('aria-label', q ? 'Fast forward' : 'Next'); if (q) n.disabled = false; }"""),
           ("src/app.js", "$('next').onclick = () => { ", "$('next').onclick = () => { if ($('next').dataset.fast) { window.fast = true; voice.stop(); turnOf(false); return; } "),
           ("src/app.js", "  busy = false; put($('pause'), 'Repeat'); turnOf(s.wait);", """  if (window.fast) { if (s.sequence && s.at < s.sequence.length - 1) return go(i + 1); window.fast = false; }
  busy = false; put($('pause'), 'Repeat'); turnOf(s.wait);""")]
FIRST = "$('first').onclick = () => { const number = s => (s.done ? 9 : s.place?.part || 2), n = number(steps[at]); let i = steps.findIndex(s => number(s) === n); if ((i === at || window.pressed === i && performance.now() - window.when < 2000) && i > 0) i = steps.findIndex(s => number(s) === number(steps[i - 1])); window.pressed = i; window.when = performance.now(); jumped = i; go(i); };\n"
FIX[37] = [("index.html", 'id="bar"><button id="back">', 'id="bar"><button id="first" aria-label="Start of the step">|◀</button><button id="back">'), ("app.css", "#bar button { padding-inline: .5rem; }", "#bar button { padding-inline: .2rem; min-width: 0; } #bar #first { flex: none; width: 2.7rem; }"),
           ("src/app.js", "$('skip').onclick = ", FIRST + "$('skip').onclick = ")]
FIX[41] = [("index.html", 'accept="image/*" multiple></label></div>', 'accept="image/*" multiple></label><button id="choose" class="main-btn three">Choose a cube</button></div>'),
           ("index.html", '<div id="noPhotos"><h2>No cube in your hand?</h2>\n    <p>Choose a ready cube and watch how it is solved.</p>\n    <button id="choose">Choose a cube</button></div>', '<div id="noPhotos"></div>'),
           ("app.css", "#bar button { padding-inline: .5rem; }", "#photos .row { flex-wrap: nowrap; } #photos .row > * { flex: 1 1 0; min-width: 0; padding: .3rem; height: 60px; font: 600 14px/1.2 sans-serif; border-radius: 10px; background: #26c; color: #fff; border: 1px solid #26c; display: flex; align-items: center; justify-content: center; text-align: center; box-sizing: border-box; } #photos .lead ~ p:not(#problem) { display: none; } #photos .row > [hidden], .nocam #photos #camera { display: none; } #bar button { padding-inline: .5rem; }")]
TRASH = """    const bin = document.createElement('button'); bin.textContent = '🗑'; bin.style.cssText = 'min-width:44px;padding:0'; bin.setAttribute('aria-label', 'Delete ' + name.textContent);
    bin.onclick = () => { const y = document.createElement('button'); y.textContent = 'Yes, delete it'; y.onclick = () => { mine.remove(c.k); library(); }; box.replaceChildren(y); };
    box.append(b, edit, bin); return box;"""
FIX[44] = [("src/app.js", "    box.append(b, edit); return box;", TRASH)]
CSS = open(os.path.join(ROOT, APP, "app.css"), "rb").read()
FIX[47] = [("index.html", 'href="app.css"', f'href="app.css?v={hashlib.sha1(CSS).hexdigest()[:8]}"'), ("index.html", '<button id="sound"><svg ', '<button id="sound"><svg width="24" height="24" stroke="currentColor" '), ("index.html", '<button id="skip" hidden><svg ', '<button id="skip" hidden><svg width="24" height="24" fill="currentColor" ')]
FIX[48] = [("src/mine.js", "if (old || k.from === 'photos') write", "if (true) write")]
FIX[26] = FIX[22]

# Changed in a wrong way: the test must still say OPEN
GO = "if (to) { jumped = to.i; go(to.i); }"
ROUGH = {
    "47, an old number": [(f, a, b.replace("?v=", "?v=00")) for f, a, b in FIX[47]],
    "47, only the address": FIX[47][:1],
    "48, all but those from a link": [("src/mine.js", "if (old || k.from === 'photos') write", "if (old || k.from === 'photos' || !window.linked) write"), ("src/app.js", "const given = location.hash;", "const given = location.hash; window.linked = given.startsWith('#cube=');")],
    "37, from the beginning": FIX[37][:2] + [("src/app.js", "$('skip').onclick = ", FIRST.replace("let i = steps.findIndex(s => number(s) === n);", "let i = window.firsts?.[n] ?? steps.findIndex(s => number(s) === n); (window.firsts ||= {})[n] = i;") + "$('skip').onclick = ")],
    "44, without a question": [("src/app.js", "    box.append(b, edit); return box;", TRASH.replace("box.replaceChildren(y); };", "y.click(); };"))],
    "44, only out of the picture": [("src/app.js", "    box.append(b, edit); return box;", TRASH.replace("mine.remove(c.k); library();", "box.remove(); $('mineNone').hidden = !!$('mineList').children.length;"))],
    "44, only where there is a name": [("src/app.js", "    box.append(b, edit); return box;", TRASH.replace("box.append(b, edit, bin)", "box.append(...(c.saved ? [b, edit, bin] : [b, edit]))"))],
    "41, another look": [(f, a, b.replace(' class="main-btn three"', "")) for f, a, b in FIX[41][:2]],
    "41, the row goes down when photos come": FIX[41][:2] + [("app.css", "#bar button { padding-inline: .5rem; }", "#photos:has(#thumbs button) .row { margin-top: 300px; } #bar button { padding-inline: .5rem; }")],
    "37, never the step before": FIX[37][:2] + [("src/app.js", "$('skip').onclick = ", FIRST.replace("&& i > 0", "&& false") + "$('skip').onclick = ")],
    "37, always the step before": FIX[37][:2] + [("src/app.js", "$('skip').onclick = ", FIRST.replace("(i === at || ", "(true || ") + "$('skip').onclick = ")],
    "37, at the wrong end": [("index.html", '</svg></button></nav>', '</svg></button><button id="first" aria-label="Start of the step">|◀</button></nav>')] + FIX[37][1:],
    "35, only to the end of the step": FIX[35][:5] + [("src/app.js", FIX[35][5][1 - 1 + 1], "  window.fast = false;\n" + FIX[35][5][1])],
    "35, not faster": FIX[35][1:],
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


asked = [int(a) for a in sys.argv[1:]] or [*FIX, 30]
with ThreadPoolExecutor(3) as pool:
    got = list(pool.map(test, [n for n in asked if n in FIX] + [k for k in ROUGH if int(k.split(",")[0]) in asked]))
bad = 0
for key, line in got:
    ok = line.startswith("OPEN" if key in ROUGH else "FIXED") and "THE TEST ITSELF" not in line
    bad += not ok
    print("ok   " if ok else "WRONG", f"[{key}]" if key in ROUGH else "", line)
sys.exit(1 if bad else 0)
