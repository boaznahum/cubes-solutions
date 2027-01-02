// The menu at the start of the first line: the guide, all apps (the page apps/, #159), the release notes, about (#141). It looks like the picture that Boaz chose (tools/cube-infra/menu_preview.cjs).
// Its words, looks and what it does are here; what belongs to one app comes in: menu({ version, guide, code, does: { en, he }, notes: [[version, English, Hebrew], newest first], photos, hold }).
// photos: false: the app takes no photos, so "About" doesn't speak of them (#180).
// hold(true): it opens, the guiding waits as with Pause; hold(false): it is closed, the guiding goes on where it was, if it was going on before; hold(false, true): the reader left for the guide or the page with all apps: it stays on Pause, because Safari may keep this page and show it again. The phone's Back closes it. The language is the one of <html lang>.
// settings: what settings() of settings.js gives: then the menu has the line "Settings", with a gear (#272).
// help: true, or the app's own part (help.js): the "?" beside the menu, "How to use the app" (#226). It opens in the same panel. Without it there is no "?". thing: what the reader holds, when it isn't a cube (thing.js). voice: false: an app that doesn't speak yet, the help says nothing of a voice.
import { HELP_LOOKS, closes, help as helpText, name as helpName } from './help.js';

const TEXT = {
  en: { menu: 'Menu', close: 'Close the menu', guide: 'The guide', apps: 'All apps', notes: 'Release notes', about: 'About', now: 'Current version', safe: 'Free, nothing to install, no sign-up.', photos: 'Your photos never leave your phone.', code: 'Its code, open to everyone', made: 'Made by Boaz Nahum and Claude', ask: 'Comments, fixes or ideas to make this better? Write to me: ' },
  he: { menu: 'תפריט', close: 'סגירת התפריט', guide: 'המדריך', apps: 'כל האפליקציות', notes: 'מה חדש', about: 'על האפליקציה', now: 'הגרסה הנוכחית', safe: 'בחינם, בלי התקנה ובלי הרשמה.', photos: 'התמונות לא יוצאות מהטלפון.', code: 'הקוד, פתוח לכולם', made: 'נוצר על ידי בועז נחום ו-\u2066Claude\u2069', ask: 'הערות, תיקונים או רעיונות לשיפור? כתבו לי: ' },
};
// The looks come with the code: an older page of the browser's store still gets them (#45). Only the closed button stands in the page's own looks too, so that nothing jumps at the start (test/menu.cjs compares them).
const LOOKS = `
#menuBtn { width: 44px; height: 44px; min-height: 48px; margin: -.5rem 0; margin-inline-start: -10px; padding: 0; border: 0; border-radius: 10px; background: none; color: var(--accent); display: inline-grid; place-items: center; vertical-align: middle; cursor: pointer; }
.home { display: inline-flex; align-items: center; position: relative; } #version { margin-inline-start: 0 !important; }
#menuShade { position: fixed; inset: 0; z-index: 19; background: #0005; } .home.open { z-index: 21; } .open #menuBtn { background: var(--card); width: 36px; height: 36px; margin-block: -.25rem; margin-inline: -6px 4px; }
#menu { position: absolute; z-index: 20; inset-inline: 12px; top: 50px; max-width: 420px; max-height: calc(100vh - 62px); max-height: calc(100svh - 62px); overflow: hidden auto; overscroll-behavior: contain; display: flex; flex-direction: column; background: var(--card); color: var(--fg); border: 1px solid var(--line); border-radius: 14px; box-shadow: 0 10px 34px #0006; font-size: 1rem; }
#menu .m-row { box-sizing: content-box; display: flex; flex: none; align-items: center; gap: 12px; min-height: 50px; margin: 0; padding: 0 16px; border: 0; border-radius: 0; background: none; font: inherit; font-weight: 600; text-align: start; color: var(--fg); text-decoration: none; cursor: pointer; } #menu .m-row ~ .m-row { border-top: 1px solid var(--line); } #menu .m-row:focus-visible { outline-offset: -3px; }
#menu .m-row svg:first-child { color: var(--accent); flex: none; } #menu .m-row .m-end { margin-inline-start: auto; color: var(--muted); } [dir=rtl] #menu .m-go { transform: scaleX(-1); }
#menu .m-in { flex: none; padding: 0 16px 14px; } #menu .now { color: var(--muted); font-size: .9rem; margin: 0 0 6px; } #menu ul { list-style: none; margin: 0; padding: 0; } #menu li { display: flex; gap: 10px; margin: 0; line-height: 1.75; } #menu li b { flex: none; width: 2.1em; color: var(--muted); font-weight: 600; } #menu li:first-child, #menu li:first-child b { font-weight: 700; color: var(--fg); }
#menu .m-in p { margin: 0 0 8px; line-height: 1.45; } #menu .m-in p:last-child { margin: 0; } #menu .made { font-weight: 600; } #menu .ask a { display: inline-block; }
@media (max-width: 374px) { #menu { inset-inline: 6px; } #menu .m-row, #menu .m-in { padding-inline: 12px; } #menu li { gap: 6px; font-size: .95rem; } #menu .m-row { min-height: 46px; } }`;
const MAIL = 'boaznahumcubes@gmail.com';      // as tools/contact.py, which checks it (HOW-TO-MAKE-A-GUIDE.md)
const SVG = 'http://www.w3.org/2000/svg', BARS = 'M4 7h16M4 12h16M4 17h16', CROSS = 'M6 6l12 12M18 6L6 18', DOWN = 'M6 9l6 6 6-6', UP = 'M6 15l6-6 6 6';
const APPS = 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z', BOOK = 'M4 5a2 2 0 0 1 2-2h13v15H6a2 2 0 0 0-2 2zM4 20a2 2 0 0 0 2 1h13', STAR = 'M12 3l2.6 5.8 6.2.7-4.6 4.2 1.3 6.2L12 16.7l-5.5 3.2 1.3-6.2L3.2 9.5l6.2-.7z', INFO = 'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M12 11v5M12 7.5v.1';
const make = (name, more = {}, ...inside) => { const e = document.createElement(name); for (const [k, v] of Object.entries(more)) k === 'class' ? (e.className = v) : k in e ? (e[k] = v) : e.setAttribute(k, v); e.append(...inside); return e; };
const icon = (d, name = '') => { const s = document.createElementNS(SVG, 'svg'), p = document.createElementNS(SVG, 'path'); for (const [k, v] of Object.entries({ class: name, width: 22, height: 22, viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'aria-hidden': 'true' })) s.setAttribute(k, v); p.setAttribute('d', d); s.append(p); return s; };

export function menu({ version, guide, code, does, notes, photos = true, help = null, thing, voice = true, settings = null, hold = () => {} }) {
  const root = document.documentElement, home = document.querySelector('.home'), t = () => TEXT[root.lang === 'he' ? 'he' : 'en'];
  document.head.append(make('style', { id: 'menuCss', textContent: LOOKS + (help ? HELP_LOOKS : '') + (settings ? settings.looks : '') }));
  let button = document.getElementById('menuBtn'); if (!button) { button = make('button', { id: 'menuBtn', type: 'button' }); const link = home.querySelector('a'); link ? link.replaceWith(button) : home.prepend(button); }      // a page from before the menu
  let asks = null; if (help) { asks = document.getElementById('helpBtn'); if (!asks) { asks = make('button', { id: 'helpBtn', type: 'button' }); button.after(asks); } }
  let helps = false;      // the panel shows the help, not the menu
  let part = '', panel = null, shade = null, ours = false, leaving = false;      // part: what is unfolded; ours: Back has an entry of its own for the open menu; leaving: on the way back from it
  const label = () => { button.setAttribute('aria-label', panel ? t().close : t().menu); button.setAttribute('aria-expanded', String(!!panel)); button.replaceChildren(icon(panel ? CROSS : BARS)); button.classList.toggle('on', !!panel && !helps);
    if (asks) { const on = !!panel && helps; asks.setAttribute('aria-label', on ? closes() : helpName()); asks.setAttribute('aria-expanded', String(on)); asks.replaceChildren(make('i', {}, on ? icon(CROSS) : '?')); asks.classList.toggle('on', on); } };
  const fill = () => {
    if (helps) { panel.replaceChildren(helpText(Array.isArray(help) ? help : [], thing, voice)); return; }
    const w = t(), he = w === TEXT.he, fold = (name, d) => make('button', { class: 'm-row', type: 'button', 'aria-expanded': String(part === name), onclick: () => { part = part === name ? '' : name; fill(); panel.querySelector(`[data-part=${name}]`).focus(); }, 'data-part': name }, icon(d), make('span', {}, name === 'settings' ? settings.name(he) : w[name]), icon(part === name ? UP : DOWN, 'm-end'));
    const go = e => { if (e.ctrlKey || e.metaKey || e.shiftKey || e.button) return; e.preventDefault(); const own = ours; ours = false; close(true); if (own) location.replace(e.currentTarget.href); else location.assign(e.currentTarget.href); };      // in place of the menu's entry: Back from there opens the app, not its menu
    const link = (name, d, href) => make('a', { class: 'm-row', href, onclick: go }, icon(d), make('span', {}, w[name]), icon('M9 6l6 6-6 6', 'm-end m-go'));
    panel.replaceChildren(link('guide', BOOK, guide), link('apps', APPS, '../'),
      ...(settings ? [fold('settings', settings.gear), ...(part === 'settings' ? [make('div', { class: 'm-in m-set' }, ...settings.rows(he))] : [])] : []),
      fold('notes', STAR), ...(part === 'notes' ? [make('div', { class: 'm-in' }, make('p', { class: 'now' }, w.now + ': ', make('bdi', {}, version)), make('ul', {}, ...notes.map(n => make('li', {}, make('b', {}, n[0]), make('span', {}, n[he ? 2 : 1])))))] : []),
      fold('about', INFO), ...(part === 'about' ? [make('div', { class: 'm-in' }, make('p', { class: 'made' }, w.made), make('p', {}, does[he ? 'he' : 'en']), make('p', {}, photos ? `${w.safe} ${w.photos}` : w.safe), make('p', {}, make('a', { href: code }, w.code)), make('p', { class: 'ask' }, w.ask, make('a', { href: 'mailto:' + MAIL, dir: 'ltr' }, MAIL)))] : []));
  };
  const open = (which = false) => {
    if (panel) return; part = ''; helps = which; shade = make('div', { id: 'menuShade', onclick: leave }); panel = make('div', { id: 'menu' }); fill(); document.body.append(shade, panel); home.classList.add('open'); label(); hold(true);
    try { history.pushState({ menu: true }, ''); ours = true; } catch { ours = false; }
  };
  const close = left => { if (!panel) return; const inside = panel.contains(document.activeElement); panel.remove(); shade.remove(); panel = shade = null; home.classList.remove('open'); label(); if (inside) (helps ? asks : button).focus(); hold(false, !!left); };
  /** Closed by hand: its entry goes too, so the next Back does what it did before. */
  const leave = () => { close(); if (ours) { ours = false; leaving = true; history.back(); } };
  button.onclick = () => { if (leaving) return; panel ? leave() : open(); }; if (asks) asks.onclick = () => { if (leaving) return; panel ? leave() : open(true); };
  addEventListener('popstate', () => { leaving = ours = false; close(); });
  addEventListener('keydown', e => { if (!panel) return; e.stopPropagation(); if (e.key === 'Escape') { e.preventDefault(); leave(); } }, true);      // the keys of the guiding wait while it is open
  new MutationObserver(() => { label(); if (panel) fill(); }).observe(root, { attributes: true, attributeFilter: ['lang'] }); label();
}
