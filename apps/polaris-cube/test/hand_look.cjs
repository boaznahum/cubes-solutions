// Pictures of "Enter your cube" (#188), for the eye:   NODE_PATH=$(npm root -g) node test/hand_look.cjs OUTDIR [he] [check: only "Is this your cube?" and the start] [390x664 | 320x568 | 844x390]
const path = require('path'), { open } = require('./site.cjs'), args = process.argv.slice(3), [width, height] = (args.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  const quick = args.includes('check'), site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 2, hasTouch: true }, { at: '' }), shot = async n => { await p.waitForTimeout(2500); await p.screenshot({ path: path.join(process.argv[2], `${n}.png`) }); };
  if (args.includes('he')) await p.click('#lang'); await shot('begin'); await p.click('#byHand'); await shot('empty');
  const c = await p.evaluate(async () => { const { read } = await import('./src/hand.js'), { ready } = await import('./src/bank.js'); return read(ready((await (await fetch('cubes.json')).json())[4])); });
  if (quick) { const at = await p.evaluate(async c => (await import('./src/hand.js')).FIELDS.map(id => c[id]).join(''), c); await p.goto(site.url + '?1#check=' + at + '0'); await shot('check'); await p.click('#checkYes'); await shot('start'); console.log(p.errors.join('; ') || 'no error'); await site.close(); process.exit(0); }
  const side = async (n, most = 13) => { for (const id of await p.evaluate(async ([n, most]) => (await import('./src/hand.js')).SIDES[n].cells.slice(0, most).map(c => c[0]), [n, most])) { await p.click(`[data-key="colour${c[id]}"]`); await p.click(`.face [data-key="${id}"]`); } };
  await side(0, 7); await shot('half'); await p.evaluate(() => 0); await p.click('[data-do=empty]'); await side(0); await shot('side1'); await p.click('[data-do=on]'); await shot('side2'); await side(1); await p.click('[data-do=on]'); await side(2);
  // a mistake: a leaf between side 2 and side 3 with its two colours changed
  const [a, b] = await p.evaluate(async () => { const { SIDES } = await import('./src/hand.js'), on = n => SIDES[n].cells.map(c => c[0]), id = on(2).find(x => x.startsWith('leaf') && on(1).some(y => y.split('|')[0] === x.split('|')[0])); return [id, on(1).find(y => y.split('|')[0] === id.split('|')[0])]; });
  await p.click(`[data-key="colour${c[b]}"]`); await p.click(`.face [data-key="${a}"]`); await shot('wrong');
  console.log(p.errors.join('; ') || 'no error'); await site.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
