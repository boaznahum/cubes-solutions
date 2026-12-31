/* For the review of the Polaris guide: the page at iPhone width, whole, and both cheat sheets, as pictures to look at.
   Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/review_shots.cjs OUTDIR [REPO]
   REPO: another checkout to look at (a worktree of the commit under review); default: this one.
   Writes guide.png, cheat-sheet.png and cheat-sheet-bw.png, and prints the pictures of the page that are missing. */
const {chromium} = require('playwright'), path = require('path');
const out = process.argv[2], repo = path.resolve(process.argv[3] || path.join(__dirname, '../..'));
if (!out) { console.error('usage: node review_shots.cjs OUTDIR [REPO]'); process.exit(1); }
(async () => {
  const b = await chromium.launch();
  for (const [name, file, width] of [['guide', 'index', 390], ['cheat-sheet', 'cheat-sheet', 800], ['cheat-sheet-bw', 'cheat-sheet-bw', 800]]) {
    const p = await b.newPage({viewport: {width, height: 900}});
    await p.goto('file://' + path.join(repo, 'guides/polaris-cube', file + '.html'));
    await p.evaluate(async () => { document.querySelectorAll('img').forEach(i => i.loading = 'eager');
      await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))); });
    console.log(name, 'missing:', await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src)));
    await p.screenshot({path: path.join(out, name + '.png'), fullPage: true});
    await p.close();
  }
  await b.close();
})();
