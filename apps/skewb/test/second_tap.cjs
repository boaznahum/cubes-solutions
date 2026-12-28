// Voice off: a second tap on Next while the Skewb still turns goes at once to the next page (Boaz, 2026-12-27: "yes, jump straight to the next move").   NODE_PATH=$(npm root -g) node test/second_tap.cjs [live]
// The same pages twice: one tap, then a second one 300 ms later. How long until the next page comes, and is it one page further? Exit 1: the second tap changes nothing.
const { open, ready } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]), run = async second => {
    const p = await site.page(); await ready(p, 4); await p.click('#sound');
    const l = await p.evaluate(async second => {
      const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), play = Drawing.prototype.play, $ = id => document.getElementById(id), sleep = ms => new Promise(r => setTimeout(r, ms)), at = () => JSON.parse(localStorage['skewb']).at; let turning = 0; const out = [];
      Drawing.prototype.play = async function (...a) { turning++; try { return await play.apply(this, a); } finally { turning--; } };
      for (let n = 0; n < 12; n++) {
        while ($('next').disabled) await sleep(20); const page = at(), t = performance.now(); $('next').click(); while (!turning && at() === page && performance.now() - t < 1500) await sleep(10);
        if (at() !== page) continue; let began = performance.now(), tapped = false; await sleep(300); if (second && at() === page && turning) { tapped = true; began = performance.now() - 300; $('next').click(); }      // from the tap itself; it draws the new page, and without a graphics card that takes 0.1 to 0.4 s: hence 700 below, half of the time without the jump
        while (at() === page && performance.now() - t < 20000) await sleep(10); out.push({ page, tapped, ms: Math.round(performance.now() - began - 300), moved: at() - page });
      }
      return out;
    }, second); if (p.errors.length) throw new Error(p.errors.join(' ')); await p.context().close(); return l;
  };
  const [one, two] = await Promise.all([run(false), run(true)]); let bad = 0, seen = 0; await site.close();
  for (const b of two.filter(x => x.tapped)) { const a = one.find(x => x.page === b.page); seen++; const ok = b.ms < 700 && b.moved === 1; if (!ok) bad++; console.log(`${ok ? 'ok   ' : 'WRONG'} page ${b.page}: the next page ${b.ms} ms after the second tap${a ? `, ${a.ms} ms without it` : ''}, ${b.moved} page further`); }
  if (!seen) { console.log('WRONG: no turn was tapped'); bad++; } process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
