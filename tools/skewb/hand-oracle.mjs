// The by-hand check of the Skewb app (#188) against group theory: is a full entry in the group of the turns? sympy decides, not legal.js.
//   node tools/skewb/hand-oracle.mjs [APPDIR] > cases.json && python3 tools/skewb/hand_oracle.py cases.json
import { resolve } from 'node:path';
const app = resolve(process.argv[2] || 'apps/skewb'), { CELLS, Cube, FACES, SOLVED } = await import(app + '/src/cube.js'), { possible } = await import(app + '/src/hand.js'), { SPOTS } = await import(app + '/src/assemble.js');
const names = () => new Cube(Object.fromEntries(CELLS.map(id => [id, id]))), gens = ['R', 'L', 'y', "x'"].map(m => { const c = names(); c.turn(m); return CELLS.map(id => CELLS.indexOf(c.colours[id])); });
const mix = l => { l = [...l]; for (let i = l.length; i > 1;) { const j = Math.floor(Math.random() * i--); [l[i], l[j]] = [l[j], l[i]]; } return l; }, r = n => Math.floor(Math.random() * n), cases = [];
for (let k = 0; k < 6000; k++) {      // the home of every sticker; from a reachable one, 0 to 3 small changes of whole pieces
  const c = names(); c.turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'x'][r(6)]).join(' ')); const h = { ...c.colours };
  for (let n = r(4); n--;) { const kind = r(4), [i, j, l] = mix([0, 1, 2, 3, 4, 5, 6, 7]), old = { ...h };
    if (kind === 0) SPOTS[i].forEach((id, t) => { h[id] = old[SPOTS[i][(t + 1) % 3]]; });
    if (kind === 1) SPOTS[i].forEach((id, t) => { h[id] = old[SPOTS[j][t]]; h[SPOTS[j][t]] = old[id]; });
    if (kind === 2) { const [a, b] = mix([...FACES]); h[a] = old[b]; h[b] = old[a]; }
    if (kind === 3) SPOTS[i].forEach((id, t) => { h[id] = old[SPOTS[j][t]]; h[SPOTS[j][t]] = old[SPOTS[l][t]]; h[SPOTS[l][t]] = old[id]; }); }
  const got = possible(Object.fromEntries(CELLS.map(id => [id, SOLVED[h[id]]]))); cases.push({ p: CELLS.map(id => CELLS.indexOf(h[id])), ok: !got.why, why: got.why, n: got.wrong.length });
}
console.log(JSON.stringify({ gens, cases }));
