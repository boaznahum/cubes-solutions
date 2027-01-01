// A lesson beside the cube (#267): from a turn in the middle of a row to the lesson, and every way back leads to the same page, the same turn and the same picture.   NODE_PATH=$(npm root -g) node test/help.cjs [live]
const { open } = require('./site.cjs'); let bad = 0; const say = (is, t) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); };
(async () => {
  const app = await open(process.argv.includes('live') ? 'live' : '');
  const one = async (w, h, he, hash, name) => {
    const p = await app.page(w, h), at = `${w} x ${h}${he ? ', Hebrew' : ''}, ${name}`; if (he) await p.click('#lang');
    await p.evaluate(async hash => { const { PACE } = await import(new URL('src/pace.js', location.href.split(/[?#]/)[0]).href); Object.assign(PACE, { sentence: 60, letter: 0, shortest: 60, beforeMoves: 30, firstWords: 20, outlineNamed: 20, flash: 20, arrow: 20 }); location.hash = hash; }, hash); await p.waitForSelector('#guide:not([hidden])');
    for (let k = 0; k < 6 && await p.locator('#row span').count() < 3; k++) { await p.click('#next'); await p.waitForTimeout(500); } await p.waitForFunction(() => document.querySelectorAll('#row .was').length >= 2, null, { timeout: 15000 }); await p.click('#pause'); await p.waitForTimeout(1300);
    const now = () => p.evaluate(() => [document.getElementById('title').textContent, document.querySelectorAll('#row .was').length, document.getElementById('count').textContent, location.hash].join(' | ')), before = await now(), turns = +before.split(' | ')[1]; say(turns >= 2, `${at}: in the middle of a row, after ${turns} turns`);
    const over = await p.evaluate(() => { const r = document.querySelector('#beside button').getBoundingClientRect(); return [...document.querySelectorAll('#guide button')].filter(b => b.offsetParent && !b.closest('#beside')).filter(b => { const q = b.getBoundingClientRect(); return q.left < r.right - 1 && q.right > r.left + 1 && q.top < r.bottom - 1 && q.bottom > r.top + 1; }).map(b => b.id); }); say(!over.length, `${at}: its button lies on no other ${over}`);
    const ways = { '"To your step"': () => p.click('#beside button'), '"Back" at the top': () => p.click('#out'), "the phone's own Back": () => p.goBack(), 'Next on the last page': async () => { for (let k = 0; k < 120 && await p.evaluate(() => document.querySelector('main').classList.contains('lesson')); k++) { await p.click('#next'); await p.waitForTimeout(120); } }, 'a reload': () => p.reload() };
    for (const [way, back] of Object.entries(ways)) { await p.click('#beside button'); await p.waitForSelector('main.lesson'); await p.waitForTimeout(150); await back(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForFunction(() => !document.querySelector('main').classList.contains('lesson'), null, { timeout: 5000 }).catch(() => {}); await p.waitForTimeout(400); const after = await now(); say(after === before, `${at}: ${way}${after === before ? '' : `: ${before} -> ${after}`}`); }
    say(!p.errors.length, `${at}: no errors ${p.errors.join()}`); await p.context().close();
  };
  await Promise.all([one(390, 664, false, 'ready=ygr-ufl&step=2.1', 'the loop'), one(320, 568, true, 'ready=wgo-ubl&step=3', 'the top loop'), one(667, 331, false, 'ready=last&step=1.4', 'the shape')]);
  await app.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 500)); process.exit(2); });
