// The question of #156 as a picture: which outline can be seen on an orange square? A as now, B with a thin dark line, C white with dark.
//   NODE_PATH=$(npm root -g) node tools/manager/outline_abc.cjs OUT.png
const { chromium } = require('playwright');
const sides = [['#ff8a1f', 'M20 60 L110 105 L110 215 L20 165 Z'], ['#1c5fd6', 'M110 105 L200 60 L200 165 L110 215 Z'], ['#f4f4f4', 'M110 15 L200 60 L110 105 L20 60 Z']];
const O = '#ff9500', D = '#111';
const inset = (p, k) => { const n = p.match(/-?\d+/g).map(Number), x = (n[0] + n[2] + n[4] + n[6]) / 4, y = (n[1] + n[3] + n[5] + n[7]) / 4;
  return 'M' + [0, 2, 4, 6].map(i => `${x + (n[i] - x) * k} ${y + (n[i + 1] - y) * k}`).join(' L') + ' Z'; };
const line = (p, c, w, k) => `<path d="${inset(p, k)}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round"/>`;
const how = {
  'A  as it is now': p => line(p, O, 8, .86),
  'B  orange, thin dark line': p => line(p, O, 8, .86) + line(p, D, 3, .75),
  'C  white, dark edges': p => line(p, D, 12, .84) + line(p, '#fff', 6, .84),
};
const cube = f => `<svg viewBox="0 0 220 230" width="270">${sides.map(([c, p]) => `<path d="${p}" fill="${c}" stroke="#222" stroke-width="4" stroke-linejoin="round"/>`).join('')}${sides.map(([, p]) => f(p)).join('')}</svg>`;
(async () => {
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 900, height: 340 }, deviceScaleFactor: 2 });
  await page.setContent(`<body style="margin:0;background:#fff;font:600 21px sans-serif;display:flex;justify-content:space-around;text-align:center;padding-top:14px">${Object.entries(how).map(([t, f]) => `<div><div>${t}</div>${cube(f)}</div>`).join('')}</body>`);
  await page.screenshot({ path: process.argv[2] }); await b.close();
})();
