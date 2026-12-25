// "Is this your cube?" (issue 16): a tap on a square that was read wrong, and its right colour. Also from step 4, when the page finds that some squares are not right.
//   NODE_PATH=$(npm root -g) node test/mend.cjs [OUTDIR]      OUTDIR: for pictures
const path = require('path'), { devices } = require('playwright'), { open, facesOf, photosOf, shown, taken, ready, next, toTheEnd } = require('./site.cjs'), out = process.argv[2];
const LOOKS = [['iphone', '', devices['iPhone 13']], ['hebrew', '?he', devices['iPhone 13']], ['android', '', { ...devices['Pixel 7'], viewport: { width: 360, height: 700 } }], ['small', '', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['wide', '', { viewport: { width: 1000, height: 700 } }]];
const NAME = { B: ['blue', 'כחול'], R: ['red', 'אדום'], G: ['green', 'ירוק'], O: ['orange', 'כתום'], Y: ['yellow', 'צהוב'], W: ['white', 'לבן'] };
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  /** Where square id is on the canvas (from its left top corner), by the drawing's own geometry. */
  const spot = (p, id) => p.evaluate(async id => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { PLACE, SPIN } = await load('cube.js'), e = document.getElementById('checkCube'), d = new Drawing(e); d.size(); const f = { L: [-4.6, 0, 0], B: [0, 0, -4.6], D: [0, -4.6, 0] }[id[0]] || [0, 0, 0], [x, y] = d.at(PLACE[id].map((v, i) => v + SPIN[id][i] * .5 + f[i])); return { x: x * e.clientWidth / e.width, y: y * e.clientWidth / e.width }; }, id);
  const tap = async (p, id) => p.click('#checkCube', { position: await spot(p, id) });
  const warn = p => p.textContent('#warn'), frames = p => p.evaluate(() => { const c = document.getElementById('checkCube'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0, m = 0; for (let i = 0; i < d.length; i += 4) { if (d[i] === 245 && d[i + 1] === 135 && d[i + 2] === 31) n++; if (!d[i] && d[i + 1] === 184 && d[i + 2] === 230) m++; } return { orange: n, cyan: m }; });
  await Promise.all(LOOKS.map(async ([name, query, look]) => {
    const p = await site.page(query, look), he = query ? 1 : 0, wrong = [], shot = n => out && p.screenshot({ path: path.join(out, `mend-${name}-${n}.png`), fullPage: true }), say = t => wrong.push(t);
    if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    const { colours, tiles } = await facesOf(p, 3), long = tiles.join().split(/[ ,]/), x = Object.keys(colours).find(id => /^[LBD][24][24]$/.test(id) && !long.includes(id) && colours[id] !== 'B'), edge = Object.keys(colours).find(id => /^F5[24]$/.test(id) && !long.includes(id));
    // 1. a square in the middle of a hidden face, and one of an edge piece
    const other = id => Object.keys(NAME).find(c => c !== colours[id] && !'YW'.includes(c)), change = { [x]: other(x), [edge]: other(edge) }, s = await shown(p, await photosOf(p, (await facesOf(p, 3, change)).faces));
    if (s.screen !== 'check' || !s.start) say(`not opened: ${s.says}`);
    const first = await warn(p); if (!/hard to read|קשה לקרוא/.test(first)) say('says nothing: ' + first); if ((await frames(p)).orange < 20) say('no orange frame for the edge');
    await shot('1-wrong');
    // every square answers a tap, the middle ones don't; a second tap on another square moves the frame
    if (name === 'small' || name === 'wide') {
      const lost = await p.evaluate(async () => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { PLACE, SPIN, CELLS } = await load('cube.js'), e = document.getElementById('checkCube'), d = new Drawing(e); d.size(); return CELLS.filter(id => { const f = { L: [-4.6, 0, 0], B: [0, 0, -4.6], D: [0, -4.6, 0] }[id[0]] || [0, 0, 0], [x, y] = d.at(PLACE[id].map((v, i) => v + SPIN[id][i] * .5 + f[i])); return d.squareAt(x * e.clientWidth / e.width, y * e.clientWidth / e.width) !== id; }); });
      if (lost.length) say(`a tap finds another square: ${lost}`);
    }
    await tap(p, 'F33'); if (await p.locator('#palette').isVisible()) say('a middle square can be changed');
    await tap(p, 'R22'); if (!(await p.locator('#palette').isVisible()) || (await frames(p)).cyan < 20) say('no colours after a tap');
    await tap(p, x); await shot('2-tapped'); const names = await p.locator('#palette button').evaluateAll(l => l.map(b => b.getAttribute('aria-label'))); if (names.join() !== Object.values(NAME).map(n => n[he]).join()) say('the colours: ' + names);
    if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) say('the page is too wide');
    await p.click(`#palette [data-colour=${colours[x]}]`); if (await p.locator('#palette').isVisible()) say('the colours stay'); if (!/hard to read|קשה לקרוא/.test(await warn(p))) say('one is still wrong, and the page says: ' + await warn(p));
    await tap(p, edge); await p.click(`#palette [data-colour=${colours[edge]}]`); const end = await warn(p); if (!/^(Now all squares fit together\.|עכשיו כל הריבועים מתאימים\.)$/.test(end)) say('all right, and the page says: ' + end);
    await shot('3-right'); const now = await taken(p), off = Object.keys(colours).filter(id => now.colours[id] !== colours[id]); if (off.length) say('still wrong: ' + off);
    const e = await toTheEnd(p); if (!/4/.test(e.title)) say('the end: ' + e.title);
    // 2. from step 4: a yellow piece that was read white
    await p.route('**/cubes.json', async r => { const l = await (await r.fetch()).json(), c = l.find(x => x.name === 'Step 4: only three pieces'), i = [...c.colours].findIndex((x, k) => x === 'Y' && k > 30 && k < 125); c.colours = c.colours.slice(0, i) + 'W' + c.colours.slice(i + 1); await r.fulfill({ json: l }); });
    await p.evaluate(() => localStorage.removeItem('bandaged-step2')); await p.goto(site.url + query); await p.waitForFunction(() => document.getElementById('choose')?.onclick); const n = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => c.name === 'Step 4: only three pieces'));
    await ready(p, n); await next(p); await next(p); await p.waitForTimeout(300); await shot('4-step-4-stops'); await p.click('#mend'); await p.waitForTimeout(200); await shot('5-put-right');
    if (!/25/.test(await warn(p)) && (await frames(p)).orange < 20) say('no hint which square: ' + await warn(p));
    const id = await p.evaluate(async () => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { kind, CELLS } = await load('cube.js'), { ready } = await load('bank.js'), c = ready((await (await fetch('cubes.json')).json()).find(x => x.name === 'Step 4: only three pieces')).colours, few = ['x', 't'].find(k => CELLS.filter(id => kind(id) === k && c[id] === 'Y').length !== 4); return CELLS.filter(id => kind(id) === few && c[id] === 'W'); });
    let right = false; for (const w of id) { await tap(p, w); await p.click('#palette [data-colour=Y]'); if (/^(Now all|עכשיו כל)/.test(await warn(p))) { right = true; break; } await tap(p, w); await p.click('#palette [data-colour=W]'); }
    if (!right) say('step 4: not put right: ' + await warn(p)); else { await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); const e2 = await toTheEnd(p); if (!/4/.test(e2.title)) say('from step 4 on, the end: ' + e2.title); }
    const errors = p.errors.filter(e => !/voice\/he\/index\.json/.test(e));      // there are no Hebrew clips yet
    ok(!wrong.length && !errors.length, `${name}: "${first}" ${wrong.join('; ')} ${errors}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
