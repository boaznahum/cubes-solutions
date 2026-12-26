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
CYAN75 = [("src/app.js", "const along = a.along || orange();", "const along = [...(a.along || orange())]; if (s.sequence) along.push(...along.filter(m => m.colour === 'orange').map(m => ({ place: s.sequence.slice((s.start || s.at || 0) + done).filter(x => /^[UDFRLBudfrlbM]/.test(x)).reduce((l, x) => moved(l, x), m.place), colour: 'cyan' }))); window.slot = s.sequence ? along.filter(m => m.colour === 'cyan') : [];"),
          ("src/app.js", "  drawing.show(cube, drawn);\n  // a sentence", "  if (s.sequence && (s.start || s.at)) drawn = [...drawn, ...(window.slot || [])];\n  drawing.show(cube, drawn);\n  // a sentence"),
          ("src/app.js", "  if (!tries.length) drawing.show(cube, s.marks);", "  if (!tries.length) drawing.show(cube, s.sequence ? [...s.marks, ...(window.slot || [])] : s.marks);"),
          ("src/draw.js", "marks = marks.map(x => ({ ...x, place: moved(x.place, m) }));", "marks = marks.map(x => (x.colour === 'cyan' ? x : { ...x, place: moved(x.place, m) }));"),
          ("src/app.js", "drawn = along.map(m => ({ ...m, place: moved(m.place, a.move) }));", "drawn = along.map(m => (m.colour === 'cyan' ? m : { ...m, place: moved(m.place, a.move) }));")]
SKIP74 = [("src/app.js", "forward(!on && left > 0); }", "forward(!on); }"),
          ("src/app.js", "$('fast').onclick = () => { if (rush || !left) return; hurry(true);", "let brief = false; $('fast').onclick = () => { if (rush) return; brief = !left || fresh; hurry(true);"),
          ("src/app.js", "f.setAttribute('aria-pressed', rush);", "f.setAttribute('aria-pressed', rush && !brief);"),
          ("src/app.js", "let left = 0, rush = false,", "let fresh = true, left = 0, rush = false,"),
          ("src/app.js", "if (rush) { $('subtitle').textContent = ''; break; }", "if (rush) { $('subtitle').textContent = brief ? t : ''; break; }"),
          ("src/app.js", "  left = s.sequence &&", "  fresh = !done && !(s.start || s.at); left = s.sequence &&"),
          ("src/app.js", "const along = a.along || orange(); drawing.arrows = [];", "const along = a.along || orange(); drawing.arrows = []; fresh = false; if (brief) { brief = false; hurry(false); forward(true); }"),
          ("src/app.js", "  if (rush) { await gate; if (on()) go(i + 1, 0, true); return; }", "  if (brief) { brief = false; hurry(false); }\n  if (rush) { await gate; if (on()) go(i + 1, 0, true); return; }")]
BACK71 = [("src/app.js", "settled = new Set(); ask(read.cube, cube => check(cube));", """const start = read.cube.copy(); window.asked = false;
  window.again = () => { settled = new Set(); ask(start.copy(), cube => check(cube)); if (!$('which').hidden) window.asked = true; }; window.again();
  if (!$('forward')) { const b = document.createElement('button'); b.id = 'forward'; b.textContent = 'Go on'; b.style.cssText = 'position:sticky;bottom:0'; b.onclick = () => window.again(); $('problem').after(b); }""")]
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
    74: SKIP74,
    75: CYAN75,
    71: BACK71 + [("src/app.js", "$('no').onclick = () => { screen('photos'); };", "$('no').onclick = () => { if (window.asked) window.again(); else screen('photos'); };")],
}
FIX[26] = FIX[22]

# Changed in a wrong way: the test must still say OPEN
GO = "if (to) { jumped = to.i; go(to.i); }"
ROUGH = {
    "75, a wrong place": [CYAN75[0]],
    "75, only until the first turn is over": [(CYAN75[0][0], CYAN75[0][1], CYAN75[0][2].replace("if (s.sequence)", "if (s.sequence && !done && !s.start)")), *CYAN75[1:]],
    "74, the row is played fast too": [(f, a, b.replace("brief = !left || fresh", "brief = !left")) for f, a, b in SKIP74],
    "71, Back jumps over the question": BACK71,
    "71, analyzes again": [(f, a, b.replace("b.onclick = () => window.again()", "b.onclick = () => look()")) for f, a, b in FIX[71]],
    "61, only while it reads": [("app.css", "#problem:not(:empty) { position: sticky;", "#problem.busy { position: sticky;")],
    "53, the long tiles don't count": [("src/assemble.js", "return pieces(col) + t.bad + strangers(col, t.tiles).length; }", "return pieces(col) + t.bad; }")],
    "53, never asks": [("src/app.js", "if (!f) { done(cube); return; }", "if (f || !f) { done(cube); return; }")],
    "49, all of it again in the other way": [("src/app.js", "way = changed(way, r + later1, b.dataset.way);", "way = b.dataset.way;")],
    "56, back to the start of the case": [("src/app.js", "later1 = inside(), one", "later1 = false, one")],
    "53, the right cube is not always there": [("src/app.js", "on(c, f)) === i).map((c, i)", "on(c, f)) === i).slice(0, 2).map((c, i)")],
    "53, the same cube twice": [("src/app.js", "on(c, f)) === i).map((c, i)", "on(c, f)) === i).flatMap((c, i) => (i ? [c] : [c, c])).map((c, i)")],
    "52, Cancel saves too": [("src/app.js", "name === plain ? undefined : name); back();\n  }, back));", "name === plain ? undefined : name); back();\n  }, () => { mine.call({ colours: chosen().colours, tiles: chosen().tiles, from: 'photos', way: 'learn', at: 0, look: null, sound: true }, 'Other'); back(); }));")],
    "52, only until the page is closed": [("src/app.js", "name === plain ? undefined : name); back();", "name === plain ? undefined : name); addEventListener('pagehide', () => localStorage.removeItem('bandaged-step2-cubes')); back();")],
    "53, never asks": [("src/app.js", "if (!f) { done(cube); return; }", "done(cube); return;")],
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


asked = [int(a) for a in sys.argv[1:]] or [*FIX, 30, 35, 37, 41, 44, 47, 48, 49, 52, 53, 56]
with ThreadPoolExecutor(3) as pool:
    got = list(pool.map(test, [n for n in asked if n in FIX] + [k for k in ROUGH if int(k.split(",")[0]) in asked]))
bad = 0
for key, line in got:
    ok = line.startswith("OPEN" if key in ROUGH else "FIXED") and "THE TEST ITSELF" not in line
    bad += not ok
    print("ok   " if ok else "WRONG", f"[{key}]" if key in ROUGH else "", line)
sys.exit(1 if bad else 0)
