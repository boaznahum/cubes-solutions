// The outline that a sentence names flashes until the sentence is over, and only then (#202): pink the piece, cyan its place; in both languages, not on a phone that is set to reduce motion, and it waits while the page is on Pause.
//   NODE_PATH=$(npm root -g) node test/flash.cjs [en] [he] [live] [=WORD: only the runs with this word in their name] [OUTDIR: with pictures]      no language: both. The colour is taken from the words on the screen, so in Hebrew from the Hebrew ones
const { open } = require('./site.cjs'), args = process.argv.slice(2), only = args.find(a => a[0] === '=')?.slice(1) || '', out = args.find(a => !['live', 'en', 'he'].includes(a) && a[0] !== '='), tongues = ['en', 'he'].filter(l => args.includes(l) || !args.includes('en') && !args.includes('he')); let bad = 0; const ok = (is, t) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${t}`); if (!is) bad++; };
const colourIn = t => { const m = /highlighted in (?:(pink)|(cyan))|(ורוד)|(תכלת)/.exec(t); return m ? (m[1] || m[3] ? 'orange' : 'cyan') : null; };
(async () => {
  const site = await open(args.includes('live') ? 'live' : '', false), seen = new Set();
  const run = async (name, { cube = 3, skips = 0, seconds = 75, he = false, calm = false, hold = false } = {}) => {
    const p = await site.page('', { viewport: { width: 390, height: 780 }, isMobile: true, hasTouch: true, reducedMotion: calm ? 'reduce' : 'no-preference' }); if (he) await p.click('#lang');
    await p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, show = P.show, sub = document.getElementById('subtitle'); window.log = [];
      P.show = function (c, m = [], t) { if (this.el.id === 'cube') log.push([sub.textContent, m.map(x => [x.colour, x.alpha ?? 1]), !!t]); return show.call(this, c, m, t); }; });
    await p.click('#choose'); await p.locator('#list button').nth(cube).click(); await p.waitForSelector('#guide:not([hidden])'); for (let k = 0; k < skips; k++) { await p.waitForTimeout(150); await p.click('#skip'); }
    let held = null, shot = 0; const end = Date.now() + seconds * 1000, repeats = () => p.evaluate(() => /^(Repeat|שוב|חזרה)/.test(document.getElementById('pause').getAttribute('aria-label')) || document.getElementById('next').classList.contains('calls'));
    while (Date.now() < end) {
      const text = await p.textContent('#subtitle'); if (colourIn(text)) { if (out && shot < 4) { await p.waitForTimeout(700); await p.screenshot({ path: `${out}/${name.replace(/\W+/g, '-')}-${shot++}.png` }); }
        if (hold && held === null) { await p.waitForTimeout(1200); await p.click('#pause'); await p.waitForTimeout(300); const a = () => p.evaluate(() => JSON.stringify(log.at(-1)[1])), was = await a(); await p.waitForTimeout(900); held = was === await a(); await p.click('#pause'); } }
      if (await repeats()) await p.click('#next'); await p.waitForTimeout(60);
    }
    // one row for each sentence: how often each colour went down and came up again, by its brightest outline: an old one that goes while a new one comes never leaves less than half
    const rows = [], log = await p.evaluate(() => window.log); for (const [text, marks, turning] of log) { if (rows.at(-1)?.text !== text) rows.push({ text, shows: [] }); if (!turning) rows.at(-1).shows.push(marks); }
    const flashes = (r, colour) => { const a = r.shows.map(m => m.filter(x => x[0] === colour).map(x => x[1])).filter(l => l.length).map(l => Math.max(...l)); let n = 0; for (let j = 2; j < a.length; j++) if (a[j - 1] < a[j - 2] && a[j - 1] <= a[j] && a[j - 1] < .5) n++; return n; };
    let named = 0; for (const r of rows.slice(0, -1)) { const want = colourIn(r.text), n = { orange: flashes(r, 'orange'), cyan: flashes(r, 'cyan') }, still = !r.shows.length || r.shows.at(-1).every(m => m[1] === 1);
      if (want && !calm) { named++; seen.add(r.text.replace(/\b(white|green|blue|red|orange)(?=[, ]| and)/g, 'c').replace(/ו?ה?(לב[נן]|ירוק|כחול|אדו[מם]|כתו[מם])ה?/g, 'c')); const other = want === 'orange' ? 'cyan' : 'orange'; if (!n[want] || n[other] || !still) ok(false, `${name}: ${want} flashed ${n[want]} times, ${other} ${n[other]}, still at its end: ${still}: ${r.text}`); } else { if (want) named++; if (n.orange > 1 || n.cyan > 1 || want && n[want]) ok(false, `${name}: it flashes in "${r.text}": pink ${n.orange}, cyan ${n.cyan}: ${JSON.stringify(r.shows.map(m => m.map(x => x[0][0] + (+x[1]).toFixed(2)).join('+')).filter((x, i, l) => x !== l[i - 1])).slice(0, 900)}`); } }
    ok(named > 0 && rows.every(r => !/[א-תA-Za-z]/.test(r.text) || /[א-ת]/.test(r.text) === he), `${name}: ${rows.length} sentences, ${named} that name an outline`); if (hold) ok(held, `${name}: on Pause it stands`); if (p.errors.length) ok(false, p.errors.join()); await p.close();
  };
  const jobs = [['a corner', { cube: 4, hold: true, seconds: 90 }], ['one matches', { cube: 0 }], ['the yellow centre', { cube: 2 }], ['two show yellow', { cube: 3 }], ['step 2', { cube: 5, skips: 1 }], ['step 4', { cube: 5, skips: 3 }], ['reduce motion', { cube: 3, calm: true }]].flatMap(([name, o]) => tongues.map(l => [l === 'he' ? name + ', Hebrew' : name, { ...o, he: l === 'he' }])).filter(j => j[0].includes(only));
  await Promise.all([1, 2, 3, 4].map(async () => { for (let j; (j = jobs.shift());) await run(...j); })); ok(only || seen.size >= 6, `${seen.size} kinds of sentences: ${[...seen].join(' | ')}`);
  console.log(bad ? `WRONG: ${bad}` : 'all right'); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
