// Every sentence that the app can say, for the voice (#251), with its label as it is heard: "Goal: It is home, ...". All 440 ways how the tiles can lie (step 1 depends on nothing else), all ready cubes, many scrambled ones, both ways, and the lessons.
//   node build/sentences.mjs [en|he]      prints them, one a line, a tab, as they are spoken; the count goes to stderr
import { readFileSync } from 'node:fs';
import { SOLVED, random } from '../test/_solved.mjs';
import { engine, free, singleOf } from '../src/engine.js';
import { heard, page } from '../src/guide.js';
import { LESSONS, lesson } from '../src/lesson.js';
import { CELLS } from '../src/cube.js';
import { byColours } from '../src/hand.js';
import { reader } from '../src/assemble.js';
import { pagesOf } from '../src/parts.js';
import { scramble } from '../src/scramble.js';
/** All ways how the tiles can lie, a cube of each, white on top */
function shapes(solved) {
  const key = c => c.tiles.map(t => [...t].sort().join()).sort().join(' ') + singleOf(c).map(id => id + c.colours[id]).join(), seen = new Map([[key(solved), solved]]);
  for (const c of seen.values()) for (const f of free(c)) for (const m of [f, f + "'", f + '2']) { const d = c.copy().turn(m), k = key(d); if (!seen.has(k)) seen.set(k, d); } return [...seen.values()];
}
let kept = null;
export function sentences(lang, more = 1500) {
  if (!kept) {
    const solved = SOLVED(), E = engine(solved), H = byColours(solved, reader(solved)), rnd = random(251), pages = new Map(), all = shapes(solved); if (all.length !== 440) throw new Error(`${all.length} shapes`);
    const ready = JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url))).map(({ colours }) => H.cubeOf(Object.fromEntries(CELLS.map((id, i) => [id, colours[i]]))));
    const hear = p => { const r = page(p, 'en'), k = JSON.stringify([...r.lines, ...r.then.slice(0, 1)]); if (!pages.has(k)) pages.set(k, p); };
    for (const c of [...all, ...ready, ...Array.from({ length: more }, () => scramble(solved, rnd).cube)]) for (const way of ['beginner', 'advanced']) pagesOf(E, c, [{ way }]).forEach(hear);
    for (const n of LESSONS) lesson(n, E, solved).forEach(hear); kept = [...pages.values()];
  }
  return [...new Set(kept.flatMap(p => { const { lines, then } = page(p, lang); return [...lines, ...then.slice(0, 1)].map(heard); }))];
}
/** The words in the recording of a sentence. Boaz, 2027-01-02 (#316): the place is now called "launch position" on the page, and no clip is made again for it: 12 in each language still say "home gate". They are to be made again: empty OLD, then voice_list.mjs. */
const OLD = [['to this position, and', 'to the gate, and'], ['launch position', 'home gate'], ['זאת עמדת הזינוק', 'זה שער הבית'], ['צריכה עמדת זינוק', 'צריכה שער'], ['אותה לעמדת הזינוק', 'אותה לשער'], ['פינה שבבית', 'פינה שכבר בבית'], ['אל העמדה', 'אל השער'], ['עמדת הזינוק', 'שער הבית']];
export const recorded = t => OLD.reduce((s, [now, was]) => s.replaceAll(now, was), t);
/** An English sentence as the voice gets it */
export const aloud = t => recorded(t).replace('Jaap Scherphuis', 'Yahp Skairp-house');
// A Hebrew sentence as the voice gets it: the letters of the turns by name, numbers in words, and points on words that can be read in two ways
const LETTER = { U: 'יוּ', F: 'אֶף', B: 'בִּי', L: 'אֶל', R: 'אָר' }, NUMBER = ['אפס', 'אחת', 'שתיים', 'שלוש', 'ארבע', 'חמש'];
const ONLY = { 'שלה': 'שלָהּ', 'אותה': 'אותָהּ', 'איתה': 'אִיתָהּ', 'סובבו': 'סובְבו', 'עשו': 'עֲשו', 'צבע': 'צֶבע', 'שם': 'שָם', 'משם': 'מִשָם', 'לשם': 'לְשָם', 'ומשם': 'ומִשָם', 'אלה': 'אֵלה', 'מהן': 'מֵהן', 'מהם': 'מֵהם', 'רצף': 'רֶצף', 'שער': 'שַעַר', 'לשער': 'לַשַעַר', 'מהלך': 'מַהֲלָך', 'צד': 'צַד' };
export const spoken = t => recorded(t).replace(/[\u2066-\u2069]/g, '').replace('Jaap Scherphuis', 'יאפ סקרפ האוס').replace(/(\d)\.(\d)/g, (_, a, b) => `${NUMBER[a]} נקודה ${NUMBER[b]}`).replace(/-(?=\d)/g, '').replace(/\d/g, n => NUMBER[n]).replace(/[UFBLR]/g, l => LETTER[l])
  .replace(/(?<![א-ת])(וה|ש?ה|ו|ל|מ)?([א-ת]+)/g, (w, a = '', b) => (w === 'האלה' ? w : ONLY[w] || (ONLY[b] ? a + ONLY[b] : w))).replace(/-/g, ' ');
if (process.argv[1]?.endsWith('sentences.mjs')) { const lang = process.argv[2] || 'en', l = sentences(lang); console.log(l.map(t => `${t}\t${lang === 'he' ? spoken(t) : aloud(t)}`).join('\n')); console.error(`${lang}: ${l.length} sentences, ${l.join('').length} letters`); }
