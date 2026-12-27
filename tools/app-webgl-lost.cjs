/* A phone may take the WebGL picture away while an app is in the background. Is the cube still drawn after that? Both apps, half a minute.
     NODE_PATH=$(npm root -g) node tools/app-webgl-lost.cjs [ADDRESS]      ADDRESS: the site (without it), or http://localhost:8000/ (python3 -m http.server in the repository)
   It starts the first ready cube, takes the WebGL picture away, goes to the next step and counts the coloured points of the drawn cube. Exit 1: a cube is gone. */
const { chromium } = require('playwright');
const SITE = process.argv[2] || 'https://boaznahum.github.io/cubes-solutions/', APPS = ['beginner-3x3', 'bandaged-5x5-step2'];
const keep = () => { const get = HTMLCanvasElement.prototype.getContext, all = window.gl = new Set(); HTMLCanvasElement.prototype.getContext = function (kind, ...a) { const g = get.call(this, kind, ...a); if (g && /webgl/.test(kind)) all.add(g); return g; }; };
/** Coloured points on the canvases that are seen (not grey, not empty) */
const coloured = () => [...document.querySelectorAll('canvas')].filter(c => c.offsetParent && c.width).reduce((n, c) => { const d = c.getContext('2d')?.getImageData(0, 0, c.width, c.height).data || []; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 200 && Math.max(d[i], d[i + 1], d[i + 2]) - Math.min(d[i], d[i + 1], d[i + 2]) > 60) n++; return n; }, 0);

async function look(browser, app) {
  const p = await browser.newPage({ viewport: { width: 390, height: 664 } }); await p.addInitScript(keep);
  await p.goto(`${SITE}apps/${app}/`); await p.waitForTimeout(1500); await p.click('#choose');
  await p.locator('#library button:visible, #bank button:visible').first().click(); await p.waitForTimeout(1500);
  if (await p.locator('#yes').isVisible()) await p.click('#yes');
  await p.waitForFunction(`(${coloured})() > 5000`, null, { timeout: 40000 }); const before = await p.evaluate(coloured);
  const lost = await p.evaluate(() => [...window.gl].filter(g => { const x = g.getExtension('WEBGL_lose_context'); x?.loseContext(); return x; }).length);
  await p.waitForTimeout(500); await p.click('#skip'); await p.waitForTimeout(6000);
  const after = await p.evaluate(coloured); await p.close();
  const ok = lost && after > before / 3; console.log(`${ok ? 'right' : 'WRONG'}  ${app}: coloured points ${before} before, ${after} after ${lost} WebGL picture(s) taken away`); return ok;
}
(async () => { const b = await chromium.launch(), all = await Promise.all(APPS.map(a => look(b, a).catch(e => { console.log(`WRONG  ${a}: ${e.message.split('\n')[0]}`); return false; }))); await b.close(); process.exit(all.every(Boolean) ? 0 : 1); })();
