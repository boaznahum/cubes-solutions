// The cube by hand (#188): a mixed cube that is entered comes out as the same cube; and every mistake is found, at the right place.   node test/hand.mjs [HOW_MANY]
import { AXIS, corner, solved, step, times } from '../src/cube.js';
import { mix } from '../src/live.js';
import { FIELDS, SIDES, entered, heldFor, possible, read, same } from '../src/hand.js';
import { OPEN } from '../src/way.js';
import { T, page } from '../src/words.js';
const N = +process.argv[2] || 100, bad = {}, wrong = t => { bad[t] = (bad[t] || 0) + 1; }, found = {}, said = new Set([...SIDES.map(s => s.how), 'These pieces are never together like this. Look at them again.']); let seed = 5; const random = () => (seed = seed * 48271 % 2147483647) / 2147483647, any = l => l[Math.floor(random() * l.length)];
if (SIDES.some(s => s.cells.length !== 13) || new Set(SIDES.flatMap(s => s.cells.map(c => c[0]))).size !== 78) wrong('the sides have other fields');
const HOLDS = [...'UDFBLR'].flatMap(u => [...'UDFBLR'].filter(f => !['UD', 'DU', 'FB', 'BF', 'LR', 'RL'].includes(u + f) && u !== f).map(f => u + f)), places = [...new Set(FIELDS.map(id => id.split('|')[0]))];
for (let n = 0; n < N; n++) {
  const cube = [...mix(n ? 40 : 0, random)].reduce((c, m) => step(c, m).next, step(solved(), OPEN).next), closed = step(step(cube, { kind: 'all', what: -60 }).next, { kind: 'hold', what: any(HOLDS) }).next, c = read(closed), side = n % 6;
  const p = possible(c); if (p.why || p.wrong.length) { wrong('a real cube is refused: ' + p.why); continue; }
  const e = entered(c, side), want = { ...closed, pose: Object.fromEntries(Object.entries(closed.pose).map(([q, m]) => [q, times(heldFor(side), m)])) }; if (!same(read(e), read(want))) wrong('another cube comes out');
  // half of it: never a fault
  const half = Object.fromEntries(Object.entries(c).filter(() => random() < random())); if (possible(half).why) wrong('a part of a real cube is refused: ' + possible(half).why);
  const swap = (a, b) => { const x = { ...c }; [x[a], x[b]] = [c[b], c[a]]; return x; }, sure = (name, x, ids, exact) => { const r = possible(x); found[name] ||= new Set(); said.add(r.why); found[name].add(r.why.replace(/\b(white|yellow|blue|green|red|orange)\b/gi, 'C').replace(/\d+/, 'n')); if (!r.why) wrong(`${name}: not found`); else if (exact ? !ids.every(id => r.wrong.includes(id)) : !ids.some(id => r.wrong.includes(id))) wrong(`${name}: the wrong place (${r.why})`); else if (exact && r.wrong.length > 6) wrong(`${name}: ${r.wrong.length} squares are framed (${r.why})`); };
  const id = any(FIELDS), other = any([...'OWYRGB'].filter(k => k !== c[id])); sure('one wrong colour', { ...c, [id]: other }, [id], true);
  const s = places.filter(q => q.startsWith('star')), a = any(s), b = any(s.filter(q => q !== a)); sure('two stars', swap(FIELDS.find(f => f.startsWith(a + '|')), FIELDS.find(f => f.startsWith(b + '|'))), [a, b].map(q => FIELDS.find(f => f.startsWith(q + '|'))), true);
  const leaf = any(places.filter(q => q.startsWith('leaf'))), two = FIELDS.filter(f => f.startsWith(leaf + '|')); sure('a leaf with its colours changed', swap(...two), two, true);
  for (const k of ['leaf', 'corner']) {      // two whole pieces have changed places, each stays a real piece
    const l = places.filter(q => q.startsWith(k)), A = any(l), B = any(l.filter(q => q !== A)), fa = ORDER(A), fb = ORDER(B), z = { ...c }; fa.forEach((f, i) => { z[f] = c[fb[i]]; z[fb[i]] = c[f]; }); sure(`two ${k}s`, z, [...fa, ...fb], false);
  }
}
/** The fields of a place, the same way round everywhere. */
function ORDER(q) { const l = FIELDS.filter(f => f.startsWith(q + '|')),  c = corner(l[0].split(':')[1].slice(0, 3)), next = f => { const a = AXIS[f], r = [c[1] * a[2] - c[2] * a[1], c[2] * a[0] - c[0] * a[2], c[0] * a[1] - c[1] * a[0]]; return Object.keys(AXIS).find(g => g !== f && AXIS[g].reduce((s, x, i) => s + x * c[i], 0) > 0 && AXIS[g].reduce((s, x, i) => s + x * r[i], 0) < 0); }, by = f => l.find(x => x.endsWith('|' + f)), f0 = l.map(x => x.at(-1)).find(f => l.length === 3 || by(next(f))); const out = [by(f0), by(next(f0))]; if (l.length === 3) out.push(by(next(next(f0)))); return out; }
for (const k of ['star', 'corner', 'leaf']) said.add(`No ${k === 'star' ? 'leaf' : k} has red twice.`); said.add('Red is there 14 times. Each colour is there 13 times.'); page.lang = 'he'; for (const t of said) if (!/[א-ת]/.test(T(t)) || /[A-Za-z]|undefined/.test(T(t))) wrong(`no Hebrew: ${t} -> ${T(t)}`);
if (process.argv.includes('he')) console.log([...said].slice(0, 60).map(T).join('\n'));
console.log(`${N} cubes entered; found: ${Object.entries(found).map(([k, v]) => `\n  ${k}: ${[...v].join(' | ')}`).join('')}`); for (const [t, n] of Object.entries(bad)) console.log(`WRONG ${n} times: ${t}`); process.exit(Object.keys(bad).length ? 1 : 0);
