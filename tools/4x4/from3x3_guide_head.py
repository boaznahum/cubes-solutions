"""How the head of apps/4x4/src/guide.js came from the 3x3 app's guide.js: steps, sentences, counting. First of two; then from3x3_guide_steps.py.
A record of 2 January 2027 (#351), and a help when the 3x3 app changes: it says what is other here. It stops if a place in the 3x3 app's file isn't found.
The app's own file was changed by hand afterwards, so this never writes into the app, only into FOLDER.
    python3 tools/4x4/from3x3_guide_head.py FOLDER"""
import os, sys  # noqa: E401
if len(sys.argv) < 2 or "apps" in os.path.abspath(sys.argv[1]).split(os.sep):
    sys.exit("give a folder outside of apps/")
APPS, OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apps"), sys.argv[1]
t=open(os.path.join(APPS, 'beginner-3x3/src/guide.js')).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:100]); t=t.replace(a,b)
def cut(a,b,keep=True):
    global t
    i=t.index(a); j=t.index(b,i); t=t[:i]+t[j:]
i=t.index("const NUMBER ="); t='''// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// From the 3x3 app's guide.js: its steps and sentences for the 3x3 part; new are the centres, the pairs, the two special cases, and the way back to an earlier step after them.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the
// sentence, then the turn. A pink outline goes with its piece when the cube turns, a cyan one is a place and stays; in the white cross it goes with the top, in the next two steps with the turn that takes its place away and with the one that brings it back.
// Two ways. "beginner": with the reasons; in the white cross each turn has its own page and its own reason the first time; a row of moves is always on one page, after the arrows that say what it will do (#259). "advanced": what to do.
import { STEPS, next } from './engine.js';
import { AT, FACES, MIDDLE, carry } from './cube.js';
import { eyes } from './solve.js';
import { carried } from './draw.js';
import { SPOT, movedTo } from './spot.js';
import { say, tell } from './words.js';

export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' }, ORDER = 'WYBRGO';
'''+t[i:]
i=t.index("/** The guide's steps as the reader counts them"); j=t.index("/** The names of the layers")
t=t[:i]+'''/** The steps: [number in the 4x4's guide, number in the 3x3's guide or 0, heading, guide, its place in that page]. 4a and 4b of the 3x3 are both its step 4. */
export const STAGES = { centres: [1, 0, 'Centres', '4x4', 'centres'], pairs: [2, 0, 'Edge pairs', '4x4', 'pairs'], ...Object.fromEntries(Object.entries({ cross: [1, 'White cross', 'cross'], corners: [2, 'White corners', 'corners'], middle: [3, 'Second layer', 'middle'], up: [4, 'Yellow cross', 'yellow-cross'], sides: [4, 'Yellow cross', 'yellow-cross'], places: [5, 'Corners to their places', 'corner-places'], twist: [6, 'Turn the corners', 'twist'] }).map(([k, [n, name, at]]) => [k, [3, n, name, 'beginner-3x3', at]])) };
/** The eight parts of the bar of steps: centres, pairs, and the six steps of the 3x3. */
export const PARTS = 8, part = stage => (stage === 'centres' ? 0 : stage === 'pairs' ? 1 : 1 + STAGES[stage][1]);

'''+t[j:]
cut("  from: { layer:","  start: 'Press Next")
cut("  // the reader has played with the cube","  // a step begins")
sub("bank: 'This is the cube you chose.'","bank: 'This is the cube you chose.'")
for a,b in [("'Step 1: the white cross.'","'3x3 step 1: the white cross.'"),("'Step 2: the white corners.'","'3x3 step 2: the white corners.'"),("`Step 3: the ${SECOND}.`","`3x3 step 3: the ${SECOND}.`"),("Step 4: the yellow cross","3x3 step 4: the yellow cross"),("'Step 5: the yellow","'3x3 step 5: the yellow"),("'Step 6: turn","'3x3 step 6: turn"),
 ("x2: 'Turn the whole cube over, x2: yellow comes to the top.' }","x2: 'Turn the whole cube over, x2: yellow comes to the top.', white: 'Turn the whole cube over, x2: white comes to the top.' }")]: sub(a,b)
i=t.index("/** The colours of a piece as they are named"); j=t.index("/** Which squares have their colour")
t=t[:i]+'''/** The colours of a piece as they are named: white or yellow first. */
export const names = piece => [...piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]);

'''+t[j:]
sub("const MATTERS = {\n","const MATTERS = {\n  centres: piece => piece.length === 1, pairs: piece => piece.length < 3,\n")
i=t.index("export const matters = s =>"); j=t.index("/** The places that a step fills")
t=t[:i]+'''export const matters = s => MATTERS[s.stage];
const pieceAt = (cube, at) => [...at].map(f => cube.see(at, f)).sort().join(''), find = (cube, piece) => Object.keys(AT).find(p => p.length === piece.length && pieceAt(cube, p) === piece);
'''+t[j:]
sub("  if (!GOAL[stage]) return null;\n","  if (stage === 'centres') return [...FACES].filter(f => cube.whole(f)).length;\n  if (stage === 'pairs') return 12 - cube.open().length;\n  if (!GOAL[stage]) return null;\n")
i=t.index("/** The turns of the whole cube that bring it to the hold"); j=t.index("/** All steps from this cube to the end.")
t=t[:i]+t[j:]
i=t.index(" *  base: the start colour;"); j=t.index(" *  open: {stage, intro}"); t=t[:i]+t[j:]
open(os.path.join(OUT, 'guide.js'), 'w').write(t)
