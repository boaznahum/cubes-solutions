// What a reader sees after a tap on a link from the guide into the 2x2x3 app: a phone screen for each address, side by side, with its address above.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2x3/app_links.cjs OUTDIR [ADDRESS ...]      ADDRESS: c07/1.1; none: all links of the guide
const {chromium} = require('playwright'), path = require('path'), fs = require('fs'), {serve} = require('../../apps/shared/test/cubes.cjs');
const [out, ...want] = process.argv.slice(2), root = path.join(__dirname, '../..'), ROW = 8;
(async () => {
  const html = fs.readFileSync(path.join(root, 'guides/2x2x3/index.html'), 'utf8');
  const all = want.length ? want.map(a => '#ready=' + a.replace('/', '&step=')) : [...new Set([...html.matchAll(/apps\/2x2x3\/(#ready=[^"]+)"/g)].map(m => m[1].replace(/&amp;/g, '&')))];
  const s = await serve(root), b = await chromium.launch(), shots = []; let bad = 0;
  const one = async (a, k) => {
    const c = await b.newContext({viewport: {width: 390, height: 780}, hasTouch: true, isMobile: true}), p = await c.newPage();
    p.on('pageerror', e => { bad++; console.log('WRONG', a, e.message); });
    await p.goto(`http://localhost:${s.address().port}/apps/2x2x3/${a}`, {waitUntil: 'load'}); await p.waitForTimeout(3500);
    shots[k] = `<div><b>${a.replace('&', '&amp;')}</b><br><img src="data:image/jpeg;base64,${(await p.screenshot({type: 'jpeg', quality: 80})).toString('base64')}"></div>`; await c.close();
  };
  const todo = all.map((a, k) => [a, k]); await Promise.all([1, 2, 3].map(async () => { for (let t; (t = todo.shift());) await one(...t); }));
  for (let k = 0; k * ROW < all.length; k++) {
    const p = await b.newPage({viewport: {width: 4 * 400, height: 800}});
    await p.setContent(`<body style="margin:0;font:16px sans-serif;display:grid;grid-template-columns:repeat(4,390px);gap:10px">${shots.slice(k * ROW, k * ROW + ROW).join('')}`);
    await p.screenshot({path: path.join(out, `links-${k}.png`), fullPage: true}); await p.close();
  }
  console.log(`${all.length} links opened, ${bad} errors`); await b.close(); s.close(); process.exit(bad ? 1 : 0);
})();
