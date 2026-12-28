// By hand with sides held any way round and in any order (#203): a reachable Skewb must be offered, and all offered must be reachable (group theory, hand_oracle.py) and have these six sides.
//   node tools/skewb/hand-any-oracle.mjs [APPDIR] > any.json && python3 tools/skewb/hand_oracle.py any.json
import { resolve } from 'node:path';
const app = resolve(process.argv[2] || 'apps/skewb'), { CELLS, Cube, FACES, SOLVED } = await import(app + '/src/cube.js'), { SIDES, check, skewbs } = await import(app + '/src/hand.js');
const names = () => new Cube(Object.fromEntries(CELLS.map(id => [id, id]))), gens = ['R', 'L', 'y', "x'"].map(m => { const c = names(); c.turn(m); return CELLS.map(id => CELLS.indexOf(c.colours[id])); });
const r = n => Math.floor(Math.random() * n), mix = l => { l = [...l]; for (let i = l.length; i > 1;) { const j = r(i--); [l[i], l[j]] = [l[j], l[i]]; } return l; };
const RING = [0, 1, 4, 3], sig = (c, s) => { const ids = SIDES[s].cells.map(x => x[0]), ring = RING.map(n => c[ids[n]]); return c[ids[2]] + [0, 1, 2, 3].map(k => ring.slice(k).concat(ring.slice(0, k)).join('')).sort()[0]; }, all = c => [0, 1, 2, 3, 4, 5].map(s => sig(c, s)).sort().join();
const cases = []; let missing = 0, odd = 0, flagged = 0, many = 0, maxn = 0, n = 3000;
for (let k = 0; k < n; k++) {
  const c = names(); c.turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', "x'"][r(6)]).join(' ')); const home = c.colours, real = Object.fromEntries(CELLS.map(id => [id, SOLVED[home[id]]]));
  const order = mix([0, 1, 2, 3, 4, 5]), entry = {};      // side i of the entry is side order[i] of the real one, turned
  order.forEach((from, to) => { const a = SIDES[from].cells.map(x => x[0]), b = SIDES[to].cells.map(x => x[0]), t = r(4); entry[b[2]] = real[a[2]]; RING.forEach((n, i) => { entry[b[n]] = real[a[RING[(i + t) % 4]]]; }); });
  if (check(entry).why) flagged++; const found = skewbs(entry); if (!found.length) missing++; if (found.length > 1) many++; maxn = Math.max(maxn, found.length);
  if (!found.some(f => all(f.colours || f) === all(real))) odd++;
  for (const f of found) { const got = f.colours || f; if (all(got) !== all(entry)) odd++; }
  // every offered one against the group: the stickers of a Skewb of colours can be named in one way only if reachable, so ask the app's cube which home each sticker has
  for (const f of found) { const got = f.colours || f, p = homes(got); cases.push({ p, ok: true, n: 0 }); }
}
function homes(col) {      // the home of each sticker from the colours: a centre by its colour, a corner sticker by its corner's colours in order
  const solved = SOLVED, out = [], spotsOf = {}; for (const id of CELLS) if (id.length > 1) (spotsOf[id.slice(1)] ||= []).push(id);
  for (const id of CELLS) {
    if (id.length === 1) { out.push(CELLS.indexOf([...FACES].find(f => solved[f] === col[id]))); continue; }
    const spot = spotsOf[id.slice(1)], mine = spot.map(x => col[x]).sort().join(), home = Object.keys(spotsOf).find(k => spotsOf[k].map(x => solved[x]).sort().join() === mine);
    out.push(CELLS.indexOf(spotsOf[home].find(x => solved[x] === col[id])));
  }
  return out;
}
console.error(`${n} reachable Skewbs, sides in any order and way round: false faults ${flagged}, none offered ${missing}, wrong ${odd}, several offered ${many}, most ${maxn}`);
console.log(JSON.stringify({ gens, cases }));
