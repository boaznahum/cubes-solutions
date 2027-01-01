// "I'm lost" in the middle of a page, then "Back" (#223, #231): the same page waits there in the middle, and nothing is said or turned until the reader goes on.   NODE_PATH=$(npm root -g) node test/lost_back.cjs [live]
// Found on 2027-01-01: a page that only talks was ended, and the rest of its sentence was lost.
const { open, ready, next } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]); let bad = 0; const say = (ok, t) => { if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'}: ${t}`); };
  await Promise.all([[true, 0], [true, 1], [false, 0], [false, 1]].map(async ([voice, turns]) => {
    const what = `voice ${voice ? 'on' : 'off'}, a page ${turns ? 'with turns' : 'that only talks'}`, p = await site.page(); p.setDefaultTimeout(30000);
    try {
      await p.evaluate(() => { window.said = 0; const { play } = HTMLMediaElement.prototype; HTMLMediaElement.prototype.play = function () { if (this.src && !/^data:/.test(this.src)) window.said++; return play.call(this); }; });
      await ready(p, 5); if (!voice) await p.click('#sound');
      const see = () => p.evaluate(() => { const [at, done] = decodeURIComponent(location.hash).split(';')[2].split('.'); return { at, done, title: document.getElementById('title').textContent, text: document.getElementById('subtitle').textContent, button: document.getElementById('pause').getAttribute('aria-label'), said: window.said }; });
      if (turns) { for (let k = 0; k < 30 && !(await p.evaluate(async () => (await import(new URL('src/guide.js', location.href.split('#')[0]).href), /^[URFDLB]/.test(document.getElementById('title').textContent) || +decodeURIComponent(location.hash).split(';')[2].split('.')[1] > 0))); k++) { await next(p); await p.waitForFunction(() => +decodeURIComponent(location.hash).split(';')[2].split('.')[1] > 0, null, { timeout: 4000 }).catch(() => {}); } } else { await next(p); await p.waitForTimeout(700); }
      const was = await see(); if (was.button !== 'Pause') throw new Error(`it isn't in the middle: ${JSON.stringify(was)}`);
      await p.click('#lostBtn'); await p.waitForTimeout(300); await p.evaluate(() => { window.said = 0; }); await p.click('#lostBack'); await p.waitForTimeout(3000); const s = await see();
      say(s.at === was.at && +s.done >= +was.done && s.title === was.title && s.button === 'Go on', `${what}: the same page waits (${was.at}.${was.done} -> ${s.at}.${s.done}, "${s.button}")`); say(!s.said, `${what}: nothing is said while it waits`);
      const still = await see(); await p.waitForTimeout(1500); say(JSON.stringify(await see()) === JSON.stringify(still), `${what}: and nothing moves`);
      await p.click('#pause'); await p.waitForTimeout(1200); const on = await see(); say(on.button !== 'Go on' && (on.at !== s.at || on.text) && (!voice || on.said > 0), `${what}: "Go on" goes on${voice ? ', and it speaks' : ''}: "${on.text.slice(0, 40)}"`);
    } catch (e) { say(false, `${what}: ${e.message.split('\n')[0]}`); } say(!p.errors.length, `${what}: no errors ${p.errors}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
