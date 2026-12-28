// How long does the Polaris app draw one outline, in ms (the median of 60)? To compare two checkouts: is a new outline slower?
//   NODE_PATH=$(npm root -g) node tools/cube-infra/outline_ms.cjs [ROOT ...]      ROOT: a checkout of this repository; none: this one
const path = require('path'), roots = process.argv.slice(2).length ? process.argv.slice(2) : [path.join(__dirname, '../..')];
(async () => {
  for (const root of [...roots, ...roots]) {      // each twice, in turn: a busy moment shows
    const { open } = require(path.resolve(root, 'apps/polaris-cube/test/site.cjs')), site = await open(''), p = await site.page(undefined, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(6)'); await p.waitForFunction(() => globalThis.app?.steps?.length);
    const l = await p.evaluate(async () => {
      const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), was = Drawing.prototype.outline, one = [];
      Drawing.prototype.outline = function (...a) { const c = this.g; if (a[4] && !one.length) for (let i = 0; i < 60; i++) { const t = performance.now(); was.apply(this, a); c.getImageData(0, 0, 1, 1); one.push(performance.now() - t); } return was.apply(this, a); };
      const next = document.getElementById('next'); for (let k = 0; k < 200 && !one.length; k++) { if (next && !next.disabled) next.click(); await new Promise(r => setTimeout(r, 100)); }
      return one.sort((a, b) => a - b);
    });
    console.log(root, l.length && typeof l[0] === 'number' ? `${l[l.length >> 1].toFixed(1)} ms` : 'no outline seen'); await site.close();
  }
})().catch(e => { console.error(e.message); process.exit(1); });
