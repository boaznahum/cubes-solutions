/* Tests a guide on the live site, after a push to main:
   1. every site file of guides/<guide>/ and guides/assets/ equals origin/main;
   2. each page of the guide at phone width: no failed file, no script error, no broken picture, nothing wider than the phone;
   3. prints each page to OUT/live-<page>.pdf (A4) and says how many pages. Look at the PDFs by eye.

   git fetch origin main
   NODE_PATH=$(npm root -g) NODE_USE_ENV_PROXY=1 node tools/guide-live-test.js skewb OUT_FOLDER
   (NODE_USE_ENV_PROXY: only in the cloud, where the network goes through a proxy) */
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path');

const [guide, out] = process.argv.slice(2);
if (!guide || !out) { console.error('usage: guide-live-test.js GUIDE OUT_FOLDER'); process.exit(2); }
const SITE = 'https://boaznahum.github.io/cubes-solutions/';
const git = (...a) => execFileSync('git', a, { maxBuffer: 1 << 28 });
let faults = 0;
const fault = t => { faults++; console.log('FAULT ' + t); };

(async () => {
  const files = git('ls-tree', '-r', '--name-only', 'origin/main', `guides/${guide}`, 'guides/assets')
    .toString().trim().split('\n').filter(f => !/\.(md|py)$/.test(f));
  const todo = [...files];
  await Promise.all(Array.from({ length: 12 }, async () => {
    for (let f; (f = todo.pop());) {
      const r = await fetch(SITE + f);
      if (!r.ok) { fault(`${f}: ${r.status}`); continue; }
      if (!Buffer.from(await r.arrayBuffer()).equals(git('show', `origin/main:${f}`))) fault(`${f}: not the same as main`);
    }
  }));
  console.log(`${files.length} files compared with main`);

  const browser = await chromium.launch();
  const pages = files.filter(f => f.startsWith(`guides/${guide}/`) && f.endsWith('.html'));
  await Promise.all(pages.map(async f => {
    const p = await browser.newPage({ viewport: { width: 390, height: 844 } });
    p.on('response', r => r.status() >= 400 && fault(`${f}: ${r.status()} ${r.url()}`));
    p.on('requestfailed', r => fault(`${f}: failed ${r.url()}`));
    p.on('pageerror', e => fault(`${f}: ${e}`));
    await p.goto(SITE + f, { waitUntil: 'networkidle' });
    const [width, broken] = await p.evaluate(() => [document.documentElement.scrollWidth,
      [...document.images].filter(i => i.complete && !i.naturalWidth).map(i => i.src)]);
    if (width > 390) fault(`${f}: ${width} px wide`);
    broken.forEach(b => fault(`${f}: broken picture ${b}`));
    const pdf = path.join(out, `live-${path.basename(f, '.html')}.pdf`);
    const data = await p.pdf({ path: pdf, format: 'A4', preferCSSPageSize: true });
    console.log(`${f}: ${(data.toString('latin1').match(/\/Type\s*\/Page\b/g) || []).length} printed pages, ${pdf}`);
  }));
  await browser.close();
  console.log(faults ? `${faults} faults` : 'ok');
  process.exit(faults ? 1 : 0);
})();
