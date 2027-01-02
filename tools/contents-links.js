// Check the "↑ Contents" rule in how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md: on a phone (390 x 844), a reader is never more than
// 2 screens from a link back to the contents. Measures every guide page from the contents box
// to its first "↑ Contents" link, between links, and from the last link to the end.
// A gap that holds only one item taller than that (one picture, one list) is allowed; a sentence that ends in a colon belongs to the
// picture after it. Only told, not a failure: links nearer to each other than a third of a screen (also on a laptop, 1280 x 720), and a
// link between such a sentence and its picture. A link at the end of a section stays, also in a short one (guide-check.py).  With names of guides (polaris-cube ...): only these.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/contents-links.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const W = 390, H = 844, MAX = 2;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: W, height: H } });
  let bad = 0;
  const only = process.argv.slice(2);
  for (const d of fs.readdirSync('guides').sort()) {
    if (only.length && !only.includes(d)) continue;
    const f = path.resolve('guides', d, 'index.html');
    if (!fs.existsSync(f) || !fs.readFileSync(f, 'utf8').includes('id="contents"')) continue;
    await pg.goto('file://' + f); await pg.waitForLoadState('load');
    const r = await pg.evaluate(({ H, MAX }) => {
      const Y = e => e.getBoundingClientRect().top + scrollY;
      const nav = document.getElementById('contents');
      // items: main's children after the contents box, with grids counted figure by figure
      const items = [];
      let on = false;
      for (const e of document.querySelector('main').children) {
        if (e === nav) { on = true; continue; }
        if (!on) continue;
        if (e.matches('div.grid2')) items.push(...e.children); else items.push(e);
      }
      let last = nav.getBoundingClientRect().bottom + scrollY, n = 0, worst = 0;
      const out = [];
      const end = y => {
        const g = (y - last) / H; worst = Math.max(worst, g);
        if (g > MAX && n > 1) out.push(`${g.toFixed(1)} screens before "${(cur || '').slice(0, 40)}"`);
      };
      let cur = 'the end';
      const leads = (e, f) => e.tagName === 'P' && /:\s*$/.test(e.textContent) && f?.tagName === 'FIGURE';
      for (const [i, e] of items.entries()) {
        if (e.matches('p.back')) { cur = 'a link at ' + (Y(e) / H).toFixed(1); end(Y(e)); last = Y(e); n = 0; continue; }
        if (!/^H[1-6]$/.test(e.tagName) && !leads(e, items[i + 1])) n++;
      }
      cur = 'the end'; end(document.querySelector('main').getBoundingClientRect().bottom + scrollY);
      const parted = items.filter((e, i) => items[i + 1]?.matches('p.back') && leads(e, items[i + 2])).map(e => `a link between "${e.textContent.trim().slice(-40)}" and its picture`);
      return { out, parted, worst: worst.toFixed(1) };
    }, { H, MAX });
    const near = [];
    for (const [w, h] of [[W, H], [1280, 720]]) {
      await pg.setViewportSize({ width: w, height: h });
      near.push(...await pg.evaluate(([w, h]) => { const l = [...document.querySelectorAll('main > p.back')], y = e => e.getBoundingClientRect().top; return l.slice(1).map((e, i) => [Math.round(y(e) - y(l[i])), e]).filter(([g]) => g < h / 3).map(([g, e]) => `${g} px apart on ${w} x ${h}, after "${(e.previousElementSibling?.textContent || '').trim().slice(0, 40)}"`); }, [w, h]));
    }
    await pg.setViewportSize({ width: W, height: H });
    bad += r.out.length > 0;
    console.log(`guides/${d}`, r.out.length ? 'TOO FAR: ' + r.out.join('; ') : `OK (at most ${r.worst} screens)`);
    for (const t of only.length ? [...r.parted, ...near] : []) console.log('  - told: ' + t);
  }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
