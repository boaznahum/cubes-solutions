// The outline that a sentence names flashes until the sentence is over, and only then (#202): pink the piece, cyan its place; in both languages, not on a phone that is set to reduce motion, and it waits while the page is on Pause.
//   NODE_PATH=$(npm root -g) node test/named.cjs [live] [OUTDIR: with pictures]
const { open, ready } = require('./site.cjs'), args = process.argv.slice(2), out = args.find(a => a !== 'live'); let bad = 0; const NAMED = /highlighted in (pink|cyan)|\bthe (cyan) (?:outline|place)|מסגרת ה?(ורודה|תכלת)/, OTHER = /slot|red outline|3x3|^Look at case|משבצת|מסגרת אדומה|^(הביטו|הסתכלו|ראו)/, colourOf = t => ({ pink: 'orange', cyan: 'cyan', ורודה: 'orange', תכלת: 'cyan' })[NAMED.exec(t)?.slice(1).find(Boolean)], ok = (is, t) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${t}`); if (!is) bad++; };
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), seen = new Set();
  const run = async (name, { cube = 23, seconds = 60, quick = false, he = false, calm = false, hold = false, off = false } = {}) => {
    const p = await site.page(he ? '?lang=he' : '', { viewport: { width: 390, height: 780 }, isMobile: true, hasTouch: true, reducedMotion: calm ? 'reduce' : 'no-preference' });
    await p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, show = P.show, sub = document.getElementById('subtitle'); window.log = [];
      P.show = function (c, m = [], t) { if (this.el.id === 'cube') log.push([sub.textContent, m.map(x => [x.colour, x.alpha ?? 1]), !!t]); return show.call(this, c, m, t); }; });
    await ready(p, cube); if (off && await p.evaluate(() => !document.getElementById('sound').classList.contains('muted'))) await p.click('#sound'); if (quick) await p.click('[data-way=quick]');
    let held = null, shot = 0; const end = Date.now() + seconds * 1000, repeats = () => p.evaluate(() => /^(Repeat|שוב|חזרה)/.test(document.getElementById('pause').getAttribute('aria-label')) || document.getElementById('next').classList.contains('calls'));
    while (Date.now() < end) {
      const text = await p.textContent('#subtitle'); if (NAMED.test(text)) { if (out && shot < 2) { await p.waitForTimeout(700); await p.screenshot({ path: `${out}/${name.replace(/\W+/g, '-')}-${shot++}.png` }); }
        if (hold && held === null) { await p.waitForTimeout(1200); await p.click('#pause'); await p.waitForTimeout(300); const a = () => p.evaluate(() => JSON.stringify(log.at(-1)[1])), was = await a(); await p.waitForTimeout(900); held = was === await a(); await p.click('#pause'); } }
      if (await repeats()) await p.click('#next'); await p.waitForTimeout(60);
    }
    // one row for each sentence: how often each colour went down and came up again. Once can be an old outline that goes while a new one comes
    const rows = [], log = await p.evaluate(() => window.log); for (const [text, marks, turning] of log) { if (rows.at(-1)?.text !== text) rows.push({ text, shows: [] }); if (!turning) rows.at(-1).shows.push(marks); }
    const flashes = (r, colour) => { const a = r.shows.map(m => m.find(x => x[0] === colour)?.[1]).filter(x => x !== undefined); let n = 0; for (let j = 2; j < a.length; j++) if (a[j - 1] < a[j - 2] && a[j - 1] <= a[j] && a[j - 1] < .5) n++; return n; };
    let named = 0; for (const r of rows.slice(0, -1)) { const want = colourOf(r.text), n = { orange: flashes(r, 'orange'), cyan: flashes(r, 'cyan') }, still = !r.shows.length || r.shows.at(-1).every(m => m[1] === 1);
      if (want && !calm) { named++; seen.add(r.text.replace(/\b(white|green|blue|red|orange)(?=[, ]| and)/g, 'c')); const other = want === 'orange' ? 'cyan' : 'orange'; if (!n[want] || n[other] || !still) ok(false, `${name}: ${want} flashed ${n[want]} times, ${other} ${n[other]}, still at its end: ${still}: ${r.text}`); } else { if (want) named++; if (!OTHER.test(r.text) && (n.orange > 1 || n.cyan > 1 || want && n[want])) ok(false, `${name}: it flashes in "${r.text}"`); } }
    ok(named > 0, `${name}: ${rows.length} sentences, ${named} that name an outline`); if (hold) ok(held, `${name}: on Pause it stands`); if (p.errors.length) ok(false, p.errors.join()); await p.close();
  };
  const jobs = [['step 1', { hold: true, seconds: 80 }], ['step 2, one tile', { cube: 0 }], ['step 2, all tiles', { cube: 8 }], ['step 3', { cube: 14, seconds: 90 }], ['step 4', { cube: 16 }], ['step 5', { cube: 19, seconds: 100 }], ['step 6', { cube: 21, seconds: 100 }], ['step 6, advanced', { cube: 20, quick: true, seconds: 100 }], ['voice off', { off: true }], ['reduce motion', { calm: true }], ['Hebrew, step 1', { he: true, seconds: 80, hold: true }], ['Hebrew, step 2', { he: true, cube: 0 }], ['Hebrew, step 3', { he: true, cube: 14, seconds: 90 }], ['Hebrew, step 5', { he: true, cube: 19, seconds: 100 }], ['Hebrew, step 6', { he: true, cube: 21, seconds: 100 }], ['Hebrew, voice off', { he: true, off: true }], ['Hebrew, reduce motion', { he: true, calm: true }]];
  await Promise.all([1, 2, 3, 4].map(async () => { for (let j; (j = jobs.shift());) await run(...j); })); ok(seen.size >= 6, `${seen.size} kinds of sentences: ${[...seen].join(' | ')}`);
  console.log(bad ? `WRONG: ${bad}` : 'all right'); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
