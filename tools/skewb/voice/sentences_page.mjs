// The list of all sentences that the Skewb app says, for Boaz to read (#150): SENTENCES.md, English and Hebrew side by side.
//   node tools/skewb/voice/sentences_page.mjs            writes SENTENCES.md beside this file
//   node tools/skewb/voice/sentences_page.mjs --check    says whether SENTENCES.md is still what the app says; changes nothing
// The words come from the app itself (apps/skewb/src/say.js, he.js). Here is only the order in which a reader hears them. A sentence of the app that has no place here, or two, stops the script.
import fs from 'node:fs';
import { sentences } from '../../../apps/skewb/build/sentences.mjs';
import { he, spoken } from '../../../apps/skewb/src/he.js';
import { SAY } from '../../../apps/skewb/src/say.js';
import { TELL as T } from '../../../apps/skewb/src/tell.js';

const COLOURS = 'blue, red, green or orange', S = SAY, FILE = new URL('SENTENCES.md', import.meta.url);
/** A sentence with a part that changes: one example is shown. like: all its forms. */
const many = (example, like, what) => ({ example, like, what });
const PARTS = [
  ['The beginning', '', [S.cube.photos, S.cube.scramble, S.cube.bank, many(S.facing('white', 'green'), /^Hold it with the /, 'the colour in front: blue, red, green, orange or yellow'), S.start]],
  ['The beginning, when something is done already', 'Each only if it is so.', [S.from.white, S.from.yellow, S.from.top, S.ready]],
  ['The Tutorial', 'The Introduction, and the lessons about the moves and the star algorithm. They say sentences of the steps too, which are in the lists below.', [T.kinds, T.corner, T.centre, T.whole, T.half, S.two, S.plan, S.signs, T.letter, T.alone, T.line, T.left, T.hands, T.row, T.button, T.back, T.bottom]],
  ['The moves and the turns, in every step', 'The four moves are said as words, never as letters.', [S.moves, S.same, S.move["R'"], S.move.R, S.move.L, S.move["L'"], S.turnTo.y, S.turnTo["y'"], S.turnTo.y2, S.turnTo.side]],
  ['Step 1: the white face', '', [S.step.white, S.goal.white, S.grey, many(S.some(2), /white corners? (is|are) done already/, 'one, two or three corners'),
    many(S.any(['white', 'green', 'red']), /^We can take any white corner/, 'the corner, one of the four white ones'), many(S.finds('red'), /^The corner that goes there has/, 'the other colour: ' + COLOURS), many(S.now(['white', 'green', 'red']), /^Now the .* corner, highlighted/, 'the corner, one of the four white ones'),
    S.place, S.back, S.bring.ULF, S.bring.URB, S.there, S.white.F, S.white.R, S.twist, S.good, S.too, S.left, S.over.white, S.already.white]],
  ['Step 2: the yellow corners', '', [S.step.yellow, S.goal.yellow, S.inPlace, S.many, S.up[0], S.pair, S.up[2], S.twisted, S.sledge.first, S.sledge.again, S.none, S.all, S.over.yellow, S.already.yellow]],
  ['Step 3: the yellow centre', '', [S.step.top, S.goal.top, S.here, S.toBack, S.star, S.three, S.starAgain, S.half, S.second, S.onTop, S.already.top]],
  ['Step 4: the last centres', '', [S.step.sides, S.goal.sides, S.match, S.fits[0], S.once, S.fits[1], S.right, S.rest, S.down, S.look, S.front, S.behind, S.last, S.stand]],
  ['The end', '', [S.solved]],
  ['Only if the guide has no answer', 'It should never be heard.', [S.no]],
];
const all = sentences(), place = new Map(all.map(t => [t, 0])), words = t => t.split(/\s+/);
/** The words that the voice gets written in another way than they are shown. */
const other = t => { const a = words(he(t).replace(/-/g, ' ')), b = words(spoken(he(t))); if (a.length !== b.length) throw new Error('other words are spoken: ' + t); return [...new Set(b.filter((w, i) => w !== a[i]).map(w => w.replace(/[.,:?!]$/, '')))].join(', '); };
let n = 0, body = '';
for (const [title, note, list] of PARTS) {
  body += `\n## ${title}\n\n${note ? note + '\n\n' : ''}| | English | Hebrew | For the voice |\n|---|---|---|---|\n`; const notes = [];
  for (const x of list) {
    const text = x.example || x, forms = x.like ? all.filter(t => x.like.test(t)) : all.filter(t => t === x); if (!forms.includes(text)) throw new Error('the app does not say: ' + text);
    forms.forEach(t => place.set(t, place.get(t) + 1)); n++;
    body += `| ${n} | ${text}${x.like ? ` **(${forms.length} clips)**` : ''} | ${he(text)} | ${other(text)} |\n`; if (x.like) notes.push(`${n}: what changes is ${x.what}.`);
  }
  if (notes.length) body += `\n${notes.join('<br>\n')}\n`;
}
const wrong = [...place].filter(([, k]) => k !== 1); if (wrong.length) { console.error('not once in the list:', wrong); process.exit(1); }
const page = `# Skewb app: every sentence that the voice will say

**Is a sentence not as you want it? Write its number.** Its clip is then made new.

- ${n} sentences. With their colours and numbers: ${all.length} clips in English and ${new Set(all.map(t => spoken(he(t)))).size} in Hebrew.
- The voice says exactly what is on the screen.
- **For the voice:** Hebrew words that get vowel points, so that they are read right. On the screen they stay without points.
${body}`;
if (process.argv.includes('--check')) { const same = fs.existsSync(FILE) && fs.readFileSync(FILE, 'utf8') === page; console.log(same ? `ok: ${n} sentences, ${all.length} clips, as the app says them` : 'WRONG: SENTENCES.md is old: run sentences_page.mjs'); process.exit(same ? 0 : 1); }
fs.writeFileSync(FILE, page); console.log(`${n} sentences, ${all.length} clips`);
