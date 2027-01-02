// Voice off: a tap on Next plays the turns of the page, a second tap, also while the cube turns, goes straight to the next move, after the last one to the next page (issues 157, 158).
//   NODE_PATH=$(npm root -g) [WAY=beginner] node test/next_twice.cjs [live]
const { open, ready, next } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
  const see = p => p.evaluate(() => { const l = [...document.querySelectorAll('#title span')]; return { at: JSON.parse(localStorage.getItem('2x2x3')).at, moves: l.length, now: l.findIndex(e => e.className === 'now') }; });
  const tap = (p, ms) => p.evaluate(ms => { document.getElementById('next').click(); return new Promise(r => setTimeout(r, ms)); }, ms), until = (p, f, a) => p.waitForFunction(f, a, { timeout: 3000, polling: 20 }).then(() => true, () => false);
  for (const way of process.env.WAY ? [process.env.WAY] : ['beginner', 'advanced']) {                                                                       // one after the other: the times count
    const p = await site.page(); await ready(p, 7); await p.click('#sound'); if (way === 'advanced') await p.click('[data-way=advanced]');
    for (let k = 0; k < 90 && (await see(p)).moves < 3; k++) await next(p);                                                   // the first page with a row of moves
    const s = await see(p); await tap(p, 60);                                                                       // the first tap: the first move begins, also in the middle of a sentence
    // each more tap: one move on, on this page (the moves together) or on the next one (a page for each move), at once; after the last move another page
    const took = []; let was = await see(p);
    for (let k = 1; k <= s.moves; k++) {
      if (k > 1 && was.fresh) await tap(p, 60);      // a new page: its first tap begins its own turn
      await p.waitForTimeout(150);
      // the time is taken in the page: from the tap to the end of the first picture that has the new move (asked from outside, it counts the page's other work too)
      const ms = await p.evaluate(([at, now]) => new Promise(done => {
        const t0 = performance.now(), on = () => { const a = JSON.parse(localStorage.getItem('2x2x3')).at, n = [...document.querySelectorAll('#title span')].findIndex(e => e.className === 'now'); return a === at && n === now + 1 || a === at + 1; };
        document.getElementById('next').click();
        (function each() { if (on()) requestAnimationFrame(() => setTimeout(() => done(performance.now() - t0))); else if (performance.now() - t0 > 3000) done(null); else requestAnimationFrame(each); })();
      }), [was.at, was.now]), there = ms !== null, is = await see(p);
      took.push(there ? Math.round(ms) : `not on: ${JSON.stringify([was, is])}`); if (!there) break; is.fresh = is.at > was.at; was = is; if (is.moves !== s.moves) break;
      await p.evaluate(() => document.getElementById('next').disabled) && took.push('Next is off');
    }
    ok(took.length && took.every(m => m < 700), `${way}: a row of ${s.moves} moves from page ${s.at} to ${was.at}, each tap goes one on, after ${took.join(', ')} ms`);
    // one tap only: all moves of the page are seen, one after the other
    const q = await site.page(); await ready(q, 0); await q.click('#sound'); if (way === 'advanced') await q.click('[data-way=advanced]'); for (let k = 0; k < 90 && (await see(q)).moves < 3; k++) await next(q);
    const a = await see(q); await q.evaluate(() => { window.moves = []; (function each() { const k = [...document.querySelectorAll('#title span')].findIndex(e => e.className === 'now'); if (moves[moves.length - 1] !== k) moves.push(k); requestAnimationFrame(each); })(); });
    await tap(q, 0); await q.waitForFunction(at => JSON.parse(localStorage.getItem('2x2x3')).at === at + 1, a.at, { timeout: 40000 }).catch(() => {}); const seen = (await q.evaluate(() => moves)).filter(k => k >= 0);
    ok(seen.length && seen.every((k, i) => !i || k === seen[i - 1] + 1 || !k), `${way}: one tap alone leaves no move out: ${seen.map(k => k + 1)}`); await q.close();
    // tapped as fast as one can, to the end
    for (let k = 0; k < 400 && !/!$/.test(await p.textContent('#title')); k++) await tap(p, 40);
    ok((await p.textContent('#title')) === 'Solved!' && !p.errors.length, `${way}: tapped on and on: "${await p.textContent('#title')}" ${p.errors}`); await p.close();
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(2); });
