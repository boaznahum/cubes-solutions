// A guide as a new reader sees it on the site, on a phone (390 px): the page and its cheat sheets, light and dark.
//
//     NODE_PATH=$(npm root -g) node tools/live-page.cjs beginner-3x3 OUTDIR
//
// Writes OUTDIR/index-light-00.jpg, -01.jpg, ... (2400 px of the page each) and the same for the sheets. Names every picture that doesn't load,
// every link inside the page that leads nowhere, every error, and says if a page is wider than the screen. Exit 1 if there is any.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const [guide, out] = process.argv.slice(2), dir = path.join(__dirname, '..', 'guides', guide), W = 390, PART = 2400;
const pages = ['index', 'cheat-sheet', 'cheat-sheet-bw'].filter(f => fs.existsSync(path.join(dir, f + '.html')));
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  let bad = 0;
  await Promise.all(pages.flatMap(f => ['light', 'dark'].map(async colorScheme => {
    const name = `${f}-${colorScheme}`, wrong = [];
    const p = await (await b.newContext({ viewport: { width: W, height: 844 }, isMobile: true, hasTouch: true, colorScheme })).newPage();
    p.on('pageerror', e => wrong.push('error: ' + e.message));
    p.on('response', r => r.status() >= 400 && wrong.push(r.status() + ' ' + r.url()));
    await p.goto(`https://boaznahum.github.io/cubes-solutions/guides/${guide}/${f}.html`);
    const r = await p.evaluate(async () => {
      const all = [...document.images]; all.forEach(i => { i.loading = 'eager'; });
      await Promise.all(all.map(i => i.decode().catch(() => {})));
      return { pictures: all.filter(i => !i.naturalWidth).map(i => 'not loaded: ' + i.src), width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight,
        links: [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href')).filter(h => h.length > 1 && !document.getElementById(h.slice(1))).map(h => 'leads nowhere: ' + h) };
    });
    wrong.push(...r.pictures, ...r.links, ...(r.width > W ? [`${r.width} px wide`] : []));
    for (let y = 0, k = 0; y < r.height; y += PART, k++)
      await p.screenshot({ path: path.join(out, `${name}-${String(k).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 75, fullPage: true, clip: { x: 0, y, width: W, height: Math.min(PART, r.height - y) } });
    bad += wrong.length;
    console.log([`${name}: ${wrong.length ? 'WRONG' : 'ok'}`, ...wrong.map(w => '  ' + w)].join('\n'));
  })));
  await b.close();
  process.exit(bad ? 1 : 0);
})();
