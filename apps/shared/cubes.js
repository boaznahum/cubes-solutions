// "My cubes" (#20, #43, #46): what the browser keeps of the cubes that were begun, and the page with the list: a row for each, a pencil for its name, a trash.
// Two parts, and an app can take the page alone:
//   store(...)    what is kept: the last cube, the last five without a name (another cube must not wipe one out), and those with a name.
//   myCubes(...)  the page #library of the app, with #mineList, #mineNone (the list is empty), #mineHow, #mineLost (this browser keeps nothing). Its looks (.pick, .own, .naming) and Back are the app's.
const TRASH = 'M4 7h16M9 7V4h6v3M6.5 7l1 13h9l1-13M10.2 11v5.5M13.8 11v5.5', PENCIL = 'M4 20l1-4.5L16.5 4a2.1 2.1 0 0 1 3 3L8.5 19zM14.5 6l3.5 3.5', FEW = 5;
const make = (name, more = {}, ...inside) => { const e = Object.assign(document.createElement(name), more); e.append(...inside); return e; };

/** A short word for a long text, always the same one. */
export const sum = t => { let h = 0; for (const c of t) h = h * 31 + c.charCodeAt(0) | 0; return (h >>> 0).toString(36); };
/** The page's address carries the cube too (after #: it is never sent anywhere), so that a reload goes on with it, also where the browser keeps nothing. */
export const address = t => { try { window.history.replaceState(null, '', location.pathname + location.search + (t && '#' + t)); } catch { /* not allowed here */ } };
/** A button that is only a symbol; name: what it says to who can't see it. */
export function symbol(path, name, onclick) { const b = make('button', { className: 'link', title: name, onclick }); b.setAttribute('aria-label', name); b.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${path}"/></svg>`; return b; }
export const trash = (name, onclick) => symbol(TRASH, name, onclick);
/** A cube in a list: its picture (an empty canvas, for the app to draw on), its name and a line. */
export function row(title, line, onclick) {
  const pic = make('canvas'); pic.setAttribute('aria-hidden', 'true');
  return make('button', { className: 'pick', onclick }, pic, make('span', {}, make('b', { dir: 'auto', textContent: title }), make('span', { textContent: line })));
}

/**
 * key: under this name the browser keeps the app's things. A kept cube is {parts, from, at, ..., time, id}; from: 'photos', 'hand', 'bank', 'scramble'.
 * start(k): how it looked at the start, as a text: the same start is the same cube, and no second row. good(k): can this version of the app still read it? If not, it is left out.
 * old: keys of earlier versions with one cube each; still read, and empty after the next cube. copy(key, text): a second place, if the app has one.
 */
export function store({ key, start, good = k => !!(k && k.parts), old = [], copy = () => {} }) {
  const RECENT = key + '-recent', MINE = key + '-mine', LINK = key + '-link', memory = {}; let lasts = true;      // some browsers keep nothing for a page: then at least until it is closed
  const read = at => { let t = memory[at]; try { t = localStorage.getItem(at) || t; } catch { lasts = false; } try { return JSON.parse(t) || null; } catch { return null; } };
  const put = (at, t) => { memory[at] = t; try { localStorage.setItem(at, t); } catch { lasts = false; } }, write = (at, k) => { const t = JSON.stringify(k); copy(at, t); put(at, t); };
  const last = (at = key) => { const k = read(at); return k && good(k) ? k : null; }, named = () => (read(MINE)?.list || []).filter(good), setNamed = list => write(MINE, { time: Date.now(), list });
  const idOf = k => k.id || 'k' + sum(start(k));
  /** The cubes without a name, the newest first, each once. */
  const recent = () => { const names = new Set(named().map(x => x.id)), seen = new Set(); return [...(read(RECENT)?.list || []), last(), ...old.map(last)].filter(k => k && good(k)).map(k => ({ ...k, id: idOf(k) })).sort((a, b) => (b.time || 0) - (a.time || 0)).filter(k => !names.has(k.id) && !seen.has(start(k)) && seen.add(start(k))); };
  /** Five, and the newest one from photos or by hand also when five others came after it. */
  const setRecent = list => { const own = list.find(k => ['photos', 'hand'].includes(k.from)); write(RECENT, { time: Date.now(), list: list.filter((k, i) => i < FEW || k === own) }); for (const at of old) if (last(at)) write(at, { time: Date.now() }); };
  /** The way of the last cube; a deleted one leaves only this. */
  const wayOf = k => (k?.parts ? k.parts[k.parts.length - 1]?.way : k?.way), way = () => { const k = read(key), l = read(LINK), w = wayOf(k); return (l && k?.id === l.id && w === l.way ? l.was : w) || 'beginner'; };
  return { keys: [key, ...old, RECENT, MINE], read, write, put, last, named, setNamed, recent, setRecent, idOf, way, get lasts() { return lasts; },
    /** A link opens cube id in this way. That is the link's way, not the reader's: way() goes on to say the reader's own, until the reader chooses one on that cube. Before the cube is saved. */
    linked(id, its) { put(LINK, JSON.stringify({ id, way: its, was: way() })); },
    /** The cube that is being solved; its id is in it. */
    save(k) {
      k = { ...k, time: Date.now() }; const list = named(), l = read(LINK), w = wayOf(k);
      if (l && k.id !== l.id && w && w !== l.was) put(LINK, JSON.stringify({ ...l, was: w })); else if (l && k.id === l.id && w !== l.way) put(LINK, 'null');
      if (list.some(x => x.id === k.id)) { setRecent(recent()); setNamed(list.map(x => (x.id === k.id ? { ...k, name: x.name } : x))); } else setRecent([k, ...recent().filter(x => x.id !== k.id && start(x) !== start(k))]);
      write(key, k);
    },
    /** The id for a cube that begins: the same cube again is not a second row. */
    idFor: k => recent().find(x => start(x) === start(k))?.id || Date.now().toString(36),
    /** This one is gone, and no other. */
    remove(k) { const rest = recent().filter(x => x.id !== k.id), l = last(); if (l && idOf(l) === k.id) write(key, { time: Date.now(), way: way() }); if (named().some(x => x.id === k.id)) setNamed(named().filter(x => x.id !== k.id)); setRecent(rest); },
    /** Its name. One without a name so far keeps its id: from now on it is a named one. */
    call(k, name) { if (named().some(x => x.id === k.id)) setNamed(named().map(x => (x.id === k.id ? { ...x, name } : x))); else { setNamed([...named(), { ...k, name }]); setRecent(recent()); } },
    /** For the page: first those without a name, called as nameOf(k, is it the last one?) says, then the others, the last used first. */
    list(nameOf) { const l = last(), id = l && idOf(l); return [...recent().map(k => ({ k, name: nameOf(k, k.id === id) })), ...named().sort((a, b) => b.time - a.time).map(k => ({ k, name: k.name, saved: true }))]; } };
}

const WORDS = { ask: 'Delete this cube?', field: 'A name for this cube' };
/**
 * T: the app's translation. words: { ask, field }, only for a puzzle that isn't called a cube. ready(): waits for what the list needs; false: no list yet. show(): shows the page #library.
 * list(): the rows, [{ k, name, saved, line, cube, value }]; saved: the reader gave the name; line: where it stands; value: what the field for the name begins with, if it isn't the reader's own name.
 * draw(canvases, cubes); open(row); call(row, name); remove(row); lasts(): does this browser keep it?
 */
export function myCubes({ T, words = WORDS, ready = () => true, show, list, draw, open, call, remove, lasts }) {
  const $ = id => document.getElementById(id);
  async function library() {
    if (!await ready()) return;
    const all = list(), box = $('mineList'); show(); $('mineNone').hidden = !!all.length; $('mineHow').hidden = !all.length; $('mineLost').hidden = lasts();
    box.replaceChildren(...all.map(c => { const own = make('div', { className: 'own' }); own.append(row(c.name, T(c.line), () => open(c)), symbol(PENCIL, `${T(c.saved ? 'Edit' : 'Name it')}: ${c.name}`, () => naming(own, c)), trash(`${T('Delete')}: ${c.name}`, () => deleting(own, c))); return own; }));
    draw([...box.querySelectorAll('canvas')], all.map(c => c.cube));
  }
  /** The row asks once; then this cube is gone, and no other one (#43). */
  function deleting(own, c) {
    const no = make('button', { textContent: T('No'), onclick: library });
    own.style.minHeight = `${own.offsetHeight}px`; own.setAttribute('role', 'group'); own.replaceChildren(make('p', {}, T(words.ask), ' ', make('b', { dir: 'auto', textContent: c.name })), make('button', { textContent: T('Yes, delete'), onclick: () => { remove(c); library(); } }), no); no.focus();
  }
  /** The row turns into a field for the name. */
  function naming(own, c) { const form = nameForm(c.value ?? (c.saved ? c.name : ''), name => { call(c, name); library(); }, library); own.replaceChildren(form); form.ready(); }
  /** The field for a cube's name, with OK and Cancel; also for "Save" on the page "Is this your cube?" (#51). ready(): it is on the page now. */
  function nameForm(value, done, cancel) {
    const says = T(words.field), field = make('input', { maxLength: 30, dir: 'auto', value, placeholder: says, enterKeyHint: 'done' }); field.setAttribute('aria-label', says);
    const form = make('form', { className: 'naming', onsubmit: e => { e.preventDefault(); const now = field.value.trim(); if (now) done(now); else field.focus(); } }, field, make('button', { type: 'submit', className: 'go', textContent: T('OK') }), make('button', { type: 'button', textContent: T('Cancel'), onclick: cancel }));
    form.ready = () => { field.focus(); field.select(); form.scrollIntoView({ block: 'nearest' }); }; return form;
  }
  $('mine').onclick = library;
  return { library, nameForm };
}
