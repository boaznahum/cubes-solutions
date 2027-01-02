// Pictures for the auditor's eye, no test: the Polaris guide on a phone in dark mode at some headings, both cheat sheets on a phone
// in dark mode, and both cheat sheets as A4 paper (PDF; `pdftoppm -r 130 -png FILE.pdf NAME` makes a picture of it).
// Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/audit_look.cjs OUTDIR [id of a heading ...]      default headings: check moves-front corners-example leaves-both
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const G = 'file://' + path.join(__dirname, '../../guides/polaris-cube/'), [out, ...ids] = process.argv.slice(2);
if (!out) { console.error('Where to? node audit_look.cjs OUTDIR'); process.exit(2); } fs.mkdirSync(out, { recursive: true });
const ready = p => p.evaluate(async () => { const all = [...document.images]; await Promise.all(all.map(i => { i.loading = 'eager'; return i.decode().catch(() => 0); })); });
(async () => {
  const b = await chromium.launch(), phone = { viewport: { width: 390, height: 844 }, colorScheme: 'dark' };
  let p = await b.newPage(phone); await p.goto(G + 'index.html'); await ready(p);
  for (const id of ids.length ? ids : ['check', 'moves-front', 'corners-example', 'leaves-both']) { await p.evaluate(i => document.getElementById(i).scrollIntoView(), id); await p.waitForTimeout(150); await p.screenshot({ path: path.join(out, `dark-${id}.png`) }); }
  await p.close();
  for (const f of ['cheat-sheet', 'cheat-sheet-bw']) {
    p = await b.newPage(phone); await p.goto(G + f + '.html'); await ready(p); await p.screenshot({ path: path.join(out, f + '-dark.png'), fullPage: true }); await p.close();
    p = await b.newPage({ viewport: { width: 794, height: 1123 } }); await p.goto(G + f + '.html'); await ready(p); await p.pdf({ path: path.join(out, f + '.pdf'), format: 'A4' }); await p.close();
  }
  await b.close(); console.log('written to', out);
})();
