// After a reload the app is where the reader was, also in the middle of a page (#223): the same page, as many turns made, the same cube; Next makes the others. As a phone does it: the page is dropped while it runs.
//   NODE_PATH=$(npm root -g) node apps/shared/test/_reload.cjs APP [live, or an address]      (the 3x3 and Polaris apps have their own, test/reload.cjs)
// What is right comes from the same page played without a break: each turn, with the cube before it.
const app = process.argv[2], { open } = require('./_site.cjs')(app);
const { key, links, off, dots, name = k => { const r = JSON.parse(localStorage.getItem(k + '-recent')).list; localStorage.setItem(k + '-mine', JSON.stringify({ time: 1, list: [{ ...r[0], name: 'Mine' }] })); } } = {      // two pages with a row of turns, and how many at least
  '2x2': { key: '2x2', links: [['ready=c04&step=2&way=advanced', 3], ['ready=c04&step=3&way=advanced', 3]] },
  '2x2x3': { key: '2x2x3', links: [['ready=c06&step=2&way=advanced', 3], ['ready=c04&step=3&way=advanced', 3]] },
  'redi-barrel': { key: 'redi-barrel', links: [['ready=c08&step=2.2&way=advanced', 1], ['ready=c04&step=3&way=advanced', 3]] },
  skewb: { key: 'skewb', links: [['ready=c04&step=2&way=advanced', 3], ['ready=c04&step=4&way=advanced', 3]] },
  'bandaged-5x5-step2': { key: 'bandaged-step2', off: 'off', name: k => { const l = JSON.parse(localStorage.getItem(k + '-cubes')); l[0].name = 'Mine'; localStorage.setItem(k + '-cubes', JSON.stringify(l)); }, links: [['ready=c23&step=4.2', 3], ['ready=c21&step=6a&way=advanced', 3]] },
  'bandaged-3x3-tiles': { key: 'bandaged-3x3-tiles', dots: true, links: [['ready=wgo-ubl', 3], ['ready=wgr-ubl&way=advanced', 3]] } }[app] || {};
if (!key) { console.error(`WRONG: ${app} is not in the list of this test`); process.exit(2); }
/** In the page: where the address says that the reader is, [page, turns made]. #cube=...;...;page.turns or, with dots, #cube=....(page * 100 + turns).... */
const PLACE = dots ? () => { window.placeNow = () => { const n = +decodeURIComponent(location.hash).split('.')[1]; return [Math.floor(n / 100), n % 100]; }; } : () => { window.placeNow = () => { const [at, done] = decodeURIComponent(location.hash).split(';')[2].split('.'); return [+at, +done]; }; };
(async () => {
  const site = await open(process.argv[3]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  /** The page's own drawing tells what it shows and plays; nothing is drawn, so it is quick. turn: how long one takes. */
  const watch = (p, turn = 60) => p.evaluate(async turn => {
    const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { PACE } = await load('pace.js'), { Drawing: { prototype: D } } = await load('draw.js'), barrel = /redi-barrel/.test(location.href), { CELLS } = barrel ? {} : await load('cube.js'), text = c => (barrel ? c.key : CELLS.map(id => c.colours[id]).join('')); window.played = [];
    Object.assign(PACE, { sentence: 60, letter: 0, shortest: 60, beforeMoves: 60, outline: 60, outlineNamed: 60, arrow: 60, firstWords: 20, nextPage: 600000, turn, wholeTurn: turn });
    if (!D.watched) { D.watched = true; const { play } = D; D.show = function (c, ...a) { if (this.canvas?.id !== 'lostCube') window.shown = text(c); this.last = [c, ...a]; }; D.play = function (c, m, ...a) { window.played.push([text(c), m.join()]); return play.call(this, c, m, ...a); }; }
  }, turn);
  const place = p => p.evaluate(() => placeNow()), waits = p => p.waitForFunction(() => !document.getElementById('guide').hidden && !/^(Pause|השהיה|עצירה|הפסקה)/.test(document.getElementById('pause').title) && !document.getElementById('next').disabled, null, { timeout: 30000 });
  const now = p => p.evaluate(async dots => { dispatchEvent(new Event('resize')); if (dots) { const b = document.getElementById('cubebox'), frames = () => new Promise(r => setTimeout(r, 60)); b.style.width = '90%'; await frames(); b.style.width = ''; await frames(); } return window.shown; }, !!dots) /* dots: that app draws again when the box gets another size */, again = async p => { await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await watch(p); const is = [...await place(p), await now(p)]; await quiet(p); return is; };
  /** Where nothing is kept the voice is on again each time. */
  const quiet = async p => { await p.waitForSelector('#guide:not([hidden])'); if (!await p.evaluate(() => { const b = document.getElementById('sound'); return !b || b.classList.contains('muted'); })) await p.click('#sound'); };
  const begin = async (link, closed) => { const p = await site.page(); await p.addInitScript(PLACE); if (closed) { await p.addInitScript(() => { for (const f of ['getItem', 'setItem', 'removeItem']) Storage.prototype[f] = () => { throw new Error('not allowed'); }; }); await p.reload(); await p.waitForFunction(() => document.getElementById('choose').onclick); } else { await p.evaluate(([k, t]) => localStorage.setItem(k, t || JSON.stringify({ time: Date.now(), on: false })), [key + '-sound', off]); await p.reload(); await p.waitForFunction(() => document.getElementById('choose').onclick); } await watch(p); await p.evaluate(h => { location.hash = h; }, link); await quiet(p); return p; };
  /** To the first page from here with so many turns. Returns its turns, each with the cube before it, and the cube at its end. */
  const long = async (p, least) => { for (let k = 0; k < 40; k++) { await p.waitForFunction(() => /^#cube=/.test(location.hash)); await waits(p); const l = await p.evaluate(() => window.played), [at, n] = await place(p); if (n >= least && l.length === n) return { at, l, end: await now(p) }; await p.evaluate(() => { window.played = []; }); await p.click('#next'); await p.waitForFunction(at => placeNow()[0] !== at, at); } throw new Error(`no page with ${least} turns`); };
  /** The page again, and it is dropped after n of its turns. */
  const dropped = async (p, n) => { await p.evaluate(() => { window.played = []; }); await p.click('#pause'); await p.waitForFunction(n => placeNow()[1] === n, n, { polling: 5 }); return again(p); };
  const job = async (name, link, least, part, closed) => { const p = await begin(link, closed); p.setDefaultTimeout(30000); try { await part(p, await long(p, least), (is, t) => ok(is, `${name}: ${t}`)); } catch (e) { ok(false, `${name}: ${e.message.split('\n')[0]}`); } ok(!p.errors.length, `${name}: no errors ${p.errors}`); await p.context().close(); };
  const middle = async (p, { at, l, end }, say) => {
    const [a, n, cube] = await dropped(p, 1); say(a === at && n >= 1 && n < l.length && cube === l[n][0], `the page is dropped after ${n} of ${l.length} turns: it waits there, with that cube`);
    await p.click('#next'); await waits(p); const rest = await p.evaluate(() => window.played.map(([, m]) => m).join(' ')); say((await place(p)).join() === [at, l.length].join() && rest === l.slice(n).map(([, m]) => m).join(' ') && await now(p) === end, `Next makes the others: ${rest}`);
    const [b, all, last] = await again(p); say(b === at && all === l.length && last === end, 'a reload at the end of the page stays there'); await p.click('#next'); await p.waitForFunction(at => placeNow()[0] === at + 1, at); say(true, 'and Next goes to the next page');
  };
  await Promise.all([
    ...links.map(([l, n], i) => job(`page ${i + 1}`, l, n, middle)), job('nothing is kept', ...links[1], middle, true),
    job('the buttons', ...links[1], async (p, { at, l, end }, say) => {
      let [, n, cube] = await dropped(p, 1); await p.click('#pause'); await waits(p); say((await place(p)).join() === [at, l.length].join() && await now(p) === end, '"Go on" makes the other turns');
      [, n, cube] = await dropped(p, 1); await p.click('#lang2'); await waits(p); const other = await place(p), there = await now(p); say(other[0] === at && (there === end || !!dots && other[1] === n && there === cube), `the other language goes on from there${dots ? ', or waits there' : ''}: page ${other}, was ${at}.${n} of ${l.length}`); await p.click('#lang2'); await waits(p);
      [, n, cube] = await dropped(p, 1); await p.click('#back'); await p.waitForFunction(at => placeNow()[0] === at - 1, at); say(true, 'Back leads to the page before'); await waits(p); await p.click('#next'); await waits(p); if ((await place(p))[0] !== at) { await p.click('#next'); await waits(p); }
      for (const named of [false, true]) {      // left with Home, and opened in "My cubes"; a cube with a name is kept in another list
        if (named) await p.evaluate(name, key);
        [, n, cube] = await dropped(p, 1); await p.click('#restart'); await p.click('#mine'); await p.evaluate(() => { window.shown = null; window.played = []; }); await p.locator('#mineList .pick').first().click(); await waits(p); const first = await p.evaluate(() => window.played[0]?.[0]); say((await place(p))[0] === at && first === cube, `"My cubes"${named ? ', with a name' : ''}: on from the same turn`);
      }
      // what an older version kept has no number: the end of the page, as before
      if (!dots) { await p.evaluate(() => { history.replaceState(null, '', decodeURIComponent(location.hash).replace(/^(#cube=[^;]*;[^;]*;\d+)\.\d+/, '$1')); }); const [a, , c] = await again(p); say(a === at && c === end, 'an address of an older version opens'); }
    }),
  ]);
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
