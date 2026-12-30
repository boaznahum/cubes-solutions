// The side version of Step 3: every mixed cube comes to its end, only with F R L D and their small ones; and what one answer says it does is what happens.   node test/side.mjs [CUBES]
import { CORNERS, nameOf, solved, step } from '../src/cube.js'; import { next } from '../src/engine.js'; import { mix } from '../src/live.js'; import { look, rightLeaves } from '../src/see.js'; import { CLOSE, OPEN, act } from '../src/way.js'; import { pieceAt } from '../src/script.js';
const n = { across: 0, away: 0, round: 0, holds: 0, twists: 0, turns: 0, rows: 0 }, used = {}; let bad = 0, broke = 0; const cubes = +process.argv[2] || 60;
for (let i = 0; i < cubes; i++) {
  let c = [OPEN, ...mix(40), CLOSE].reduce((c, m) => step(c, m).next, solved()), mine = null, k = 0; c = step(c, OPEN).next; for (const s of ['corners', 'stars', 'leaves']) for (mine = null, k = 0; k < 99; k++) {
    const see = look(c), hit = next(s, see, mine); if (hit.do === 'done') break; if (hit.do !== 'case') { bad++; console.log('no answer', s, k); break; }
    const old = rightLeaves(see), was = old.length; mine = hit.mine || null; const c0 = c; for (const a of hit.acts) c = step(c, act(a)).next;
    if (s === 'leaves') { n[hit.case]++; n.rows++; for (const a of hit.acts) { if (a.hold) n.holds++; else { a.turn ? n.turns++ : n.twists++; const x = (a.turn || a.twist).replace("'", ''); used[x] = (used[x] || 0) + 1; } } const now = rightLeaves(look(c)).length, say = t => { bad++; if (bad < 6) console.log('not as said:', hit.case, t, was, '->', now); };
      // by the pieces, not by the places: a corner that twists takes its leaves with it
      const held = hit.acts.filter(a => a.hold).map(act).reduce((c, m) => step(c, m).next, c0), pieces = c => new Set(rightLeaves(look(c)).map(x => pieceAt(c, x))), before = pieces(held), after = pieces(c), lost = [...before].filter(q => !after.has(q));
      const whole = CORNERS.map(nameOf).filter(q => [...q].every(f => rightLeaves(look(held)).includes(`${q}:${f}`))).flatMap(q => [...q].map(f => pieceAt(held, `${q}:${f}`)));
      if (hit.case === 'across' && !rightLeaves(look(c)).includes(hit.spot)) say('its place is not right ' + hit.spot); if (lost.length > (hit.case === 'round' ? 0 : 1)) say('lost ' + lost); if (lost.some(q => whole.includes(q))) { broke++; if (hit.first) say('a finished corner lost ' + lost); } if (hit.case === 'round' && now !== was + 3) say(''); if (now < was + (hit.case === 'across' ? 1 - lost.length : -1)) say('fewer'); }
    if (k === 98) { bad++; console.log('no end', s); }
  }
  if (rightLeaves(look(c)).length !== 24) { bad++; console.log('not solved'); }
}
console.log(bad ? 'WRONG' : 'all right', cubes, 'cubes; per cube:', Object.entries(n).map(([k, v]) => `${k} ${(v / cubes).toFixed(1)}`).join(', '), '; a finished corner opened again:', broke, '; moves', JSON.stringify(used)); process.exit(bad ? 1 : 0);
