// Changes between Beginner and Advanced, without a browser: where do the numbers of the steps begin anew? Finds cubes for test/first.cjs (Boaz, issue 36: the button back jumped to an older part).
// And at each change: does the page go on from the cube in the reader's hand (issue 54)? Exit 1 if not.
//   node test/ways.mjs [TRIES] [SEED]      prints for each kind one way there: ready cube, how many screens on before each change, the numbers of the steps
import fs from 'fs';
const at0 = new URL('..', import.meta.url).pathname, { Cube } = await import('../src/cube.js'), G = await import('../src/guide.js'), { readPage } = await import('../src/page.js'), { simple } = await import('../src/simple.js'), { ready } = await import('../src/bank.js');
const { SOLVED } = await import('../src/cube.js'); const { cases } = readPage(fs.readFileSync(at0 + '../../guides/beginner-3x3/index.html', 'utf8')), rules = { beginner: simple(cases), advanced: cases }, STAGES = G.STAGES, bank = JSON.parse(fs.readFileSync(at0 + 'cubes.json'));
const num = s => (s.done ? 7 : (STAGES[s.stage] || [0])[0]), { change, first, made: make, pending } = await import('../src/way.js'), made = parts => make(parts, rules, 'bank');
/** The same ready cube, but the yellow layer is done and not the white one. */
const yellow = c => { const k = ready(c).copy(); for (const id in k.colours) k.colours[id] = { W: 'Y', Y: 'W', B: 'G', G: 'B', R: 'R', O: 'O' }[k.colours[id]]; return G.held(k); };
let seed = +(process.argv[3] || 3); const wrong = {}, text = c => Object.keys(c.colours).sort().map(k => c.colours[k]).join(''), any = c => ROUND.map(m => text(m ? c.copy().turn(m) : c)).sort()[0], ROUND = ['', 'x', 'x2', "x'", 'z', "z'"].flatMap(a => ['', 'y', 'y2', "y'"].map(b => `${a} ${b}`.trim())); const count = { all: 0, differ: 0, taps: 0, atOnce: 0, later: 0 }; const hits = {}, rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
for (let t = 0; t < +(process.argv[2] || 600); t++) {
  const c = rnd(bank.length + 6), other = bank[c] && rnd(2), cube = other ? yellow(bank[c]) : bank[c] ? ready(bank[c]) : G.held(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '))), log = []; let way = 'beginner', parts = [first(cube.colours, way)], steps = made(parts), at = 0;
  for (let k = 0; k < 4; k++) {      // as the two buttons in app.js do it
    const n = 1 + rnd([9, 30, 70][rnd(3)]); at = Math.min(steps.length - 2, at + n); log.push(n); if (k === 3) break; way = way === 'beginner' ? 'advanced' : 'beginner';
    const s = steps[at], turned = rnd(3) ? rnd(s.turn.length + 1) : s.turn.length, hand = s.cube.copy().turn(s.turn.slice(0, turned).join(' ')), was = parts, to = change(parts, rules, 'bank', at, hand, way), now = made(to.parts), go = to.go ?? at, back = was.some(p => p.cut > at);      // back: the tap takes back a change that hasn't begun
    count.taps++;
    // Boaz, issue 54: the cube on the page is the one in the hand; from there every step begins with the cube that the one before leaves (it may be held another way), to the solved cube
    const on = to.go === null ? now[at].cube.copy().turn(now[at].turn.slice(0, turned).join(' ')) : now[go].cube, says = pending(to.parts, now, at); let e = go + 1; while (e < now.length && any(now[e].cube) === any(now[e - 1].after)) e++;
    const why = (to.go !== null && now[go].stage === 'start' ? any : text)(on) !== (to.go !== null && now[go].stage === 'start' ? any : text)(hand) ? 'an older cube' : e < now.length ? 'a gap between two steps' : !now.at(-1).done || !now.at(-1).after.solved() ? 'not solved at the end' : to.go === null && !s.end && says !== (back ? null : way) ? 'the page does not say that the way changes later' : to.go !== null && says ? 'it says "later", and it is now' : '';
    if (why) (wrong[why] ??= []).push(`${bank[c]?.name || 'scrambled'} ${log} step ${at} of ${steps.length} (${s.stage}, ${turned} of ${s.turn.length} turns), to ${way}`); count[to.go === null ? 'later' : 'atOnce']++;
    const undo = change(to.parts, rules, 'bank', at, hand, way === 'beginner' ? 'advanced' : 'beginner'); if (to.go === null && !s.end && !back && made(undo.parts).length !== made(was.filter((p, k) => !k || p.cut <= at)).length) (wrong['a second tap does not take it back'] ??= []).push(`${log} step ${at}`);
    parts = to.parts; steps = now; at = go;
  }
  {      // the rule of before (from the beginning, while the numbers go up) and the one of now (back from here)
    const N = steps.map(num), before = i => { const l = [0]; for (let k; (k = steps.findIndex((x, k) => k > l.at(-1) && N[k] > N[l.at(-1)] && !x.none)) > 0 && k <= i;) l.push(k); return l.at(-1); }, now = i => { while (i && N[i - 1] === N[i]) i--; return i; };
    const path = f => { const l = [f(at)]; while (l.at(-1) > 0) l.push(f(l.at(-1) - 1)); return l.join(' '); }; count.all++; if (path(before) !== path(now)) { count.differ++; (hits['the old rule goes another way'] ??= []).push(`${other ? 'yellow first, ' : ''}${bank[c]?.name || 'scrambled'} ${log} at ${at}: ${path(before)} / ${path(now)}: ${N.slice(0, at + 1).join('')}`); } }
  const l = steps.slice(0, at + 1).map(num), f = l.findIndex((x, i) => i && x < l[i - 1]); if (f > 0) (hits[`${other ? 'yellow first, ' : ''}${bank[c]?.name || 'scrambled'}: ${l[f - 1]} then ${l[f]}`] ??= []).push(`${log}   ${l.join('')}`);
}
for (const [k, v] of Object.entries(hits)) console.log(k, `(${v.length})`, v.sort((a, b) => a.length - b.length)[0]);
console.log(count);
for (const [k, l] of Object.entries(wrong)) console.log(`WRONG: ${k}: ${l.length} times, such as ${l.slice(0, 2).join(' | ')}`); if (!Object.keys(wrong).length) console.log(`ok: ${count.taps} changes: the page always shows the cube in the hand, and goes on from it to the solved cube`); process.exit(Object.keys(wrong).length ? 1 : 0);
