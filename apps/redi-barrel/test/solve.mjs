// The engine against the guide's solver in Python: the same barrel, seen the same, and the same turns, cases and holds, one by one.
//   node test/solve.mjs FILE...      the files are from test/python_solutions.py; test/stress.py does all of it
import { readFileSync } from 'node:fs';
const src = process.env.SRC || '../src';                            // test/stress.py broken: a copy with a fault in it
const { Barrel, PLACE, PLACES, ROTATIONS, isWhole, moved, words } = await import(src + '/barrel.js');
const { solve, count } = await import(src + '/engine.js');
const { RECIPES } = await import(src + '/recipe.js');
const same = (a, b, what) => { const [x, y] = [a, b].map(v => JSON.stringify(v)); if (x !== y) throw new Error(`${what}\n  app    ${x}\n  Python ${y}`); };
const barrel = how => new Barrel(PLACES.map(p => ROTATIONS.findIndex(r => r.join() === how[p].join())));

/** Holding is compared by where the front and the top of the beginning are now; turns by the corner that turns, as it was called at the beginning. */
class Held {
  constructor() { this.back = Object.fromEntries(PLACES.map(p => [p, p])); }
  turn(m) { const b = {}; for (const p of PLACES) b[moved(p, m)] = this.back[p]; this.back = b; }
  get way() { return this.back.UFR + ' ' + this.back.UFL; }
}
const corner = { 1: 'UFR', 2: 'UFL', 3: 'DFR', 4: 'DFL' };
/** [how it is held, turns] for each thing done, in the names of the beginning. */
function real(list) {
  const h = new Held(), out = [];
  for (const moves of list) { const t = []; let way; for (const m of words(moves)) { if (isWhole(m)) h.turn(m); else { way ??= h.way; t.push(h.back[corner[m[0]]] + (m.endsWith('i') ? 'i' : '')); } } if (t.length) out.push(t.length > 1 ? `${way}: ${t.join(' ')}` : t[0]); }
  return out;
}
const CASE = {                                                       // the names of the cases there, and here
  '1 corner turned': '1a corner turned', '1 edge in the long place under it': '1b launch', '1 edge elsewhere, below': '1b elsewhere', '1 edge in a wrong place of this end': '1b wrong place', '2 corner turned': '2a corner turned',
  '2 goal front left, edge top right': '2b goal left, edge UR', '2 goal front left, edge top front': '2b goal left, edge UF', '2 goal front right, edge top left': '2b goal right, edge UL', '2 goal front right, edge top front': '2b goal right, edge UF',
  '2 no long edge at the top, one is wrong': '2b none at the top', '3 three wrong': '3 three wrong, to the right', '3 three wrong, the other way': '3 three wrong, to the left', '3 all four wrong': '3 four wrong',
};
const NOTHING = ['1 corner lies flat already', '1 edge in place already', '2 corner lies flat already', '3 done already', '1 the other one of this colour was needed'];       // nothing is done there
const met = {}; let n = 0, turns = 0, most = 0;
for (const file of process.argv.slice(2)) for (const line of readFileSync(file, 'utf8').split('\n').filter(Boolean)) {
  const p = JSON.parse(line), b = barrel(p.start);
  try {
    for (const [place, seen] of Object.entries(p.look)) same([b.shape(place), b.colour(place), b.flat(place)], seen, 'what is seen in ' + place);
    same(Barrel.from(b.key).how, b.how, 'the key'); same(b.copy().turn(p.row).how, barrel(p.after).how, 'the barrel after ' + p.row);
    const list = solve(b, RECIPES);
    // "1", "1" there is one thing here: 1i. Only the corners of 1a and 2a are turned so
    const log = []; for (const [what, text] of p.log) if (what === 'do') { if (text === '1' && log.at(-1) === '1') log[log.length - 1] = '1i'; else log.push(text); }
    same(real(list.map(a => `${a.hold} ${a.moves}`)), real(log.map(t => t.trim())), 'the turns');
    const cases = list.filter(a => !a.about.part).map(a => `${a.step} ${a.case}`);
    for (const c of p.log.filter(l => l[0] === 'case' && !CASE[l[1]])) if (!NOTHING.includes(c[1])) throw new Error('a case that the app doesn\'t know: ' + c[1]);
    same(cases, p.log.filter(l => l[0] === 'case' && CASE[l[1]]).map(l => CASE[l[1]]), 'the cases');
    same(list.filter(a => a.about.other).length > 0, p.log.some(l => l[1] === '1 the other one of this colour was needed'), 'the other one of this colour');
    same(count(list), p.turns, 'how many turns');
    const play = b.copy(); for (const a of list) { play.turn(a.hold); same(play.how, a.from.how, 'the barrel on the way'); play.turn(a.moves); } if (!play.solved()) throw new Error('not solved');
    for (const c of cases) met[c] = (met[c] || 0) + 1; n++; turns += p.turns; most = Math.max(most, p.turns);
  } catch (e) { console.log(`scramble ${p.seed}: ${e.message}`); process.exit(1); }
}
const never = Object.values(CASE).filter(c => !met[c]); if (never.length && n >= 200) { console.log('never met: ' + never.join(', ')); process.exit(1); }
console.log(JSON.stringify({ n, turns, most, met, pieces: Object.keys(PLACE).length }));
