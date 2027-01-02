// Every sentence that the page can say, for the recorded voice: file name, tab, sentence.   node build/voice_list.mjs > voice/sentences.txt
// Hebrew: node build/voice_list.mjs he > voice/he/sentences.txt, and `node build/voice_list.mjs he index`.
// The files go in voice/, and `node build/voice_list.mjs index` writes voice/index.json for the files that are there.
// Moves are written as in the guide; how they are spoken is the third column.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { SAY } from '../src/guide.js';
import { TELL } from '../src/lesson.js';
import { signed } from '../src/guide34.js';
import { readLater, readPage } from '../src/page.js';
import { spoken } from '../src/voice.js';
import { NAMES } from '../src/assemble.js';
import { COLOURS } from '../src/engine.js';
import { spokenHe } from '../src/he.js';
import { hebrew } from '../src/words.js';
const he = process.argv[2] === 'he', args = process.argv.slice(he ? 3 : 2), dir = he ? 'voice/he/' : 'voice/';
const here = new URL('..', import.meta.url), guide = f => fs.readFileSync(new URL('../../guides/bandaged-5x5/' + f, here), 'utf8'), { cases } = readPage(guide('index.html')), later = readLater(guide('index.html'), JSON.parse(guide('algs.json')), guide('../beginner-3x3/index.html'));
const SIDES = ['blue', 'red', 'green', 'orange'], PAIRS = SIDES.flatMap((c, i) => [[c, SIDES[(i + 1) % 4]], [SIDES[(i + 1) % 4], c]]), FOR = { edge1: SIDES, corner1: [['blue', 'red'], ['red', 'green'], ['green', 'orange'], ['blue', 'orange']], some1: ['edge', 'corner'].flatMap(k => [1, 2, 3].map(n => [n, k])), half: [...PAIRS, ...SIDES.map(c => ['white', c])], face6: SIDES, missing: [1, 2, 3, 4, 5], piece6: SIDES, noneTop: SIDES, back6: SIDES, some: [1, 2, 3], edge: [['blue', 'red'], ['blue', 'orange'], ['red', 'green'], ['green', 'orange']], centre: SIDES, noTurn: SIDES, at: ['top', 'bottom'].flatMap(w => [[w, 1, 1], [w, 8, 8], ...[1, 2, 3, 4, 5, 6, 7].map(k => [w, k, 8])]), emptyFor: ['blue', 'grey'], several: [2, 3, 4, 5, 6], nth: [1, 2, 3, 4, 5, 6], down: [1, 2, 3, 4, 5, 6, 7, 8], only: COLOURS, hold: ['blue', 'red', 'green', 'orange'], look: cases.map(c => c.number), facing: ['blue', 'red', 'green', 'orange'], no: cases.map(c => c.number), yes: cases.map(c => c.number), title: [...cases, ...later[3], ...later[4]].map(c => c.title), move: [...new Set([...cases.flatMap(c => c.pictures.flatMap(p => p.moves.split(' '))), ...[...later[3], ...later[4]].flatMap(c => c.moves.split(' ')), ...[...later[1].cases, ...later[5].cases].flatMap(c => c.moves), ...['6a', '6b', '6c'].flatMap(n => later[6][n].flatMap(c => c.moves.split(' '))), 'U', 'U2', "U'", 'Uw', 'Uw2', "Uw'"])].filter(m => m[0] !== 'y'), wrong: [2, 3, 4, 5, 6, 7, 8], below: [1, 2, 3, 4, 5, 6, 7, 8], tile: ['blue', 'red', 'green', 'orange'] };
const english = [...new Set([...Object.values(TELL), signed(new Set())[0].say, ...Object.entries(SAY).flatMap(([k, v]) => (typeof v === 'string' ? [v] : typeof v === 'object' ? Object.values(v).flat() : FOR[k].map(x => (Array.isArray(x) ? v(...x) : v(x)))))])];
const all = he ? [...new Set(english.map(hebrew))] : english;
const file = t => createHash('sha256').update(t).digest('hex').slice(0, 10) + '.m4a';
if (args[0] === 'index') {
  const got = all.filter(t => fs.existsSync(new URL(dir + file(t), here)));
  // sentences that aren't used any more stay while their file is there: a phone may still have the old app for some minutes after an update
  const index = new URL(dir + 'index.json', here), old = Object.entries(fs.existsSync(index) ? JSON.parse(fs.readFileSync(index, 'utf8')) : {}).filter(([t, f]) => !all.includes(t) && fs.existsSync(new URL(dir + f, here)));
  fs.writeFileSync(index, JSON.stringify(Object.fromEntries([...got.map(t => [t, file(t)]), ...old]), null, 1));
  if (old.length) console.log(`${old.length} old sentences kept: delete their files at the next update`);
  console.log(`${got.length} of ${all.length} sentences have a clip`);
} else console.log(all.map(t => [file(t), t, (he ? spokenHe : spoken)(t)].join('\t')).join('\n'));
