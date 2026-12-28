// The outline that a sentence names flashes until the sentence is over, and only then (#202): pink the piece, cyan its place; in Hebrew too; not on a phone that is set to reduce motion; it waits on Pause, and Next ends it. With the voice too.
//   NODE_PATH=$(npm root -g) node test/flash.cjs [live] [OUTDIR: with pictures, English at 390 and Hebrew at 320]
const { open } = require('./site.cjs'), args = process.argv.slice(2), out = args.find(a => a !== 'live'); let bad = 0; const ok = (is, t) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${t}`); if (!is) bad++; };
// A computer without a graphics card needs a second for a picture of the puzzle. So without OUTDIR each piece is a disc; the outlines round it and all the rest are the app's own.
const DISCS = `import { corner, on } from './cube.js';
export function scene() {}
export function draw(canvas, pose, { scale, x, y, yaw, pitch, only = null, mask = null, keep = false }) {
  const g = canvas.getContext('2d'), cam = camera(yaw, pitch), r = .12 * scale; if (!keep) g.clearRect(0, 0, canvas.width, canvas.height); g.fillStyle = mask ? '#fff' : '#777';
  for (const [q, m] of Object.entries(pose)) if (!only || only(q)) { const c = q.split(':')[0].match(/[A-Z]+$/)?.[0] || 'U', p = on(cam, on(m, AXIS[c] || corner(c))); g.beginPath(); g.arc(x + p[0] * scale * .7, y - p[1] * scale * .7, r, 0, 7); g.fill(); } return true; }`;
const NAMED = /highlighted in (pink|cyan)|מסגר(?:ת|ות) (ה?וורוד|בתכלת)/, colourOf = t => { const m = NAMED.exec(t); return m && (m[1] === 'pink' || m[2]?.includes('ורוד') ? 'orange' : 'cyan'); }, KINDS = 9;      // into, piece, now, star, home, corner, and the leaf at an opposite corner, at its own corner, the last three
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), seen = new Set();
  /** cube: which ready cube; until: the stage where it ends; the pages without such a sentence are tapped away. */
  const run = async (name, { cube, until = null, way = 'beginner', he = false, calm = false, hold = false, tap = false, voice = false, width = 390 }) => {
    const p = await site.page({ viewport: { width, height: width < 390 ? 568 : 780 }, deviceScaleFactor: out ? 2 : 1, isMobile: true, hasTouch: true, reducedMotion: calm ? 'reduce' : 'no-preference' }, { at: '', voice }); 
    if (!out) { const lines = (await (await p.request.get(site.url + 'src/render.js')).text()).split('\n'), camera = lines.find(l => /^export (function|const) camera/.test(l)); await p.route('**/src/render.js*', r => r.fulfill({ contentType: 'text/javascript', body: `${lines.filter(l => l.startsWith('import ')).join('\n')}\n${camera}\n${DISCS}` })); await p.reload(); await p.waitForFunction(() => globalThis.app); }
    if (he) await p.click('#lang');
    // what stands on the page after each picture: [the sentence, [colour, alpha] of the outlines, is something turning, how many points are pink or cyan]
    await p.evaluate(async small => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, { show, mix } = P, sub = document.getElementById('subtitle'); let next = null; window.log = [];
      const note = (d, marks, turning) => { const first = !next; next = [sub.textContent, marks, turning]; if (first) queueMicrotask(() => { if (small && !turning) { const a = d.g.getImageData(0, 0, d.el.width, d.el.height).data, n = [0, 0]; for (let i = 0; i < a.length; i += 4) { if (a[i] > 220 && a[i + 1] < 90 && a[i + 2] > 110) n[0]++; if (a[i] < 50 && a[i + 1] > 170 && a[i + 2] > 220) n[1]++; } next.push(n); } log.push(next); next = null; }); };
      P.show = function (c, m = [], t) { const r = show.call(this, c, m, t); if (this === app.drawing) note(this, m.map(x => [x.colour, x.alpha ?? 1]), !!t); return r; };
      if (mix) P.mix = function (a, b, f) { mix.call(this, a, b, f); note(this, this.last[1].map(m => [m.colour, m.colour === document.flashes ? f : 1]), false); };
      const flash = P.flash; if (flash) P.flash = function (c, m, colour, ...l) { document.flashes = colour; return flash.call(this, c, m, colour, ...l); };
      if (small) for (const [k, v] of [['clientWidth', 100], ['clientHeight', 120]]) Object.defineProperty(app.drawing.el, k, { get: () => v }); else Object.assign(app.PACE, { sentence: 14000, longest: 20000, flash: 6000 });
      Object.assign(app.PACE, { turn: 100, wholeTurn: 100, openTurn: 100, afterTurn: 10, beforeMoves: 300 }); }, !out);
    await p.click('#choose'); await p.click(`#list button:nth-child(${cube})`); await p.waitForSelector('#guide:not([hidden])'); if (way === 'advanced') await p.click('[data-way=advanced]');
    const now = () => p.evaluate(() => { const s = app.steps[app.at]; return { at: app.at, stage: s.stage, end: !!s.end, busy: app.busy, named: s.acts.some(a => /highlighted in/.test(a.say || a)), text: document.getElementById('subtitle').textContent }; }), last = () => p.evaluate(() => JSON.stringify(log.at(-1)[1])); let held = null, tapped = null, shots = new Set(); const till = Date.now() + 150000;
    while (Date.now() < till) {
      const s = await now(); if (s.end || s.stage === until || p.errors.length) break;
      if (!s.named || !s.busy) await p.click('#next');
      else if (out && NAMED.test(s.text) && !shots.has(s.text)) { shots.add(s.text); for (const [part, f] of [['pale', a => a < .3], ['strong', a => a > .9]]) { for (let k = 0; k < 100 && !f(await p.evaluate(() => (document.flashes ? log.at(-1)?.[1].find(m => m[0] === document.flashes)?.[1] ?? 1 : 1))) ; k++) await p.waitForTimeout(100); await p.screenshot({ path: `${out}/${name.replace(/\W+/g, '-')}-${s.at}-${shots.size}-${part}.png` }); } }
      else if (hold && held === null && NAMED.test(s.text)) { await p.waitForTimeout(1100); await p.click('#pause'); await p.waitForTimeout(300); const was = await last(); await p.waitForTimeout(900); held = was === await last(); await p.click('#pause'); }
      else if (tap && tapped === null && NAMED.test(s.text)) { await p.waitForTimeout(1100); await p.click('#next'); await p.waitForTimeout(400); const n = await now(); tapped = n.text !== s.text; }
      await p.waitForTimeout(80);
    }
    const s = await now(); if (!s.end && s.stage !== until) ok(false, `${name}: it did not come to its end: page ${s.at + 1}`);
    // one row for each sentence: how often each colour went down and came up again. Once can be an old outline that goes while a new one comes
    const rows = [], log = await p.evaluate(() => window.log); for (const [text, marks, turning, points] of log) { if (rows.at(-1)?.text !== text) rows.push({ text, shows: [], points: [] }); if (!turning) { rows.at(-1).shows.push(marks); rows.at(-1).points.push([marks, points]); } }
    const flashes = (r, colour) => { const a = r.shows.map(m => m.find(x => x[0] === colour)?.[1]).filter(x => x !== undefined); let n = 0; for (let j = 2; j < a.length; j++) if (a[j - 1] < a[j - 2] && a[j - 1] <= a[j] && a[j - 1] < .5) n++; return n; }; let named = 0;
    for (const r of rows.slice(0, -1)) {
      const want = colourOf(r.text), n = { orange: flashes(r, 'orange'), cyan: flashes(r, 'cyan') }, still = !r.shows.length || r.shows.at(-1).every(m => m[1] === 1), other = want === 'orange' ? 'cyan' : 'orange'; if (want) named++;
      if (want && !calm && !tap) { if (!he) seen.add(r.text.replace(/\b(white|yellow|green|blue|red|orange)\b/g, 'c')); if (n[want] < 1 + (n[other] > 0) || n[other] > 1 || !still) ok(false, `${name}: ${want} flashed ${n[want]} times, ${other} ${n[other]}, still at its end: ${still}: ${r.text}`);
        if (!out) { const k = want === 'orange' ? 0 : 1, at = l => r.points.filter(x => l(x[0].find(m => m[0] === want)?.[1])).map(x => x[1][k]), high = Math.max(...at(a => a === 1)), low = Math.min(...at(a => a < .3)); if (!(high > 20 && high - low > .4 * high)) ok(false, `${name}: on the picture: ${high} points of the colour, and ${low} when it is pale: ${r.text}`); } } else if (!tap && (n.orange > 1 || n.cyan > 1 || want && n[want])) ok(false, `${name}: it flashes in "${r.text}"`);
    }
    ok(he ? rows.length > 4 && named > 1 && rows.every(r => !/[A-Za-z]/.test(r.text)) : named > 0, `${name}: ${rows.length} sentences, ${named} that name an outline`); if (voice) ok(await p.evaluate(() => performance.getEntriesByType('resource').filter(e => /voice\/\w+\.m4a/.test(e.name)).length > 3), `${name}: the clips were played`); if (hold) ok(held, `${name}: on Pause it stands`); if (tap) ok(tapped, `${name}: Next ends the sentence`); if (p.errors.length) ok(false, `${name}: ${p.errors.join()}`); await p.context().close();
  };
  const jobs = [['the corners', { cube: 2, until: 'stars', hold: true }], ['the corners, Advanced', { cube: 2, until: 'stars', way: 'advanced' }], ['a star', { cube: 6, until: 'leaves' }], ['four leaves', { cube: 10 }], ['the last three leaves', { cube: 9 }], ['Next', { cube: 9, tap: true }], ['reduce motion', { cube: 9, calm: true }], ['Hebrew', { cube: 9, he: true, width: 320 }], ['with the voice', { cube: 9, voice: true }]];
  if (out) jobs.splice(0, 9, ['a star', { cube: 6, until: 'leaves' }], ['the last three leaves', { cube: 9 }], ['Hebrew', { cube: 9, he: true, width: 320 }]);      // to look at
  await Promise.all(Array.from({ length: out ? 3 : 6 }).map(async () => { for (let j; (j = jobs.shift());) await run(...j); })); if (!out) ok(seen.size === KINDS, `${seen.size} of ${KINDS} kinds of sentences: ${[...seen].join(' | ')}`);
  console.log(bad ? `WRONG: ${bad}` : 'all right'); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
