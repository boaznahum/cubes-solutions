// Next without the voice, before the turns of a page are seen (#158): how soon do they come, and does every other button still do its own job?
//   NODE_PATH=$(npm root -g) node test/next.cjs [live]
const { devices } = require('playwright'), { open, ready } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]); let bad = 0; const say = (ok, what) => { if (!ok) bad++; console.log(`${ok ? 'ok ' : 'BAD'} ${what}`); };
  const start = async (sound = false) => {
    const p = await site.page('', { ...devices['iPhone 13'], deviceScaleFactor: 1 }); await ready(p, 5); if (!sound) await p.click('#sound');
    p.need = await p.evaluate(async () => {
      const at = f => new URL('src/' + f, location.href).href, [{ Drawing }, { readPage }, { script }, { ready }] = await Promise.all(['draw.js', 'page.js', 'guide.js', 'bank.js'].map(f => import(at(f)))), show = Drawing.prototype.show;
      window.seen = []; let now = null;      // each turn: [begins, ends], in ms
      Drawing.prototype.show = function (c, m, t, ...more) { if (t && t.angle) { if (!now) seen.push(now = [performance.now(), 0]); now[1] = performance.now(); } else now = null; return show.call(this, c, m, t, ...more); };
      const { cases } = readPage(await (await fetch('../../guides/bandaged-5x5/index.html')).text()); return script(ready((await (await fetch('cubes.json')).json())[5]), cases, 'learn').map(s => s.turn.length); });
    p.at = () => p.evaluate(() => JSON.parse(localStorage['bandaged-step2']).at);
    p.tap = id => p.evaluate(id => { seen.length = 0; window.t0 = performance.now(); document.querySelector(id).click(); }, id);
    p.times = () => p.evaluate(() => seen.map(([a, b]) => [Math.round(a - t0), Math.round(b - a)]));
    p.until = async (test, ms = 9000) => { for (const t = Date.now(); Date.now() - t < ms;) { if (await test()) return true; await p.waitForTimeout(40); } return false; };
    p.to = async many => { for (let k = 0; k < 90; k++) { const i = await p.at(); if (many(p.need[i])) return i; await p.click('#next'); await p.until(async () => await p.at() !== i); } throw new Error('no such page'); };      // a page with so many turns, just begun
    return p;
  };
  const tests = [
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.waitForTimeout(150); await p.tap('#next'); const on = await p.until(async () => await p.at() === i + 1), [t] = await p.times(); say(on && t && t[0] < 200 && t[1] > 600, `the turn begins ${t && t[0]} ms after the tap and takes ${t && t[1]} ms, then the next page: ${on}`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.click('#pause'); await p.waitForTimeout(300); await p.tap('#next'); const on = await p.until(async () => await p.at() === i + 1), t = await p.times(); say(on && t.length === 1, `after Pause: ${t.length} turn seen, then the next page: ${on}`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.tap('#next'); await p.waitForTimeout(250); await p.click('#pause'); await p.waitForTimeout(1800); const stays = await p.at() === i; await p.click('#pause'); const on = await p.until(async () => await p.at() === i + 1); say(stays && on, `Pause during the turn holds the page: ${stays}; Go on: the next page: ${on}`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.tap('#next'); await p.waitForTimeout(250); await p.click('#menuBtn'); await p.waitForTimeout(2500); const stays = await p.at() === i; await p.keyboard.press('Escape'); const on = await p.until(async () => await p.at() === i + 1); say(stays && on, `the menu opened during the turn holds the page: ${stays}; closed: the next page: ${on}`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.tap('#next'); await p.waitForTimeout(250); await p.click('#next'); const on = await p.until(async () => await p.at() === i + 1, 300); say(on, `a second tap during the turn goes on at once: ${on}`); return p; },
    async () => { const p = await start(), i = await p.to(n => n > 1), n = p.need[i]; await p.tap('#next'); const on = await p.until(async () => await p.at() === i + 1, 20000), t = await p.times(); say(on && t.length >= n, `a page with ${n} turns: ${t.length} seen, then the next page: ${on}`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.tap('#next'); await p.waitForTimeout(200); await p.click('#fast'); const on = await p.until(async () => await p.at() > i + 1 || await p.evaluate(() => document.querySelector('#fast').getAttribute('aria-pressed') === 'false'), 20000); say(on && await p.at() > i, `>> during that turn runs on: page ${i} to ${await p.at()}`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.tap('#next'); await p.waitForTimeout(200); await p.click('#back'); await p.waitForTimeout(200); say(await p.at() === i - 1, `Back during that turn: the page before`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 1); await p.tap('#next'); await p.waitForTimeout(250); await p.reload(); await p.waitForTimeout(1500); const j = await p.at(); say(j === i || j === i + 1, `a reload during that turn: page ${j} (was ${i})`); return p; },
    async () => { const p = await start(), i = await p.to(n => n === 0); await p.tap('#next'); const on = await p.until(async () => await p.at() === i + 1, 300); say(on, `a page without a turn: the next page at once: ${on}`); return p; },
    async () => { const p = await start(true), off = await p.evaluate(() => document.querySelector('#next').disabled); say(off, `with the voice Next waits, as before: ${off}`); return p; },
  ];
  await Promise.all([0, 1, 2, 3].map(async () => { for (let t; (t = tests.shift());) { try { const p = await t(); say(!p.errors.length, `no error${p.errors.length ? ': ' + p.errors[0] : ''}`); await p.close(); } catch (e) { say(false, String(e).slice(0, 200)); } } }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
