// Every sentence that the app can say: the list for the voice.   node build/sentences.mjs
// test/script.mjs looks that nothing is said that isn't here, and that everything here is said by somebody.
import { LESSONS, lesson } from '../src/lesson.js';
import { NAMES, SAY } from '../src/say.js';
/** The colours of a piece, in the order in which the app names them: no two opposite ones. */
const PAIRS = [['white', 'yellow'], ['blue', 'green'], ['orange', 'red']], C = Object.values(NAMES), at = (...i) => i.reduce((l, k) => l.flatMap(x => PAIRS[k].map(c => [...x, c])), [[]]);
const letter = Object.fromEntries(Object.entries(NAMES).map(([k, n]) => [n, k])), of = (f, rows) => rows.map(r => f(...r.map(n => letter[n]))), beside = PAIRS.slice(1).flat().map(c => [c]), round = [['green', 'orange'], ['orange', 'blue'], ['blue', 'red'], ['red', 'green']], leaves = [...at(0, 1), ...at(0, 2), ...at(1, 2)];
/** The sentences with a colour or a direction in them: what can stand there. */
const WITH = { hold: C.flatMap(a => C.filter(b => b !== a).map(b => [a, b])), star: [['white']], home: C.map(c => [c]), firstIs: C.map(c => [c]), inPlace: C.map(c => [c]), oppositeIs: C.map(c => [c]), one4: C.map(c => [c]), back: C.map(c => [c]), opposite: PAIRS.flatMap(([a, b]) => [[a, b], [b, a]]), colour: round, piece: round, now: beside, 'leaf.corner': null, 'leaf.needs': leaves, 'leaf.home': leaves };
export function sentences() {
  const out = new Set(), { guide, lesson: own, no, ...mine } = SAY;      // guide and lesson: only what the lessons take; the others are said by nobody
  for (const name in LESSONS) for (const s of lesson(name)) for (const a of s.acts) out.add(a.say || a);
  const walk = (v, path) => {
    if (typeof v === 'string') out.add(v); else if (typeof v !== 'function') Object.entries(v).forEach(([k, x]) => walk(x, path ? `${path}.${k}` : k));
    else if (path === 'leaf.corner') CORNER.forEach(r => out.add(v(...r.map(n => letter[n])))); else if (WITH[path]) of(v, WITH[path]).forEach(t => out.add(t)); else if (path === 'leaf.round.twist') ['', "'"].forEach(way => out.add(v(way))); else if (path === 'leaf.fetch.pick') ['r', "r'"].forEach(x => out.add(v(x))); else if (/^leaf\.(fetch|away)\.open$/.test(path)) ['f', "f'"].forEach(x => out.add(v(x)));
    else throw new Error(`no words for ${path}`);
  };
  walk(mine, ''); return [...out];
}
const CORNER = at(0, 1, 2);
/** An English sentence as the voice must say it: R' is "R prime", l is "small L", y2 is "Y two". (Hebrew: spoken() in src/he.js.) */
export const aloud = t => t.replace("R', say R prime", 'R with a stroke, say R prime').replace(/2x2/g, 'two by two').replace(/\b([Ss]mall )?([RLBFfry])(['2]?)(?![\w'])/g, (_, small, l, more) => (small || (/[fr]/.test(l) ? 'small ' : '')) + l.toUpperCase() + ({ "'": ' prime', 2: ' two' }[more] || '')).replace(/^small/, 'Small');
if (process.argv[1]?.endsWith('sentences.mjs')) sentences().forEach(t => console.log(t));
