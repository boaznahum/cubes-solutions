// The pages that lead to an app show its version (#213): the right number, on two widths; it moves nothing when it comes; it stays empty, and the page whole, when the file can't be read; not on paper.
//   NODE_PATH=$(npm root -g) node tools/app-versions-test.cjs [OUTDIR for pictures]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { serve } = require('../apps/shared/test/cubes.cjs'), root = path.join(__dirname, '..'), out = process.argv[2], wrong = [];
const pages = ['apps/', 'guides/', ...fs.readdirSync(path.join(root, 'guides')).filter(d => fs.existsSync(path.join(root, 'guides', d, 'index.html')) && fs.readFileSync(path.join(root, 'guides', d, 'index.html'), 'utf8').includes('app-version')).map(d => `guides/${d}/`)], real = app => /VERSION = '([\d.]+)'/.exec(fs.readFileSync(path.join(root, 'apps', app, 'src/version.js'), 'utf8'))[1];
(async () => {
  const s = await serve(root), b = await chromium.launch(); let seen = 0;
  for (const page of pages) for (const w of [320, 390, 1000]) {
    const p = await b.newPage({ viewport: { width: w, height: 800 }, deviceScaleFactor: 2 }), where = `${page} ${w}`; let go, fail = false; const held = new Promise(r => { go = r; }); p.on('pageerror', e => wrong.push(`${where}: ${e.message}`));
    await p.route('**/src/version.js', async r => { await held; await (fail ? r.abort() : r.continue()); });
    const look = () => p.evaluate(() => ({ places: [...document.querySelectorAll('.app-version')].map(e => [e.dataset.app, e.textContent, Math.round(e.getClientRects().length)]), at: [...document.querySelectorAll('.app-version, h2, #apps li, #app')].slice(0, 40).map(e => { const r = e.getBoundingClientRect(); return [r.left, r.top + scrollY, r.height].map(Math.round).join(); }).join(' '), wide: document.documentElement.scrollWidth }));
    await p.goto(`http://localhost:${s.address().port}/${page}`, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); const before = await look(); go(); await p.waitForTimeout(400); const after = await look();
    if (!after.places.length) wrong.push(`${where}: no place`); for (const [app, text] of after.places) { seen++; if (text !== `version ${real(app)}`) wrong.push(`${where}: ${app}: "${text}", not ${real(app)}`); } if (before.places.some(q => q[1])) wrong.push(`${where}: there too early`);
    if (before.at !== after.at) wrong.push(`${where}: the page moves`); const bare = await p.evaluate(() => { const all = document.querySelectorAll('.app-version'); all.forEach(e => { e.style.display = 'none'; }); const w = document.documentElement.scrollWidth; all.forEach(e => { e.style.display = ''; }); return w; }); if (after.wide > bare) wrong.push(`${where}: it makes the page wider`);
    if (out) { const e = p.locator('#apps, #app').first(); await e.screenshot({ path: path.join(out, `${page.replace(/\W+/g, '-')}${w}.png`) }); }
    await p.emulateMedia({ media: 'print' }); if ((await look()).places.some(q => q[2])) wrong.push(`${where}: it is on paper`); await p.emulateMedia({ media: null });
    fail = true; await p.reload({ waitUntil: 'load' }); await p.evaluate(() => { scrollTo(0, 0); return document.fonts.ready; }); await p.waitForTimeout(700); const none = await look(); if (none.places.some(q => q[1]) || none.at !== after.at) wrong.push(`${where}: without the file it isn't empty, or the page is another`); await p.close();
  }
  console.log(wrong.length ? wrong.map(t => 'WRONG: ' + t).join('\n') : `ok: ${pages.length} pages, ${seen} times the right version, nothing moves`); await b.close(); s.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
