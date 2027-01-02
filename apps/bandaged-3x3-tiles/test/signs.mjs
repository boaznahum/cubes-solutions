// The small signs on the corners (#266), on 200 mixed cubes, both ways: every sign is true, the corner that the page is about has one, a lock never comes off, no sign stands on a grey corner, and one page explains them.   node test/signs.mjs
import { SOLVED, anyCube, random } from './_solved.mjs';
import { PAIRS, engine } from '../src/engine.js';
import { dimmed, page, signs } from '../src/guide.js';
import { cubeAt, pagesOf } from '../src/parts.js';
import { LESSONS, lesson } from '../src/lesson.js';
const solved = SOLVED(), E = engine(solved), rnd = random(266), many = { yes: 0, no: 0, safe: 0 }; let bad = 0; const wrong = t => { if (bad++ < 10) console.log('WRONG', t); };
for (let i = 0; i < 200; i++) { const c = anyCube(rnd); for (const way of ['beginner', 'advanced']) {
  const pages = pagesOf(E, c, [{ way }]), told = pages.filter(p => ['en', 'he'].every(l => page(p, l).lines.some(x => x[2] === 'signs'))), first = pages.findIndex(p => signs(p, p.before, E).length); let safe = new Set();
  if (first >= 0 && (told.length !== 1 || pages.indexOf(told[0]) > first)) wrong(`cube ${i} ${way}: the signs are explained ${told.length} times, or too late`);
  for (const p of pages) for (const k of new Set([0, p.moves.length])) {
    const cube = cubeAt(p, k), l = signs(p, cube, E), name = `cube ${i} ${way} ${p.stage} ${p.sub || ''} ${p.kind} after ${k}`, seen = dimmed(p, cube, E), now = new Set();
    for (const s of l) { const pair = PAIRS.find(x => E.pairAt(cube, x).includes(s.ids[0])); if (!pair) { wrong(`${name}: not on a corner`); continue; } many[s.kind]++; if (E.atHome(cube, pair) !== (s.kind !== 'no')) wrong(`${name}: ${s.kind} on ${pair}`); if (seen.colours[s.ids[0]] === 'grey') wrong(`${name}: on a grey one`); if (s.kind === 'safe') now.add(pair); }
    if (p.pair && p.stage !== 'hold' && !l.some(s => E.pairAt(cube, p.pair).includes(s.ids[0]))) wrong(`${name}: none on ${p.pair}`); if (l.length) { for (const x of safe) if (!now.has(x)) wrong(`${name}: the lock of ${x} is gone`); safe = now; }
  }
} }
for (const n of LESSONS) for (const p of lesson(n, E, solved)) if (signs(p, p.before, E).length) wrong(`lesson ${n}: a sign`);
console.log(`${bad ? 'WRONG' : 'ok'}  signs: ${JSON.stringify(many)}`); process.exit(bad ? 1 : 0);
