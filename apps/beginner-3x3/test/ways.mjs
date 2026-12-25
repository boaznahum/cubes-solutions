// Changes between Beginner and Advanced, without a browser: where do the numbers of the steps begin anew? Finds cubes for test/first.cjs (Boaz, issue 36: the button back jumped to an older part).
//   node test/ways.mjs [TRIES]      prints for each kind one way there: ready cube, how many screens on before each change, the numbers of the steps
import fs from 'fs';
const at0 = new URL('..', import.meta.url).pathname, { Cube } = await import('../src/cube.js'), G = await import('../src/guide.js'), { readPage } = await import('../src/page.js'), { simple } = await import('../src/simple.js'), { betterStart, startOf } = await import('../src/colours.js'), { ready } = await import('../src/bank.js');
const { SOLVED } = await import('../src/cube.js'); const { cases } = readPage(fs.readFileSync(at0 + '../../guides/beginner-3x3/index.html', 'utf8')), rules = { beginner: simple(cases), advanced: cases }, STAGES = G.STAGES, bank = JSON.parse(fs.readFileSync(at0 + 'cubes.json'));
const num = s => (s.done ? 7 : (STAGES[s.stage] || [0])[0]), first = (colours, way, cut = 0) => ({ colours, way, base: startOf(new Cube(colours), way), open: null, cut });
const made = parts => parts.reduce((l, p) => [...l.slice(0, p.cut), ...G.script(new Cube(p.colours), rules[p.way], p.way, { from: 'bank', open: p.open, base: p.base || 'W' })], []);
/** The same ready cube, but the yellow layer is done and not the white one. */
const yellow = c => { const k = ready(c).copy(); for (const id in k.colours) k.colours[id] = { W: 'Y', Y: 'W', B: 'G', G: 'B', R: 'R', O: 'O' }[k.colours[id]]; return G.held(k); };
let seed = +(process.argv[3] || 3); const count = { all: 0, differ: 0 }; const hits = {}, rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
for (let t = 0; t < +(process.argv[2] || 600); t++) {
  const c = rnd(bank.length + 6), other = bank[c] && rnd(2), cube = other ? yellow(bank[c]) : bank[c] ? ready(bank[c]) : G.held(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '))), log = []; let way = 'beginner', parts = [first(cube.colours, way)], steps = made(parts), at = 0;
  for (let k = 0; k < 4; k++) {      // as the two buttons in app.js do it
    const n = 1 + rnd([9, 30, 70][rnd(3)]); at = Math.min(steps.length - 2, at + n); log.push(n); if (k === 3) break; way = way === 'beginner' ? 'advanced' : 'beginner';
    const cut = [...parts].reverse().find(p => p.cut <= at).cut; let i = at; while (i > cut && steps[i - 1].round === steps[at].round) i--; const s = steps[i];
    if (way === 'advanced' && betterStart(s.cube, s.base, s.stage)) parts = [...parts.filter(x => x.cut < i), first(s.cube.colours, 'advanced', i)];
    else parts = s.stage === 'start' ? [...parts.filter(p => p.cut < cut), first(s.cube.colours, way, cut)] : [...parts.filter((p, k) => !k || p.cut < i), { colours: s.cube.colours, way, open: { stage: s.stage, intro: !!s.intro }, base: s.base, cut: i }];
    steps = made(parts); at = i;
  }
  {      // the rule of before (from the beginning, while the numbers go up) and the one of now (back from here)
    const N = steps.map(num), before = i => { const l = [0]; for (let k; (k = steps.findIndex((x, k) => k > l.at(-1) && N[k] > N[l.at(-1)] && !x.none)) > 0 && k <= i;) l.push(k); return l.at(-1); }, now = i => { while (i && N[i - 1] === N[i]) i--; return i; };
    const path = f => { const l = [f(at)]; while (l.at(-1) > 0) l.push(f(l.at(-1) - 1)); return l.join(' '); }; count.all++; if (path(before) !== path(now)) { count.differ++; (hits['the old rule goes another way'] ??= []).push(`${other ? 'yellow first, ' : ''}${bank[c]?.name || 'scrambled'} ${log} at ${at}: ${path(before)} / ${path(now)}: ${N.slice(0, at + 1).join('')}`); } }
  const l = steps.slice(0, at + 1).map(num), f = l.findIndex((x, i) => i && x < l[i - 1]); if (f > 0) (hits[`${other ? 'yellow first, ' : ''}${bank[c]?.name || 'scrambled'}: ${l[f - 1]} then ${l[f]}`] ??= []).push(`${log}   ${l.join('')}`);
}
for (const [k, v] of Object.entries(hits)) console.log(k, `(${v.length})`, v.sort((a, b) => a.length - b.length)[0]);
console.log(count);
