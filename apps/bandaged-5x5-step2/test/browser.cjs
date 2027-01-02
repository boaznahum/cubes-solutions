// The whole page in a phone-size browser.  NODE_PATH=$(npm root -g) node test/browser.cjs [OUTDIR for pictures] [six photos, JPG]
// A ready cube goes to the end in both ways, and voice and turns come one after the other; with photos: they are read, checked by the reader, and guided to the end.
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
// PART=1..7: only that part, so that they can run at the same time (4: the photos, 5: clips that are missing or fail, 6: steps 3 and 4, 7: steps 5 and 6, and a guide that can't be read). APP=DIR: another copy of the page (build/preview.py).
const own = path.join(__dirname, '..'), APP = process.env.APP || own, root = APP === own ? path.join(own, '../..') : APP, [out, ...photos] = process.argv.slice(2), TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json' };
const server = http.createServer((q, r) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
});
(async () => {
  await new Promise(r => server.listen(0, r));
  const url = `http://localhost:${server.address().port}${APP === own ? '/apps/bandaged-5x5-step2/' : '/'}`, b = await chromium.launch(), c = await b.newContext(devices['iPhone 13']), p = await c.newPage(), errors = [];
  // (ERR_FAILED: part 5 makes clips fail on purpose)
  p.on('pageerror', e => errors.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|net::ERR_FAILED/.test(m.text())) errors.push(m.text()); });
  const shot = n => out && p.screenshot({ path: path.join(out, n + '.png'), fullPage: n[0] === '6' });
  // to the next step. While the page speaks Next is off: Pause first, then Next
  const next = () => p.evaluate(async () => {
    const $ = id => document.getElementById(id), at = () => JSON.parse(localStorage.getItem('bandaged-step2')).at, was = at();
    for (let k = 0; at() === was; k++) { if (k > 200) throw new Error('Next does not work'); if (!$('next').disabled) $('next').click(); else if ($('pause').textContent === 'Pause') $('pause').click(); await new Promise(r => setTimeout(r, 5)); }
  });
  const end = async name => {
    let n = 0;
    while (await p.textContent('#title') !== 'Step 6 is done') { await next(); if (++n > 900) throw new Error('no end'); }
    await p.waitForTimeout(100);
    const t = await p.textContent('#title'); console.log(`${name}: ${n} times Next, then "${t}"`); if (t !== 'Step 6 is done' || !(await p.locator('#next').isDisabled())) errors.push(`${name}: ${t}`);
  };
  // the test browser can't play .m4a: a short sound stands in for every clip
  const n = 2400, wav = Buffer.alloc(44 + n * 2); wav.write('RIFF', 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(8000, 24); wav.writeUInt32LE(16000, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(n * 2, 40);
  let clips; await p.route('**/voice/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav }));
  await p.addInitScript(() => { window.byPhone = []; const s = speechSynthesis.speak.bind(speechSynthesis); window.played = 0; const pl = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (!this.src.startsWith('data:')) window.played++; return pl.call(this); }; speechSynthesis.speak = u => { if (u.text) window.byPhone.push(u.text); s(u); }; });
  const choose = async n => { await p.click('#choose'); await p.waitForSelector('#list button'); if (n === undefined) await shot('B-bank'); await p.locator('#list button').nth(n || 0).click(); await p.waitForSelector('#guide:not([hidden])'); };
  const part = async n => { if (process.env.PART && process.env.PART !== n) return false; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url); return true; };
  if (await part('1')) {
    await shot('1-start');
    await choose();
    await p.waitForTimeout(400); await shot('2-first');
    await p.waitForTimeout(2500); clips = await p.evaluate(() => window.played); console.log(`first step: ${clips} clips played, by the phone's voice: ${JSON.stringify(await p.evaluate(() => window.byPhone))}`);
    if (fs.readFileSync(path.join(APP, 'voice/index.json'), 'utf8').length > 5 && (clips < 1 || (await p.evaluate(() => window.byPhone.length)))) errors.push('the clips are not used');
    const seen = new Set();
    for (let i = 0; i < 40 && seen.size < 3; i++) {
      await next(); const has = await p.locator('#lines li.small').count() ? 'fits' : await p.locator('#title.big').count() ? 'move' : 'look';
      if (!seen.has(has)) { seen.add(has); if (has === 'move') await p.waitForTimeout(450); else await p.waitForTimeout(has === 'fits' ? 7500 : 4200); await shot('3-' + has); }
    }
    // lost: back to every earlier look, the right one is offered, and from there it still goes to the end
    await p.click('#lostBtn'); await p.waitForTimeout(200); await shot('8-lost');
    let back = 0; while (!(await p.locator('#lostNo').isDisabled())) { await p.click('#lostNo'); back++; }
    await shot('8-lost-start'); console.log(`lost: ${back} turns back to the start`); if (!back) errors.push('lost: nothing to go back to');
    await p.click('#lostYes'); await end('from the start again after being lost, step by step');
  }
  if (APP === own && await part('5')) {
    // never two voices: a sentence that isn't in the list of clips, and a clip that doesn't load, are left to the subtitle; a clip that fails once is played
    const list = JSON.parse(fs.readFileSync(path.join(APP, 'voice/index.json'), 'utf8')), first = 'This is the cube you chose.', second = 'The yellow face is on top, the blue face is in front.';
    const asked = {}; delete list[first];
    await p.route('**/voice/index.json', r => r.fulfill({ json: list }));
    await p.route(`**/voice/${list[second]}`, r => { asked.second = (asked.second || 0) + 1; return asked.second === 1 ? r.abort() : r.fulfill({ contentType: 'audio/wav', body: wav }); });
    await p.route('**/voice/' + list['Press Next to start.'], r => { asked.start = (asked.start || 0) + 1; return r.abort(); });
    await p.goto(url); await choose(1); await p.waitForFunction(() => document.querySelector('#pause').textContent === 'Repeat', null, { timeout: 40000 });
    const by = await p.evaluate(() => window.byPhone); console.log(`clips that are missing or fail: tried ${JSON.stringify(asked)}, by the phone's voice: ${by.length}`);
    if (by.length || asked.second !== 2 || asked.start !== 2) errors.push('two voices');
    await p.unroute('**/voice/index.json'); await p.unroute(`**/voice/${list[second]}`); await p.unroute('**/voice/' + list['Press Next to start.']); await p.goto(url);
  }
  if (await part('2')) {
    // the start: only the cube, then the tiles that are not in place, then clean again; it waits
    await choose(4);
    const steps = await p.evaluate(async () => {
      const g = document.querySelector('#cube').getContext('2d'), out = [], t0 = performance.now(), px = () => { const d = g.getImageData(0, 0, g.canvas.width, g.canvas.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] === 255 && d[i + 1] === 43 && d[i + 2] === 214) n++; return n > 200; };
      let last = ''; while (performance.now() - t0 < 40000) { const s = document.querySelector('#subtitle').textContent, o = px(), on = !document.querySelector('#next').disabled, k = s + o + on; if (k !== last) out.push([+((performance.now() - t0) / 1000).toFixed(1), s, o, on]); last = k; if (document.querySelector('#pause').textContent === 'Repeat') break; await new Promise(r => setTimeout(r, 100)); }
      return out;
    });
    console.log('the start: ' + steps.map(([t, s, o, on]) => `${t} s "${s}"${o ? ' + pink' : ''}${on ? ' + Next is on' : ''}`).join(' | '));
    if (steps[0][2] || !steps[0][1].startsWith('This is the cube') || !steps.some(s => s[2] && /not in place/.test(s[1])) || !steps.some(s => /skip the others/.test(s[1])) || steps[steps.length - 1][2] || steps[steps.length - 1][1] !== 'Press Next to start.' || steps.some((s, i) => s[3] !== (i === steps.length - 1))) errors.push('the start');
    await p.waitForTimeout(1500); if (await p.textContent('#pause') !== 'Repeat') errors.push('the start does not wait');
    await p.click('#restart');
    // a case: its name while its outlines fade in, time to look, then the answer; and Pause holds it, Go on says the sentence again
    await choose(1);
    for (let i = 0; i < 60 && !(await p.locator('#lines li[hidden]').count()); i++) await next();
    await p.evaluate(() => { window.told = []; window.fades = []; /* the white rim of each outline */ const put = WebGL2RenderingContext.prototype.uniform4f; WebGL2RenderingContext.prototype.uniform4f = function (at, ...v) { if (v[0] === 1 && v[1] === 1 && v[2] === 1 && v[3] > 0 && v[3] < 1) window.fades.push([performance.now(), v[3]]); return put.call(this, at, ...v); }; const s = document.querySelector('#subtitle'), note = () => window.told.push([Math.round(performance.now()), s.textContent, document.querySelectorAll('#lines li:not([hidden])').length]); new MutationObserver(note).observe(s, { childList: true }); });
    await p.click('#pause'); const label = await p.textContent('#pause'), open = await p.locator('#next').isEnabled(); await p.waitForTimeout(1500); const quiet = await p.evaluate(() => window.told.length); await p.click('#pause');
    if (label !== 'Go on' || quiet || !open || await p.locator('#next').isEnabled()) errors.push(`pause: ${label}, ${quiet} sentences while paused`);
    await p.waitForFunction(() => window.told.filter(t => t[1].startsWith('Look at case')).length && document.querySelector('#pause').textContent === 'Repeat', null, { timeout: 60000 });
    const told = await p.evaluate(() => window.told), fades = await p.evaluate(() => window.fades), looks = told.map((t, i) => [t, told[i + 1]]).filter(([t]) => t[1].startsWith('Look at case'));
    const fading = (t, n) => { const f = fades.filter(x => x[0] > t[0] && x[0] < n[0]); return f.length > 5 ? [f[0][0], f[f.length - 1][0]].map(x => +((x - t[0]) / 1000).toFixed(1)) : [99, 99]; };
    console.log(looks.map(([t, n]) => `${t[1]} ${((n[0] - t[0]) / 1000).toFixed(1)} s later: ${n[1]} (outlines fade in from ${fading(t, n)[0]} to ${fading(t, n)[1]} s)`).join(' | '));
    if (!looks.length || looks.some(([t, n]) => n[0] - t[0] < 4300 || fading(t, n)[0] > 1 || fading(t, n)[1] < 1.8 || fading(t, n)[1] > 3.5 || !n[1].startsWith(t[1].slice(8).replace('case', 'Case').replace('.', ' ')))) errors.push('no time to look at a case');
    // the reason: its outline flashes while it is said; the case has its colour in the list
    const flashes = told.map((t, i) => [t[1], fades.filter((x, k) => x[0] > t[0] && (!told[i + 1] || x[0] < told[i + 1][0]) && x[1] < .15 && !(fades[k - 1] && fades[k - 1][1] < .15)).length]).filter(([t]) => /outline\.$|slot\.$|slot is empty\.$/.test(t));
    const colour = await p.evaluate(() => [document.querySelector('#where b').className, document.querySelector('#lines [class^=c-]').className, document.querySelector('#lines [class^=c-]').textContent]);
    console.log('flashes: ' + flashes.map(([t, n]) => `${t} ${n}`).join(' | '), '| in the list:', colour.join(' '));
    if (!flashes.length || flashes.some(([, n]) => n < 3) || colour[1] !== 'c-' + colour[0] || !/^Case \d+$/.test(colour[2])) errors.push('the reason does not flash, or the case has not its colour');
    // start again: the first step, the same cube
    const first = await p.evaluate(() => JSON.parse(localStorage.getItem('bandaged-step2')).colours);
    await p.click('#again'); await p.waitForTimeout(300); if (await p.evaluate(() => { const w = document.querySelector('#where'); return !/Home\.$/.test(w.textContent) || w.scrollWidth > w.clientWidth; })) errors.push('start again: its line is cut off'); await shot('C-start-again');
    const kept = await p.evaluate(() => JSON.parse(localStorage.getItem('bandaged-step2'))); if (kept.at !== 0 || JSON.stringify(kept.colours) !== JSON.stringify(first)) errors.push('start again');
    await p.click('#restart'); const last = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => c.name.startsWith('The hardest'))); await choose(last); await end('the hardest ready cube, step by step');
  }
  for (const half of ['6', '7']) if (await part(half)) {
    // steps 3 to 6: a cube that starts there; the piece and its place are outlined, a case is explained once and flows after that
    const names = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).map(c => c.name)), wait = async ms => { await p.waitForFunction(() => document.querySelector('#pause').textContent === 'Repeat', null, { timeout: 90000 }); await p.waitForTimeout(ms); };
    for (const [name, first] of [['Step 3: four times', 'Step 3'], ['Step 4: all seven cases', 'Step 4'], ['Step 5: nearly every case', 'Step 5: back to the 3x3'], ['Step 6: with two swapped halves', 'Step 6']].filter(([, s]) => (s < 'Step 5') === (half === '6'))) {
      const n = first[5]; await choose(names.indexOf(name)); await next(); if (await p.textContent('#title') !== first) errors.push(`${name} starts with ${await p.textContent('#title')}`);
      await wait(100); await shot(`E-step${n}-start`); const big = {}; let k = 0;
      while (await p.textContent('#title') !== `Step ${n} is done`) {
        if (++k > 300) throw new Error('no end of step ' + n);
        await next(); const t = await p.evaluate(() => document.querySelector('#lines li')?.textContent), b = await p.locator('#title.big').count();
        if (b) big[t] = (big[t] || 0) + 1; else if (k < 4 && /^(Turn|Hold)/.test(await p.textContent('#title'))) { await wait(200); await shot(`E-step${n}-piece`); }
        if (b && !big.shot) { big.shot = 1; await p.waitForTimeout(3200); await shot(`E-step${n}-move`); }
      }
      delete big.shot; console.log(`${name}: ${JSON.stringify(big)}`); if (Object.keys(big).length < ({ 3: 4, 4: 4, 5: 0, 6: 0 })[n]) errors.push(`${name}: its cases`);      // step 4: its four cases; the setup and the undo are in the row of their case (#259)
      if (n > 3) await shot(`E-step${n}-done`); await p.click('#restart');
    }
    if (half === '6') continue;
    // a small square that was read wrong: step 4 says so and stops
    await p.route('**/cubes.json', async r => { const l = await (await r.fetch()).json(), c = l.find(x => x.name === 'Step 4: only three pieces'), i = [...c.colours].findIndex((x, k) => x === 'Y' && k > 30 && k < 125); c.colours = c.colours.slice(0, i) + 'W' + c.colours.slice(i + 1); await r.fulfill({ json: l }); });
    await p.goto(url); await choose(names.indexOf('Step 4: only three pieces')); await next(); await next(); const stop = await p.textContent('#title'); console.log('a square read wrong:', stop); if (stop !== 'Some squares are not right' || !(await p.locator('#next').isDisabled())) errors.push('a square read wrong: ' + stop);
    await p.unroute('**/cubes.json');
    // the guide's list of cases can't be read: the app still does step 2
    await p.route('**/algs.json', r => r.abort()); await p.goto(url); await p.waitForTimeout(600); console.log('without the cases of steps 3 and 4:', await p.textContent('#notice')); await choose(0); let m = 0; while (await p.textContent('#title') !== 'Step 2 is done' && ++m < 200) await next(); if (m > 199 || !(await p.locator('#next').isDisabled())) errors.push('without algs.json');
    await p.unroute('**/algs.json');
  }
  if (await part('3')) {
    await choose(3); await p.click('[data-way=quick]');
    // one after the other: no turn while a sentence is said, no sentence while the cube turns
    await p.evaluate(() => { window.both = 0; window.turns = 0; let saying = 0; const V = HTMLMediaElement.prototype, play = V.play; V.play = function () { saying++; const over = () => { saying--; this.removeEventListener('ended', over); this.removeEventListener('pause', over); }; this.addEventListener('ended', over); this.addEventListener('pause', over); return play.call(this); };
      const c = document.querySelector('#cube').getContext('2d'), alpha = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, 'globalAlpha'); Object.defineProperty(c, 'globalAlpha', { get() { return alpha.get.call(c); }, set(v) { if (v === .3) { window.turns++; if (saying > 0) window.both++; } alpha.set.call(c, v); } }); });
    await next(); await p.waitForTimeout(9000); console.log('drawn while turning:', await p.evaluate(() => window.turns), 'of them while a clip played:', await p.evaluate(() => window.both)); if (clips && (await p.evaluate(() => window.both > 2 || !window.turns))) errors.push('voice and turn at the same time');
    if (await p.textContent('#title') === 'Step 2 is done') errors.push('too far');
    await next(); await p.waitForTimeout(6000); await shot('4-advanced');
    await next(); await p.waitForTimeout(300); await p.click('#lostBtn'); await p.click('#lostNo'); await p.click('#lostYes'); await p.waitForTimeout(300); await shot('9-rest-of-moves');
    const before = await p.textContent('#title'); await p.reload(); await p.waitForTimeout(500); await shot('D-reload');
    if (!(await p.locator('#guide').isVisible()) || await p.textContent('#title') !== before || await p.locator('#next').isDisabled()) errors.push('a reload: not the same cube at the same step, waiting for Next');
    await p.goto('about:blank'); await p.goto(url); await p.waitForTimeout(500); if (await p.locator('#guide').isVisible() || !(await p.locator('#mine').isVisible())) errors.push('opened again: not the first screen');
    await p.click('#mine'); await p.locator('#mineList .pick').first().click(); await p.waitForSelector('#guide:not([hidden])'); const now = await p.textContent('#title'); if (now !== before) errors.push(`opened again: ${now}, not ${before}`);
    await end('advanced, page opened again');
  }
  if (photos.length && await part('4')) {
    const t = Date.now(); await p.setInputFiles('#files', photos);
    await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); console.log(`photos read in ${Date.now() - t} ms`, await p.textContent('#warn'));
    await p.waitForTimeout(200); await shot('5-check'); await p.click('#no'); await shot('6-photos'); await p.locator('#thumbs > div > button').first().click(); await shot('7-corners'); await p.click('#cornersOk'); await p.click('#yes'); await end('photos');
    // hard to read, but it can be solved: the reader may go on. One wrong square in a yellow layer that is done: the app puts it right by itself (yellowDone), so he may go on too. A cube that can't be solved: not (#67)
    const LAYER = "cube.colours.U11 = 'G'; ", FLIPPED = '[cube.colours.F53, cube.colours.D13] = [cube.colours.D13, cube.colours.F53]; ';
    for (const [bad, wrong, hidden] of [[6, '', false], [6, LAYER, false], [0, LAYER, false], [0, FLIPPED, true]]) {
      await p.route('**/src/assemble.js', async r => { const t = await (await r.fetch()).text(); await r.fulfill({ contentType: 'text/javascript', body: t.replace('return { cube, bad, unsure, badTiles, yellow,', `${wrong}return { cube, bad: ${bad}, unsure: ${bad > 0}, badTiles, yellow: ${wrong !== LAYER},`) }); });
      await p.evaluate(() => localStorage.clear()); await p.reload(); await p.setInputFiles('#files', photos); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); await p.waitForFunction(() => !document.getElementById('warn').classList.contains('clock'));
      console.log(`yellow layer ${wrong === LAYER ? 'not ' : ''}seen, ${wrong === FLIPPED ? 'an edge flipped' : bad + ' pieces misread'}: "${await p.textContent('#warn')}"`);
      if (await p.locator('#yes').isHidden() !== hidden) errors.push(`the button Yes, with ${bad}, ${wrong || 'nothing wrong'}`);
      if (!hidden) { await p.waitForTimeout(200); await shot('A-hard-to-read'); await p.click('#yes'); await end('hard to read, the reader went on'); }
      await p.unroute('**/src/assemble.js');
    }
  }
  await b.close(); server.close();
  console.log(errors.length ? 'ERRORS\n' + errors.join('\n') : 'no errors'); process.exit(errors.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
