// The outline that a sentence names flashes until the sentence is over, and only then (#202): pink the piece, cyan its place; in both languages, with the voice and without; not on a phone that is set to reduce motion, and it waits while the page is on Pause.
//   NODE_PATH=$(npm root -g) node test/flash.cjs [live] [OUTDIR: with pictures]
const { open, clips } = require('./site.cjs'), args = process.argv.slice(2), out = args.find(a => a !== 'live'); let bad = 0;
const NAMES = /highlighted in (pink|cyan)|(וורוד)|(תכלת)/, named = t => { const m = NAMES.exec(t); return !m ? undefined : m[1] === 'pink' || m[2] ? 'orange' : 'cyan'; };      // the colour that a sentence names, in English or in Hebrew
 const ok = (is, t) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${t}`); if (!is) bad++; };
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), seen = new Set();
  const run = async (name, { cube = 7, skips = 0, way = 'beginner', seconds = 75, he = false, calm = false, hold = false, mute = false, spoken = false } = {}) => {
    const p = await site.page('', { viewport: { width: 390, height: 780 }, isMobile: true, hasTouch: true, reducedMotion: calm ? 'reduce' : 'no-preference' }); if (spoken) await clips(p, 3); if (he) await p.click('#lang');
    await p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, show = P.show, sub = document.getElementById('subtitle'); window.log = [];
      P.show = function (c, m = [], t) { if (this.el.id === 'cube') log.push([sub.textContent, m.map(x => [x.colour, x.alpha ?? 1]), !!t]); return show.call(this, c, m, t); }; });
    await p.click('#choose'); await p.locator('#list button').nth(cube).click(); await p.waitForSelector('#guide:not([hidden])'); if (mute) await p.click('#sound'); await p.click(`[data-way=${way}]`); for (let k = 0; k < skips; k++) { await p.waitForTimeout(150); await p.click('#skip'); }
    let held = null, shot = 0; const end = Date.now() + seconds * 1000, repeats = () => p.evaluate(() => /^(Repeat|שוב|חזרה)/.test(document.getElementById('pause').getAttribute('aria-label')) || document.getElementById('next').classList.contains('calls'));
    while (Date.now() < end) {
      const text = await p.textContent('#subtitle'); if (named(text)) { if (out && shot < 4) { await p.waitForTimeout(700); await p.screenshot({ path: `${out}/${name.replace(/\W+/g, '-')}-${shot++}.png` }); }
        if (hold && held === null) { await p.waitForTimeout(1200); await p.click('#pause'); await p.waitForTimeout(300); const a = () => p.evaluate(() => JSON.stringify(log.at(-1)[1])), was = await a(); await p.waitForTimeout(900); held = was === await a(); await p.click('#pause'); } }
      if (await repeats()) await p.evaluate(() => { const n = document.getElementById('next'); if (!n.disabled) n.click(); }); await p.waitForTimeout(60);      // (the page may go on by itself in between)
    }
    // one row for each sentence: how often each colour went down and came up again. Once can be an old outline that goes while a new one comes
    const rows = [], log = await p.evaluate(() => window.log); for (const [text, marks, turning] of log) { if (rows.at(-1)?.text !== text) rows.push({ text, shows: [] }); if (!turning) rows.at(-1).shows.push(marks); }
    const flashes = (r, colour) => { const a = r.shows.map(m => m.find(x => x[0] === colour)?.[1]).filter(x => x !== undefined); let n = 0; for (let j = 2; j < a.length; j++) if (a[j - 1] < a[j - 2] && a[j - 1] <= a[j] && a[j - 1] < .5) n++; return n; };
    let count = 0; for (const r of rows.slice(0, -1)) { const want = named(r.text), n = { orange: flashes(r, 'orange'), cyan: flashes(r, 'cyan') }, still = !r.shows.length || r.shows.at(-1).every(m => m[1] === 1);
      if (want && !calm) { count++; if (!he) seen.add(r.text.replace(/\b(white|green|blue|red|orange)(?=[, ]| and)/g, 'c')); const other = want === 'orange' ? 'cyan' : 'orange'; if (!n[want] || n[other] || !still) ok(false, `${name}: ${want} flashed ${n[want]} times, ${other} ${n[other]}, still at its end: ${still}: ${r.text}`); } else { if (want) count++; if (n.orange > 1 || n.cyan > 1 || want && n[want]) ok(false, `${name}: it flashes in "${r.text}"`); } }
    ok(count > 0, `${name}: ${rows.length} sentences, ${count} that name an outline`); if (hold) ok(held, `${name}: on Pause it stands`); if (p.errors.length) ok(false, p.errors.join()); await p.close();
  };
  const jobs = [['step 1', { hold: true, seconds: 75 }], ['three fit', { cube: 6, seconds: 45 }], ['one is in its place', { cube: 4, skips: 1, seconds: 65 }], ['across', { cube: 5, way: 'advanced', skips: 1, seconds: 40 }], ['side by side', { cube: 4, way: 'advanced', skips: 1, seconds: 40 }], ['reduce motion', { calm: true, seconds: 40 }], ['spoken', { spoken: true, seconds: 60 }], ['Hebrew', { he: true, spoken: true, hold: true, seconds: 75 }], ['Hebrew, voice off', { he: true, mute: true, seconds: 60 }], ['Hebrew, one is in its place', { he: true, cube: 4, skips: 1, seconds: 65 }], ['voice off', { mute: true, seconds: 50 }]];
  await Promise.all([1, 2, 3, 4, 5].map(async () => { for (let j; (j = jobs.shift());) await run(...j); })); ok(seen.size >= 7, `${seen.size} kinds of sentences: ${[...seen].join(' | ')}`);
  console.log(bad ? `WRONG: ${bad}` : 'all right'); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
