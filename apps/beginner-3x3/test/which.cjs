// "Which one is yours?" (issue 58): a reader who holds the cube as the page says and taps the picture that is the same comes to their own cube. Photos taken any way round.
//   NODE_PATH=$(npm root -g) node test/which.cjs [OUTDIR]      with OUTDIR: a picture of each question, on small phones, English and Hebrew
const { devices } = require('playwright'), { open } = require('./site.cjs'), { none, fresh } = require('../../shared/test/_none.cjs'), out = process.argv[2];
const CUBES = ['U2 R2 F2', 'R2 L2 U2', 'R2 U2', 'R', 'U2 D2 F2 B2 R2 L2', 'R2 L2', "U D' R L' F B' U D'", 'F2 R2 F2 R2', 'L2 D2 B2 R2', 'U2 B2 D2'];
let bad = 0; const ok = (yes, t) => { console.log(`${yes ? 'ok' : 'WRONG'}: ${t}`); if (!yes) bad++; };
/** Six made-up photos of the solved cube after these moves, each turned some quarters. */
const photos = (p, moves, k) => p.evaluate(async ([moves, k]) => {
  const { Cube, SOLVED } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), cube = new Cube(SOLVED).turn(moves), C = { Y: '#ecde32', W: '#e4e2e0', B: '#285ac8', G: '#37a550', R: '#be2837', O: '#f27d28' };
  return [...'UDFBRL'].map((f, n) => { const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = 900; c.height = 1200; g.fillStyle = '#a89a86'; g.fillRect(0, 0, 900, 1200); g.translate(450, 600); g.rotate((n - 2.5) * .03 + ((n * k + k) % 4) * Math.PI / 2); g.fillStyle = '#141414'; g.fillRect(-300, -300, 600, 600);
    for (let i = 0; i < 9; i++) { g.fillStyle = C[cube.colours[f + (Math.floor(i / 3) + 1) + (i % 3 + 1)]]; g.fillRect(-288 + (i % 3) * 196, -288 + Math.floor(i / 3) * 196, 184, 184); } return c.toDataURL('image/png').split(',')[1]; });
}, [moves, k]).then(l => l.map((b, i) => ({ name: `${i + 1}.png`, mimeType: 'image/png', buffer: Buffer.from(b, 'base64') })));
/** Which pictures show the reader's own cube, held as the page says? It is drawn beside them and compared, dot by dot. */
const same = (p, moves) => p.evaluate(async moves => {
  const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube, SOLVED } = await load('cube.js'), { Drawing } = await load('draw.js'), N = { yellow: 'Y', blue: 'B', white: 'W', red: 'R', orange: 'O', green: 'G', 'צהובה': 'Y', 'כחולה': 'B', 'לבנה': 'W', 'אדומה': 'R', 'כתומה': 'O', 'ירוקה': 'G' };
  const text = document.getElementById('whichHold').textContent, [top, front] = [...text.matchAll(/(?:the |האמצעית ה)([a-zא-ת]+)/g)].map(m => N[m[1]]).filter(Boolean), cube = new Cube(SOLVED).turn(moves);
  const turn = ['', 'x', 'x2', "x'", 'z', "z'"].flatMap(a => ['', 'y', 'y2', "y'"].map(b => `${a} ${b}`.trim())).find(t => { const c = cube.copy().turn(t); return c.colours.U22 === top && c.colours.F22 === front; }), mine = cube.copy().turn(turn);
  const buttons = [...document.querySelectorAll('#cubes button')]; return { text, n: buttons.length, hit: buttons.map((b, i) => { const e = b.firstChild, now = e.toDataURL(), whole = e.classList.contains('cube'), c = e.cloneNode(); b.append(c); e.style.display = 'none'; const d = new Drawing(c, !whole); if (!whole) d.matters = (_, __, id) => 'UF'.includes(id[0]); d.show(mine); const hit = c.toDataURL() === now; c.remove(); e.style.display = ''; return hit ? i : -1; }).filter(i => i >= 0), over: document.documentElement.scrollHeight - innerHeight, wide: document.documentElement.scrollWidth - innerWidth, least: Math.min(...buttons.map(b => b.getBoundingClientRect().width)) };
}, moves);
(async () => {
  const site = await open(), one = async (moves, k, he, size) => {
    const p = await site.page('', { ...devices['iPhone 13'], viewport: size }); if (he) { await p.click('#lang'); await p.waitForTimeout(200); }
    const name = `${moves}${he ? ', Hebrew' : ''}, ${size.width} x ${size.height}`, own = await p.evaluate(async m => { const { Cube, SOLVED, CELLS } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), l = []; for (const a of ['', 'x', 'x2', "x'", 'z', "z'"]) for (const b of ['', 'y', 'y2', "y'"]) { const c = new Cube(SOLVED).turn(`${m} ${a} ${b}`.trim()).colours; l.push([...CELLS].sort().map(id => c[id]).join('')); } return l; }, moves);
    await p.setInputFiles('#files', await photos(p, moves, k)); await p.waitForFunction(() => ['which', 'check'].some(x => !document.getElementById(x).hidden), null, { timeout: 60000 });
    const told = [];
    while (await p.locator('#which').isVisible()) {
      const s = await same(p, moves); told.push(s.n); if (out) await p.screenshot({ path: `${out}/which-${moves.replace(/[^\w]/g, '')}-${told.length}${he ? '-he' : ''}-${size.width}.png` });
      if (s.hit.length !== 1) { ok(false, `${name}: ${s.hit.length} of ${s.n} pictures are the reader's own: ${s.text}`); return; }
      if (s.over > 0 || s.wide > 0 || s.least < 64) ok(false, `${name}: ${s.n} pictures don't fit on one screen: ${s.over} px too high, ${s.wide} too wide, ${Math.round(s.least)} px each`);
      const hold = [...s.text.matchAll(/(?:the |האמצעית ה)([a-zא-ת]+) (?:middle|למעלה|מקדימה)/g)].map(m => m[1]), odd = await none(p, he, hold, n => out && p.screenshot({ path: `${out}/${n}-${told.length}${he ? '-he' : ''}-${size.width}.png` })); if (odd.length || hold.length !== 2) ok(false, `${name}: "None of these": ${odd.join('; ')} ${hold}`);      // #145
      await p.locator('#cubes button').nth(s.hit[0]).click(); await p.waitForTimeout(150);
    }
    const is = /check=([A-Z]+)/.exec(await p.evaluate(() => location.hash))?.[1]; ok(own.includes(is), `${name}: ${told.join(' pictures, then ') || 'no question'}${told.length ? ' pictures' : ''}, and it is the reader's own cube`);
    const steps = [...told]; let right = true; for (const n of steps.reverse()) { await p.locator('#which:visible #whichBack, #check:visible #no').click(); right &&= (await same(p, moves)).n === n; }
    if (told.length) { ok(right, `${name}: each Back one page back`); await p.click('#whichBack'); } else await p.click('#no'); ok(await p.locator('#photos').isVisible(), `${name}: then the photos`);
    await p.click('#onward'); ok(told.length ? (await same(p, moves)).n === told[0] : await p.locator('#check').isVisible(), `${name}: "Go on": forward again`);
    if (told.length) ok(await fresh(p), `${name}: "None of these", "New photos": the first screen without the old photos`); await p.close();
  };
  const big = { width: 390, height: 664 }, small = { width: 320, height: 568 };
  for (let i = 0; i < CUBES.length; i += 3) await Promise.all(CUBES.slice(i, i + 3).map((m, j) => one(m, i + j + 1, (i + j) % 2 === 1, (i + j) % 3 ? big : small)));
  await Promise.all([one('U2 R2 F2', 3, true, small), one('R2 L2 U2', 2, true, small), one("U D' R L' F B' U D'", 1, false, small)]);
  // a colour that was put right by hand is still there after Back and "Go on"
  { const p = await site.page('', { ...devices['iPhone 13'], viewport: big }), hash = () => p.evaluate(() => location.hash), m = "R U2 F' D L B2 U' R2 F D2"; await p.setInputFiles('#files', await photos(p, m, 1)); await p.waitForSelector('#check:not([hidden])'); const was = await hash(), box = await p.locator('#checkCube').boundingBox();
    await p.click('#checkCube', { position: { x: box.width * .5, y: box.height * .27 } }); if (await p.locator('#palette').isHidden()) await p.click('#checkCube', { position: { x: box.width * .5, y: box.height * .4 } }); await p.locator('#palette button[aria-pressed=false]').first().click(); const now = await hash(), warn = await p.textContent('#warn');
    await p.click('#no'); if (out) await p.screenshot({ path: `${out}/photos-go-on.png` }); ok(await p.evaluate(() => { const r = document.getElementById('onward').getBoundingClientRect(); return r.height > 40 && r.top >= 0 && r.bottom <= innerHeight; }), '"Go on" is on the screen without scrolling'); await p.click('#onward'); ok(now !== was && await hash() === now && await p.textContent('#warn') === warn, 'a colour put right by hand stays after Back and "Go on"');
    await p.click('#no'); await p.locator('#thumbs > div > button').first().click(); await p.click('#cornersOk'); await p.waitForSelector('#check:not([hidden])'); ok(await hash() === now, 'a photo looked at, nothing changed: also as it was'); ok(!p.errors.length, `no errors ${p.errors}`); await p.close(); }
  await site.close(); process.exit(bad ? 1 : 0);
})();
