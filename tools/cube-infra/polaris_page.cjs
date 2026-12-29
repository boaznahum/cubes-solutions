// A picture of one page of the Polaris app's guiding, by its number, of a ready cube: to look at an outline.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/polaris_page.cjs OUT.png PAGE [ROOT] [CUBE, 6]      ROOT: another checkout of this repository
const path = require('path'), [out, page, root = path.join(__dirname, '../..'), cube = 6] = process.argv.slice(2);
if (!page) { console.error('OUT.png and PAGE are missing'); process.exit(2); }
(async () => {
  const { open } = require(path.resolve(root, 'apps/polaris-cube/test/site.cjs')), site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }, { at: '' });
  await p.evaluate(() => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }); });
  await p.click('#choose'); await p.click(`#list button:nth-child(${cube})`); const rest = () => p.waitForFunction(() => !app.busy, null, { timeout: 90000 });
  await rest();
  // the page's address carries the cube and the page: the same one, for the page wanted (app.js: short, sum, lookOf)
  const hash = await p.evaluate(async at => {
    const { packed } = await import(new URL('src/pack.js', location.href.split(/[?#]/)[0]).href), s = app.steps[at], sum = t => { let h = 0; for (const c of t) h = h * 31 + c.charCodeAt(0) | 0; return (h >>> 0).toString(36); };
    const l = decodeURIComponent(location.hash).split(';'); l[2] = at; l[3] = sum(`${s.title} ${packed(s.after)}`); localStorage.clear(); location.hash = l.join(';'); return l.join(';').slice(0, 60);
  }, page - 1);
  await p.reload(); await p.waitForFunction(() => globalThis.app?.steps?.length); await p.evaluate(() => { for (const k in app.PACE) if (typeof app.PACE[k] === 'number') app.PACE[k] = 1; app.PACE.nextPage = 600000; }); await rest(); await p.waitForTimeout(300); if (!hash) throw new Error('no address');
  const n = await p.evaluate(() => (app.drawing.floats || []).map(e => { const g = app.drawing.el.getContext('2d'), r = .14 * app.drawing.s, l = []; for (let i = 0; i < 49; i++) l.push([...g.getImageData(Math.round(e.x + (i % 7 - 3) / 3 * r), Math.round(e.y + ((i - i % 7) / 7 - 3) / 3 * r), 1, 1).data].slice(0, 3).join()); return `${e.f} ${e.star}: ${l.join(' ')}`; })); if (process.env.DOTS) console.log(n.join('\n'));      // the 49 dots of guide.cjs
  await p.screenshot({ path: out }); console.log(`page ${await p.evaluate(() => app.at + 1)}: ${await p.textContent('#title')}`); await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
