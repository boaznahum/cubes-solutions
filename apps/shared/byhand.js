// Enter the cube by hand, colour by colour, without photos (#188). One side at a time, big, held as the picture beside it shows; tap a colour, then its squares.
// The app has an empty section for it and passes in:
//   colours: { Y: ['#ffd800', 'yellow'], ... }, many: how many fields each colour has on the whole cube, or { Y: 4, B: 6, ... }, where they differ (the 2x2x3)
//   sides: [{ cells: [[id, x, y, wide, high, shape], ...], how }], in the order in which they are entered. A cell stands as the reader sees it when the cube is held for this side, all from 0 to 1; shape: a CSS clip-path, only for a field that isn't a rectangle; together: ids that one tap fills (a long tile).
//     how: what to do with the whole cube to come here from the side before, one sentence.
//   given: { id: colour }, fields that nobody has to enter (the centres of a 3x3)
//   check(colours) -> { wrong: [ids], why }: at once after each tap, with empty fields too; an empty one is no fault. wrong and why are empty when all is well so far
//   draw(canvas, colours, side, wrong, turn): the picture of the cube, held for this side; turn: it is turned to here from the side before
//   T(text): how, why and the names of the colours in the reader's language; keep(state): keep it for a reload, state is plain JSON; done(colours, side): all is there and fits; leave(): back to where the reader came from
//   words, only where the fields aren't squares: { en: { first, more, ... }, he: { ... } }, what is other than in TEXT (#201)
//   A field that is more than one colour (the Redi Barrel: an edge place holds one of 12 pieces, a corner lies in one of 3 ways). Its value is any text that the app likes; all five may be left out:
//     put(id, picked, was) -> the new value, or null for empty: what a tap makes of the field; was: its value now, null when empty. Left out: the picked colour, and the same once more empties it
//     paint(id, value) -> an SVG as text: how the field looks, also an empty one (value null), here and in the small sides; '': as always, with the colour behind it
//     colourOf(value, id) -> the colour that it counts for under the colours, or null; named(id, value) -> its name for a screen reader, goes through T; no name: not a value, a kept one is thrown away
//     turns(id) -> true: a tap needs no picked colour (picked may be null in put), and a field of `given` can be tapped too: it begins with that value, and "empty" gives it back
// It returns { open(state) }: shows it, with what was kept, or empty.
import { PINK } from './marks.js';
const TEXT = {
  en: { title: 'Enter your cube', side: (n, all) => `Side ${n} of ${all}`, first: 'Tap a colour, then its squares.', more: n => (n === 1 ? '1 square to go.' : `${n} squares to go.`), good: 'All squares are there, and they fit.', pick: 'Tap a colour first.', as: 'Hold your cube as in the picture.', undo: 'Undo', back: 'Back', next: 'Next side', done: 'Done', clear: 'Empty all', left: n => `${n} to go`, over: n => `${n} too many`, empty: 'empty', square: (n, c) => `Square ${n}: ${c}`, small: (n, k, all) => `Side ${n}: ${k} of ${all} entered`, palette: 'The colours', picture: 'Your cube, held for this side', full: 'done' },
  he: { title: 'הזינו את הקובייה', side: (n, all) => `פאה ${n} מתוך ${all}`, first: 'לחצו על צבע, ואחר כך על המשבצות שלו.', more: n => (n === 1 ? 'נשארה משבצת אחת.' : `נשארו ${n} משבצות.`), good: 'כל המשבצות מלאות, והכול מתאים.', pick: 'קודם לחצו על צבע.', as: 'החזיקו את הקובייה כמו בתמונה.', undo: 'ביטול צעד', back: 'חזרה', next: 'הפאה הבאה', done: 'סיימתי', clear: 'לרוקן הכול', left: n => `נשארו ${n}`, over: n => `${n} יותר מדי`, empty: 'ריקה', square: (n, c) => `משבצת ${n}: ${c}`, small: (n, k, all) => `פאה ${n}: ${k} מתוך ${all} מלאות`, palette: 'הצבעים', picture: 'הקובייה שלכם, מוחזקת לפאה הזאת', full: 'מלא' },
};
const LOOKS = `.byhand h2 { border: 0; margin: .2rem 0 0; padding: 0; display: flex; justify-content: space-between; align-items: baseline; gap: .5rem; } .byhand h2 small { font-size: .95rem; font-weight: 400; color: var(--muted); white-space: nowrap; }
.byhand p { margin: .3rem 0; min-height: 2.7em; line-height: 1.35; } .byhand .now { display: flex; align-items: center; justify-content: center; gap: .6rem; } .byhand .face { position: relative; flex: none; width: min(54vw, 38svh, 250px); aspect-ratio: 1; direction: ltr; }
.byhand .face button { position: absolute; min-height: 0; padding: 0; border: 0; border-radius: 0; background: none; } .byhand .face i { position: absolute; inset: 2.5px; border: 2px dashed var(--muted); border-radius: 12%; background: var(--line); } .byhand .face .has i { border: 1.5px solid rgba(0,0,0,.45); } .byhand .face .wrong i { outline: 4px solid ${PINK}; outline-offset: -1px; } .byhand .face button:focus-visible { outline: 0; } .byhand .face button:focus-visible i { outline: 3px solid var(--accent); }
.byhand canvas { flex: 0 1 200px; min-width: 0; width: 36%; cursor: pointer; } .byhand .colours, .byhand .sides { display: grid; grid-template-columns: repeat(6, minmax(0, 46px)); justify-content: space-between; margin: .5rem auto 0; max-width: 400px; } .byhand .colours { grid-template-columns: repeat(var(--n), minmax(0, 46px)); }
.byhand .colours span { display: grid; justify-items: center; gap: .4rem; font-size: .85rem; line-height: 1.25; color: var(--muted); } .byhand .colours button { width: 100%; height: 46px; min-height: 0; padding: 0; border: 2px solid var(--line); } .byhand .colours [aria-pressed=true] { outline: 3px solid var(--accent); outline-offset: 2px; } .byhand .colours b { color: #c0261f; } @media (prefers-color-scheme: dark) { .byhand .colours b { color: #ff8b85; } }
.byhand .sides button { position: relative; width: 100%; aspect-ratio: 1; min-height: 0; padding: 0; direction: ltr; border-radius: 8px; } .byhand .sides button[aria-current] { outline: 3px solid var(--accent); outline-offset: 1px; } .byhand .sides i { position: absolute; border-radius: 12%; background: var(--line); } .byhand .sides i.has { box-shadow: 0 0 0 1px rgba(0,0,0,.3); } .byhand .sides i.wrong { outline: 2px solid ${PINK}; }
.byhand .face i.own { inset: 0; border: 0; background: none; } .byhand .sides i.own { background: none; box-shadow: none; } .byhand .own svg { display: block; width: 100%; height: 100%; }
.byhand .say.bad { color: #c0261f; font-weight: 600; } @media (prefers-color-scheme: dark) { .byhand .say.bad { color: #ff8b85; } } .byhand .row { margin: .4rem 0; gap: .4rem; } .byhand .row button { padding: .5rem .2rem; min-width: 0; } .byhand .row button:disabled:not(.go) { opacity: .45; } .byhand .empty { text-align: center; margin: 0; }
@media (max-height: 600px) { .byhand .face { width: min(50vw, 32svh); } .byhand p { margin: .1rem 0; } }
@media (max-height: 480px) and (min-width: 560px) { .byhand { display: grid; grid-template-columns: 1fr 1fr; column-gap: 1rem; } .byhand > * { grid-column: 2; } .byhand h2, .byhand .how, .byhand .now { grid-column: 1; } .byhand .now { grid-row: 3 / 7; } .byhand .face { width: min(26vw, 56svh); } .byhand .colours { grid-row: 1 / 3; } }`;
const make = (name, more = {}, ...inside) => { const e = Object.assign(document.createElement(name), more); e.append(...inside); return e; };

export function byHand({ section, colours, many, sides, given = {}, check, draw, T, keep, done, leave, words = {}, put: next = (id, picked, was) => (was === picked ? null : picked), paint: look = () => '', colourOf = v => v, named = (id, v) => colours[v]?.[1], turns = () => false }) {
  const root = document.documentElement, t = () => { const l = root.lang === 'he' ? 'he' : 'en'; return { ...TEXT[l], ...words[l] }; }, all = [...new Set(sides.flatMap(s => s.cells.map(c => c[0])))], count = Object.keys(colours).length;
  document.head.append(make('style', { textContent: LOOKS })); section.classList.add('byhand');
  let c = {}, side = 0, past = [], picked = null, turned = true, asked = false;      // past: what each tap changed, {id: what was there}; turned: come here from the side before; asked: a square was tapped before a colour
  const title = make('span'), where = make('small'), how = make('p', { className: 'how' }), face = make('div', { className: 'face' }), picture = make('canvas'), palette = make('div', { className: 'colours' }), say = make('p', { className: 'say' }), small = make('div', { className: 'sides' });
  const button = (onclick, className = '') => make('button', { type: 'button', onclick, className }), back = button(() => (side ? go(side - 1) : leave())), undo = button(() => { const p = past.pop(); for (const id in p.was) if (p.was[id]) c[id] = p.was[id]; else delete c[id]; side = p.side; turned = false; now(true); }), on = button(() => onward()), empty = button(() => { put(Object.fromEntries(all.filter(id => c[id] !== given[id]).map(id => [id, given[id] || null]))); side = 0; turned = true; now(true); }, 'link');
  back.dataset.do = 'back'; undo.dataset.do = 'undo'; on.dataset.do = 'on'; empty.dataset.do = 'empty'; palette.setAttribute('role', 'group'); palette.style.setProperty('--n', count); picture.setAttribute('role', 'img'); say.setAttribute('role', 'status');
  section.replaceChildren(make('h2', {}, title, where), how, make('div', { className: 'now' }, face, picture), palette, say, small, make('div', { className: 'row' }, back, undo, on), make('p', { className: 'empty' }, empty));
  const missing = () => all.filter(id => !c[id]), ready = () => !missing().length && !check(c).why;
  function put(change) { past.push({ side, was: Object.fromEntries(Object.keys(change).map(id => [id, c[id] || null])) }); if (past.length > 200) past.shift(); for (const id in change) if (change[id]) c[id] = change[id]; else delete c[id]; }
  function go(n) { turned = n === side + 1; side = n; now(true, turned); }
  /** On: the next side; on the last one the first with an empty square. All there and right: done. */
  function onward() {
    if (ready()) return done({ ...c }, side);
    if (side < sides.length - 1) return go(side + 1);
    const open = sides.findIndex(s => s.cells.some(([id]) => !c[id])); go(open < 0 ? 0 : open);
  }
  function tap(id, together) {
    if (given[id] && !turns(id)) return;
    if (!picked && !turns(id)) { asked = true; return now(); }
    const to = next(id, picked, c[id] || null) || given[id] || null; put(Object.fromEntries((together || [id]).map(i => [i, to]))); now(true);
  }
  /** How a field looks: the app's own picture, or its colour. */
  const fill = (i, id) => { const own = look(id, c[id] || null); if (own) { i.classList.add('own'); i.innerHTML = own; } else if (c[id]) i.style.background = colours[colourOf(c[id], id)][0]; return i; };
  function now(paint = false, turn = false) {
    const w = t(), { wrong, why } = check(c), s = sides[side], held = document.activeElement?.closest?.('.byhand [data-key]')?.dataset.key, left = missing().length, full = ready(), fresh = all.every(id => c[id] === given[id]);
    title.textContent = w.title; where.textContent = w.side(side + 1, sides.length); how.textContent = turned ? T(s.how) : w.as; picture.setAttribute('aria-label', w.picture);
    face.replaceChildren(...s.cells.map(([id, x, y, wide, high, shape, together], n) => { const b = button(() => tap(id, together), `${c[id] ? 'has' : ''} ${wrong.includes(id) ? 'wrong' : ''}`), i = make('i'); b.dataset.key = id; Object.assign(b.style, { left: x * 100 + '%', top: y * 100 + '%', width: wide * 100 + '%', height: high * 100 + '%', clipPath: shape || '' }); b.append(fill(i, id)); b.setAttribute('aria-label', w.square(n + 1, c[id] ? T(named(id, c[id])) : w.empty)); return b; }));
    palette.setAttribute('aria-label', w.palette);
    palette.replaceChildren(...Object.entries(colours).map(([k, [paintOf, name]]) => { const n = (many[k] ?? many) - all.filter(id => c[id] && colourOf(c[id], id) === k).length, b = button(() => { picked = k; asked = false; now(); }), e = make(n < 0 ? 'b' : 'span', { textContent: n > 0 ? n : n ? `+${-n}` : '✓' }); b.style.background = paintOf; b.dataset.key = 'colour' + k; b.setAttribute('aria-pressed', picked === k); b.setAttribute('aria-label', `${T(name)}, ${n > 0 ? w.left(n) : n ? w.over(-n) : w.full}`); return make('span', {}, b, e); }));
    say.textContent = why ? T(why) : asked ? w.pick : full ? w.good : fresh ? w.first : w.more(left); say.classList.toggle('bad', !!why);
    small.replaceChildren(...sides.map((o, n) => { const b = button(() => go(n)); b.dataset.key = 'side' + n; if (n === side) b.setAttribute('aria-current', 'true'); b.setAttribute('aria-label', w.small(n + 1, o.cells.filter(([id]) => c[id]).length, o.cells.length)); b.append(...o.cells.map(([id, x, y, wide, high, shape]) => { const i = make('i', { className: `${c[id] ? 'has' : ''} ${wrong.includes(id) ? 'wrong' : ''}` }); Object.assign(i.style, { left: 8 + x * 84 + 2 + '%', top: 8 + y * 84 + 2 + '%', width: wide * 84 - 4 + '%', height: high * 84 - 4 + '%', clipPath: shape || '' }); return fill(i, id); })); return b; }));
    back.textContent = w.back; undo.textContent = w.undo; undo.disabled = !past.length; on.textContent = full ? w.done : w.next; on.className = full || s.cells.every(([id]) => c[id]) ? 'go' : ''; empty.textContent = w.clear; empty.hidden = fresh;
    if (held) section.querySelector(`[data-key="${held}"]`)?.focus({ preventScroll: true });
    if (paint) { keep({ c: { ...c }, side, past, turned }); draw(picture, c, side, wrong, turn); }
  }
  picture.onclick = () => draw(picture, c, side, check(c).wrong, side > 0);      // once more: how to turn it
  const again = () => { if (section.offsetParent && !document.hidden) { now(); draw(picture, c, side, check(c).wrong, false); } };
  new MutationObserver(again).observe(root, { attributes: true, attributeFilter: ['lang'] }); for (const e of ['visibilitychange', 'picturelost']) document.addEventListener(e, again); for (const e of ['pageshow', 'resize']) addEventListener(e, again);
  return { open(kept) {
    const known = o => Object.fromEntries(Object.entries(o || {}).filter(([id, k]) => all.includes(id) && (k === null || named(id, k))));
    c = { ...Object.fromEntries(Object.entries(known(kept?.c)).filter(([, k]) => k)) }; for (const id in given) if (!c[id] || !turns(id)) c[id] = given[id]; side = sides[kept?.side] ? kept.side : 0; turned = kept?.turned ?? true; past = Array.isArray(kept?.past) ? kept.past.filter(p => p?.was && sides[p.side]).map(p => ({ side: p.side, was: known(p.was) })) : []; picked = null; asked = false; now(true);
  } };
}
