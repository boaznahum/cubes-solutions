// The signs on the corners (#266, #276), on all ready cubes and 100 random ones, both ways:   node test/signs.mjs
// While nothing of a case is turned and when all of it is, each says what is so; in between each rides on its own corner and doesn't change; the lock only in Step 2 of Beginner, on the corner at the front right that stays.
import { readFileSync } from 'fs';
import { Cube, SOLVED, squares } from '../src/cube.js';
import { ready } from '../src/bank.js';
import { placeOf } from '../src/draw.js';
import { SAY, script } from '../src/guide.js';
import { standing } from '../src/signs.js';
import { CASES, scramble } from './solve.mjs';
const bad = {}, wrong = t => { bad[t] = (bad[t] || 0) + 1; }, count = { yes: 0, no: 0, safe: 0 }, TOP = ['UFL', 'UFR', 'UBR', 'UBL'], home = (c, p) => c.piece(p).replace('Y', '') === c.piece('D' + p.slice(1)).replace('W', '');
const cubes = [...JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url))).map(ready), ...Array.from({ length: 100 }, (_, k) => new Cube(SOLVED).turn(scramble(k + 500)))];
for (const cube of cubes) for (const way of ['beginner', 'advanced']) {
  const steps = script(cube, CASES, way); let locked = null, kinds = {}, said = 0;
  steps.forEach((s, i) => {
    said += s.acts.filter(a => a.say === SAY.signs).length;
    for (let made = 0; made <= s.turn.length; made++) {
      const c = s.cube.copy().turn(s.turn.slice(0, made).join(' ')), l = standing(steps, i, made), on = ['places', 'twist'].includes(s.stage) && !s.done, whole = !made && !(s.part > 0) || made === s.turn.length && s.last !== false;
      if (!on) { if (l.length) wrong('a sign outside Steps 2 and 3'); kinds = {}; continue; }
      if (!l.length) { if (!TOP.some(p => !c.piece(p).includes('Y'))) wrong(`${way}: no signs: ${s.title}`); continue; }
      const now = Object.fromEntries(l.map(x => [c.piece(placeOf(x.id)), x.kind]));
      if (l.length !== 4 || Object.keys(now).length !== 4 || !Object.keys(now).every(p => p.includes('Y'))) wrong(`${way}: not one sign for each corner of the last layer: ${s.title}`);
      for (const { id, kind } of l) {
        count[kind]++; const at = placeOf(id), piece = c.piece(at); if (!'UFR'.includes(id[0]) && squares(at).some(x => 'UFR'.includes(x[0]))) wrong('a sign on a hidden side of a corner that is seen');
        if (!whole) { if (kinds[piece] && kinds[piece] !== kind) wrong(`${way}: a sign changes in the middle of a case: ${s.title}`); continue; }
        if (id[0] !== 'U') wrong(`${way}: a sign that doesn't stand on top: ${s.title}`); const right = s.stage === 'twist' ? c.see(at, 'U') === 'Y' : home(c, at); if ((kind !== 'no') !== right) wrong(`${way}: "${kind}" is not so: ${s.title}`);
        if (kind === 'safe') { if (way !== 'beginner' || s.stage !== 'places' || at !== 'UFR') wrong(`${way}: a lock at ${at}: ${s.title}`); if (locked && locked !== piece) wrong('the lock goes to another corner'); locked = piece; }
      }
      kinds = now;
    }
  });
  if (said > 1) wrong('the signs are explained twice'); if (!said && steps.some((s, i) => standing(steps, i, 0).some(x => x.kind === 'no'))) wrong(`${way}: the signs are not explained`); if (way === 'beginner' && !locked && steps.some(s => s.rule && /^places/.test(s.rule.case))) wrong('no lock in Step 2');
}
console.log(`${cubes.length} cubes, signs seen: ${JSON.stringify(count)}`); console.log(Object.keys(bad).length ? Object.entries(bad).slice(0, 20).map(([t, n]) => `WRONG ${n} times: ${t}`).join('\n') : 'all right'); process.exit(Object.keys(bad).length ? 1 : 0);
