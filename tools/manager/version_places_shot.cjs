// The picture for the choice of #213: where an app's version stands in the main list, A a line of its own, B beside the title.
// Run: node tools/manager/version_places_shot.cjs OUTDIR   writes OUTDIR/version-AB.png (not in git).
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const root = path.resolve(__dirname, '../..'), S = path.resolve(process.argv[2] || '.');
const ver = d => fs.readFileSync(`${root}/apps/${d}/src/version.js`, 'utf8').match(/VERSION = '([^']+)'/)[1];
(async () => {
  const b = await chromium.launch(), shots = [];
  for (const mode of ['own', 'beside']) {
    const p = await b.newPage({ viewport: { width: 360, height: 800 }, deviceScaleFactor: 2 });
    await p.goto(`file://${root}/guides/index.html`);
    const apps = await p.$$eval('#apps a', as => as.map(a => a.getAttribute('href').split('/')[2]));
    await p.$$eval('#apps a', (as, [v, mode]) => as.forEach((a, i) => {
      const el = document.createElement(mode === 'own' ? 'small' : 'span');
      el.textContent = (mode === 'own' ? '' : ' ') + 'version ' + v[i];
      el.style.cssText = 'color:#666;font-size:13px;font-weight:400' + (mode === 'own' ? ';display:block' : '');
      const t = a.querySelector(':scope > span');
      if (mode === 'own') t.insertBefore(el, t.querySelector('.flag')); else t.querySelector('strong').after(el);
    }), [apps.map(ver), mode]);
    shots.push((await (await p.$('#apps')).screenshot()).toString('base64'));
  }
  const p = await b.newPage({ viewport: { width: 760, height: 400 }, deviceScaleFactor: 2 });
  await p.setContent(`<body style="margin:0;padding:10px;font:bold 18px sans-serif;display:flex;gap:20px;align-items:flex-start;background:#ddd">` + ['A: a line of its own', 'B: beside the title'].map((t, i) => `<div style="width:360px">${t}<br><img width=360 src="data:image/png;base64,${shots[i]}"></div>`).join('') + '</body>');
  await p.screenshot({ path: S + '/version-AB.png', fullPage: true });
  await b.close();
})();
