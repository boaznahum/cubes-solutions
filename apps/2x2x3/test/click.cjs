// The click of a turning layer (#274): one for each turn of a layer, none for the whole cube, quieter at fast forward, none after a turn that is broken off, none when the speaker button or the setting is off, and no error without sound.
//   NODE_PATH=$(npm root -g) node test/click.cjs
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..');
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), site = `http://localhost:${server.address().port}/apps/2x2x3/`; let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const open = async (before = () => {}) => { const p = await (await b.newContext(devices['iPhone 13'])).newPage(); p.errors = []; p.on('pageerror', e => p.errors.push(e.message)); await p.addInitScript(before); await p.goto(site); return p; };
  // the big cube alone, with a sound that only counts
  const p = await open(), got = await p.evaluate(async () => {
    const [{ Drawing }, { Cube, SOLVED }, { PACE }] = await Promise.all(['draw', 'cube', 'pace'].map(f => import(`./src/${f}.js`)));
    const el = document.createElement('canvas'); el.style.cssText = 'display:block;width:360px;height:400px'; document.body.append(el);
    const c = new Cube({ ...SOLVED }), play = async (moves, rate, stopAt) => { const d = new Drawing(el), log = []; d.rate = rate; d.sound = { slide: ms => log.push(['slide', Math.round(ms)]), click: q => log.push(['click', q]), stop: () => log.push(['stop']) }; d.show(c); if (stopAt) setTimeout(() => d.stop(), stopAt); await d.play(c, moves); await new Promise(r => setTimeout(r, 300)); return log; };
    return { layers: await play(['E', "U'", 'F2'], 1), whole: await play(['z2', "y'", 'y2'], 1), fast: await play(['D', 'U'], PACE.fast), cut: await play(['D', 'U'], 1, 350), turn: PACE.turn, half: PACE.halfTurn };
  });
  const n = (l, w) => l.filter(x => x[0] === w).length;
  ok(n(got.layers, 'click') === 3 && n(got.layers, 'slide') === 3 && !n(got.layers, 'stop'), 'three turns, a half one too: three clicks'); ok(got.layers.every(x => x[0] !== 'click' || x[1] === false), 'at Normal not the quiet one');
  ok(got.layers[0][1] === got.turn && got.layers[4][1] === got.half, 'the slide is as long as the turn'); ok(!got.whole.length, 'the whole cube turned: nothing');
  ok(n(got.fast, 'click') === 2 && got.fast.every(x => x[0] !== 'click' || x[1] === true), 'fast forward: the quiet click'); ok(!n(got.cut, 'click') && n(got.cut, 'stop') === 1, 'a turn that is broken off: no click, and the slide stops');
  // the app itself: counted where a sound begins
  const count = () => { window.ticks = 0; const s = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (...a) { window.ticks++; return s.apply(this, a); }; };
  const walk = async (p, voice = true) => { await p.evaluate(() => { location.hash = '#ready=c08&step=1'; }); await p.waitForSelector('#guide:not([hidden])'); await p.click('#cube'); if (!voice) await p.click('#sound');
    for (let k = 0; k < 3; k++) { await p.click('#fast'); await p.waitForTimeout(5000); } };      // >> plays every turn up to the next sub-step; quick taps on Next would jump over them
  const [on, mute, off, none] = await Promise.all([open(count), open(count), open(new Function(`(${count})(); `)), open(() => { delete window.AudioContext; delete window.webkitAudioContext; })]);
  await off.click('#menuBtn'); await off.locator('#menu').getByText('Settings').first().click(); await off.locator('[data-set=sound]').first().click(); await off.click('#menuBtn').catch(() => {}); await off.reload();
  await Promise.all([on, mute, off, none].map(p => walk(p, p !== mute)));
  const m = await mute.evaluate(() => window.ticks); await mute.click('#sound'); for (let k = 0; k < 4 && !await mute.evaluate(() => window.ticks); k++) { await mute.click('#fast').catch(() => {}); await mute.waitForFunction(() => window.ticks > 0, null, { timeout: 6000 }).catch(() => {}); } const back = await mute.evaluate(() => window.ticks);
  ok(m === 0, `the speaker button is off: ${m} clicks`); ok(back > 0, `on again: ${back}`);
  const a = await on.evaluate(() => window.ticks), z = await off.evaluate(() => window.ticks);
  ok(a >= 3, `in the guiding: ${a} clicks`); ok(z === 0, `switched off, after a reload: ${z}`); for (const [x, w] of [[on, 'on'], [off, 'off'], [none, 'no AudioContext']]) ok(!x.errors.length, `${w}: no error ${x.errors.join(' | ')}`);
  ok(/R|U|D|F|L/.test(await none.textContent('#guide')), 'without sound the guide runs');
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
