// The moves under the cube: is a line cut at the bottom, on small phones? All pages of a ready cube, step by step.
// The lists of cases in step 2 are meant to scroll: they are named, but not counted as wrong (issue 168).
//   NODE_PATH=$(npm root -g) PLAIN=1 node test/lines_cut.cjs [CUBE, 0] [PICTURE.png]      the picture: the first page that is cut
const { devices } = require('playwright'), { open, ready, kept } = require('./site.cjs');
const SIZES = [[320, 568], [375, 547], [390, 664]], cube = +process.argv[2] || 0, png = process.argv[3];
(async () => {
  const site = await open(); let bad = 0, shot = false;
  await Promise.all(SIZES.map(async ([width, height]) => {
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height } }), found = new Map(); let pages = 0;
    await ready(p, cube); if (await p.locator('#sound[aria-pressed=true]').count()) await p.click('#sound');
    for (let was = -1; ;) {
      const at = (await kept(p)).at; if (at === was) break; was = at; pages++;
      const x = await p.evaluate(() => { const box = document.getElementById('listbox'), b = box.getBoundingClientRect(), rows = [...document.querySelectorAll('#lines li')].filter(l => l.offsetHeight), last = rows.find(l => /^Orange:/.test(l.textContent)) || rows[rows.length - 1], end = last ? last.getBoundingClientRect().bottom : 0;      // the line that explains the colours, else the last one
       
        return { over: Math.round(end - Math.min(b.bottom, document.getElementById('bar').getBoundingClientRect().top)), rows: rows.length, title: document.getElementById('title').textContent, last: last ? last.textContent : '', where: document.getElementById('where').textContent }; });
      if (x.over > 6) {      // less is only the empty space under the letters
        const k = `${x.where} | ${x.title.replace(/ .*/, '')} | ${x.rows} lines, cut: "${x.last}"`, f = found.get(k) || { n: 0, over: 0 }; f.n++; f.over = Math.max(f.over, x.over); found.set(k, f); if (png && width === 390 && !shot) { shot = true; await p.screenshot({ path: png }); } }
      if (await p.locator('#next').isHidden()) break;
      const moved = await p.evaluate(async was => { const $ = id => document.getElementById(id), at = () => JSON.parse(localStorage.getItem('bandaged-step2')).at; for (let k = 0; k < 300; k++) { if (at() !== was) return true; if (!$('next').disabled) $('next').click(); else if (!$('pause').disabled && /^Pause/.test($('pause').textContent)) $('pause').click(); await new Promise(r => setTimeout(r, 10)); } return false; }, at);
      if (!moved) break;
    }
    const wrong = [...found.keys()].filter(k => !/Tile/.test(k.split(' | ')[1])).length; bad += wrong; console.log(`${wrong ? 'WRONG' : 'ok'}: ${width}x${height}, ${pages} pages` + [...found].map(([k, f]) => `\n   ${f.n} times, up to ${f.over} px: ${k}`).join('')); if (p.errors.length) { bad++; console.log('WRONG: ' + p.errors[0]); }
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})();
