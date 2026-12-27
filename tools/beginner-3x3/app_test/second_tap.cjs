// The corrected copy of apps/beginner-3x3/test/second_tap.cjs, offered to the QA (#182): the clock starts at the second tap, the two runs come one after the other, and the screen has scale 1, so a slow computer doesn't make it WRONG.
// NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/second_tap.cjs [live]      When the QA has taken it over, this file goes.
// The same pages twice: one tap, then a second one 300 ms later. How long until the next page comes, and is its cube the right one? Exit 1: the second tap changes nothing.
const { open, ready } = require('../../../apps/beginner-3x3/test/site.cjs');
(async () => {
  const site = await open(process.argv[2]), run = async second => {
    const p = await site.page('', { ...require('playwright').devices['iPhone 13'], deviceScaleFactor: 1 }); await ready(p, 5); await p.click('#sound');
    const l = await p.evaluate(async second => {
      const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), play = Drawing.prototype.play, $ = id => document.getElementById(id), sleep = ms => new Promise(r => setTimeout(r, ms)), at = () => JSON.parse(localStorage['beginner-3x3']).at; let turning = 0; const out = [];
      Drawing.prototype.play = async function (...a) { turning++; try { return await play.apply(this, a); } finally { turning--; } };
      for (let n = 0; n < 12; n++) {
        while ($('next').disabled) await sleep(20); const page = at(), t = performance.now(); $('next').click(); while (!turning && at() === page && performance.now() - t < 1500) await sleep(10);
        if (at() !== page) continue; const began = performance.now(); let tapped = false, tap = began + 300; await sleep(300); if (second && at() === page && turning) { tapped = true; tap = performance.now(); $('next').click(); }
        while (at() === page && performance.now() - t < 20000) await sleep(10); out.push({ page, tapped, ms: Math.round(performance.now() - tap), moved: at() - page });
      }
      return out;
    }, second); if (p.errors.length) throw new Error(p.errors.join(' ')); await p.context().close(); return l;
  };
  const [one, two] = [await run(false), await run(true)]; let bad = 0, seen = 0; await site.close();
  for (const b of two.filter(x => x.tapped)) { const a = one.find(x => x.page === b.page); seen++; const ok = b.ms < 250 && b.moved === 1; if (!ok) bad++; console.log(`${ok ? 'ok   ' : 'WRONG'} page ${b.page}: the next page ${b.ms} ms after the second tap${a ? `, ${a.ms} ms without it` : ''}, ${b.moved} page further`); }
  if (!seen) { console.log('WRONG: no turn was tapped'); bad++; } process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
