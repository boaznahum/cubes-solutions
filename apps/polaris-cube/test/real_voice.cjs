// The recorded clips themselves, through a whole cube and the three lessons: each sentence on the screen has its clip, which loads and plays to its end.   NODE_PATH=$(npm root -g) node test/real_voice.cjs [live] [en | he] [beginner | advanced]
// Six times as fast, with quick movements and discs for the pieces. Without a language or a way: all four, two at a time.
const fs = require('fs'), path = require('path'), { discs, open } = require('./site.cjs'), args = process.argv.slice(2), only = l => l.filter(x => args.includes(x)).length ? l.filter(x => args.includes(x)) : l;
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), { he } = await import('../src/he.js'), all = {}; let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
  for (const [lang, f] of [['en', 'index.json'], ['he', 'he/index.json']]) all[lang] = Object.fromEntries(Object.entries(JSON.parse(fs.readFileSync(path.join(__dirname, '../voice', f)))).map(([t, clip]) => [lang === 'he' ? he(t) : t, clip]));
  const jobs = only(['en', 'he']).flatMap(lang => only(['beginner', 'advanced']).map(way => async () => {
    const wrong = new Set(), different = new Set(); let clips = 0, pages = 0;
    const p = await site.page({ viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true }, { at: '', voice: true, before: async p => {
      await discs(p, site.url);
      await p.addInitScript(() => { window.log = []; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { const m = /voice\/(?:he\/)?(\w+\.m4a)$/.exec(this.src); if (m) { this.playbackRate = 6; const one = { clip: m[1], he: /\/he\//.test(this.src), text: document.getElementById('subtitle').textContent, ended: false }; window.log.push(one); this.addEventListener('ended', () => { one.ended = true; }, { once: true }); } return play.call(this); }; });
      await p.route(/\/pace\.js/, async r => { const a = await r.fetch(); return r.fulfill({ response: a, body: (await a.text()).replace(/\b(turn|openTurn|wholeTurn|halfTurn|afterTurn|outline|outlineNamed|arrow|firstWords|beforeMoves): [\d.]+/g, '$1: 30') }); });
    } });
    if (lang === 'he') await p.click('#lang');
    const through = async last => { for (let k = 0; k < 150; k++) { await p.waitForFunction(() => !document.getElementById('next').disabled || app.steps[app.at].end && !app.busy, null, { timeout: 240000 }); pages++; if (await p.evaluate(last => app.steps[app.at][last], last)) return; await p.click('#next'); } wrong.add('no end'); };
    /** Looks at the clips since the last time; the last one may have been cut off, because the reader went elsewhere. */
    const take = async () => { const log = await p.evaluate(() => window.log.splice(0)); clips += log.length; log.forEach((x, i) => { different.add(x.clip); if (x.he !== (lang === 'he') || all[lang][x.text] !== x.clip) wrong.add(`"${x.text}" with ${x.clip}`); if (!x.ended && i < log.length - 1) wrong.add(`not to its end: "${x.text}"`); }); };
    await p.click('#tutorialLink'); if (way === 'beginner') { await p.click('#puzzle'); await through('last'); await take(); await p.click('#lessonBack'); }
    await p.click('#step1'); if (way === 'advanced') { await take(); await p.click('[data-way=advanced]'); }
    await through('end'); await take();
    if (way === 'advanced') for (const name of ['solved', 'wrong']) { await p.click('#restart'); await p.click('#tutorialLink'); await p.click('#step2'); await take(); await p.click(`[data-lesson=${name}]`); await through('last'); await take(); await p.click('#lessonBack'); }
    await take(); if (p.errors.length) wrong.add(p.errors.join()); await p.context().close();
    ok(!wrong.size && clips > 5, `${lang}, ${way}: ${pages} pages, ${clips} clips, ${different.size} different ones, each with its own sentence and to its end ${[...wrong].slice(0, 4).join(' | ')}`);
  }));
  let next = 0; await Promise.all([0, 1].map(async () => { while (next < jobs.length) await jobs[next++](); })); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
