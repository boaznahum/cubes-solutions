// The Tutorial (#230) and the small buttons beside the cube (#267): the frame, without anything of this cube in it, so that other apps can have it too.
// The page "Tutorial": its lessons, and "Try it" beside a step; Back at the top. A lesson that opens in the middle of a step lies over that step: every way back leads to the same page and the same turn of it:
// "To your step" beside the cube, "Back" at the top (the app asks helping), Next on the last page, the phone's own Back. A reload: the address is still the step's, so the step comes back.
// The app gives:  T: its translation;  rows: [{ id, name, line, tries }]: the lessons, tries: 'Try it' opens this link;  ready(): is all loaded? else false;  screen(name), home(): the first screen;
//   play(id, alone): shows the lesson from its first page, alone: only this one;  hold(): stops the step and gives the function that shows it again as it was;  follow(link): opens a ready cube;  keep(): writes the address again.
// It gives:  helping: does a lesson lie over a step?;  help(id), leave();  beside([{ text, tap }]): the buttons beside the cube on this page;  box: their element, or null when there are none.
const LOOK = `#tutorial h2 { border: 0; margin: .3rem 0; padding: 0; } #tutorial .lessons { display: grid; gap: .45rem; margin: .6rem 0; } #tutorial .lessons > div { display: flex; gap: .45rem; } #tutorial .lessons button { min-height: 50px; padding: .35rem .8rem; }
#tutorial .lesson { flex: 1; min-width: 0; text-align: start; line-height: 1.25; } #tutorial .lesson b, #tutorial .lesson span { display: block; pointer-events: none; } #tutorial .lesson span { color: var(--muted); font-size: .9rem; } #tutorial .try { flex: none; color: var(--accent); }
#beside { position: absolute; bottom: 50px; inset-inline-end: 0; display: grid; gap: 4px; width: 64px; } #beside button { width: 64px; min-height: 46px; padding: 0 .1rem; font-size: .8rem; line-height: 1.1; color: var(--accent); }
@media (min-width: 560px) { #tutorial .lessons { grid-template-columns: 1fr 1fr; } }`;
export function tutorial({ T, rows, ready, screen, home, play, hold, follow, keep = () => {} }) {
  const el = (tag, cls, ...inside) => { const e = document.createElement(tag); if (cls) e.className = cls; e.append(...inside); return e; }, button = (text, cls, tap) => { const b = el('button', cls); b.type = 'button'; b.dataset.own = ''; b.dataset.says = text; b.textContent = T(text); b.onclick = tap; return b; };
  document.head.append(el('style', '', LOOK)); let back = null, ours = false, closing = false;      // back: shows the step again; ours: this lesson has its own step in the history
  const box = el('div'), h = el('h2'), list = el('div', 'lessons'), page = el('section', '', el('div', 'top', button('Back', '', home), h), list); page.id = 'tutorial'; page.hidden = true; box.id = 'beside'; box.hidden = true;
  h.dataset.own = ''; h.dataset.says = 'Tutorial'; document.querySelector('main').append(page); document.getElementById('cubebox').append(box);
  for (const { id, name, line, tries } of rows) {
    const b = button('', 'lesson', async () => { if (await ready()) play(id, false); }), put = (tag, text) => { const e = el(tag, '', T(text)); e.dataset.own = ''; e.dataset.says = text; b.append(e); }; delete b.dataset.says; b.dataset.lesson = id; put('b', name); if (line) put('span', line);
    const all = el('div', '', b); if (tries) { const t = button('Try it', 'try', () => follow(tries)); t.dataset.named = name; all.append(t); } list.append(all);
  }
  const say = () => { for (const e of [page, box]) e.querySelectorAll('[data-says]').forEach(x => { x.textContent = T(x.dataset.says); if (x.dataset.named) x.setAttribute('aria-label', `${T('Try it')}: ${T(x.dataset.named)}`); }); }; say();
  new MutationObserver(say).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  const leave = (gone = false) => { const show = back; if (!show) return; back = null; show(); if (ours) { ours = false; if (!gone) { closing = true; history.back(); } } };
  addEventListener('popstate', e => { if (closing) { closing = false; keep(); } else if (back && !e.state?.lesson) leave(true); });      // the list "Moves" over a lesson has its own; closing it leads back to ours
  return {
    get helping() { return !!back; }, get box() { return box.hidden ? null : box; }, leave: () => leave(),
    /** The reader goes somewhere else from a lesson: the step is kept where it was, and doesn't come back by itself. */
    drop() { back = null; ours = false; },
    async help(id) { if (back || !await ready()) return; back = hold(); play(id, true); try { history.pushState({ lesson: true }, '', location.href); ours = true; } catch { ours = false; } },
    /** True: other buttons than before. */
    beside(l) { const was = box.dataset.now || '', now = l.map(x => x.text).join('|'); if (was === now) return false; box.dataset.now = now; box.hidden = !l.length; box.replaceChildren(...l.map(({ text, tap }) => button(text, '', tap))); return true; },
  };
}
