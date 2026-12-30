// Step 3 with other moves (Boaz's idea, 30 December 2026: the working corner at the bottom front left, R and L in place of B, all in front). A question to the model, nothing on a page uses it.
//   node tools/polaris-cube/leaves_rl_try.mjs search TURNS TWISTS LONGEST      e.g.  search URF,ULF URF,ULF,DLF,ULB 5
// It tries every row of turns (capital: half the puzzle) and twists (small: a corner with its 3 leaves), and tells which rows bring a leaf from another corner to the target, and change nothing else but the leaves of that one other corner (the store).
import { CORNERS, cap, nameOf, on, AXIS, solved, step, PIECES } from '../../apps/polaris-cube/src/cube.js';
import { next } from '../../apps/polaris-cube/src/engine.js';
import { leafPlace, look, rightLeaves } from '../../apps/polaris-cube/src/see.js';
export const NAMES = CORNERS.map(nameOf), FACES = [...'UDFBRL'];
/** All places: a star 'U', a side of a corner 'URF.U', a leaf 'URF:U'. */
export const PLACES = [...FACES, ...NAMES.flatMap(c => [...c].map(f => `${c}.${f}`)), ...NAMES.flatMap(c => [...c].map(f => `${c}:${f}`))], AT = Object.fromEntries(PLACES.map((p, i) => [p, i]));
const open = step(solved(), { kind: 'all', what: 60 }).next, faceOf = v => FACES.find(f => AXIS[f].every((x, i) => Math.abs(x - v[i]) < 1e-3));
/** What is where, by the names of the pieces: from the real matrices of the app's model. The sides of a corner by their colours. */
const COLOUR = { O: 'U', R: 'D', Y: 'F', W: 'B', G: 'R', B: 'L' };
function where(cube) {
  const see = look(cube), out = {};
  for (const q of PIECES) { const [kind, name] = q.split(':'); if (kind === 'star') out[faceOf(on(cube.pose[q], AXIS[name]))] = q; else if (kind === 'leaf') out[leafPlace(cube, q)] = q; else { const c = nameOf(cap(cube.pose[q], q)); for (const f of c) out[`${c}.${f}`] = `${name}.${COLOUR[see[`${c}.${f}`]]}`; } }
  return out;
}
const first = where(open), byPiece = Object.fromEntries(Object.entries(first).map(([p, q]) => [q, p]));
/** A move as a permutation: at place i then is what was at place [i] before. */
export const perm = s => { const now = where(step(open, s).next); return Int8Array.from(PLACES.map(p => AT[byPiece[now[p]]])); };
export const apply = (state, p) => { const out = new Int8Array(54); for (let i = 0; i < 54; i++) out[i] = state[p[i]]; return out; };
export const START = Int8Array.from(PLACES.map((_, i) => i));
const LETTER = { URF: 'R', ULF: 'L', URB: 'B', DRF: 'D', DLF: 'F', ULB: 'K', DRB: 'X', DLB: 'Y' };      // R L B D as on the page; F K X Y only here: bottom front left, top back left, bottom back right, bottom back left
export const moves = (turns, twists) => [...turns.map(c => ['turn', c, LETTER[c]]), ...twists.map(c => ['twist', c, LETTER[c].toLowerCase()])].flatMap(([kind, c, l]) => ['', "'"].map(b => ({ kind, corner: c, name: l + b, p: perm({ kind, what: (kind === 'turn' ? c : c.toLowerCase()) + b }) })));
/** Do the corners and stars stand in their places? How a corner is twisted doesn't matter. */
export const kept = s => { for (let i = 0; i < 6; i++) if (s[i] !== i) return false; for (let c = 0; c < 8; c++) if (((s[6 + 3 * c] - 6) / 3 | 0) !== c) return false; return true; };
/** The leaf that a corner has beside each of its own sides: [corner][side] -> where it comes from. */
export const leaves = s => NAMES.map((c, k) => { const out = []; for (let j = 0; j < 3; j++) out[s[6 + 3 * k + j] - 6 - 3 * k] = s[30 + 3 * k + j] - 30; return out; });
function search(turns, twists, longest, target = 'DLF') {
  const all = moves(turns, twists), t = NAMES.indexOf(target), found = {}, row = []; let tried = 0;
  const go = (s, left, last) => {
    if (kept(s) && row.length) { tried++; const l = leaves(s), changed = l.map((x, c) => x.some((v, j) => v !== 3 * c + j)), here = changed.flatMap((x, c) => (x ? [c] : []));
      if (changed[t] && here.length === 2) { const came = l[t].map((v, j) => [v / 3 | 0, j, v]).filter(([c]) => c !== t), keeps = l[t].filter((v, j) => v === 3 * t + j).length; for (const [c] of came) { const key = `${NAMES[c]} -> ${target}, ${keeps} of its 3 leaves stay`; (found[key] ||= new Set()).add(row.map(m => m.name).join(' ')); } } }
    if (!left) return;
    for (const m of all) { if (last && (m.corner === last.corner || (m.kind === 'twist' && last.kind === 'twist' && m.name < last.name))) { if (m.corner === last.corner && m.kind !== last.kind) { /* a turn and its own corner's twist go together: either order is the same */ if (m.kind === 'twist') continue; } else continue; } row.push(m); go(apply(s, m.p), left - 1, m); row.pop(); }
  };
  go(START, longest, null);
  for (const [k, l] of Object.entries(found).sort()) { const a = [...l].sort((x, y) => x.split(' ').length - y.split(' ').length || (x < y ? -1 : 1)), n = a[0].split(' ').length; console.log(`${k}: ${a.filter(x => x.split(' ').length === n).length} rows of ${n} moves: ${a.slice(0, 6).join('  |  ')}`); }
  if (!Object.keys(found).length) console.log('none');
}
if (process.argv[2] === 'search') { const [, , , turns, twists, n, target] = process.argv; console.time('time'); console.log(`turns ${turns}, twists ${twists}, up to ${n} moves`); search(turns.split(',').filter(Boolean), twists.split(',').filter(Boolean), +n, target); console.timeEnd('time'); }

// ---- what one row does, leaf by leaf:   node ... row "R' d R" "L f L'"
const MOVES = Object.fromEntries(moves(Object.keys(LETTER), Object.keys(LETTER)).map(m => [m.name, m.p]));
export const play = (s, row) => row.split(' ').filter(Boolean).reduce((s, m) => apply(s, MOVES[m]), s);
if (process.argv[2] === 'row') for (const row of process.argv.slice(3)) {
  const s = play(START, row), l = leaves(s), name = i => PLACES[30 + i], out = l.flatMap((x, c) => x.flatMap((v, j) => (v === 3 * c + j ? [] : [`${name(v)} -> ${name(3 * c + j)}`])));
  console.log(`${row}: ${kept(s) ? 'corners and stars stay' : 'NOT kept'}; twisted: ${NAMES.filter((_, c) => s[6 + 3 * c] !== 6 + 3 * c).join(' ') || '-'}; leaves (beside which side of their corner): ${out.join(', ') || 'none'}`);
}

// ---- whole cubes:   node ... solve 300 L:DLF      only L, and the working corner at the bottom front left; RLDF:DLF,DRF,ULF,URF: all that is in front. Step 3 with the front corners alone, beside the way the app does now, on the same mixed cubes.
// First the 4 bottom corners, each brought to the bottom front by turning the whole puzzle; their leaves come from the top front corner across: R' d R (or R' d' R), or as in a mirror L f L'.
// Then the puzzle is tipped, so that the 4 corners that are left are the front ones, and the same again. A corner whose 3 leaves are its own, one place round: R' d R l R' d R.
const hp = Object.fromEntries(['UF', 'UR', 'UB', 'UL', 'BU', 'FU', 'RU', 'LU'].map(w => [w, perm({ kind: 'hold', what: w })])), sideOf = Object.fromEntries(NAMES.map((c, i) => [c, i]));
const ok = (s, c, j) => s[30 + 3 * c + j] - 30 === s[6 + 3 * c + j] - 6, good = (s, c) => ok(s, c, 0) + ok(s, c, 1) + ok(s, c, 2), who = (s, c) => (s[6 + 3 * c] - 6) / 3 | 0, USED = [];
/** What is allowed: which turns, and which corners may be the working corner ("LD:DLF": the turns L and D, the working corner at the bottom front left). Always  turn, twist of the working corner, turn back:  the turn goes round a corner beside the working one and carries the corner with the leaf to it. */
const allow = what => { const [turns, targets] = what.split(':'), axis = l => Object.keys(LETTER).find(c => LETTER[c] === l), out = [];
  for (const t of targets.split(',')) for (const l of turns) if ([...axis(l)].filter(f => t.includes(f)).length === 2) for (const up of [l, l + "'"]) { const from = NAMES[(play(START, up)[6 + 3 * sideOf[t]] - 6) / 3 | 0]; out.push([t, from, LETTER[t].toLowerCase(), LETTER[from].toLowerCase(), [up, up === l ? l + "'" : l]]); }
  return out; };

const total = s => NAMES.reduce((n, _, c) => n + good(s, c), 0), twist = (l, n) => ['', l, l + "'"][n];
/** All that can be done now. holds: allowed ways to hold it; may(s, c): may this corner be worked on? */
function* choices(s, holds, may) {
  for (const h of holds) { const a = h === 'UF' ? s : apply(s, hp[h]); for (const [t, src, tl, sl, [up, down]] of USED) { const T = sideOf[t], S = sideOf[src]; if (good(a, T) === 3 || !may(a, T) ) continue;
    for (const n of [0, 1, 2]) for (const m of [0, 1, 2]) for (const back of ['', "'"]) { const row = [twist(sl, n), twist(tl, m), up, tl + back, down].filter(Boolean), z = play(a, row.join(' ')); yield { h, row, z, T, S, id: who(a, T), gain: good(z, T) - good(a, T), store: good(z, S) - good(a, S), broke: good(a, S) === 3, cost: (n > 0) + (m > 0) + (h !== 'UF') * 1.1 }; } } }
}
export function solveFront(s, tell = null) {
  const c = { turns: 0, twists: 0, holds: 0, rows: 0, away: 0, round: 0, plain: 0, pre: 0 }, does = x => { if (x.h !== 'UF') c.holds++; if (tell) tell(x); for (const m of x.row) /[A-Z]/.test(m) ? c.turns++ : c.twists++; c.rows++; const extra = x.row.length - 3; if (!extra) c.plain++; c.pre += extra; s = x.z; };
  const bottom = new Set(NAMES.filter(n => n[0] === 'D').map(n => who(s, sideOf[n]))), best = l => l.reduce((a, b) => (!a || b.score > a.score ? b : a), null);
  for (const phase of [1, 2]) {
    const mine = x => (phase === 1) === bottom.has(x), left = () => NAMES.map((_, i) => i).filter(i => mine(who(s, i)) && good(s, i) < 3); let now = null, first = phase === 2;
    while (left().length) {
      if (c.rows > 80) throw new Error('no end');
      if (now !== null && !left().some(i => who(s, i) === now)) now = null; const holds = phase === 1 ? ['UF', 'UR', 'UB', 'UL'] : first ? ['BU', 'FU', 'RU', 'LU'].filter(h => NAMES.filter(n => n.includes('F')).every(n => mine(who(apply(s, hp[h]), sideOf[n])))) : ['UF', ...ROLL];
      const may = (a, T) => mine(who(a, T)) && (now === null || who(a, T) === now), safe = x => !x.broke || phase === 1 && !mine(who(x.z, x.S));
      const one = best([...choices(s, holds, may)].filter(x => x.gain > 0 && safe(x)).map(x => ({ ...x, score: 10 * x.gain + 3 * x.store * (phase === 2) - x.cost })));
      if (one) { now = one.id; does(one); first = false; continue; }
      // the leaf that is missing isn't across at the top: a corner whose leaves are all its own, or one row more to bring it there
      const alone = left().find(i => (now === null || who(s, i) === now) && [0, 1, 2].every(j => (s[30 + 3 * i + j] - 30) / 3 % 8 >= 0 && ((s[30 + 3 * i + j] - 30) / 3 | 0) === who(s, i)) && good(s, i) === 0);
      const hold2 = phase === 1 ? ['UF', 'UR', 'UB', 'UL'] : ['UF', ...ROLL], any = (a, T) => mine(who(a, T));
      const two = best([...choices(s, holds, any)].filter(x => x.gain >= 0 && safe(x)).flatMap(x => { const y = best([...choices(x.z, hold2, (a, T) => mine(who(a, T)) && (now === null || who(a, T) === now))].filter(y => y.gain > 0 && (!y.broke || phase === 1 && !mine(who(y.z, y.S)))).map(y => ({ ...y, score: 10 * y.gain - y.cost }))); return y ? [{ ...x, then: y, score: y.score + 10 * x.gain - x.cost }] : []; }));
      if (two) { c.away++; now ??= two.then.id; does(two); does(two.then); first = false; continue; }
      if (alone === undefined) return { ...c, stuck: true, s };
      const id = who(s, alone); let done = null; for (const h of [...holds, ...hold2]) for (const row of ["R' d R l R' d R", "R' d' R l' R' d' R"]) { const a = h === 'UF' ? s : apply(s, hp[h]), z = play(a, row); if (who(a, sideOf.ULF) === id && good(z, sideOf.ULF) === 3 && total(z) === total(a) + 3) done ??= { h, row: row.split(' '), z }; }
      if (!done) return { ...c, stuck: true, s }; does(done); c.round++; c.pre -= 4; first = false; now = null;
    }
  }
  return { ...c, right: total(s) };
}
const ROLL = ['RF', 'LF', 'DF']; ROLL.forEach(w => { hp[w] = perm({ kind: 'hold', what: w }); });
if (process.argv[2] === 'solve') {
  USED.push(...allow(process.argv[4] || 'L:DLF')); console.log(USED.map(([t, from, tl, , [u, d]]) => `${u} ${tl} ${d}: ${from} -> ${t}`).join(' | '));
  const [{ first: begin, made }, { mix }, { CLOSE, OPEN }] = await Promise.all(['parts', 'live', 'way'].map(f => import(`../../apps/polaris-cube/src/${f}.js`))), sum = {}, add = (k, o) => { for (const [n, v] of Object.entries(o)) { (sum[n] ||= { now: [], front: [] })[k].push(v); } }; let wrong = 0, cubes = +process.argv[3] || 50;
  for (let i = 0; i < cubes; i++) {
    const steps = made([begin([OPEN, ...mix(40), CLOSE].reduce((c, m) => step(c, m).next, solved()), 'advanced')]).filter(x => x.stage === 'leaves' && !x.end), kinds = steps.flatMap(x => x.turn.map(t => t.kind)), n = k => kinds.filter(x => x === k).length;
    const at = where(steps[0].cube), did = [], s = Int8Array.from(PLACES.map(p => AT[byPiece[at[p]]])), r = solveFront(s, x => did.push(x)); let real = steps[0].cube; for (const x of did) { if (x.h !== 'UF') real = step(real, { kind: 'hold', what: x.h }).next; for (const m of x.row) { const c = Object.keys(LETTER).find(c => LETTER[c] === m[0].toUpperCase()), big = /[A-Z]/.test(m); real = step(real, { kind: big ? 'turn' : 'twist', what: (big ? c : c.toLowerCase()) + (m[1] || '') }).next; } }
    if (!r.stuck && (rightLeaves(look(real)).length !== 24 || next('leaves', look(real)).do !== 'done')) { console.log('the real cube is not solved'); r.stuck = true; }      // played again on the app's cube, and its own engine says: done
    if (r.stuck || r.right !== 24) { wrong++; if (wrong < 4) console.log('stuck', JSON.stringify({ rows: r.rows, holds: r.holds }), r.s && NAMES.map((c, i) => `${c} ${good(r.s, i)} right${good(r.s, i) < 3 ? `: ${[0, 1, 2].map(j => { const v = r.s[30 + 3 * i + j] - 30; return NAMES.findIndex((_, k) => who(r.s, k) === (v / 3 | 0)); }).map(k => NAMES[k]).join(',')}` : ''}`).join(' | ')); continue; }
    add('now', { turns: n('turn'), twists: n('twist'), holds: n('hold') }); add('front', r);
  }
  const mean = l => (l.length ? (l.reduce((a, b) => a + b, 0) / l.length).toFixed(1) : '-'), top = l => (l.length ? Math.max(...l) : '-'); console.log(`${cubes} cubes, ${wrong} not solved`); for (const [k, v] of Object.entries(sum)) console.log(`${k}: now ${mean(v.now)} (most ${top(v.now)}), front ${mean(v.front)} (most ${top(v.front)})`);
}
