// The row at the top of every guide and cheat sheet, on small and big screens: does a button lie over the title, over the link or over another button, or is it off the screen?
//   NODE_PATH=$(npm root -g) node tools/buttons-check.js [live] [picture folder]
const { chromium, devices } = require('playwright'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '..'), args = process.argv.slice(2), live = args.includes('live'), folder = args.find(a => a !== 'live');
const pages = fs.readdirSync(path.join(root, 'guides'), { recursive: true }).filter(f => /^[^/]+\/(index|cheat-sheet(-bw)?)\.html$/.test(f)).sort();
(async () => {
  const b = await chromium.launch(live && process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY } } : {}); let bad = 0;
  for (const width of [320, 390, 430, 768, 1200]) {
    const p = await (await b.newContext({ ...devices['iPhone 13'], viewport: { width, height: 700 }, deviceScaleFactor: 1 })).newPage();
    for (const f of pages) {
      await p.goto(live ? `https://boaznahum.github.io/cubes-solutions/guides/${f}` : `file://${root}/guides/${f}`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => document.fonts.ready);
      const wrong = await p.evaluate(() => { const l = [...document.querySelectorAll('.crumb > *, h1')].map(e => [e.textContent.trim(), e.getBoundingClientRect()]), out = l.filter(([, r]) => r.left < 0 || r.right > innerWidth).map(([t]) => `"${t}" is off the screen`); l.forEach(([t, r], i) => l.slice(i + 1).forEach(([u, q]) => { if (r.left < q.right && q.left < r.right && r.top < q.bottom && q.top < r.bottom) out.push(`"${t}" lies over "${u}"`); })); return out; });
      if (wrong.length) { bad++; console.log(`WRONG  ${width} px, ${f}: ${wrong.join('; ')}`); }
      if (folder) await p.screenshot({ path: path.join(folder, `${width}-${f.replace('/', '-').replace('.html', '')}.png`), clip: { x: 0, y: 0, width, height: 260 } });
    }
  }
  await b.close(); console.log(`${pages.length} pages at 5 widths, ${bad} wrong`); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
