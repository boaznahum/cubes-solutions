// Pictures of every page of one step of a ready cube, each at its first move (with its arrow) and at its end, and what it says: to follow a step as a reader does.
//   NODE_PATH=$(npm root -g) node test/walk_look.cjs OUTDIR CUBE STAGE [FROM TO: which pages of the step] [390x664] [advanced]      STAGE: corners, stars, leaves
const { open } = require('./site.cjs'), [out, cube, stage, ...rest] = process.argv.slice(2), [from = 0, to = 99] = rest.filter(a => /^\d+$/.test(a)).map(Number), [width, height] = (rest.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '' });
  await p.evaluate(() => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 });
    const d = app.drawing, { play } = d, { growing } = Object.getPrototypeOf(Object.getPrototypeOf(d)); d.growing = async function (c, m, all, ms) { this.held = all; return growing.call(this, c, m, all, ms); };
    d.play = async function (...a) { if (!globalThis.seen) { this.arrows = this.held || []; this.show(...this.last); globalThis.atMove = true; await new Promise(r => { globalThis.goOn = r; }); globalThis.seen = true; this.arrows = []; } return play.apply(this, a); }; });
  await p.evaluate(l => { location.hash = l; }, `ready=${cube}&step=1${rest.includes('advanced') ? '&way=advanced' : ''}`); await p.waitForFunction(() => app.steps.length);
  const pages = await p.evaluate(s => app.steps.map((x, i) => [x.stage, i, x.title, x.acts.map(a => a.say || a)]).filter(x => x[0] === s), stage); let n = 0;
  for (const [, i, title, says] of pages.slice(from, to + 1)) {
    console.log(`${from + n} (page ${i + 1}) ${title}: ${says.join(' / ')}`); await p.evaluate(i => { globalThis.seen = globalThis.atMove = false; app.go(i); }, i); const name = `${out}/${cube}-${String(from + n++).padStart(2, '0')}`;
    await p.waitForFunction(() => globalThis.atMove || !app.busy, null, { timeout: 40000 }); if (await p.evaluate(() => globalThis.atMove)) { await p.screenshot({ path: `${name}a.png` }); await p.evaluate(() => goOn()); }
    await p.waitForFunction(() => !app.busy, null, { timeout: 40000 }); await p.waitForTimeout(60); await p.screenshot({ path: `${name}b.png` });
  }
  console.log(p.errors.join('; ') || 'no error'); await site.close(); process.exit(0);
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
