/* For the Polaris QA: the guide and both cheat sheets as a phone sees them (390 px).
   Prints each page's height, width, broken pictures and contents links that lead nowhere,
   and saves a full-page screenshot of each.
   Run: node tools/polaris-cube/guide_shots.cjs OUTDIR [REPO]      (SCHEME=dark: a dark phone)
   REPO is another checkout (a worktree of the branch under review); default: this one. */
const {chromium} = require('playwright');
const path = require('path');
const out = process.argv[2];
const repo = path.resolve(process.argv[3] || path.join(__dirname, '../..'));
if (!out) { console.error('usage: node guide_shots.cjs OUTDIR [REPO]'); process.exit(1); }
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 390, height: 800}, colorScheme: process.env.SCHEME || 'light'});
  for (const f of ['index.html', 'cheat-sheet.html', 'cheat-sheet-bw.html']) {
    await p.goto('file://' + path.join(repo, 'guides/polaris-cube', f));
    await p.evaluate(async () => { for (const i of document.images) { i.loading = 'eager'; await i.decode().catch(() => {}); } });
    const r = await p.evaluate(() => ({
      height: document.body.scrollHeight, width: document.documentElement.scrollWidth,
      broken: [...document.images].filter(i => !i.naturalWidth).map(i => i.src),
      deadLinks: [...document.querySelectorAll('a[href^="#"]')]
        .filter(a => !document.getElementById(a.getAttribute('href').slice(1))).map(a => a.getAttribute('href'))}));
    console.log(f, JSON.stringify(r));
    await p.screenshot({path: path.join(out, f + '.png'), fullPage: true});
  }
  await b.close();
})();
