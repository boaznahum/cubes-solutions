// The QA's look at guides/4x4/ before it goes live: nothing sticks out at 390 and 320 wide, every link to a page of ours opens at its
// place, and two screenshots to read: the whole page, and its row in the list of guides.
// Run:  node tools/4x4/qa_look.cjs OUT_FOLDER [ROOT]      (ROOT: another checkout to look at; some seconds)
const { chromium } = require('playwright'), path = require('path');
const out = process.argv[2], root = path.resolve(process.argv[3] || path.join(__dirname, '../..'));
if (!out) { console.error('say the folder for the screenshots'); process.exit(2); }
(async () => {
  const b = await chromium.launch(), base = 'file://' + root + '/guides/', dead = []; let bad = false;
  for (const w of [390, 320]) {
    const p = await b.newPage({ viewport: { width: w, height: 844 } }); await p.goto(base + '4x4/index.html');
    const over = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); bad = bad || over > 0;
    console.log(w, 'wide, sticks out by', over);
    if (w !== 390) continue;
    await p.screenshot({ path: path.join(out, '4x4-page.png'), fullPage: true });
    const links = await p.$$eval('a[href]', a => [...new Set(a.map(x => x.href))].filter(h => h.startsWith('file:')));
    for (const l of links) {
      const q = await b.newPage(), u = l.replace(/\/(#|$)/, '/index.html$1');
      try {
        await q.goto(u); const id = decodeURIComponent(new URL(u).hash.slice(1));
        if (id && !await q.evaluate(i => !!document.getElementById(i), id)) dead.push(l);
      } catch (e) { dead.push(l); }
      await q.close();
    }
    console.log(links.length, 'links, dead:', dead.length ? dead : 'none');
  }
  const g = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); await g.goto(base + '4x4/index.html');
  let n = 0;
  for (const f of await g.$$('figure')) {             // each figure as on a phone: 4x4-figure-1.png ...
    await f.scrollIntoViewIfNeeded(); await g.waitForTimeout(150); await f.screenshot({ path: path.join(out, `4x4-figure-${++n}.png`) });
    const box = await f.boundingBox(); console.log('figure', n, Math.round(box.width), 'x', Math.round(box.height));
  }
  const p = await b.newPage({ viewport: { width: 390, height: 844 } }); await p.goto(base + 'index.html');
  await (await p.$('a[href="4x4/"]')).scrollIntoViewIfNeeded(); await p.screenshot({ path: path.join(out, '4x4-list.png') });
  await b.close(); process.exit(bad || dead.length ? 1 : 0);
})();
