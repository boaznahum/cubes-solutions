// What the reader can turn on and off (#272): the line "Settings", with a gear, in the menu (menu.js). Kept on the phone, for each app on its own. An app with nothing to set has no such line.
//   const set = settings(KEEP, { signs: true }, name => ...)      the switches of this app, each with what it is at first; the function is called when one was changed
//   set.now.signs      on or off;      menu({ ..., settings: set })
const TEXT = {
  signs: { en: 'Signs on the pieces', he: 'סימנים על החלקים' },      // the tick, the cross and the lock of signs.js (#266)
};
const GEAR = 'M12 8.6a3.4 3.4 0 1 1 0 6.8 3.4 3.4 0 0 1 0-6.8M10.3 2.8h3.4l.5 2.6 1.9 1.1 2.5-.9 1.7 2.9-2 1.8v2.2l2 1.8-1.7 2.9-2.5-.9-1.9 1.1-.5 2.6h-3.4l-.5-2.6-1.9-1.1-2.5.9-1.7-2.9 2-1.8v-2.2l-2-1.8 1.7-2.9 2.5.9 1.9-1.1z';
const LOOKS = `
#menu .m-set { padding: 0; } #menu .m-switch { box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; gap: 12px; width: 100%; min-height: 48px; margin: 0; padding: 0 16px; border: 0; border-radius: 0; background: none; color: var(--fg); font: inherit; text-align: start; cursor: pointer; } #menu .m-switch:focus-visible { outline-offset: -3px; }
#menu .m-switch i { flex: none; box-sizing: border-box; width: 46px; height: 28px; padding: 3px; border-radius: 14px; background: var(--muted); transition: background .15s; } #menu .m-switch i::after { content: ""; display: block; width: 22px; height: 22px; border-radius: 50%; background: #fff; transition: margin .15s; }
#menu .m-switch[aria-checked=true] i { background: #14833b; } #menu .m-switch[aria-checked=true] i::after { margin-inline-start: 18px; }
@media (max-width: 374px) { #menu .m-switch { padding-inline: 12px; } } @media (prefers-reduced-motion: reduce) { #menu .m-switch i, #menu .m-switch i::after { transition: none; } } @media (forced-colors: active) { #menu .m-switch i { border: 1px solid; } }`;

export function settings(key, first, changed = () => {}) {
  const at = name => `${key}-set-${name}`, now = { ...first };
  for (const name in first) { let was = null; try { was = localStorage.getItem(at(name)); } catch { /* this browser keeps nothing: as at first */ } if (was === 'on' || was === 'off') now[name] = was === 'on'; }
  const turn = (name, on) => { now[name] = on; try { localStorage.setItem(at(name), on ? 'on' : 'off'); } catch { /* until the page is closed */ } changed(name); };
  /** The switches, for the open menu. */
  const rows = he => Object.keys(first).map(name => {
    const b = document.createElement('button'), words = document.createElement('span'); b.type = 'button'; b.className = 'm-switch'; b.dataset.set = name; b.setAttribute('role', 'switch'); b.setAttribute('aria-checked', String(now[name])); words.textContent = TEXT[name][he ? 'he' : 'en'];
    b.append(words, document.createElement('i')); b.onclick = () => { turn(name, !now[name]); b.setAttribute('aria-checked', String(now[name])); }; return b;
  });
  return { now, rows, name: he => (he ? 'הגדרות' : 'Settings'), gear: GEAR, looks: LOOKS };
}
