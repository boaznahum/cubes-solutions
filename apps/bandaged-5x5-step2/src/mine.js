// "My cubes": every cube from photos and every one with a name, and the last five others (ready ones), each where the reader left it. Kept in this browser only.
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

/** What was entered by hand so far (hand.js), until the guiding starts with it */
export const hand = () => read(LAST + '-hand') || {}, setHand = k => write(LAST + '-hand', k);

/** A link opened a cube in its own way: {was: the reader's own way, way: the link's}, until the reader chooses one or takes another cube */
export const link = () => read(LAST + '-link'), setLink = k => write(LAST + '-link', k);

const FEW = 5, passing = k => !k.name && !['photos', 'hand'].includes(k.from);      // ready cubes without a name: only the last few
/** Keeps the cube that is being solved: as the last one, and in the list. turn: only one more turn is made, so the list stays as it is (#223) */
export function save(k, turn = false) {
  k = { ...k, time: Date.now() }; write(LAST, k); if (turn) return;
  const all = list(), old = all.find(sameAs(k));
  let few = 0; write(LIST, [{ ...k, name: old?.name, n: old?.n || free(all) }, ...all.filter(x => x !== old)].filter(x => !passing(x) || ++few <= FEW));
}
const free = all => 1 + Math.max(0, ...all.map(x => x.n || 0));
/** The cube of the list that looks so at the start, or undefined. */
export const find = k => list().find(sameAs(k));
/** The number that a new cube gets: "Cube 3". */
export const number = () => free(list());
/** Gives a cube a name (none: it is "Cube n"). One that isn't in the list yet comes into it, not started. */
export function call(k, name) { const all = list(), old = all.find(sameAs(k)); write(LIST, old ? all.map(x => (x === old ? { ...x, name } : x)) : [...all, { ...k, name, n: free(all), time: k.time || Date.now() }]); }
export function remove(k) { const is = sameAs(k), l = last(); write(LIST, list().filter(x => !is(x))); if (l && is(l)) write(LAST, null); }
/** The colours of cube a were put right: it is b now, with the same name, not started. */
export function becomes(a, b) { const all = list(), old = all.find(sameAs(a)); if (old) write(LIST, all.filter(x => x === old || !sameAs(b)(x)).map(x => (x === old ? { ...x, colours: b.colours, tiles: b.tiles, at: 0, look: null } : x))); }
const listed = k => list().some(sameAs(k));
// before 2026-12-25 only the last cube was kept: it comes into the list too
{ const k = last(); if (k && !listed(k)) save(k); }
