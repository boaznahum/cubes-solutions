// A reader who stopped in the middle of a row in 1.36, where each turn of a new row was a page of its own, goes on at the same turn (#259).   NODE_PATH=$(npm root -g) node test/old_row.cjs
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../shared/test/cubes.cjs');
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch(), wrong = []; let n = 0;
  await Promise.all([0, 1, 2].map(async part => {
    const p = await (await b.newContext({ viewport: { width: 390, height: 664 } })).newPage(), url = `http://localhost:${s.address().port}/apps/skewb/`; p.on('pageerror', e => wrong.push(e.message));
    await p.route('**/src/app.js*', async r => { const a = await r.fetch(); await r.fulfill({ response: a, body: await a.text() + '\nwindow.app = { sum, steps: () => steps, at: () => at, waits: () => waits, packed: () => packed(inside(steps[at], waits ?? steps[at].turn.length)) };' }); });
    await p.goto(url + '#ready=c07'); await p.waitForFunction(() => window.app?.steps().length > 1);
    const old = await p.evaluate(async () => { const { packed } = await import(new URL('src/bank.js', location.href.split(/[?#]/)[0]).href), l = []; app.steps().forEach((x, i) => { if (!x.together) return; for (let d = 1; d < x.turn.length; d++) for (const made of [0, 1]) { const at = k => packed(x.cube.copy().turn(x.turn.slice(0, k).join(' '))); l.push({ look: `${x.title} ${at(d)}`, want: at(d - 1 + made), made, row: x.title }); } }); return l; });
    for (const o of old.filter((_, i) => i % 3 === part).slice(0, 8)) {
      await p.evaluate(o => { const k = JSON.parse(localStorage.getItem('skewb')); sessionStorage.setItem('k', JSON.stringify({ ...k, at: 999, turned: o.made, look: o.look })); location.hash = ''; }, o);
      const hash = await p.evaluate(() => { const k = JSON.parse(sessionStorage.getItem('k')), q = k.parts[0], { c } = { c: Object.values(q.colours) }; return `#cube=${k.from};${k.id || ''};999.${k.turned};${app.sum(k.look)};${c.join('')},${q.way},,0`; });
      await p.goto('about:blank'); await p.goto(url + hash); await p.waitForFunction(() => window.app?.steps().length > 1); const got = await p.evaluate(() => app.packed()); n++; if (got !== o.want) wrong.push(`${o.row}, ${o.made}: another Skewb, page ${await p.evaluate(() => app.at())}`);
    }
  }));
  console.log(wrong.length ? [...new Set(wrong)].map(t => 'WRONG: ' + t).join('\n') : `ok: ${n} places in the middle of a row are found again`); await b.close(); s.close(); process.exit(wrong.length || !n ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
