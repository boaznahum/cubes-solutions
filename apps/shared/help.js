// "How to use the app", behind the "?" beside the menu (#226): one text for all apps. menu.js opens it, in the same panel, with everything the menu does: the guiding waits, Back closes it.
// A line is there only when the app has its button; its picture is the button's own, so it can't become another one. What belongs to one app comes in as own: [{ en: [name, text], he: [name, text] }], below the common part.
import { called } from './thing.js';
const TEXT = {
  en: {
    help: 'How to use the app', close: 'Close the help', begin: 'The app shows you what to turn. Do the same on your cube, then tap Next.', under: 'Under the cube', beside: 'Beside the cube', top: 'At the top', auto: 'Auto', speed: 'Speed', voice: 'Voice', click: 'Sound',
    first: 'To the start of this step. Tap twice: the step before.', back: 'One page back.', pause: 'Pause, go on, or see it again.', next: 'the next page. Grey: the voice is still speaking.', silent: 'the next page.', fast: 'Runs fast to the next part.', skip: 'To the next step. Your cube must then look like the one on the screen.',
    plays: 'goes on by itself, without Next, to the solved cube.', pace: 'each tap changes it.', ways: ['every step explained.', 'shorter.'], sound: 'on or off. Beside it: the language.', lost: 'your cube looks different? This finds the place again.', again: 'the same cube, from the first page.', out: 'the screen before this one.', home: 'the first screen. Your cube stays in My cubes.', gear: 'what you want to see and hear.',
    leave: 'You can leave at any time. When you come back, the app waits where you were.',
  },
  he: {
    help: 'איך משתמשים באפליקציה', close: 'סגירת העזרה', begin: 'האפליקציה מראה מה לסובב. עושים אותו דבר בקובייה שלכם, ואז לוחצים על הכפתור הכחול.', under: 'מתחת לקובייה', beside: 'ליד הקובייה', top: 'למעלה', auto: 'אוטומטי', speed: 'מהירות', voice: 'קול', click: 'צליל',
    first: 'לתחילת השלב. לחיצה כפולה: לשלב הקודם.', back: 'עמוד אחד אחורה.', pause: 'עצירה, המשך, או לראות שוב.', next: 'העמוד הבא. אפור: הקול עוד מדבר.', silent: 'העמוד הבא.', fast: 'רץ מהר לחלק הבא.', skip: 'לשלב הבא. הקובייה שלכם צריכה להיראות אז כמו זו שעל המסך.',
    plays: 'ממשיך לבד, בלי ללחוץ, עד הקובייה הפתורה.', pace: 'כל לחיצה משנה אותה.', ways: ['הסבר לכל צעד.', 'קצר יותר.'], sound: 'מופעל או כבוי. לידו: השפה.', lost: 'הקובייה שלכם נראית אחרת? כאן מוצאים שוב את המקום.', again: 'אותה קובייה, מהעמוד הראשון.', out: 'למסך הקודם.', home: 'המסך הראשון. הקובייה נשארת ב"הקוביות שלי".', gear: 'בוחרים מה לראות ומה לשמוע.',
    leave: 'אפשר לצאת בכל רגע. כשחוזרים, האפליקציה מחכה במקום שבו הייתם.',
  },
};
const SVG = 'http://www.w3.org/2000/svg', $ = id => document.getElementById(id), words = () => TEXT[document.documentElement.lang === 'he' ? 'he' : 'en'];
// Three that are more than one path, or change with their state, on the button
const SOUND = '<path fill="currentColor" stroke="none" d="M3 9.5v5h3.6L12 19V5L6.6 9.5z"/><path d="M15.2 9a4.2 4.2 0 0 1 0 6M17.8 6.4a8 8 0 0 1 0 11.2"/>', SWITCH = '<rect x="1.5" y="6" width="21" height="12" rx="6" fill="currentColor" stroke="none"/><circle cx="16.5" cy="12" r="4" fill="var(--card)" stroke="none"/>', SPEED = '<path stroke-width="3.4" stroke-linecap="butt" d="M5 18v-6M10 18v-8M15 18V8M20 18V6"/>';
const el = (name, cls, ...inside) => { const e = document.createElement(name); if (cls) e.className = cls; e.append(...inside); return e; };
const drawn = inner => { const s = document.createElementNS(SVG, 'svg'); for (const [k, v] of Object.entries({ viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' })) s.setAttribute(k, v); s.innerHTML = inner; return s; };
/** The picture of a button as it is on the page, turned round in Hebrew as there. Next shows a word on a larger phone and its arrow isn't turned then: here it is. */
const copied = (id, path) => { const from = document.querySelector(`#${id} svg`); if (!from) { const s = drawn('<path stroke-width="2.6" d="M4 12h15M13 6l6 6-6 6"/>'); if (document.documentElement.dir === 'rtl') s.style.transform = 'scaleX(-1)'; return s; } const s = from.cloneNode(true), look = getComputedStyle(from); for (const k of ['fill', 'stroke', 'strokeWidth', 'strokeLinecap', 'strokeLinejoin', 'transform']) s.style[k] = look[k]; for (const k of ['fill', 'stroke']) if (look[k] !== 'none') s.style[k] = 'currentColor'; if (id === 'next') s.style.transform = document.documentElement.dir === 'rtl' ? 'scaleX(-1)' : 'none'; if (path) s.querySelector('path').setAttribute('d', path); return s; };
const PAUSE = 'M7 5h3.5v14H7zM13.5 5H17v14h-3.5z';

export const name = () => words().help, closes = () => words().close;
export const HELP_LOOKS = `
#helpBtn { width: 40px; height: 44px; min-height: 48px; margin: -.5rem 0; margin-inline-end: 2px; padding: 0; border: 0; border-radius: 10px; background: none; display: inline-grid; place-items: center; cursor: pointer; } #helpBtn i { display: grid; place-items: center; width: 26px; height: 26px; border-radius: 50%; background: #0b8457; color: #fff; font: 700 17px/1 system-ui, sans-serif; padding-top: 1px; box-sizing: border-box; } #helpBtn svg { width: 18px; }
.home.open > button:not(.on) { visibility: hidden; }
#menu .h { padding: 14px 16px; } #menu .h h2 { margin: 0 0 8px; padding: 0; border: 0; font-size: 1.15rem; } #menu .h p { margin: 0 0 6px; line-height: 1.4; } #menu .h h3 { margin: 12px 0 2px; padding: 0; border: 0; font-size: .85rem; font-weight: 600; color: var(--muted); }
#menu .h div { display: flex; align-items: center; gap: 12px; min-height: 36px; padding: 3px 0; line-height: 1.35; font-size: .95rem; } #menu .h i { flex: none; display: grid; place-items: center; width: 34px; height: 30px; border: 1px solid var(--line); border-radius: 8px; color: var(--fg); } #menu .h .h-go { background: var(--accent); border-color: var(--accent); color: var(--card); } #menu .h .h-top { border-color: transparent; color: var(--accent); } #menu .h .h-on { color: var(--accent); border-color: var(--accent); } #menu .h i svg { width: 20px; height: 20px; } [dir=rtl] #menu .h .h-bars svg { transform: scaleX(-1); } #menu .h .last { margin: 12px 0 0; }
@media (max-width: 374px) { #menu .h { padding-inline: 12px; } }`;

/** What stands in the panel now. thing: what the reader holds, when it isn't a cube (thing.js). voice: false: the app doesn't speak yet, its loudspeaker is only for the click of a turn. */
export function help(own = [], thing, voice = true) {
  const said = words(), he = said === TEXT.he, w = called(said, thing), row = (pic, text, cls = '', called = '') => { const i = el('i', cls, pic); i.setAttribute('aria-hidden', 'true'); return el('div', '', i, el('span', '', ...(called ? [el('b', '', called), ': '] : []), text)); };
  const line = (id, text) => { const b = $(id); if (!b) return []; const called = b.textContent.trim(); return [b.querySelector('svg') ? row(copied(id), text, 'h-top', called) : el('p', '', el('b', '', called), ': ', text)]; },      // an icon of top.js (#275), or a link in words
    bar = [['first'], ['back'], ['pause'], ['next', 'h-go'], ['fast', $('fast') && $('skip') && getComputedStyle($('fast')).color !== getComputedStyle($('skip')).color ? 'h-on' : ''], ['skip']], ways = [...document.querySelectorAll('[data-way]')].slice(0, 2);
  return el('div', 'h', el('h2', '', w.help), el('p', '', w.begin),
    el('h3', '', w.under), ...bar.filter(([id]) => $(id)).map(([id, cls]) => row(copied(id, id === 'pause' ? PAUSE : ''), w[id === 'next' && !voice ? 'silent' : id], cls, id === 'next' ? $('next').textContent.trim() : '')),
    ...($('auto') || $('speed') ? [el('h3', '', w.beside)] : []), ...($('auto') ? [row(drawn(SWITCH), w.plays, 'h-on', w.auto)] : []), ...($('speed') ? [row(drawn(SPEED), w.pace, 'h-bars', w.speed)] : []),
    el('h3', '', w.top), ...($('sound') ? [row(drawn(SOUND), w.sound, '', voice ? w.voice : w.click)] : []), ...ways.map((b, i) => el('p', '', el('b', '', b.textContent.trim()), ': ', w.ways[i])),
    ...line('lostBtn', w.lost), ...line('again', w.again), ...line('out', w.out), ...line('restart', w.home), ...line('gearBtn', w.gear),
    ...own.map(o => { const [called, text] = o[he ? 'he' : 'en']; return el('p', '', el('b', '', called), ': ', text); }), el('p', 'last', w.leave));
}
