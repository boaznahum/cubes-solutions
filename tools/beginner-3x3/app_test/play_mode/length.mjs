// How long would the whole solution of the 3x3 play by itself (#211)?   node tools/beginner-3x3/app_test/play_mode/length.mjs [CUBES]      (30 scrambled cubes; needs ffprobe; half a minute)
// The middle one of the cubes: pages, pages that wait for Next, turns, minutes with the voice; and with two kinds of break on the pages that wait: 1.5 s, or 1.5 s and one more for each turn of the page (at most 6 s).
import fs from 'node:fs'; import { execFileSync } from 'node:child_process';
const app = new URL('../../../../apps/beginner-3x3/', import.meta.url), load = f => import(new URL('src/' + f, app).href);
const { Cube, SOLVED } = await load('cube.js'), { held, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js'), { startOf } = await load('colours.js'), { PACE } = await load('pace.js');
const { cases } = readPage(fs.readFileSync(new URL('../../guides/beginner-3x3/index.html', app), 'utf8')), index = JSON.parse(fs.readFileSync(new URL('voice/index.json', app))), known = {};
const clip = t => known[t] ??= 1000 * +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', new URL('voice/' + index[t], app).pathname], { encoding: 'utf8' });
let seed = 211; const rnd = n => Math.floor((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648 * n), middle = l => l.sort((a, b) => a - b)[l.length >> 1];
for (const way of ['beginner', 'advanced']) {
  const all = [...Array(+process.argv[2] || 30)].map(() => {
    const c = new Cube(SOLVED).turn([...Array(25)].map(() => 'UDLRFB'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')), pages = script(held(c, startOf(c, way)), way === 'beginner' ? simple(cases) : cases, way); let ms = 0;
    for (const s of pages) { if (!s.wait) ms += PACE.nextPage; for (const a of s.acts) { const say = typeof a === 'string' ? a : a.say; if (say) ms += clip(say); if (a.rest) ms += PACE.beforeMoves; if (a.move) ms += (a.move.includes('2') ? PACE.halfTurn : PACE.turn) + PACE.afterTurn; } }
    const waits = pages.filter(s => s.wait); return { pages: pages.length, waits: waits.length, turns: pages.flatMap(s => s.turn).length, plain: ms / 6e4, short: (ms + 1500 * waits.length) / 6e4, longer: (ms + waits.reduce((t, s) => t + Math.min(6000, 1500 + 1000 * s.turn.length), 0)) / 6e4 };
  });
  console.log(way, Object.keys(all[0]).map(k => `${k} ${+middle(all.map(x => x[k])).toFixed(1)}`).join(', '));
}
