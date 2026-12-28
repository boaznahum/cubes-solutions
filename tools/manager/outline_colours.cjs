// The second picture of #156 (Boaz: "suggest a different color that looks good on all colors or let me chose"): each outline on all six colours.
//   NODE_PATH=$(npm root -g) node tools/manager/outline_colours.cjs OUT.png
const { chromium } = require('playwright');
const c = require('../../guides/beginner-3x3/look.json').colours;
const names = ['white', 'yellow', 'orange', 'red', 'green', 'blue'];
const rows = [['Now', 'orange', '#ff8a10'], ['1', 'pink', '#ff2bd6'], ['2', 'purple', '#7a00e6'], ['3', 'light blue', '#00d5ff'], ['4', 'black', '#000'], ['5', 'white, dark edges', '#fff', '#111'], ['6', 'pink, white edges', '#ff2bd6', '#fff']];
const sq = (fill, a, b) => `<svg width="96" height="96" viewBox="0 0 96 96"><rect width="96" height="96" rx="12" fill="#17171a"/><rect x="5" y="5" width="86" height="86" rx="12" fill="${fill}"/>${b ? `<rect x="14" y="14" width="68" height="68" rx="7" fill="none" stroke="${b}" stroke-width="14"/>` : ''}<rect x="14" y="14" width="68" height="68" rx="7" fill="none" stroke="${a}" stroke-width="8"/></svg>`;
(async () => {
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 800, height: 100 }, deviceScaleFactor: 2 });
  await page.setContent(`<body style="margin:0;padding:12px;background:#fff;font:19px sans-serif">${rows.map(([n, t, a, d]) => `<div style="display:flex;align-items:center;gap:6px;margin-bottom:8px"><div style="width:165px"><b style="font-size:26px">${n}</b><br>${t}</div>${names.map(k => sq(c[k], a, d)).join('')}</div>`).join('')}</body>`);
  await page.screenshot({ path: process.argv[2], fullPage: true }); await b.close();
})();
