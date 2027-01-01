"""Breaks a COPY of the Polaris app on purpose, to see that the tests of test/comments.cjs then fail.

    mkdir /tmp/x && git archive HEAD apps guides | tar x -C /tmp/x && python3 tools/polaris-cube/spoil.py /tmp/x
    then run the tests in the copy. It refuses a folder that has .git. A spot whose text has changed stops it.
"""
import os, sys
os.chdir(sys.argv[1])
assert not os.path.exists('.git'), 'only on a copy'
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f, 'w').write(s.replace(a, b, 1))
A = 'apps/polaris-cube/'; H = A + 'index.html'; J = A + 'src/app.js'
sub(H, '.top { position: sticky;', '.top { position: static;')                      # 256
sub(H, '</style>', '#ways { flex-wrap: wrap; } #ways > :last-child { flex-basis: 100%; }\n#movesBtn { height: 300px !important; width: 300px !important; }\n#version { display: block; }\n</style>')   # 39, 258, 127
sub(H, '<p id="safe">', '<p id="safe" hidden>')                                     # 90
sub('apps/shared/bar.js', "const { at, turned } = a.now(), again", "a.go(Math.max(0, a.now().at - 1)); return; const { at, turned } = a.now(), again")   # 38
sub('apps/shared/bar.js', "this.#app.voice.on && !reader && !plays", "!reader && !plays")   # 94: Next grey while it rolls
sub(J, "const runOn = () => waits !== null ? go(at, waits, true)", "const runOn = () => waits !== null ? go(at)")
sub(J, "a.rushes(); " if False else "const MOST = 4", "const MOST = 1")              # 57
sub(J, "bar.menu(on); moves(", "moves(") if False else None
sub(J, "b.querySelector('svg').toggleAttribute('hidden', !saved)", "b.querySelector('svg').toggleAttribute('hidden', true)")   # 50, 262
sub(J, "$('checkBack').hidden = !came", "$('checkBack').hidden = !came; document.getElementById('onward').remove && (document.getElementById('onward').style.display = 'none')")   # 69
sub(J, "drawing.view = s.stage === 'leaves' ? VIEW3 : null", "drawing.view = null")   # 268
sub(J, "$('lessonBack').onclick = () => leave();", "$('lessonBack').onclick = () => { halt(); outer = null; screen('tutorial'); };")   # 267
sub(A + 'src/album.js', "busy('Analyzing your cube…', 1, true)", "busy('Reading…', 1, false)")   # 65
sub(A + 'src/notation.js', "NAMED.filter(m => !m.what.endsWith(\"'\"))", "NAMED.filter(m => !m.what.endsWith(\"'\") && m.what !== 'urf')")   # 257
sub(A + 'src/script.js', "{ say: L.goal, flies, rest: true }", "{ say: L.goal, rest: true }")   # 259, 265
sub(A + 'src/script.js', "acts: [{ say: round3 ? A.all : turns.length > 3 ? A.five : A.same, flies, rest: true }", "acts: [{ say: round3 ? A.all : turns.length > 3 ? A.five : A.same, rest: true }")
sub(A + 'src/script.js', "acts: [...(round3 ? [L.why, L.against[hit.clockwise ? 1 : 0]] : L.why).map(say => ({ say, flies }))]", "acts: [...(round3 ? [L.why, L.against[hit.clockwise ? 1 : 0]] : L.why).map(say => ({ say }))]")
sub(A + 'src/arrows.js', "SMALL = 1.5", "SMALL = 1")                                 # 260
sub('apps/shared/signs.js', "export function badge(g, [x, y], kind, r, alpha = 1) {", "export function badge(g, [x, y], kind, r, alpha = 1) { return;")   # 266
sub('apps/shared/pace.js', 'fast', 'fast') 
sub(A + 'src/pace.js', "turn: 1600,", "turn: 1600, fast: 1,")                          # 33
sub('apps/shared/menu.js', "fold('notes', STAR), ...", "...") if False else None
sub('apps/shared/menu.js', "link('apps', APPS, '../'),", "")                            # 135
sub('apps/shared/menu.js', "onclick: () => { part", "onclick: () => { part") 
sub(A + 'src/app.js', "$('version').textContent = VERSION;", "$('version').textContent = VERSION; $('restart').addEventListener('click', () => { $('version').textContent = '0.1'; });")   # 97
sub(A + 'src/album.js', "const $ = id => document.getElementById(id), pause", "const $ = id => document.getElementById(id), pause") 
sub(H, '</style>', '@media (max-height: 480px) { #check:not([hidden]) { display: block !important; } #check .cube { height: 300px !important; } #thumbs .link { margin-top: 400px; } }\n#files { pointer-events: none; }\n</style>')   # 263
sub(H, 'accept="image/*" multiple', 'accept="image/*" data-multiple multiple')
sub(H, 'capture="environment" aria-label="Take a photo"', 'capture="environment" aria-label="Take a photo"')
sub(H, '<input type="file" id="shot"', '<input type="file" id="noshot"')            # 261
