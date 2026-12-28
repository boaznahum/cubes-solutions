// Pictures of "Enter your cube" (#188): the first side, a half full side with long tiles, a mistake, all there, and "Is this your cube?".
//   NODE_PATH=$(npm root -g) node test/hand_shots.cjs OUTDIR [he] [WIDTHxHEIGHT]
const { open } = require('./site.cjs'), [out, ...args] = process.argv.slice(2), he = args.includes('he'), [width, height] = (args.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  const s = await open(), p = await s.page(he ? '?lang=he' : '', { viewport: { width, height }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }), { scramble } = await import('../src/scramble.js'); let r = 7; const c = scramble(() => (r = r * 48271 % 2147483647) / 2147483647, 60).cube.colours, shot = async n => { await p.waitForTimeout(900); await p.screenshot({ path: `${out}/hand-${width}${he ? '-he' : ''}-${n}.png` }); };
  const empty = () => p.evaluate(() => [...document.querySelectorAll('#hand .face button:not(.has)')].map(b => b.dataset.key)), put = async (id, k = c[id]) => { await p.click(`#hand [data-key=colour${k}]`); await p.click(`#hand .face [data-key=${id}]`); }, fill = async (max = 99) => { for (let l; (l = await empty()).length && max--;) await put(l[0]); }, go = () => p.click('#hand [data-do=on]');
  await shot('0-first'); await p.click('#byHand'); await shot('1-empty'); await fill(); await go(); await shot('2-tiles'); await fill(12); await shot('3-half'); await fill(); const at = 'F12';      // its other square is U52, on the side before
  await put(at, c.U52); await shot('4-mistake'); await p.click('#hand [data-do=undo]');
  for (let n = 0; n < 4; n++) { await go(); await fill(); } await shot('5-full'); await go(); await shot('6-check'); console.log(p.errors.join() || 'no error'); await s.close();
})();
