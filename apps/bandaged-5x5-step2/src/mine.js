// "My cubes": every cube from photos, and a ready one that got a name, each where the reader left it. Kept in this browser only.
// A cube is known by how it looked at the start: the same cube photographed again is the same one in the list.
import { packed } from './bank.js';
import { Cube } from './cube.js';

const LAST = 'bandaged-step2', LIST = LAST + '-cubes', memory = {};
/** Does this browser keep anything? If not: at least until the page is closed. */
export let lasts = true;
function read(key) { let t = memory[key]; try { t = localStorage.getItem(key) || t; } catch { lasts = false; } try { return JSON.parse(t) || null; } catch { return null; } }
function write(key, k) { const t = JSON.stringify(k); memory[key] = t; try { localStorage.setItem(key, t); } catch { lasts = false; } }

const sameAs = a => { const t = nameless(a); return b => nameless(b) === t; }, nameless = k => packed(new Cube(k.colours, [])) + k.tiles.map(t => t.join('-')).sort().join();
const whole = k => k && k.colours && Object.keys(k.colours).length === 150 && Array.isArray(k.tiles) && k.tiles.every(Array.isArray);
/** The last cube of any kind: {colours, tiles, from, way, at, look, sound, time} */
export const last = () => { const k = read(LAST); return whole(k) ? k : null; };
/** The list, the last used first. name: the reader's own; n: else it is "Cube n" */
export const list = () => [].concat(read(LIST) || []).filter(whole).sort((a, b) => b.time - a.time);

/** Keeps the cube that is being solved: as the last one, and in the list if it is from photos or stands there already. */
export function save(k) {
  k = { ...k, time: Date.now() }; write(LAST, k);
  const all = list(), old = all.find(sameAs(k));
  if (old || k.from === 'photos') write(LIST, [{ ...k, name: old?.name, n: old?.n || free(all) }, ...all.filter(x => x !== old)]);
}
const free = all => 1 + Math.max(0, ...all.map(x => x.n || 0));
/** Gives a cube a name. A ready one comes into the list with it. */
export function call(k, name) { const all = list(), old = all.find(sameAs(k)); write(LIST, old ? all.map(x => (x === old ? { ...x, name } : x)) : [...all, { ...k, name, n: free(all), time: k.time || Date.now() }]); }
export function remove(k) { const is = sameAs(k), l = last(); write(LIST, list().filter(x => !is(x))); if (l && is(l)) write(LAST, null); }
/** The colours of cube a were put right: it is b now, with the same name. */
export function becomes(a, b) { const all = list(), old = all.find(sameAs(a)); if (old) write(LIST, all.filter(x => x === old || !sameAs(b)(x)).map(x => (x === old ? { ...x, colours: b.colours, tiles: b.tiles } : x))); }
export const listed = k => list().some(sameAs(k));
// before 2026-12-25 only the last cube was kept: it comes into the list too
{ const k = last(); if (k && k.from === 'photos' && !listed(k)) save(k); }
