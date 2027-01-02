// A phone may take the WebGL picture away while the page is in the background, or empty every flat canvas; the camera sends the page there at each photo (#100, #196). Then every picture must be back, point for point (see off()): on the open screen, and also on a screen that was not open then and comes back later (#316).
//   [ONLY=guide | lists | mix | hand | photos | turn] NODE_PATH=$(npm root -g) node test/picture_lost.cjs [live]
const { open } = require('./site.cjs'), path = require('path');
const SIX = ['blue', 'green', 'orange', 'red', 'white', 'yellow'].map(c => path.join(__dirname, `../../../tools/polaris-cube/photos/mixed1-${c}-star-straight.jpg`));
const spy = () => { const get = HTMLCanvasElement.prototype.getContext, all = new Set(), flat = new Set();
  HTMLCanvasElement.prototype.getContext = function (kind, ...a) { const g = get.call(this, kind, ...a); if (g && /webgl/.test(kind)) all.add(g); if (g && kind === '2d') flat.add(g); return g; };
  window.empty = () => { let n = 0; for (const g of flat) if (g.canvas.width) { g.save(); g.resetTransform(); g.clearRect(0, 0, g.canvas.width, g.canvas.height); g.restore(); n++; } return n; };      // also those that are on no page
  window.take = () => { let n = 0; for (const g of all) if (!g.isContextLost()) { g.getExtension('WEBGL_lose_context').loseContext(); n++; } return n; }; };
/** For each canvas: n, the points with something on them, and sum, a number that another picture doesn't have */
const points = sel => [...document.querySelectorAll(sel)].map(c => { let n = 0, sum = 0; if (!c.width || !c.height) return { n, sum }; const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < d.length; i += 4) n += d[i] > 128; for (let i = 0; i < d.length; i++) sum = (sum * 31 + d[i]) % 4294967291; return { n, sum }; });
/** How many pictures are not as keep() saw them. A new WebGL canvas of another size rounds a little differently: measured, 19 of 147,456 values off by at most 13 of 255, which nobody sees. So: at most 200 values, none by more than 24. */
const keep = sel => { window.kept = [...document.querySelectorAll(sel)].map(c => c.getContext('2d').getImageData(0, 0, c.width, c.height)); };
const off = sel => [...document.querySelectorAll(sel)].filter((c, k) => { const a = window.kept[k]; if (!a || a.width !== c.width || a.height !== c.height) return true; const b = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0, most = 0; for (let i = 0; i < b.length; i++) { const d = Math.abs(a.data[i] - b[i]); if (d) { n++; most = Math.max(most, d); } } return n > 200 || most > 24; }).length;
(async () => {
  const site = await open(process.argv.includes('live') ? 'live' : ''); let bad = 0; const ok = (is, what) => { console.log(is ? 'ok   ' : 'WRONG', what); if (!is) bad++; }, pages = [];
  const page = async (at = '') => { const p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }, { at, before: p => p.addInitScript(spy) }); p.setDefaultTimeout(90000); pages.push(p); return p; };
  /** The pictures stand still: twice the same */
  const calm = async (p, sel) => { let was = ''; for (let k = 0; k < 60; k++) { const now = JSON.stringify(await p.evaluate(points, sel)); if (now === was) return JSON.parse(now); was = now; await p.waitForTimeout(700); } throw new Error(`${sel} never stands still`); };
  /** Everything is emptied and the WebGL picture taken. gone: the screen that is not open meanwhile; or two ways of the reader, away from the screen and back to it */
  const wiped = async (p, sel, what, gone) => {
    const was = await calm(p, sel); await p.evaluate(keep, sel); const hide = is => p.evaluate(([id, is]) => { document.getElementById(id).hidden = is; }, [gone, is]), [away, home] = Array.isArray(gone) ? gone : gone ? [() => hide(true), () => hide(false)] : [async () => {}, async () => {}];
    await away(); const none = await p.evaluate(([f, sel]) => { take(); empty(); return (0, eval)(f)(sel); }, [`(${points})`, sel]); await p.waitForTimeout(100); await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForTimeout(1500); await home(); await p.waitForTimeout(700); const now = await calm(p, sel);
    const lost = await p.evaluate(off, sel); ok(was.length && was.every(x => x.n > 100) && none.every(x => !x.n) && now.length === was.length && !lost, `${what}${Array.isArray(gone) ? ', emptied while the reader is on another screen' : gone ? ', emptied while it is not open' : ''}: ${was.length} picture${was.length > 1 ? 's' : ''}${lost ? `, ${lost} not the same: ${was.map(x => x.n)} -> ${now.map(x => x.n)}` : ''}`);
  };
  const both = async (p, sel, what, screen) => { await wiped(p, sel, what); await wiped(p, sel, what, screen); };
  const quick = p => p.evaluate(() => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 50, wholeTurn: 50, openTurn: 50, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }); }), rest = p => p.waitForFunction(() => app.steps.length && !app.busy);
  const parts = {
    async guide() {
      const p = await page(); await quick(p); await p.evaluate(() => { location.hash = 'ready=p02'; }); await rest(p); await p.evaluate(() => { app.go(app.steps.findIndex(s => s.stage === 'stars' && s.sequence && s.turn.length > 4)); }); await rest(p);
      await both(p, '#cube', 'the cube of the guiding', 'guide'); await p.click('#lostBtn'); await p.waitForSelector('#lostCube:visible'); await both(p, '#lostCube', '"I\'m lost"', 'lost');
    },
    async lists() { const p = await page(); await p.click('#choose'); await p.waitForSelector('#list canvas'); await both(p, '#list canvas', 'the ready cubes', 'bank'); },
    async mix() { const p = await page(); await p.click('#scramble'); await p.waitForSelector('#mixCube:visible'); await both(p, '#mixCube', 'the scramble', 'mix'); },
    async hand() { const p = await page(); await p.click('#byHand'); await p.waitForSelector('#hand canvas'); await both(p, '#hand canvas', '"By hand"', 'hand'); },
    async turn() { const p = await page('#turn'); await p.waitForSelector('#live:visible'); await wiped(p, '#live, #turnShown, #twistShown', '"Turn it"'); await wiped(p, '#live, #turnShown, #twistShown', '"Turn it"', [() => p.click('#playBack'), () => p.click('#free')]); },
    async photos() {
      const p = await page(); await p.setInputFiles('#files', SIX); await p.waitForSelector('#check:not([hidden])'); await both(p, '#checkCube, #checkOther', '"Is this your cube?"', 'check');
      await wiped(p, '#checkCube, #checkOther', '"Is this your cube?"', [() => p.click('#checkBack'), () => p.click('#onward')]);      // what a reader does: Back, the camera, "Go on"
      await p.click('#checkBack'); await both(p, '#thumbs canvas', 'the six photos', 'begin');
    },
  };
  for (const [name, f] of Object.entries(parts)) if (!process.env.ONLY || process.env.ONLY === name) await f().catch(e => ok(false, `${name}: ${e.message.split('\n')[0]}`));
  const errors = pages.flatMap(p => p.errors); ok(!errors.length, `no errors ${errors.join()}`); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error('WRONG', e.message.split('\n')[0]); process.exit(1); });
