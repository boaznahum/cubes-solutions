// The rolling text when the phone is turned (#312, ../rolled.js), in the real guiding of an app, without the voice: on its side, then upright, and back: the last sentence is whole, or its beginning if it is longer than the box. After the reader scrolled back the text stays where it is.
//   NODE_PATH=$(npm root -g) node apps/shared/test/_rolled.cjs APP [live] [without]      without: the app without rolled.js, to see the fault
const [app, ...rest] = process.argv.slice(2), without = rest.includes('without'), live = rest.includes('live'), own = require('./_site.cjs')(app, true), BOX = app === 'bandaged-3x3-tiles' ? 'told' : 'rolled', SIDE = { width: 844, height: 390 }, UP = { width: 390, height: 664 };
let bad = 0; const ok = (is, what) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${app}: ${what}`); };
const QUICK = { sentence: 60, letter: 0, shortest: 60, longest: 60, beforeMoves: 30, nextPage: 30, turn: 50, halfTurn: 50, wholeTurn: 50, openTurn: 50, afterTurn: 20, firstWords: 20, flash: 30, flashNamed: 30, arrow: 30, roll: 100 };
(async () => {
  const s = await own.open(live ? 'live' : undefined), p = await s.page('', { viewport: SIDE, hasTouch: true, isMobile: true }, async q => { if (own.discs) await own.discs(q, s.url); if (without) await q.route('**/shared/rolled.js*', r => r.fulfill({ contentType: 'text/javascript', body: 'export function stays() {}' })); });
  await p.evaluate(async q => { const { PACE } = await import(new URL('src/pace.js', location.href.split(/[?#]/)[0]).href); for (const k in q) if (k in PACE) PACE[k] = q[k]; }, QUICK); await own.ready(p, 4); if (!await p.evaluate(() => document.getElementById('sound').className.includes('muted'))) await p.click('#sound');
  /** How much of the last sentence is cut, at the bottom (or, if it is longer than the box, how far its beginning is from the top); and how much there is to roll. */
  const look = () => p.evaluate(id => { const b = document.getElementById(id), last = document.getElementById('subtitle') || b.lastElementChild, q = b.getBoundingClientRect(), r = last.getBoundingClientRect(), long = last.offsetHeight > b.clientHeight + 2; return { cut: Math.round(long ? Math.abs(r.top - q.top) : Math.max(r.bottom - q.bottom, 0)), rolls: b.scrollHeight - b.clientHeight, top: b.scrollTop, long }; }, BOX);
  /** Until the page stands still: no new text and no rolling for 1.2 seconds. */
  const rest = async () => { let was = '', since = Date.now(); for (const end = Date.now() + 60000; Date.now() < end && Date.now() - since < 1200;) { const now = await p.evaluate(id => { const b = document.getElementById(id); return b.textContent + b.scrollTop; }, BOX); if (now !== was) { was = now; since = Date.now(); } await p.waitForTimeout(100); } };
  /** Cut, but the page went on just then (a sentence can come later than 1.2 seconds after the one before): that was the middle of the rolling, so look again. Cut and standing still is a fault. */
  const still = async () => { for (let i = 0; ; i++) { await rest(); const at = await look(); if (at.cut <= MOST || i === 5) return at; const text = () => p.evaluate(id => document.getElementById(id).textContent, BOX), was = await text(); await p.waitForTimeout(1500); const now = await look(); if (await text() === was && now.top === at.top) return at; } };
  const turn = async v => { await p.setViewportSize(v); await p.waitForTimeout(300); return still(); }, MOST = 3, seen = []; let tried = 0, scrolled = 0;
  for (let i = 0; i < 60 && tried < 8; i++) {
    await rest(); const before = await look();
    if (before.rolls > 8 && before.cut <= MOST) {
      tried++; const up = await turn(UP), side = await turn(SIDE); seen.push(`${up.cut}/${side.cut}`); if (up.cut > MOST || side.cut > MOST) ok(false, `text ${tried}: the last sentence is cut by ${up.cut} pixels upright, ${side.cut} on its side again`);
      if (!scrolled && side.rolls > 20 && !side.long) { scrolled = 1; await p.evaluate(id => { const b = document.getElementById(id); b.dispatchEvent(new Event('touchstart')); b.scrollTop = 0; b.dispatchEvent(new Event('touchend')); }, BOX); await p.waitForTimeout(300); await p.setViewportSize({ width: 820, height: 390 }); await p.waitForTimeout(700); const back = await look();      // (after PACE.letGo a page that still plays rolls on, rightly)
        ok(back.top < 2, `the reader scrolled back: the text stays there (${back.top})`); await turn(SIDE); }
    }
    if (await p.isDisabled('#next')) break; await p.click('#next');
  }
  ok(tried >= 3, `${tried} rolled texts, turned twice; cut by, upright/on its side: ${seen.join(' ')}`); ok(!p.errors.length, `no error ${p.errors}`);
  await s.close(); console.log(`${app}: ${bad ? `WRONG: ${bad}` : 'all right'}`); process.exit(bad ? 1 : 0);
})().catch(e => { console.log(`WRONG: ${app}: ${e.message.split('\n')[0]}`); process.exit(1); });
