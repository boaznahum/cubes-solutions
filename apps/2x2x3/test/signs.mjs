// The small signs (#266, #276), on all ready cubes and 200 random ones, both ways:   node test/signs.mjs
// While nothing of a case is turned and when all of it is, each says what is so; in between each rides on its own piece and doesn't change. Locks only in Step 2, on the four corners of the first layer; a tick or a cross only in Step 3, on each middle piece.
import { readFileSync } from 'fs';
import { Cube, MIDDLES, SOLVED, squares } from '../src/cube.js';
import { ready } from '../src/bank.js';
import { placeOf } from '../src/draw.js';
import { SAY, script } from '../src/guide.js';
import { fits, hidden, matched, standing } from '../src/signs.js';
import { CASES, scramble } from './solve.mjs';
const bad = {}, wrong = t => { bad[t] = (bad[t] || 0) + 1; }, count = { yes: 0, no: 0, safe: 0 };
const cubes = [...JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url))).map(ready), ...Array.from({ length: 200 }, (_, k) => new Cube(SOLVED).turn(scramble(k + 500)))];
for (const cube of cubes) for (const way of ['beginner', 'advanced']) {
  const steps = script(cube, CASES, way), said = {}, first = {}; let kinds = {};
  steps.forEach((s, i) => {
    for (const a of s.acts) for (const k of ['signs', 'lock']) if ((a.say || a) === SAY[k]) { said[k] = (said[k] || 0) + 1; first[k] ??= i; }
    for (let made = 0; made <= s.turn.length; made++) {
      const c = s.cube.copy().turn(s.turn.slice(0, made).join(' ')), l = standing(steps, i, made), whole = !made || made === s.turn.length, now = {};
      if (l.length && !['last', 'middle'].includes(s.stage)) wrong(`a sign in "${s.stage}"`); if (l.length && l.length !== 4) wrong('not four signs: ' + l.length);
      if (!l.length && whole && !s.done && !s.already && (s.stage === 'last' && c.see('UFR', 'U') === 'Y' || s.stage === 'middle' && matched(c))) wrong('no signs: ' + s.title);
      for (const { id, kind } of l) {
        const at = placeOf(id), piece = c.piece(at); count[kind]++; if (now[piece]) wrong('two signs on one piece'); now[piece] = kind;
        if (hidden(id) && squares(at).some(x => !hidden(x))) wrong('a sign on a hidden side of a piece that is seen');
        if (kind === 'safe' ? s.stage !== 'last' || !piece.includes('W') : s.stage !== 'middle' || !MIDDLES.includes(at)) wrong(`a wrong place for "${kind}"`);
        if (!whole && kinds[piece] !== kind) wrong('a sign changes in the middle of a case'); if (whole && kind !== 'safe' && (kind === 'yes') !== fits(c, at)) wrong(`"${kind}" is not so: ${s.title}`);
        if (first[kind === 'safe' ? 'lock' : 'signs'] === undefined) wrong(`a sign before it is explained: ${kind}, ${s.title}`);
      }
      kinds = now;
    }
  });
  if (Object.values(said).some(n => n > 1)) wrong('the signs are explained twice');
}
console.log(`${cubes.length} cubes, signs seen: ${JSON.stringify(count)}`); console.log(Object.keys(bad).length ? Object.entries(bad).slice(0, 20).map(([t, n]) => `WRONG ${n} times: ${t}`).join('\n') : 'all right'); process.exit(Object.keys(bad).length ? 1 : 0);
