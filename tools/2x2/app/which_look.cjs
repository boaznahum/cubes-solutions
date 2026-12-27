// A picture, before it is built: how "Which one is your cube?" could look for a 2x2, where no face has a middle square that names it. For Boaz's choice (#174).
//   NODE_PATH=$(npm root -g) node tools/2x2/app/which_look.cjs OUT.png [he] [CUBES, 2 if left out]
// The cubes are true ones: six faces of a random cube that really fit so many cubes. Only the photo is drawn, in place of the reader's own.
const { devices } = require('playwright'), { open } = require('../../../apps/2x2/test/site.cjs'), [out, ...more] = process.argv.slice(2), he = more.includes('he'), want = +(more.find(a => /^\d+$/.test(a)) || 2);
(async () => {
  const site = await open(''), p = await site.page('', { ...devices['iPhone 13'] }); if (he) await p.click('#lang');
  console.log(await p.evaluate(async ({ want, he }) => {
    const load = f => import(new URL('src/' + f, location.href).href), [{ Cube, SOLVED, CELLS, PLACES, square }, { legal }, { Drawing }] = await Promise.all(['cube.js', 'legal.js', 'draw.js'].map(load));
    // every photo in every place and every way round, the first one stays in front; only cubes that can be
    const FACE = 'FURBLD', IDS = ['11', '12', '22', '21'];
    // the three colours of a corner, clockwise as one looks at it; only corners that are whole
    const trips = c => PLACES.map(at => { const f = [...at], odd = (at[0] === 'U') === (at[1] === 'F') === (at[2] === 'R'); return (odd ? [f[0], f[2], f[1]] : f).map(x => c[square(at, x)]); }).filter(l => l.every(Boolean)).map(l => l.join(''));
    const right = new Set(); for (const t of trips(SOLVED)) for (const k of [0, 1, 2]) right.add(t.slice(k) + t.slice(0, k));
    const fits = colours => {
      const shots = [...FACE].map(f => IDS.map(k => colours[f + k])), found = new Map();
      const put = (c, left, k) => { if (k === 6) { const r = legal({ ...c }); if (r.ok) found.set(CELLS.map(id => c[id]).join(''), new Cube({ ...c })); return; }
        for (const s of left) for (let t = 0; t < 4; t++) { IDS.forEach((id, i) => { c[FACE[k] + id] = shots[s][(i + t) % 4]; }); if (trips(c).every(x => right.has(x))) put(c, left.filter(y => y !== s), k + 1); IDS.forEach(id => { delete c[FACE[k] + id]; }); } };
      const c = {}; IDS.forEach((id, i) => { c['F' + id] = shots[0][i]; }); put(c, [1, 2, 3, 4, 5], 1); return [...found.values()];
    };
    let seed = 5, list, tries = 0; const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; };
    do { tries++; list = fits(new Cube(SOLVED).turn(Array.from({ length: 20 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')).colours); } while (list.length !== want);
    const $ = id => document.getElementById(id); document.querySelectorAll('main > section, body > section').forEach(s => { s.hidden = s.id !== 'which'; }); const which = $('which'); which.hidden = false;
    // the photo: the front face, a little turned, on a table
    const photo = document.createElement('canvas'); photo.width = photo.height = 300; photo.style.cssText = 'width:104px;height:104px;border-radius:10px;flex:none'; const g = photo.getContext('2d'); g.fillStyle = '#b08d62'; g.fillRect(0, 0, 300, 300); g.translate(150, 150); g.rotate(-.07); g.fillStyle = '#17181a'; g.beginPath(); g.roundRect(-104, -104, 208, 208, 14); g.fill();
    const COL = { W: '#eceeee', Y: '#ecd62a', B: '#2450b8', R: '#c3202f', G: '#37a04a', O: '#ee7f1f' }; IDS.forEach((k, i) => { g.fillStyle = COL[list[0].colours['F' + k]]; g.beginPath(); g.roundRect([-95, 4, 4, -95][i], [-95, -95, 4, 4][i], 91, 91, 12); g.fill(); });
    const row = document.createElement('div'); row.style.cssText = 'display:flex;gap:.9rem;align-items:center;margin:.4rem 0 .6rem'; const text = document.createElement('p'); text.style.margin = 0; text.textContent = he ? 'החזיקו את הקובייה כך שהפאה הזאת מקדימה, בדיוק כמו בתמונה שלכם. איזו מהן שלכם?' : 'Hold the cube with this face in front, just as in your photo. Which one is yours?'; row.append(photo, text); $('whichHold').replaceWith(row);
    const box = $('cubes'); box.style.setProperty('--n', 2); box.style.setProperty('--rows', Math.ceil(list.length / 2)); box.style.setProperty('--high', 1.02); box.replaceChildren(...list.map(() => { const b = document.createElement('button'), e = document.createElement('canvas'); e.className = 'cube'; b.append(e); return b; })); list.forEach((c, i) => new Drawing(box.children[i].firstChild).show(c));
    return `${list.length} cubes fit, found at random cube number ${tries}`;
  }, { want, he }).catch(e => { throw new Error(e.message); }));
  await p.waitForTimeout(400); await p.screenshot({ path: out }); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
