// The third picture of #156 (Boaz: "How 5 6 are on corner or edge with white face ?"): outlines 1, 5 and 6 ("And 1 ?") on a corner and an edge with a white side.
//   NODE_PATH=$(npm root -g) node tools/manager/outline_pieces.cjs OUT.png
const { chromium } = require('playwright');
const c = require('../../guides/beginner-3x3/look.json').colours;
const U = 62, X = [U * .87, -U * .5], Z = [-U * .87, -U * .5], Y = [0, U];   // from the corner in front: right, left, down
const at = (o, a, b, i, j) => [o[0] + a[0] * i + b[0] * j, o[1] + a[1] * i + b[1] * j];
const quad = (a, b, i, j, k) => 'M' + [[i + k, j + k], [i + 1 - k, j + k], [i + 1 - k, j + 1 - k], [i + k, j + 1 - k]].map(([p, q]) => at([170, 200], a, b, p, q).map(v => v.toFixed(1)).join(' ')).join('L') + 'Z';
const faces = { top: [X, Z, c.white], left: [Z, Y, c.orange], right: [X, Y, c.green] };   // white on top, orange in front, green on the right
const path = (d, fill, line, w) => `<path d="${d}" fill="${fill}" stroke="${line}" stroke-width="${w}" stroke-linejoin="round"/>`;
const cube = (marks, a, b) => { let s = '';
  for (const [x, y, f] of Object.values(faces)) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) s += path(quad(x, y, i, j, 0), '#17171a', '#17171a', 3) + path(quad(x, y, i, j, .06), f, f, 2);
  for (const [f, i, j] of marks) { const d = quad(faces[f][0], faces[f][1], i, j, .15); s += (b ? path(d, 'none', b, 12) : '') + path(d, 'none', a, 6.5); }
  return `<svg width="340" height="400" viewBox="0 0 340 400">${s}</svg>`; };
const corner = [['top', 0, 0], ['left', 0, 0], ['right', 0, 0]], edge = [['top', 0, 1], ['left', 1, 0]];
const rows = [['1', 'pink', '#ff2bd6'], ['5', 'white, dark edges', '#fff', '#111'], ['6', 'pink, white edges', '#ff2bd6', '#fff']];
(async () => {
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 860, height: 100 }, deviceScaleFactor: 2 });
  await page.setContent(`<body style="margin:0;padding:8px;background:#fff;font:20px sans-serif"><div style="display:flex;font-weight:600"><div style="width:150px"></div><div style="width:340px;text-align:center">Corner</div><div style="width:340px;text-align:center">Edge</div></div>${rows.map(([n, t, x, y]) => `<div style="display:flex;align-items:center"><div style="width:150px"><b style="font-size:28px">${n}</b><br>${t}</div>${cube(corner, x, y)}${cube(edge, x, y)}</div>`).join('')}</body>`);
  await page.screenshot({ path: process.argv[2], fullPage: true }); await b.close();
})();
