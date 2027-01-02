// The barrel entered by hand (../../shared/byhand.js, #328): how the reader holds it for each of the four pages, what a tap makes of a place, how a place looks, and whether all there is so far can be a barrel (legal.js).
// The corners never change their places, so with the blue ones at the front left each corner's colour is known, and only the way it lies is open until it is tapped.
// A value: 'blue.up': a corner or an end edge, its colour and where its flat side looks, for the barrel as it is held on the first page; 'blue': a long edge.
import { Barrel, CORNERS, EDGES, PLACES, moved, words } from './barrel.js';
import { check as legal, lies, look, ways } from './legal.js';
import { LOOK } from './look.js';
import { field } from './shape.js';

export const COLOURS = Object.fromEntries(['blue', 'yellow', 'green', 'red'].map(k => [k, [LOOK.colours[k][1], k]]));
/** One long edge and two end edges of each colour; the corners are known. */
export const MANY = 3;
export const HOLD = ['', '', 'y2', 'y2 flip'], TURNS = [[], [], ['y2'], ['flip']];
const COLUMN = { FL: 'blue', BL: 'yellow', BR: 'green', FR: 'red' }, corner = id => id.length === 3, own = id => COLUMN[id.slice(1)];
const WAY = { up: [0, 1, 0], down: [0, -1, 0], front: [0, 0, 1], back: [0, 0, -1], left: [-1, 0, 0], right: [1, 0, 0] }, nameOf = v => Object.keys(WAY).find(k => WAY[k].every((x, i) => x === v[i]));
/** A direction after the whole barrel was turned. */
const turned = (way, hold) => words(hold).reduce((w, m) => { const [x, y, z] = WAY[w]; return nameOf(m === 'flip' ? [-x || 0, -y || 0, z] : [-x || 0, y, -z || 0]); }, way);
const seenAt = (id, side) => words(HOLD[side]).reduce(moved, id);

/** All that can lie in a place, in the order in which the taps bring it: first what belongs to such a place. */
export const values = id => (corner(id) ? ways(id, 'corner').map(w => own(id) + '.' + w) : ['blue', 'yellow', 'green', 'red'].flatMap(c => kinds(id, c)));
const kinds = (id, c) => { const end = ways(id, 'end edge').map(w => c + '.' + w); return 'UD'.includes(id[0]) ? [...end, c] : [c, ...end]; };
export const put = (id, picked, was) => { const l = corner(id) ? values(id) : kinds(id, was && was.split('.')[0] === picked ? picked : picked || was?.split('.')[0]); return l[l.indexOf(was) + 1] || null; };
export const turns = id => corner(id);
export const colourOf = (v, id) => (id[0] === ':' || corner(id) ? null : v.split('.')[0]);
/** For a screen reader, and '': not a value of this place. */
export function named(id, v) {
  if (id[0] === ':') return v; if (!values(id).includes(v)) return '';
  const [c, way] = v.split('.'); return way ? `${c} ${corner(id) ? 'corner' : 'end edge'}, flat side to the ${{ up: 'top', down: 'top' }[way] || turned(way, HOLD[id[0] === 'D' ? 3 : 'BL,BR'.includes(id) ? 2 : 0])}` : `${c} long edge`;
}

// ---- the four pages: the upper end, the two long places in front, the two at the back, the other end
const PAGE = [id => id[0] === 'U', id => id === 'FL' || id === 'FR', id => id === 'BL' || id === 'BR', id => id[0] === 'D'];
const HOW = ['Blue corners front left, red ones front right. Look down at the upper end.', 'Now look at the side in front of you: the two long places.', 'Turn the whole barrel halfway round: now the two long places at the back.', 'Turn the barrel over, sideways: the other end comes to the top. Look down at it.'];
const sideOf = id => PAGE.findIndex(f => f(id)), SMALLER = .485, spot = ([x, y]) => [.5 + x * SMALLER, .5 + y * SMALLER];
/** Above and below the long places the corners of their columns are drawn too: they say which is which. Nobody enters them. */
const MARKS = [1, 2].flatMap(side => ['L', 'R'].flatMap(x => ['U', 'D'].map(y => { const at = PLACES.find(p => p.length === 3 && p[0] === y && seenAt(p, side) === y + 'F' + x); return { id: ':' + at, side, x: x === 'L' ? .06 : .7, y: y === 'U' ? .08 : .72, colour: own(at) }; })));
export const GIVEN = Object.fromEntries(MARKS.map(m => [m.id, m.colour]));
const polygon = id => field(seenAt(id, sideOf(id))).map(spot), box = id => { const l = polygon(id), [x, y] = [0, 1].map(i => Math.min(...l.map(p => p[i]))), [r, b] = [0, 1].map(i => Math.max(...l.map(p => p[i]))); return [x, y, r - x, b - y]; };      // [left, top, wide, high]
export const SIDES = HOW.map((how, side) => ({ how, cells: [
  ...[...CORNERS, ...EDGES].filter(PAGE[side]).map(id => { const [l, t, w, h] = box(id); return [id, l, t, w, h, `polygon(${polygon(id).map(([x, y]) => `${((x - l) / w * 100).toFixed(1)}% ${((y - t) / h * 100).toFixed(1)}%`).join()})`]; }),
  ...MARKS.filter(m => m.side === side).map(m => [m.id, m.x, m.y, .24, .2]),
] }));
const path = l => 'M' + l.map(([x, y]) => `${(x * 200).toFixed(1)} ${(y * 200).toFixed(1)}`).join('L') + 'Z', mean = l => [0, 1].map(i => l.reduce((s, p) => s + p[i], 0) / l.length);
/** How a place looks: a piece in its colour; its flat side is light: the whole piece when it lies flat, else the part of it that looks there. Empty: dashed; a corner that isn't tapped yet: pale, with a question mark. */
export function paint(id, value) {
  if (id[0] === ':') return `<svg viewBox="0 0 100 60" preserveAspectRatio="none"><rect x="2" y="2" width="96" height="56" rx="12" fill="${LOOK.colours[value][1]}" stroke="#17171a" stroke-width="3"/></svg>`;
  const l = polygon(id), shape = path(l), side = sideOf(id), key = `cut${id}`, [cx, cy] = corner(id) ? [.5 + (seenAt(id, side).endsWith('R') ? .3 : -.3), .5 + (seenAt(id, side)[1] === 'F' ? .3 : -.3)] : mean(l), svg = inside => `<svg viewBox="${box(id).map(v => (v * 200).toFixed(1)).join(' ')}"><clipPath id="${key}"><path d="${shape}"/></clipPath>${inside}</svg>`;
  const line = (fill, more = '') => `<path d="${shape}" fill="${fill}" stroke="#17171a" stroke-width="3" ${more}/>`;
  if (!value) return corner(id) ? svg(line(LOOK.colours[own(id)][1], 'fill-opacity=".38"') + `<text x="${cx * 200}" y="${cy * 200 + 9}" text-anchor="middle" font-size="26" font-weight="700" font-family="system-ui, sans-serif" fill="currentColor">?</text>`) : svg(line('var(--line)', 'stroke-dasharray="6 5" stroke-opacity=".45"'));
  const [c, way] = value.split('.'), [light, deep] = LOOK.colours[c]; if (!way) return svg(line(deep) + `<path d="${shape}" transform="translate(${cx * 200} ${cy * 200}) scale(.45) translate(${-cx * 200} ${-cy * 200})" fill="#17171a" fill-opacity=".28"/>`);
  const to = turned(way, HOLD[side]), look = { left: [-1, 0], right: [1, 0], front: [0, 1], back: [0, -1] }[to];
  if (to === 'up') return svg(line(light));
  if (side === 1 || side === 2) return svg(line(deep) + `<rect x="${(to === 'front') === (seenAt(id, side) === 'FL') ? cx * 200 : 0}" y="0" width="${(to === 'front') === (seenAt(id, side) === 'FL') ? 200 : cx * 200}" height="200" fill="${light}" clip-path="url(#${key})"/>` + `<path d="${shape}" fill="none" stroke="#17171a" stroke-width="3"/>`);      // the flat side is one half of the long place
  // at an end: a light strip at the rim, where the flat side looks
  const rim = Array.from({ length: 13 }, (_, i) => { const a = (i / 12 - .5) * Math.PI / 2, [x, y] = look; return [x * Math.cos(a) - y * Math.sin(a), y * Math.cos(a) + x * Math.sin(a)]; }), strip = path([...rim.map(([x, y]) => spot([x * 1.02, y * 1.02])), ...[...rim].reverse().map(([x, y]) => spot([x * .8, y * .8]))]);
  return svg(line(deep) + `<path d="${strip}" fill="${light}" clip-path="url(#${key})"/><path d="${shape}" fill="none" stroke="#17171a" stroke-width="3"/>`);
}

/** The values as legal.js wants them: {place: what lies there}. */
const entered = c => Object.fromEntries(PLACES.filter(p => c[p]).map(p => { const [colour, way] = c[p].split('.'); return [p, { shape: corner(p) ? 'corner' : way ? 'end edge' : 'long edge', colour, flat: way || null }]; }));
export function check(c) { const r = legal(entered(c)); return { wrong: r.wrong, why: r.why }; }
/** The barrel, held as for this page; only when all is there and fits. */
export const barrelOf = (c, side) => legal(entered(c)).barrel?.copy().turn(HOLD[side]) || null;
/** The other way round: a whole barrel as if it had been entered. */
export function whole(barrel) {
  for (const over of ['', 'flip']) for (const y of ['', 'y', 'y2', 'yi']) { const b = barrel.copy().turn(`${over} ${y}`); if (b.colour('UFL') !== 'blue' || b.colour('UFR') !== 'red') continue; return Object.fromEntries(PLACES.map(p => { const l = look(b, p); return [p, l.flat ? `${l.colour}.${l.flat}` : l.colour]; })); }
}
/** What is there so far, to be drawn, held for this page; grey where nothing is entered. */
export function soFar(c, side) {
  const all = entered(c), entries = PLACES.map(p => {
    const found = all[p] && lies(p, all[p]), i = found ? PLACES.indexOf(found[0]) : PLACES.indexOf(p), b = new Barrel(); if (found) b.how[i] = found[1];
    b.turn(HOLD[side]); return { piece: PLACES[i], how: b.how[i], colour: found ? all[p].colour : 'grey', at: seenAt(p, side) };
  });
  return { entries, key: `${side}:${PLACES.map(p => c[p] || '-').join()}` };
}
export const marked = (wrong, side) => wrong.map(p => ({ at: seenAt(p, side), colour: 'orange' }));
/** In the address: a letter for each place. */
export const packed = (c, side) => PLACES.map(p => (c[p] ? 'abcdefghijkl'[values(p).indexOf(c[p])] : '-')).join('') + side;
export function unpacked(t) { const m = /^([a-l-]{20})([0-3])$/.exec(t || ''); return m && { c: Object.fromEntries(PLACES.map((p, i) => [p, values(p)['abcdefghijkl'.indexOf(m[1][i])]]).filter(([, v]) => v)), side: +m[2], turned: false }; }
const EN = { title: 'Enter your barrel', side: (n, all) => `Page ${n} of ${all}`, first: 'Corner: tap until it fits. Edge: tap its colour, then its place; again to turn it. Light: the flat side.', more: n => (n === 1 ? '1 piece to go.' : `${n} pieces to go.`), good: 'All pieces are there, and they fit.', as: 'Hold your barrel as in the picture.', next: 'Next page', square: (n, c) => `Place ${n}: ${c}`, small: (n, k, all) => `Page ${n}: ${k} of ${all} entered`, picture: 'Your barrel, held for this page' };
const HE = { title: 'הזינו את החבית', side: (n, all) => `עמוד ${n} מתוך ${all}`, first: 'פינה: לחצו עד שהיא מתאימה. צלע: לחצו על הצבע, ואז על המקום; עוד לחיצה מסובבת אותה. הצד הבהיר הוא השטוח.', more: n => (n === 1 ? 'נשאר חלק אחד.' : `נשארו ${n} חלקים.`), good: 'כל החלקים נמצאים, והכול מתאים.', as: 'החזיקו את החבית כמו בתמונה.', next: 'העמוד הבא', square: (n, c) => `מקום ${n}: ${c}`, small: (n, k, all) => `עמוד ${n}: ${k} מתוך ${all} מלאים`, picture: 'החבית שלכם, מוחזקת לעמוד הזה' };
export const WORDS = { en: EN, he: HE };
