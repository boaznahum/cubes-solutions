// Looks at pictures of the guide side by side: node tools/bandaged-3x3-tiles/shots.cjs OUT.png name1 name2 ... [--wide] [--dark] [--dir=FOLDER]
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const [out, ...a] = process.argv.slice(2), wide = a.includes('--wide'), dark = a.includes('--dark'), names = a.filter(x => !x.startsWith('--'));
  const dir = path.resolve((a.find(x => x.startsWith('--dir=')) || '').slice(6) || path.join(__dirname, '../../guides/bandaged-3x3-tiles/img')), b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: wide ? 860 : 1500, height: 600 }, colorScheme: dark ? 'dark' : 'light' });
  require('fs').writeFileSync(out + '.html', `<body style="margin:8px;background:${dark ? '#1b1b19' : '#fbfaf7'};display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start">` + names.map(n => `<img ${wide ? '' : 'width=340'} src="file://${dir}/${n}${wide ? '-wide' : ''}.svg">`).join(''));
  await p.goto('file://' + path.resolve(out + '.html')); await p.waitForTimeout(300);
  await p.screenshot({ path: out, fullPage: true }); await b.close();
})();
