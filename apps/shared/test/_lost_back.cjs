// "I'm lost" in the middle of a page, then "Back" (#231): the same page waits there in the middle, and nothing is said or turned until the reader goes on. With turns and without, with the voice and without.
//   NODE_PATH=$(npm root -g) node apps/shared/test/_lost_back.cjs APP [live, or an address]      (from the 3x3 app, test/lost_back.cjs)
const app = process.argv[2], { open, ready, next } = require(`../../${app}/test/site.cjs`);
const TURNS = { '2x2': 'ready=c04&step=2&way=advanced', '2x2x3': 'ready=c06&step=2.1&way=advanced', 'redi-barrel': 'ready=c06&step=2.2&way=advanced', skewb: 'ready=c04&step=2&way=advanced', 'bandaged-5x5-step2': 'ready=c23&step=4.2' }[app];      // a page with a row of turns
(async () => {
  const site = await open(process.argv[3]); let bad = 0; const say = (ok, t) => { if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'}: ${t}`); };
  await Promise.all([[true, 0], [true, 1], [false, 0], [false, 1]].map(async ([voice, turns]) => {
    const what = `voice ${voice ? 'on' : 'off'}, a page ${turns ? 'with turns' : 'that only talks'}`, p = await site.page(); p.setDefaultTimeout(30000);
    try {
      await p.evaluate(() => { window.said = 0; const { play } = HTMLMediaElement.prototype; HTMLMediaElement.prototype.play = function () { if (this.src && !/^data:/.test(this.src)) window.said++; return play.call(this); }; });
      const see = () => p.evaluate(() => { const [at, done] = decodeURIComponent(location.hash).split(';').find(x => /^\d+\.\d+$/.test(x))?.split('.') || [], b = document.getElementById('pause'); return { at, done, title: document.getElementById('title').textContent, text: document.getElementById('subtitle').textContent, button: (b.getAttribute('aria-label') || b.textContent).trim(), said: window.said }; });
      if (turns) { await p.evaluate(h => { location.hash = h; }, TURNS); await p.waitForSelector('#guide:not([hidden])'); } else await ready(p, 5);
      if (await p.evaluate(() => !document.getElementById('sound').classList.contains('muted')) !== voice) await p.click('#sound');
      if (turns) for (let k = 0, n; k < 1200 && !(+(n = await see()).done > 0 && n.button === 'Pause'); k++) { if (k === 20 || n.button === 'Repeat') await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(25); } else { await next(p); await p.waitForTimeout(700); }
      const was = await see(); if (was.button !== 'Pause') throw new Error(`it isn't in the middle: ${JSON.stringify(was)}`);
      await p.evaluate(() => document.getElementById('lostBtn').click()); await p.waitForTimeout(300); await p.evaluate(() => { window.said = 0; }); await p.click('#lostBack'); await p.waitForTimeout(2500); const s = await see();
      say(s.at === was.at && +s.done >= +was.done && s.title === was.title && s.button === 'Go on', `${what}: the same page waits (${was.at}.${was.done} -> ${s.at}.${s.done}, "${s.button}")`); say(!s.said, `${what}: nothing is said while it waits`);
      await p.waitForTimeout(1500); say(JSON.stringify(await see()) === JSON.stringify(s), `${what}: and nothing moves`);
      await p.click('#pause'); await p.waitForTimeout(1200); const on = await see(); say(on.button !== 'Go on' && (on.at !== s.at || on.done !== s.done || on.text !== s.text), `${what}: "Go on" goes on: "${on.text.slice(0, 40)}"`);
    } catch (e) { say(false, `${what}: ${e.message.split('\n')[0]}`); } say(!p.errors.length, `${what}: no errors ${p.errors}`);
  }));
  await site.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
