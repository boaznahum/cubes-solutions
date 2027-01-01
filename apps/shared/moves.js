// "Moves" (#257): a button beside the cube in the guiding. It opens a page with every move of the method as a small picture with its letter, over everything; the step waits below it and is there again as it was. Every way back closes it: "Back" at the top, the large button below, a tap on a picture, the phone's own Back (Boaz, 2026-12-31: "pressing moves no way back to the step I was").
// The app gives:  moves: its letters, each once;  small(canvas, cube, move): draws one (its src/moves.js);  cube(): the cube of this page;  bar: bar.js, which holds the guiding;  keep(): writes the address again;  name(move): what stands at the picture, if not the letter itself;  note: [English, Hebrew], in place of the sentence here.
// Nothing in index.html: the button goes in #cubebox, the page at the end of <body>. The words and the looks are here.
const WORDS = {
  en: { button: 'Moves', title: 'The moves', back: 'Back', done: 'Back to your step', note: "A letter alone: clockwise, as you look at that side. With ' the other way, with 2 twice." },
  he: { button: 'סיבובים', title: 'הסיבובים', back: 'חזרה', done: 'חזרה לשלב שלכם', note: "אות לבד: עם כיוון השעון, כשמסתכלים על הצד הזה. עם ' בכיוון ההפוך, עם 2 פעמיים." },
};
const LOOK = `#cubebox { position: relative; } #movesBtn { position: absolute; bottom: 0; inset-inline-end: 0; width: 64px; height: 46px; min-height: 0; padding: 0; font-size: .8rem; line-height: 1.1; color: var(--accent); }
#moves { position: fixed; inset: 0; z-index: 30; box-sizing: border-box; display: flex; flex-direction: column; max-width: 900px; margin: 0 auto; padding: .4rem 1rem calc(.6rem + env(safe-area-inset-bottom)); background: var(--bg); box-shadow: 0 0 0 100vmax var(--bg); } #moves[hidden] { display: none; }
#moves .head { flex: none; display: flex; align-items: center; gap: .8rem; } #moves .head button { flex: none; min-height: 44px; padding: .4rem 1rem; } #moves h2 { border: 0; margin: 0; padding: 0; font-size: 1.25rem; } #moves p { flex: none; margin: .4rem 0; font-size: .92rem; line-height: 1.35; color: var(--muted); }
#moves .all { flex: 1 1 0; min-height: 0; overflow: hidden auto; display: grid; grid-template-columns: repeat(var(--n), minmax(0, 1fr)); grid-auto-rows: minmax(0, 1fr); gap: .3rem; direction: ltr; } #moves figure { margin: 0; min-width: 0; min-height: 0; position: relative; container-type: size; display: grid; place-items: center; cursor: pointer; }
#moves figcaption { position: absolute; top: 0; left: .1rem; margin: 0; font: 700 1.25rem/1 ui-monospace, Menlo, monospace; color: var(--fg); } #moves figcaption.words { font: 600 .82rem/1.2 system-ui, sans-serif; } #moves canvas { display: block; width: min(100cqw, 82cqh); align-self: end; }
#moves .done { flex: none; width: 100%; min-height: 52px; margin-top: .5rem; }
@media (max-height: 480px) { #moves .done { display: none; } #moves p { margin: .2rem 0; font-size: .85rem; } }`;      // on its side: "Back" at the top is enough, and the pictures need the room

const SMALLEST = 78;

export function list({ moves, small, cube, bar, keep = () => {}, name = m => m, note = null }) {
  const el = (tag, cls, ...inside) => { const e = document.createElement(tag); if (cls) e.className = cls; e.append(...inside); return e; }, looks = el('style', '', LOOK); document.head.append(looks);
  const words = () => WORDS[document.documentElement.lang] || WORDS.en, open = el('button'), back = el('button'), done = el('button', 'done go'), title = el('h2'), says = el('p'), all = el('div', 'all'), page = el('section', '', el('div', 'head', back, title), says, all, done);
  open.id = 'movesBtn'; page.id = 'moves'; page.hidden = true; page.setAttribute('role', 'dialog'); page.setAttribute('aria-modal', 'true'); back.id = 'movesBack'; done.id = 'movesDone'; [open, back, done].forEach(b => { b.type = 'button'; b.dataset.own = ''; });
  document.getElementById('cubebox').append(open); document.body.append(page); let ours = false, closing = false;      // closing: the step back in the history is this page's own
  const say = () => { const w = words(); open.textContent = w.button; back.textContent = w.back; done.textContent = w.done; title.textContent = w.title; says.textContent = note ? note[document.documentElement.lang === 'he' ? 1 : 0] : w.note; page.setAttribute('aria-label', w.title); }; say();
  new MutationObserver(say).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  /** As many in a row as makes the pictures largest. Too many moves for one screen: the list moves, and the buttons stay. */
  const fit = () => { const { width: w, height: h } = all.getBoundingClientRect(), n = moves.length, size = k => Math.min(w / k, h / Math.ceil(n / k) * .82); let best = 1; for (let k = 2; k <= n; k++) if (size(k) > size(best)) best = k; const long = size(best) < SMALLEST; if (long) best = Math.max(1, Math.floor(w / SMALLEST)); all.style.setProperty('--n', best); all.style.gridAutoRows = long ? `${w / best * 1.15}px` : ''; };
  const draw = () => { fit(); const c = cube(); all.querySelectorAll('canvas').forEach((e, i) => small(e, c, moves[i])); };
  const shut = () => { if (page.hidden) return; page.hidden = true; all.replaceChildren(); document.documentElement.style.overflow = ''; bar.menu(false); open.focus({ preventScroll: true }); };
  const close = () => { shut(); if (ours) { ours = false; closing = true; history.back(); } };
  open.onclick = () => {
    bar.menu(true); page.hidden = false; document.documentElement.style.overflow = 'hidden'; say();
    all.replaceChildren(...moves.map(m => { const t = name(m), c = el('figcaption', t.length > 3 ? 'words' : '', t), f = el('figure', '', c, el('canvas')); f.onclick = close; return f; })); draw(); back.focus({ preventScroll: true });
    try { history.pushState({ moves: true }, ''); ours = true; } catch { ours = false; }
  };
  back.onclick = done.onclick = close; page.onkeydown = e => { if (e.key === 'Escape') close(); };
  addEventListener('resize', () => { if (!page.hidden) draw(); });
  addEventListener('popstate', () => { const own = closing || !page.hidden; closing = false; if (!page.hidden) { ours = false; shut(); } if (own && !document.getElementById('guide').hidden) keep(); });      // another popstate is a link into the app (link.js): its address must stay as it is
}
