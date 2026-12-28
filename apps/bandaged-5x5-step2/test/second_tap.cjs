// Voice off: a second tap on Next while the cube still turns goes at once to the next page (Boaz, 2026-12-27: "yes, jump straight to the next move").   NODE_PATH=$(npm root -g) node test/second_tap.cjs [live]
// The same pages twice: one tap, then a second one 300 ms later. How long until the next page comes, and is its cube the right one? Exit 1: the second tap changes nothing, or a wrong cube.   (from the beginner 3x3 app)
const { open, ready } = require('./site.cjs'), CUBES = [1, 5];
(async () => {
  const site = await open(process.argv[2]), run = async (cube, way, second) => {
    const p = await site.page(); await ready(p, cube); await p.click('#sound'); if (way) { await p.click('[data-way=quick]'); await p.waitForTimeout(300); }
    const l = await p.evaluate(async second => {
      const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), show = Drawing.prototype.show, $ = id => document.getElementById(id), sleep = ms => new Promise(r => setTimeout(r, ms)), at = () => JSON.parse(localStorage['bandaged-step2']).at;
      let turning = false, cube = ''; const out = [], begin = performance.now();
      Drawing.prototype.show = function (c, m, t, ...more) { turning = !!(t && t.angle); cube = JSON.stringify(c); return show.call(this, c, m, t, ...more); };
      for (let n = 0; n < 40 && performance.now() - begin < 40000; n++) {
        while ($('next').disabled) await sleep(20); const page = at(), t = performance.now(); $('next').click(); while (!turning && at() === page && performance.now() - t < 1500) await sleep(10);
        if (at() !== page) { await sleep(60); continue; } const began = performance.now(); let tapped = false; await sleep(300); if (second && at() === page && turning) { tapped = true; $('next').click(); }
        while (at() === page && performance.now() - t < 20000) await sleep(10); const ms = Math.round(performance.now() - began - 300); await sleep(60); out.push({ page, tapped, ms, moved: at() - page, cube });
      }
      return out;
    }, second); if (p.errors.length) throw new Error(p.errors.join(' ')); await p.context().close(); return l;
  };
  let bad = 0, seen = 0; const slow = [], without = [];
  await Promise.all(CUBES.flatMap(c => [0, 1].map(async way => {
    const [one, two] = await Promise.all([run(c, way, false), run(c, way, true)]);
    for (const b of two.filter(x => x.tapped)) { const a = one.find(x => x.page === b.page); seen++; slow.push(b.ms); if (a) without.push(a.ms); const right = !a || a.cube === b.cube; if (b.ms < 250 && b.moved === 1 && right) continue; bad++; console.log(`WRONG cube ${c}, ${way ? 'Advanced' : 'Step by step'}, page ${b.page}: the next page ${b.ms} ms after the second tap, ${b.moved} page further, the right cube: ${right}`); }
  })));
  await site.close(); const m = l => `${Math.min(...l)} to ${Math.max(...l)} ms`;
  if (!seen) { console.log('WRONG: no turn was tapped'); bad++; } else console.log(`${bad ? 'WRONG' : 'ok'}: ${seen - bad} of ${seen} pages: the next page ${m(slow)} after the second tap${without.length ? `, ${m(without)} without it` : ''}, with the right cube`);
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
