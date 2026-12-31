// Is what one step finished still there after every page that follows? The corners of Step 1 in Steps 2 and 3, the stars of Step 2 in Step 3, and in each step its own finished pieces (Boaz, 2026-12-30).   node test/steps_kept.mjs [MIXED: so many mixed cubes beside the ready ones]
// A star is finished when the app says so, with a green tick; one with a lock stays between its corners in the row of moves after it: before its turn a star can be right by chance, and go again (the page "Is a star in place?" gives it a tick too: counted, no fault).
// Looked at when a page ends: in the middle of a row of moves pieces are on their way.
import { readFileSync } from 'fs';
import { ready } from '../src/bank.js';
import { CORNERS, cap, nameOf, solved, step } from '../src/cube.js';
import { mix } from '../src/live.js';
import { first, made } from '../src/parts.js';
import { pieceAt } from '../src/script.js';
import { COLOUR, look, rightLeaves } from '../src/see.js';
import { CLOSE, OPEN } from '../src/way.js';
const list = JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url))).map(k => [k.id, ready(k)]); for (let i = 0; i < (+process.argv[2] || 0); i++) list.push([`mixed ${i + 1}`, [OPEN, ...mix(40), CLOSE].reduce((c, m) => step(c, m).next, solved())]);
const PLACES = CORNERS.map(nameOf), FACES = [...'UDFBRL'];
/** What is right on a cube, from its colours alone: the faces whose 4 corners share a colour, the stars that have this colour (by the star's colour), the corners with their 3 leaves (by the corner's colours). */
function done(cube) {
  const see = look(cube.open ? cube : step(cube, OPEN).next), colours = c => [...c].map(f => see[`${c}.${f}`]).sort().join(''), shared = f => PLACES.filter(c => c.includes(f)).map(colours).reduce((a, b) => [...a].filter(x => b.includes(x)).join('')), good = rightLeaves(see);
  return { faces: FACES.filter(f => shared(f)).length, stars: new Set(FACES.filter(f => shared(f).includes(see[f])).map(f => see[f])), leaves: new Set(PLACES.filter(c => [...c].every(f => good.includes(`${c}:${f}`))).map(colours)) };
}
let shown = 0, locks = 0, gone = 0;
/** The corners round a star, by their pieces. */
const beside = (cube, star) => { const f = FACES.find(x => pieceAt(cube, x) === star); return Object.keys(cube.pose).filter(q => q.startsWith('corner') && nameOf(cap(cube.pose[q], q)).includes(f)).sort().join(); };
const n = { corners: 0, stars: 0, leaves: 0 }, told = [];
for (const [id, cube] of list) for (const way of ['beginner', 'advanced']) {
  let stars = new Set(), luck = new Set(), locked = [], leaves = new Set(); const steps = made([first(cube, way)]);
  steps.forEach((s, i) => {
    if (!(s.stage in n) || s.intro && s.stage === 'corners') return; n[s.stage]++; const d = done(s.after), page = `${id} ${way} page ${i + 1} ${s.title}`, lost = (a, b) => [...a].filter(x => !b.has(x));
    if (s.stage !== 'corners' && d.faces < 6) told.push(`${page}: the corners of Step 1 are not right any more: ${d.faces} of 6 sides`);
    if (s.stage === 'leaves' && d.stars.size < 6) told.push(`${page}: the stars of Step 2 are not right any more: ${d.stars.size} of 6`);
    if (s.stage === 'stars') { for (const m of s.marks) if (m.badge === 'yes' && s.intro) luck.add(COLOUR[m.star.slice(5)]); else if (m.badge === 'yes') { stars.add(COLOUR[m.star.slice(5)]); shown++; }
      if (s.turn.some(t => t.kind !== 'hold')) { for (const q of locked) { locks++; if (beside(s.cube, q) !== beside(s.after, q)) told.push(`${page}: a star with a lock moved: ${q}`); } locked = []; } else { const l = s.marks.filter(m => m.badge === 'safe').map(m => m.star); if (l.length) locked = l; }
       if (lost(luck, d.stars).length) { gone++; luck.clear(); } const l = lost(stars, d.stars); if (l.length) told.push(`${page}: a star that the app showed as finished is not right: ${l}`); }
    if (s.stage === 'leaves') { const l = lost(leaves, d.leaves); if (l.length) told.push(`${page}: a finished corner lost a leaf: ${l}`); leaves = d.leaves; }
  });
  const end = done(steps.at(-1).after); if (end.faces < 6 || end.stars.size < 6 || end.leaves.size < 8) told.push(`${id} ${way}: not solved at the end`);
}
console.log(told.slice(0, 12).join('\n')); console.log(`${told.length ? 'WRONG' : 'all right'}: ${list.length} cubes, both ways, ${n.corners} pages of Step 1, ${n.stars} of Step 2 (${shown} ticks, ${locks} locks; on ${gone} cubes a star with a tick on the page "Is a star in place?" moves on later), ${n.leaves} of Step 3: ${told.length} times something finished was lost`); process.exit(told.length ? 1 : 0);
