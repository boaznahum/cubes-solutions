// Step 3 from corner to corner: does a leaf that was put right stay right, is every corner finished before the next one, and does every finished corner keep its colours on the pages after it (Boaz, 2026-12-30)?   node test/leaves_kept.mjs [MIXED: so many mixed cubes beside the ready ones]
import { readFileSync } from 'fs';
import { ready } from '../src/bank.js';
import { cap, nameOf, solved, step } from '../src/cube.js';
import { mix } from '../src/live.js';
import { first, made } from '../src/parts.js';
import { leafPlace, look, rightLeaves } from '../src/see.js';
import { CLOSE, OPEN } from '../src/way.js';
const list = JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url))).map(k => [k.id, ready(k)]); for (let i = 0; i < (+process.argv[2] || 0); i++) list.push([`mixed ${i + 1}`, [OPEN, ...mix(40), CLOSE].reduce((c, m) => step(c, m).next, solved())]);
const leaves = c => Object.keys(c.pose).filter(q => q.startsWith('leaf')), right = c => { const ok = new Set(rightLeaves(look(c))); return new Set(leaves(c).filter(q => ok.has(leafPlace(c, q)))); };      // the pieces that are right now
let chance = 0, pages = 0, lost = 0, jumps = 0, early = 0, pale = 0; const told = [];
for (const [id, cube] of list) for (const way of ['beginner', 'advanced']) {
  const steps = made([first(cube, way)]); let last = null;
  steps.forEach((s, i) => {
    if (i && s.stage === 'leaves' && JSON.stringify(steps[i - 1].after.pose) !== JSON.stringify(s.cube.pose)) { jumps++; told.push(`${id} ${way} page ${i + 1}: begins with another cube than the last page ended with`); }
    if (s.stage !== 'leaves' || !s.cube.open || !s.after.open) return; pages++;
    const a = right(s.cube), b = right(s.after), whole = c => { const ok = new Set(rightLeaves(look(c))); return new Set(Object.keys(c.pose).filter(q => q.startsWith('corner')).filter(q => { const at = nameOf(cap(c.pose[q], q)); return [...at].every(f => ok.has(`${at}:${f}`)); })); }, was = whole(s.cube), is = whole(s.after), gone = [...was].filter(q => !is.has(q)); chance += [...a].some(q => !b.has(q)) && !gone.length; if (gone.length) { lost++; told.push(`${id} ${way} page ${i + 1} ${s.title}: no longer finished: ${gone.join()}`); }
    if (!s.colour3) return; const finished = [...was].map(q => nameOf(cap(s.cube.pose[q], q))), grey = Object.keys(s.cube.pose).filter(q => !s.colour3(q) && (!q.startsWith('leaf') || finished.includes(leafPlace(s.cube, q).split(':')[0]))); if (grey.length) { pale++; told.push(`${id} ${way} page ${i + 1} ${s.title}: grey, but finished: ${grey.join()}`); }
    const target = s.title === 'Which leaf?' || s.title === 'The last corner: wrong order' ? s.acts[0].marks?.[0]?.place : null, corner = target && Object.keys(s.cube.pose).find(q => q.startsWith('corner') && nameOf(cap(s.cube.pose[q], q)) === target);
    if (corner) { if (last && last !== corner) { const at = nameOf(cap(s.cube.pose[last], last)), n = [...at].filter(f => new Set(rightLeaves(look(s.cube))).has(`${at}:${f}`)).length; if (n < 3) { early++; if (early < 6) told.push(`${id} ${way} page ${i + 1}: goes to ${corner}, but ${last} has only ${n} right leaves`); } } last = corner; }
  });
}
console.log(told.slice(0, 20).join('\n')); console.log(`${list.length} cubes, both ways, ${pages} pages of Step 3: ${jumps} pages begin with another cube, ${lost} pages spoil a finished corner (${chance} only a leaf that was right by chance, in a corner that is not finished yet), ${early} times the next corner before the last one is finished, ${pale} pages with a grey piece that is finished (a corner, a star, a leaf of a finished corner)`); process.exit(jumps || lost || early || pale ? 1 : 0);
