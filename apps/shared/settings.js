// What the reader can turn on and off (#272): the line "Settings", with a gear, in the menu (menu.js). Kept on the phone, for each app on its own. An app with nothing to set has no such line.
//   const set = settings(KEEP, { signs: true }, name => ...)      the switches of this app, each with what it is at first; the function is called when one was changed
//   set.now.signs      on or off;      menu({ ..., settings: set })
//   set.sees(sides)    the hidden faces that this page draws ('LBD', 'B', ...): '' while the reader has the switch "shadows" off (#334). Every place that says which ones are drawn in the guiding asks it
// A switch can have a list of choices under it, while it is on: { sound: clicks() } of click.js (#274). It gives list: [{ id, en, he }], first: an id, and choose(id or null, tap): at the start, and at each change.
const TEXT = {
  signs: { en: 'Signs on the pieces', he: 'סימנים על החלקים' },      // the tick, the cross and the lock of signs.js (#266)
  shadows: { en: 'Hidden faces', he: 'הפאות הנסתרות' },      // the shadow faces, which float beside the puzzle (#334)
  sound: { en: 'Turn sound', he: 'צליל סיבוב' },      // the tick of click.js (#274)
};
const GEAR = 'M12 8.6a3.4 3.4 0 1 1 0 6.8 3.4 3.4 0 0 1 0-6.8M10.3 2.8h3.4l.5 2.6 1.9 1.1 2.5-.9 1.7 2.9-2 1.8v2.2l2 1.8-1.7 2.9-2.5-.9-1.9 1.1-.5 2.6h-3.4l-.5-2.6-1.9-1.1-2.5.9-1.7-2.9 2-1.8v-2.2l-2-1.8 1.7-2.9 2.5.9 1.9-1.1z';
const LOOKS = `
#menu .m-set { padding: 0; } #menu .m-switch { box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; gap: 12px; width: 100%; min-height: 48px; margin: 0; padding: 0 16px; border: 0; border-radius: 0; background: none; color: var(--fg); font: inherit; text-align: start; cursor: pointer; } #menu .m-switch:focus-visible { outline-offset: -3px; }
#menu .m-switch i { flex: none; box-sizing: border-box; width: 46px; height: 28px; padding: 3px; border-radius: 14px; background: var(--muted); transition: background .15s; } #menu .m-switch i::after { content: ""; display: block; width: 22px; height: 22px; border-radius: 50%; background: #fff; transition: margin .15s; }
#menu .m-switch[aria-checked=true] i { background: #14833b; } #menu .m-switch[aria-checked=true] i::after { margin-inline-start: 18px; }
#menu .m-list { padding-bottom: 6px; } #menu .m-list[hidden] { display: none; } #menu .m-choice { box-sizing: border-box; display: flex; align-items: center; gap: 12px; width: 100%; min-height: 48px; margin: 0; padding: 0 28px; border: 0; border-radius: 0; background: none; color: var(--fg); font: inherit; text-align: start; cursor: pointer; } #menu .m-choice:focus-visible { outline-offset: -3px; }
#menu .m-choice i { flex: none; box-sizing: border-box; width: 22px; height: 22px; border: 2px solid var(--muted); border-radius: 50%; } #menu .m-choice[aria-checked=true] { font-weight: 600; } #menu .m-choice[aria-checked=true] i { border: 7px solid #14833b; }
@media (max-width: 374px) { #menu .m-switch { padding-inline: 12px; } } @media (prefers-reduced-motion: reduce) { #menu .m-switch i, #menu .m-switch i::after { transition: none; } } @media (forced-colors: active) { #menu .m-switch i { border: 1px solid; } }`;

export function settings(key, first, changed = () => {}) {
  const at = name => `${key}-set-${name}`, now = {}, chosen = {}, lists = {};      // now: on or off;  chosen: the choice in the list of a switch, also while it is off
  const read = name => { try { return localStorage.getItem(at(name)); } catch { return null; } };      // this browser keeps nothing: as at first
  const keep = (name, value) => { try { localStorage.setItem(at(name), value); } catch { /* until the page is closed */ } };
  for (const name in first) {
    const was = read(name), more = typeof first[name] === 'object' ? first[name] : null; now[name] = was === 'on' || was === 'off' ? was === 'on' : !!first[name];
    if (more) { lists[name] = more; const id = read(`${name}-choice`); chosen[name] = more.list.some(x => x.id === id) ? id : more.first; more.choose(now[name] ? chosen[name] : null); }
  }
  const turn = (name, on) => { now[name] = on; keep(name, on ? 'on' : 'off'); lists[name]?.choose(on ? chosen[name] : null, on); changed(name); };
  const choose = (name, id) => { chosen[name] = id; keep(`${name}-choice`, id); lists[name].choose(id, true); changed(name); };
  const make = (cls, role, words) => { const b = document.createElement('button'), text = document.createElement('span'); b.type = 'button'; b.className = cls; b.setAttribute('role', role); text.textContent = words; return [b, text, document.createElement('i')]; };
  /** The choices under a switch: a tap chooses. Each is reached with Tab: the open menu keeps the arrow keys from the guiding, and from here. */
  const choices = (name, he) => {
    const box = document.createElement('div'), all = lists[name].list.map(x => { const [b, text, mark] = make('m-choice', 'radio', x[he ? 'he' : 'en']); b.dataset.choice = x.id; b.append(mark, text); b.onclick = () => { choose(name, x.id); show(); }; return b; });
    const show = () => all.forEach(b => { const is = b.dataset.choice === chosen[name]; b.setAttribute('aria-checked', String(is)); });
    box.className = 'm-list'; box.dataset.list = name; box.setAttribute('role', 'radiogroup'); box.setAttribute('aria-label', TEXT[name][he ? 'he' : 'en']); box.hidden = !now[name]; box.append(...all); show();
    return box;
  };
  /** The switches, for the open menu, each with its list. */
  const rows = he => Object.keys(first).flatMap(name => {
    const [b, words, knob] = make('m-switch', 'switch', TEXT[name][he ? 'he' : 'en']), list = lists[name] ? choices(name, he) : null; b.dataset.set = name; b.setAttribute('aria-checked', String(now[name])); b.append(words, knob);
    b.onclick = () => { turn(name, !now[name]); b.setAttribute('aria-checked', String(now[name])); if (list) list.hidden = !now[name]; }; return list ? [b, list] : [b];
  });
  return { now, chosen, rows, sees: sides => (now.shadows === false ? '' : sides), name: he => (he ? 'הגדרות' : 'Settings'), gear: GEAR, looks: LOOKS };
}
