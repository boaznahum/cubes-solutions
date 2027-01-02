// The lessons of the Tutorial (#230, #267), without a browser:   node test/lesson.mjs
// Every lesson has pages, each begins where its words say; the outlines are on the right pieces; every sentence has its Hebrew; the pages of "hold" and "star" are those of the guiding; an id comes once.
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { CORNERS, SOLVED } from '../src/cube.js';
import { HE } from '../src/he.js';
import { SAY } from '../src/guide.js';
import { LESSONS, TELL, TRIED, alone, course, lessonSays, pageAt } from '../src/lesson.js';
import { readPage } from '../src/page.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8')), pages = course(cases), wrong = [], ok = (is, t) => { if (!is) wrong.push(t); };
ok(JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).find(c => c.id === TRIED.id)?.colours === TRIED.colours, 'the Skewb of the lessons is not the ready one'); ok(new Set(pages.map(p => p.id)).size === pages.length, 'an id comes twice');
for (const k of Object.keys(LESSONS)) { const l = alone(pages, k); ok(l.length && l.every(p => !p.end), `${k}: no pages, or an end`); ok(pageAt(pages, k) >= 0, `${k}: no link`); console.log(`${k}: ${l.map(p => p.title).join(' | ')}`); }
const says = lessonSays(pages); for (const t of says) ok(HE[t], `no Hebrew: ${t}`); for (const t of Object.values(TELL)) ok(says.includes(t), `never said: ${t}`);
const page = t => pages.find(p => p.acts.some(a => (a.say || a) === t)), marked = (p, t) => p.acts.find(a => a.say === t).marks.map(m => m.at).join();
ok(marked(page(TELL.letter), TELL.letter) === 'URF,ULF', 'the two corners'); ok(page(TELL.kinds).cube.solved(), 'not solved');
const s = page(TELL.back).cube; ok(s.see('B', 'B') === 'Y', 'the yellow centre is not at the back'); const up = c => CORNERS.filter(a => a[0] === 'U' && c.see(a, 'U') === 'Y').length, hold = alone(pages, 'hold'); ok(up(hold[0].cube) === 2 && up(hold.at(-1).after) === 4, `hold: ${up(hold[0].cube)} to ${up(hold.at(-1).after)}`); ok(hold.some(p => p.turn.some(m => m[0] === 'y')), 'hold: the Skewb is never turned');
const low = page(TELL.bottom).cube; ok(CORNERS.filter(a => a.includes('D')).every(a => low.see(a, 'D') === low.see('D', 'D')), 'the centre at the bottom does not match');
const star = alone(pages, 'star').filter(p => p.turn.length); ok(star.at(-1).after.see('U', 'U') === 'Y', 'star: the yellow centre is not on top'); ok(star.some(p => p.acts.some(a => (a.arrows || []).filter(x => x[0] === 'centre').length === 3)), 'star: its three arrows');
for (const p of pages) { ok(p.nr && p.of && p.title, `${p.id}: no number or title`); for (const a of p.acts) if (/highlighted in pink/.test(a.say || a)) ok((a.marks || p.before).some(m => m.colour === 'orange'), `${p.id}: an outline is named that is not there`); }
console.log(wrong.length ? wrong.map(t => 'WRONG: ' + t).join('\n') : `ok: ${pages.length} pages, ${says.length} sentences`); process.exit(wrong.length ? 1 : 0);
