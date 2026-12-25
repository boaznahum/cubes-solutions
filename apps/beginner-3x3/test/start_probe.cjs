// The button back (#36): from every screen, does it go to the start of the step, and from a start to the step before? Ready cubes, also after changes between the two ways.   node test/start_probe.cjs [live]
const { open, ready, next } = require('./site.cjs');
(async () => {
  const s = await open(process.argv[2]), p0 = await s.page(); await p0.click('#choose'); await p0.waitForSelector('#list button'); const names = await p0.locator('#list button b').allTextContents(); let bad = 0;
  await Promise.all(names.map(async (name, n) => {
    const q = await s.page(); await ready(q, n); for (const [k, way] of [[5, 'advanced'], [4, 'beginner'], [6, 'advanced'], [5]]) { for (let i = 0; i < k; i++) await next(q); if (way) { await q.click(`[data-way=${way}]`); await q.waitForTimeout(100); } }
    const all = await q.evaluate(() => { const b = document.getElementById('back'), l = []; for (;;) { l.unshift({ step: +(/(\d) of 6/.exec(document.getElementById('where').textContent) || [])[1] || 0, title: document.getElementById('title').textContent.trim(), hash: location.hash }); if (b.disabled) return l; b.click(); } });
    const start = k => { while (k && all[k - 1].step === all[k].step) k--; return k; }, wrong = [], url = q.url().split(/[?#]/)[0];
    for (let k = 1; k < all.length; k++) {      // the address of each screen opens it, waiting
      await q.goto('about:blank'); await q.goto(url + all[k].hash); await q.waitForSelector('#guide:not([hidden])'); await q.waitForFunction(() => !document.getElementById('first').disabled);
      const x = await q.evaluate(() => { document.getElementById('first').click(); return JSON.parse(localStorage.getItem('beginner-3x3')).at; }), st = start(k), before = st ? start(st - 1) : 0;
      if (x !== st && !(k === st && x === before)) wrong.push(`screen ${k} (step ${all[k].step}, it starts at ${st}) -> ${x} (step ${all[x].step}, ${all[x].title})`);
    }
    bad += wrong.length; console.log(`${n} ${name}: ${all.map(x => x.step).join('')}${wrong.map(w => '\n   ' + w).join('')}`);
  })); await s.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log(e.message); process.exit(1); });
