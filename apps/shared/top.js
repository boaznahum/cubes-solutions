// The links at the top of the guiding as icons, with a gear for the settings beside them (#275).
//   top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set })      after menu(...); what an app doesn't have is left out, settings: that of settings.js
// The buttons stay the app's own: their id, onclick and hidden. So do their words, in the language of the page: nobody sees them, but a screen reader says them, and a mouse that rests on the icon shows them.
const ICONS = {      // 24 x 24, lines as in menu.js
  lost: 'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M15.8 8.2l-2.2 5.4-5.4 2.2 2.2-5.4z',      // a compass
  again: 'M4 12a8 8 0 1 0 2.6-5.9M4 4v4.6h4.6', back: 'M19 12H5M11 6l-6 6 6 6', home: 'M4 11.5 12 4.5l8 7M6.2 10v9.5h4.3v-5h3v5h4.3V10',
};
const LOOKS = `
.t-icons:not([hidden]) { display: inline-flex; align-items: center; }
.t-icon.t-icon.t-icon.t-icon { position: relative; flex: none; box-sizing: border-box; width: 48px; height: 48px; min-height: 48px; margin: -2px 0; padding: 0; overflow: hidden; font-size: 0; text-decoration: none; }
.t-icon svg { position: absolute; inset: 0; margin: auto; width: 26px; height: 26px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; pointer-events: none; } .t-icon:focus-visible { outline-offset: -3px; } [dir=rtl] .t-icon[data-icon=back] svg { transform: scaleX(-1); }
@media (max-width: 374px) { .t-icon.t-icon.t-icon.t-icon { width: 42px; } }`;      // the name again and again: stronger than what an app says of its links
const SVG = 'http://www.w3.org/2000/svg';

export function top({ settings = null, ...links }) {
  const root = document.documentElement, style = document.createElement('style'); style.id = 'topCss'; style.textContent = LOOKS; document.head.append(style);
  /** Its icon after its words; again when the app writes new words into it, which throws the icon away. */
  const dress = (b, name, d) => {
    const s = document.createElementNS(SVG, 'svg'), p = document.createElementNS(SVG, 'path'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true'); p.setAttribute('d', d); s.append(p);
    b.classList.add('t-icon'); b.dataset.icon = name; const put = () => { if (!b.contains(s)) b.append(s); const words = b.textContent.trim(); if (b.title !== words) b.title = words; }; put(); new MutationObserver(put).observe(b, { childList: true, characterData: true, subtree: true });
  };
  const all = Object.entries(links).filter(([name, b]) => b && ICONS[name]); for (const [name, b] of all) dress(b, name, ICONS[name]);
  if (!all.length) return; const line = all[all.length - 1][1].parentElement; line.classList.add('t-icons'); if (!settings) return;
  const gear = document.createElement('button'), words = () => { gear.textContent = settings.name(root.lang === 'he'); }; gear.type = 'button'; gear.id = 'gearBtn'; gear.className = 'link'; words(); new MutationObserver(words).observe(root, { attributes: true, attributeFilter: ['lang'] });
  gear.onclick = () => { document.getElementById('menuBtn').click(); document.querySelector('#menu [data-part=settings]')?.click(); };      // the menu, with Settings open: one place for them, and the guiding waits as for the menu
  line.append(gear); dress(gear, 'settings', settings.gear);
}
