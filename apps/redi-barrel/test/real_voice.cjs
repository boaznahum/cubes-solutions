// The recorded clips themselves, through whole barrels in both languages and both ways: each sentence on the screen has its clip, which loads and plays to its end.   NODE_PATH=$(npm root -g) node test/real_voice.cjs [barrels, 2] [how many times as fast, 6]
// PART="en beginner", "he lessons" ...: only this one (a language, and beginner, advanced or lessons: the whole Tutorial)
const { devices } = require('playwright'), fs = require('fs'), path = require('path'), { open, ready } = require('./site.cjs'), N = +process.argv[2] || 2, RATE = +process.argv[3] || 6;
(async () => {
  const site = await open(), { he } = await import('../src/he.js'), { lessonSays } = await import('../src/lesson.js'), { lessons } = await import('./sentences.mjs'), END = lessonSays(lessons).at(-1), all = {}; let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
  for (const [lang, f] of [['en', 'index.json'], ['he', 'he/index.json']]) all[lang] = Object.fromEntries(Object.entries(JSON.parse(fs.readFileSync(path.join(__dirname, '../voice', f)))).map(([t, clip]) => [lang === 'he' ? he(t) : t, clip]));
  const heard = { en: new Set(), he: new Set() };
  await Promise.all(['en', 'he'].flatMap(lang => ['beginner', 'advanced', 'lessons'].filter(way => !process.env.PART || process.env.PART === `${lang} ${way}`).map(async way => {
    const wrong = new Set(), last = way !== 'lessons' ? null : lang === 'he' ? he(END) : END; let clips = 0, pages = 0;
    for (let n = 0; n < (way === 'lessons' ? 1 : N); n++) {
      const p = await site.page('', devices['iPhone 13'], p => p.addInitScript(rate => { window.log = []; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { const m = /voice\/(?:he\/)?(\w+\.m4a)$/.exec(this.src); if (m) { this.playbackRate = rate; const one = { clip: m[1], he: /\/he\//.test(this.src), text: document.getElementById('subtitle').textContent.replace(/[\u2066-\u2069]/g, ''), ended: false }; window.log.push(one); this.addEventListener('ended', () => { one.ended = true; }, { once: true }); } return play.call(this); }; }, RATE));
      if (lang === 'he') await p.click('#lang'); if (way === 'lessons') await p.evaluate(() => { location.hash = '#learn=puzzle'; }); else await ready(p, way === 'beginner' ? n * 3 + 1 : n * 2 + 2); if (way === 'advanced') { await p.click('[data-way=advanced]'); await p.waitForTimeout(300); await p.evaluate(() => { window.log.length = 0; }); }
      for (let k = 0; k < 80; k++) { const end = await p.waitForFunction(last => { const b = document.getElementById('next'); return !b.disabled ? 'next' : window.log.length && window.log.at(-1).ended && (/Well done!$|כל הכבוד!$/.test(window.log.at(-1).text) || window.log.at(-1).text === last) ? 'end' : false; }, last, { timeout: 90000 }).then(h => h.jsonValue()); if (end === 'end') break; pages++; await p.click('#next'); if (k === 79) wrong.add('no end'); }
      const log = await p.evaluate(() => window.log); clips += log.length; for (const x of log) { heard[lang].add(x.clip); if (x.he !== (lang === 'he') || all[lang][x.text] !== x.clip) wrong.add(`"${x.text}" with ${x.clip}`); if (!x.ended) wrong.add(`not to its end: "${x.text}"`); }
      if (p.errors.length) wrong.add(p.errors.join()); await p.context().close();
    }
    ok(!wrong.size && clips > 20, `${lang}, ${way}: ${way === 'lessons' ? 'the whole Tutorial' : `${N} barrels`} to the end, ${pages} taps on Next, ${clips} clips, each with its own sentence and to its end ${[...wrong].slice(0, 4).join(' | ')}`);
  })));
  console.log(`different clips played: English ${heard.en.size}, Hebrew ${heard.he.size} of ${Object.keys(all.en).length}`); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
