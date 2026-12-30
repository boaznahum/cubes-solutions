// The lessons (src/lesson.js) against the cube itself: is it true what each page says and colours?     node test/lesson.mjs
import { CORNERS, cap, nameOf, solved, step } from '../src/cube.js';
import { LESSONS, lesson } from '../src/lesson.js';
import { alike } from '../src/pack.js';
import { SAY, pieceAt } from '../src/script.js';
import { leafPlace, look, rightLeaves } from '../src/see.js';
import { OPEN } from '../src/way.js';
let bad = 0; const ok = (is, t) => { if (!is) bad++; console.log(`${is ? 'ok   ' : 'WRONG'} ${t}`); }, G = SAY.guide, L = SAY.lesson, PIECES = Object.keys(solved().pose);
const seen = c => look(c.open ? c : step(c, OPEN).next), stars = c => Object.fromEntries([...'UDFBRL'].map(f => [f, seen(c)[f]])), kinds = l => ['star', 'corner', 'leaf'].map(k => l.filter(q => q.startsWith(k)).length).join(), home = c => Object.fromEntries(CORNERS.map(nameOf).map(n => [n, pieceAt(c, n)]));
/** Each sentence with the cube as it is before and after its movement, and the pieces in colour. */
const all = Object.fromEntries(Object.keys(LESSONS).map(name => { let was = null; const out = []; for (const s of lesson(name)) { if (was && !s.fresh && !alike(was, s.cube)) ok(false, `${name}, ${s.title}: it doesn't begin where the last page ended`); let c = s.cube, shown = null, marks = s.before; for (const a of s.acts) { if (a.shown !== undefined) shown = a.shown; if (a.marks) marks = a.marks; const before = c, m = a.move && step(c, a.move); if (m) c = m.next; out.push({ page: s.title, say: a.say || a, before, after: c, moving: m?.moving || [], shown: shown ? PIECES.filter(shown) : PIECES, marks }); } if (!alike(c, s.after)) ok(false, `${name}, ${s.title}: after`); was = c; } return [name, out]; }));
const at = (name, say, n = 0) => { const l = all[name].filter(x => x.say === say); if (!l[n]) throw new Error(`not said in ${name}: ${say}`); return l[n]; }, P = s => at('puzzle', s);
// the puzzle
const parts = [G.parts, G.parts4, G.parts8].map(s => P(s).shown); ok(parts.map(kinds).join(' ') === '1,0,0 0,4,0 0,0,8' && parts.flat().length === 13, `one face has ${parts.flat().length} parts: ${parts.map(kinds)}`);
ok(kinds(P(G.corner).shown) === '0,1,0' && kinds(P(G.star).shown) === '1,0,0' && kinds(P(G.leafIs).shown) === '0,0,1' && kinds(P(G.leaf3).shown) === '0,1,3', 'a corner, a star, a leaf, a corner with its 3 leaves');
ok(!P(G.solvedStill).after.open && P(G.halfFirst).after.open, 'half a click: now it is open'); { const { shown, after } = P(G.gap); ok(kinds(shown) === '1,0,4' && shown.filter(q => q.startsWith('leaf')).every(q => leafPlace(after, q).endsWith(':F')), 'a star and the 4 leaves in its gaps'); }
{ const { shown } = P(G.full), turn = P(G.turn); ok(kinds(shown) === '3,4,12' && shown.length * 2 === PIECES.length && shown.join() === turn.moving.join(), `the full corner: ${kinds(shown)}, half of ${PIECES.length}, and it is what turns`); ok(kinds(P(G.rotation).shown) === '0,1,0' && turn.moving.includes(P(G.rotation).shown[0]), 'the rotation corner'); }
{ const l = all.puzzle.filter(x => x.page === 'A turn'); ok(alike(l[0].before, l.at(-1).after) && l.filter(x => x.moving.length).length === 3, 'three clicks bring it back'); }
{ const go = P(G.leafGoes), { shown } = P(G.stays), by = c => go.marks.find(m => m.colour === c).piece; ok(kinds(shown) === '3,4,12' && shown.every(q => !go.moving.includes(q)), 'what stays: 3 stars and 4 corners'); ok(!go.moving.includes(by('cyan')) && go.moving.includes(by('orange')) && nameOf(cap(go.before.pose[by('orange')], by('orange'))) === nameOf(cap(go.before.pose[by('cyan')], by('cyan'))), 'the far corner stays, its one leaf goes with the star'); }
{ const l = all.puzzle.filter(x => x.page === 'A twist'), t = P(G.twistIs); ok(kinds(t.moving) === '0,1,3' && l[0].shown.join() === t.moving.join() && alike(l[0].before, l.at(-1).after), 'a twist: a corner and its 3 leaves, and three clicks bring it back'); }
ok(alike(all.puzzle.at(-1).after, solved()), 'the puzzle ends as it began, solved');
// on a solved cube
{ const D = all.solved, first = at('solved', G.demoHold), end = at('solved', L.white).after, now = stars(end), last = at('solved', L.home).after; ok(stars(first.before).U === 'O' && stars(first.before).F === 'Y', 'held with orange on top, yellow in front'); ok(!end.open && now.U === 'W' && now.F === 'O' && now.B === 'Y', 'after one run: white on orange, orange on yellow, yellow on white');
  ok(['D', 'R', 'L'].every(f => now[f] === stars(solved())[f]) && JSON.stringify(home(end)) === JSON.stringify(home(solved())), 'three stars moved, every corner is in its place'); const right = rightLeaves(seen(end)).length; ok(right < 24, `some leaves changed place: ${24 - right}`);
  ok(alike(last, solved()), 'after two more runs everything is back, also the leaves'); ok(D.filter(x => x.moving.length === 19).length === 24, 'three runs of eight turns');
  for (const [a, b] of [['B', 'U'], ['U', 'F'], ['F', 'B']]) ok(pieceAt(end, b) === pieceAt(solved(), a), `the arrow from ${a} to ${b}`); }
// the place is lost
{ const a = at('wrong', G.after4), was = stars(solved()), now = stars(a.before); ok(now.F === was.U && now.U === was.F && now.L === was.R && now.R === was.L && now.D === was.D && now.B === was.B, 'after four moves: front and top, left and right have changed places'); ok(JSON.stringify(home(a.before)) === JSON.stringify(home(solved())), 'all corners are in their places');
  const l = all.wrong.filter(x => x.page === "R'" && x.moving.length), up = x => pieceAt(x.after, 'U'); ok(l.length === 4 && up(l[1]) !== up(l[0]) && pieceAt(l[0].after, 'F') === pieceAt(l[0].before, 'U') && pieceAt(l[1].after, 'F') === pieceAt(l[1].before, 'U') && pieceAt(l[2].after, 'U') === pieceAt(l[2].before, 'F') && pieceAt(l[3].after, 'U') === pieceAt(l[3].before, 'F'), 'the first two moves bring the top star down, the last two take one up'); }
console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
