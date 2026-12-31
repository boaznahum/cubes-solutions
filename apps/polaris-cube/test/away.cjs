// The reader leaves the browser for another app and comes back (Boaz, 2026-12-30): meanwhile nothing plays, no voice, no movement, no next page; back again it stays on Pause until the reader taps it, and goes on at the same place (Boaz, 2026-12-31: "Stays paused, yes", #224).
//   NODE_PATH=$(npm root -g) node test/away.cjs
const { discs, open } = require('./site.cjs');
(async () => {
  const site = await open(''); let bad = 0; const ok = (is, what) => { console.log(is ? 'ok   ' : 'WRONG', what); if (!is) bad++; };
  const p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, hasTouch: true }, { at: '' }); p.setDefaultTimeout(60000); await discs(p, site.url); await p.reload(); await p.waitForFunction(() => globalThis.app);
  const times = (more = {}) => p.evaluate(more => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 150, wholeTurn: 150, openTurn: 150, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }, more); }, more);
  const hide = is => p.evaluate(is => { for (const [k, v] of [['hidden', is], ['visibilityState', is ? 'hidden' : 'visible']]) Object.defineProperty(document, k, { configurable: true, value: v }); document.dispatchEvent(new Event('visibilitychange')); }, is);
  const see = () => p.evaluate(() => ({ at: app.at, turned: app.turned, text: document.getElementById('subtitle').textContent, pause: document.getElementById('pause').title })), rest = () => p.waitForFunction(() => app.steps.length && !app.busy);
  const stays = async what => { await hide(false); const x = await see(); await p.waitForTimeout(1500); ok(same(x, await see()) && x.pause === 'Go on', `back, ${what}: it stays on Pause`); await p.click('#pause'); };
  const find = f => p.evaluate(`app.steps.findIndex(${f})`), same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  await times(); await p.evaluate(() => { location.hash = 'ready=p02'; }); await rest();
  const row = await find("s => s.stage === 'stars' && s.sequence && s.turn.length > 4");
  // in the middle of the movements: the one that runs may end, no other begins
  await p.evaluate(i => { app.go(i); }, row); await p.waitForFunction(() => app.turned === 2, null, { polling: 5 }); await hide(true); await p.waitForTimeout(400); const a = await see(); await p.waitForTimeout(1200); ok(same(a, await see()) && a.turned <= 3 && a.pause === 'Go on', `away in the middle of a row: it stands still after ${a.turned} movements`);
  await stays('in a row'); await rest(); ok((await see()).at === row && await p.evaluate(() => app.turned === app.steps[app.at].turn.length), 'a tap on Pause: it plays the rest');
  // in the middle of a sentence
  await times({ shortest: 900, longest: 900, sentence: 900 }); await p.evaluate(i => { app.go(i); }, row - 1); await p.waitForFunction(() => document.getElementById('subtitle').textContent); await p.waitForTimeout(200); await hide(true); const b = await see(); await p.waitForTimeout(2500); ok(same(b, await see()), `away in a sentence: it stays there, "${b.text.slice(0, 40)}"`);
  await stays('in a sentence'); await p.waitForTimeout(300); ok((await see()).text === b.text, 'a tap: the same sentence again'); await p.waitForFunction(t => document.getElementById('subtitle').textContent !== t, b.text); ok(true, 'and then the next one');
  // the reader's own Pause
  await p.click('#pause'); await hide(true); await p.waitForTimeout(200); await hide(false); await p.waitForTimeout(1500); ok((await see()).pause === 'Go on', "the reader's own Pause stays"); await p.click('#pause'); await times(); await rest();
  // a page that waits for Next
  const c = await see(); await hide(true); await p.waitForTimeout(500); await hide(false); await p.waitForTimeout(700); ok(same(c, await see()), 'a page that waits for Next: nothing changes');
  // a page that goes on by itself
  const own = await find('s => !s.wait && !s.end && !s.last && s.stage !== "intro"'); await times({ nextPage: 600 }); if (own < 0) ok(false, 'no page that goes on by itself');
  else { await p.evaluate(i => { app.go(i); }, own); await p.waitForFunction(i => app.at === i && !app.busy, own, { polling: 5 }); await hide(true); await p.waitForTimeout(2000); ok((await see()).at === own, 'away on a page that goes on by itself: the next one does not come'); await hide(false); await p.waitForTimeout(1500); ok((await see()).at === own && await p.isEnabled('#next'), 'back: it still waits, for Next'); await p.click('#next'); await p.waitForFunction(i => app.at > i, own); ok(true, 'Next: now it comes'); }
  // the voice: silent at once, also in the first sentence after it
  await times({ nextPage: 600000 }); await p.click('#sound'); const loud = await p.evaluate(() => document.getElementById('sound').className); await p.evaluate(() => { globalThis.sounds = 0; const { play } = HTMLMediaElement.prototype; HTMLMediaElement.prototype.play = function () { sounds++; return play.call(this); }; }); await p.evaluate(i => { app.go(i); }, row - 1); await p.waitForTimeout(500); await hide(true); const n = await p.evaluate(() => sounds); await p.waitForTimeout(2500); ok(await p.evaluate(() => sounds) === n, `away${loud === 'muted' ? ', the voice off' : ', the voice on'}: no clip begins`); await stays('with the voice'); await p.waitForTimeout(600); if (loud !== 'muted') ok(await p.evaluate(() => sounds) > n, 'a tap: the voice speaks again');
  ok(!p.errors.length, `no error ${p.errors.join()}`); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error('WRONG', e.message.split('\n')[0]); process.exit(1); });
