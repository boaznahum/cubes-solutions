// Can the 3x3 app go on from a cube that was played with? From pages of whole solutions, a few random moves (M, E, S and x, y, z too, as in free play), then the app's own solution from there.
// It must end solved, and the page to go to is the first one with something to do: its step is the first that isn't done.      node tools/designer/free-play/goes_on.mjs [CUBES]
import { readFileSync } from 'fs';
const A = new URL('../../../apps/beginner-3x3/src/', import.meta.url), { Cube, SOLVED } = await import(new URL('cube.js', A)), { readPage } = await import(new URL('page.js', A)), { held, script, STAGES } = await import(new URL('guide.js', A)), W = await import(new URL('way.js', A)), { simple } = await import(new URL('simple.js', A)).catch(() => ({}));
const page = readPage(readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8')), app = readFileSync(new URL('app.js', A), 'utf8');
const rules = { advanced: page.cases, beginner: simple ? simple(page.cases) : page.cases }, pick = l => l[Math.floor(Math.random() * l.length)];
// M, E, S as turns that cube.js knows: two outer layers and the whole cube
const AS = { M: "R L' x'", E: "U D' y'", S: "F' B z", "M'": "R' L x", "E'": "U' D y", "S'": "F B' z'" }, MOVES = [...'UDFBRLxyz'].flatMap(m => [m, m + "'"]).concat(Object.keys(AS)), mix = (c, n) => { for (let i = 0; i < n; i++) { const m = pick(MOVES); c.turn(AS[m] || m); } return c; };
let n = 0, bad = 0, same = 0; const to = {};
for (let k = 0; k < +(process.argv[2] || 60); k++) for (const way of ['beginner', 'advanced']) {
  const steps = W.made([W.first(held(mix(new Cube(SOLVED), 30)).colours, way)], rules);
  for (const s of steps.filter((_, i) => i % 9 === k % 9)) for (const moves of [0, 1, 3]) {
    const c = mix(s.cube.copy(), moves), next = W.made([W.first(held(c).colours, way)], rules), at = next.findIndex(x => x.turn.length), end = next.at(-1); n++;
    if (!end.end && !end.done || !next.length) bad++; let last = end.cube.copy(); if (end.turn.length) last.turn(end.turn.join(' ')); if (!last.solved()) bad++;
    const step = at < 0 ? 'solved' : (STAGES[next[at].stage]?.[0] ?? next[at].stage); to[step] = (to[step] || 0) + 1; if (!moves && at >= 0 && next[at].stage === s.stage) same++;
  }
}
console.log(n, 'cubes,', bad, 'not solved; goes on at step:', JSON.stringify(to), '; nothing played, the same step again:', same); process.exitCode = bad ? 1 : 0;
