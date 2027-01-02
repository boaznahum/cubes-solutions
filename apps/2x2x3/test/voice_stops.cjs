// The recorded clips at their own speed, stopped in the middle of a sentence: Pause and "Go on", Next, the speaker off and on; and a clip that hangs (#207). English and Hebrew, side by side.
//   NODE_PATH=$(npm root -g) node test/voice_stops.cjs [live]
const { devices } = require('playwright'), { open, ready } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
  /** window.log: every clip that was asked to play, how far it came, did it end. */
  const watch = p => p.addInitScript(() => { window.log = []; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (/voice\/.*\.m4a$/.test(this.src)) { window.player = this; const one = { clip: this.src.split('/').pop(), he: /\/he\//.test(this.src), text: document.getElementById('subtitle').textContent, ended: false }; log.push(one); this.addEventListener('ended', () => { one.ended = true; }, { once: true }); } return play.call(this); }; });
  const start = async (lang, before = async () => {}) => { const p = await site.page('', devices['iPhone 13'], async p => { await watch(p); await before(p); }); if (lang === 'he') await p.click('#lang'); await ready(p, 7); return p; };
  const see = p => p.evaluate(() => ({ at: JSON.parse(localStorage['2x2']).at, n: log.length, last: log.at(-1), playing: !!window.player && !player.paused && !player.ended, time: window.player?.currentTime, next: !document.getElementById('next').disabled, text: document.getElementById('subtitle').textContent }));
  const middle = (p, n = 1) => p.waitForFunction(n => log.length >= n && !player.paused && !player.ended && player.currentTime > .4, n, { timeout: 40000, polling: 20 }), done = (p, ms = 60000) => p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: ms, polling: 50 });
  await Promise.all(['en', 'he'].flatMap(lang => [
    async () => {      // three pages without a touch but Next; then Pause, long, and "Go on"; then Pause and Next
      const p = await start(lang), l = []; for (let k = 0; k < 3; k++) { await done(p); l.push((await see(p)).at); if (k < 2) { await p.click('#next'); await p.waitForFunction(a => JSON.parse(localStorage['2x2']).at > a, l[k]); } } let s = await p.evaluate(() => log); ok(s.length > 2 && s.every(x => x.ended && x.he === (lang === 'he')), `${lang}: ${l.length} pages, ${s.length} clips, each to its end`);
      await p.click('#next'); await middle(p, s.length + 1); await p.click('#pause'); const a = await see(p); await p.waitForTimeout(11500); const b = await see(p); ok(!a.playing && a.next && b.n === a.n && b.time === a.time && b.at === a.at && b.text === a.text, `${lang}: Pause in the middle: silent and still for 11 seconds, Next is on`);
      await p.click('#pause'); await middle(p, a.n + 1); const c = await see(p); ok(c.last.clip === a.last.clip && c.at === a.at && !c.next, `${lang}: "Go on": the same sentence from its beginning`);
      await p.click('#pause'); await p.click('#next'); await p.waitForFunction(a => JSON.parse(localStorage['2x2']).at > a, a.at, { timeout: 40000 }); await middle(p, c.n + 1); const d = await see(p); ok(d.last.clip !== a.last.clip, `${lang}: Pause, then Next: the next page speaks`); await done(p); ok((await p.evaluate(n => log.slice(n), c.n)).every(x => x.ended), `${lang}: and it speaks to its end`); ok(!p.errors.length, `${lang}: no errors ${p.errors}`);
    },
    async () => {      // the speaker
      const p = await start(lang); await middle(p); await p.click('#sound'); const a = await see(p); await p.waitForTimeout(800); const b = await see(p); ok(!a.playing && !b.playing && b.n === a.n && a.text, `${lang}: the speaker off in the middle: silent at once, the sentence stays to read`);
      await p.waitForFunction(() => !document.getElementById('next').disabled); await p.click('#next'); await p.waitForTimeout(700); await p.click('#sound'); await middle(p, b.n + 1).then(() => ok(true, `${lang}: on again: the voice is back`), () => ok(false, `${lang}: on again: no voice`));
      await p.click('#sound'); await p.click('#sound'); await p.waitForTimeout(500); await done(p); const s = await see(p); ok(s.last.ended && !s.playing, `${lang}: off and on at once: the page ends, its last sentence spoken to its end`); ok(!p.errors.length, `${lang}: no errors ${p.errors}`);
    },
    async () => {      // no clip comes from now on
      const p = await start(lang, p => p.route(/\.m4a/, () => {})), t = Date.now(); const went = await done(p, 90000).then(() => true, () => false), s = await p.evaluate(() => log.length); ok(went, `${lang}: every clip hangs: Next is on ${went ? `after ${Math.round((Date.now() - t) / 1000)} seconds, ${s} sentences` : 'never'}`);
    },
    async () => {      // a tap while a clip hangs
      const p = await start(lang, p => p.route(/\.m4a/, () => {})); await p.waitForFunction(() => log.length); await p.waitForTimeout(1500); await p.click('#pause'); ok((await see(p)).next, `${lang}: Pause while a clip hangs: Next is on at once`);
      await p.unroute(/\.m4a/); await p.click('#pause'); await middle(p, 2).then(() => ok(true, `${lang}: the net is back, "Go on": the sentence is spoken`), () => ok(false, `${lang}: the net is back, "Go on": no voice`)); ok(!p.errors.length, `${lang}: no errors ${p.errors}`);
    },
  ].map(f => f().catch(e => ok(false, `${lang}: stopped: ${e.message.split('\n')[0]}`)))));
  await site.close(); console.log(bad ? `${bad} WRONG` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
