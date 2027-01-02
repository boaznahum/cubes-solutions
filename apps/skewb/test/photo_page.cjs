// The photos in the whole page, as a reader does it: six drawn photos, "Is this your Skewb?", start. With black lines the app finds the faces; on a stickerless Skewb (as the real one) it may not: then the reader drags the four dots.
//   NODE_PATH=$(npm root -g) node test/photo_page.cjs [OUTDIR for pictures]
const { devices } = require('playwright'), zlib = require('zlib'), fs = require('fs'), path = require('path'), { open } = require('./site.cjs'), out = process.argv[2]; let bad = 0; const ok = (is, what) => { if (!is) bad++; console.log(is ? 'ok   ' : 'WRONG', what); };
function png({ data, w, h }) {
  const crc = b => { let c = ~0; for (const x of b) { c ^= x; for (let k = 0; k < 8; k++) c = c & 1 ? c >>> 1 ^ 0xedb88320 : c >>> 1; } return ~c >>> 0; }, part = (name, d) => { const b = Buffer.concat([Buffer.from(name), d]), l = Buffer.alloc(4), e = Buffer.alloc(4); l.writeUInt32BE(d.length); e.writeUInt32BE(crc(b)); return Buffer.concat([l, b, e]); };
  const head = Buffer.alloc(13); head.writeUInt32BE(w, 0); head.writeUInt32BE(h, 4); head.set([8, 6, 0, 0, 0], 8); const raw = Buffer.alloc(h * (w * 4 + 1)); for (let y = 0; y < h; y++) raw.set(data.subarray(y * w * 4, (y + 1) * w * 4), y * (w * 4 + 1) + 1);
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), part('IHDR', head), part('IDAT', zlib.deflateSync(raw)), part('IEND', Buffer.alloc(0))]);
}
const S = { U: ['UULB', 'UURB', 'UURF', 'UULF'], F: ['FULF', 'FURF', 'FDRF', 'FDLF'], R: ['RURF', 'RURB', 'RDRB', 'RDRF'], B: ['BURB', 'BULB', 'BDLB', 'BDRB'], L: ['LULB', 'LULF', 'LDLF', 'LDLB'], D: ['DDLF', 'DDRF', 'DDRB', 'DDLB'] };
(async () => {
  const { Cube, SOLVED, CELLS } = await import('../src/cube.js'), { draw, random } = await import('./draw_photo.mjs'), { held } = await import('../src/guide.js'), site = await open('', false), r = random(7), n = k => Math.floor(r() * k), errors = [];
  const look = (width, height) => ({ ...devices['iPhone 13'], viewport: { width, height } }), snap = async (p, name) => { if (out) { fs.mkdirSync(out, { recursive: true }); await p.screenshot({ path: path.join(out, name + '.png') }); } }, says = p => p.textContent('#problem');
  const same = (a, b) => ['', 'y', 'y2', "y'"].flatMap(y => ['', 'side', 'side side', 'side side side', 'y side', "y' side"].map(s => b.copy().turn(`${s} ${y}`))).some(x => CELLS.every((id, i) => x.colours[id] === a[i]));
  const set = (c, more) => [...'FURLDB'].map(f => { const w = n(4), face = [c.colours[f], ...S[f].map((_, k) => c.colours[S[f][(k + w) % 4]])], x = draw(face, { turn: (r() - .5) * .3, lamp: [.95, .9, .8], ...more }, r); return { ...x, face, file: { name: `${f}.png`, mimeType: 'image/png', buffer: png(x.img) } }; });
  const rest = p => p.waitForFunction(k => document.querySelectorAll('#thumbs > div').length === k && !/^(Reading|Analyzing|Waiting|קוראים|בודקים|מחכים)/.test(document.getElementById('problem').textContent), 6, { timeout: 60000 });
  const wide = p => p.evaluate(() => document.documentElement.scrollWidth <= innerWidth);
  for (const [name, plastic, w, h, he] of [['black lines', false, 390, 664, false], ['stickerless', true, 390, 664, false], ['stickerless, small, Hebrew', true, 320, 568, true]]) {
    const p = await site.page('', look(w, h)), c = new Cube(SOLVED).turn(Array.from({ length: 30 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][n(6)]).join(' ')), six = set(c, { plastic }), key = name.replace(/\W+/g, '-'); errors.push(p.errors);
    if (he) { await p.click('#lang'); await p.waitForTimeout(200); } await snap(p, key + '-first'); ok(await wide(p), `${name}: the first screen is not wider than the phone`);
    await p.setInputFiles('#files', six.map(x => x.file)); await rest(p); await p.waitForTimeout(600);
    let red = await p.locator('#thumbs .bad > button').count(); const found = 6 - red; await snap(p, key + '-photos');
    if (red) {
      await p.locator('#thumbs .bad > button').first().click(); 
      for (let i = 0; i < 6 && await p.isVisible('#corners'); i++) {
        const b = await p.locator('#big').boundingBox(), order = await p.evaluate(() => [...document.querySelectorAll('#thumbs > div')].findIndex(b => b.classList.contains('bad'))), x = six[order + i], [W, H] = [x.img.w, x.img.h], side = Math.hypot(x.q[0][0] - x.q[1][0], x.q[0][1] - x.q[1][1]);
        for (let j = 0; j < 4; j++) { const a = r() * 7, to = [x.q[j][0] + side * .02 * Math.cos(a), x.q[j][1] + side * .02 * Math.sin(a)]; await p.mouse.move(b.x + to[0] * b.width / W, b.y + to[1] * b.height / H); await p.mouse.down(); await p.mouse.move(b.x + to[0] * b.width / W, b.y + to[1] * b.height / H, { steps: 3 }); if (i === 0 && j === 2) await snap(p, key + '-corners'); await p.mouse.up(); }
        await p.click('#cornersOk'); await p.waitForTimeout(150);
      } await rest(p); await p.waitForTimeout(900);
    }
    if (await p.isVisible('#which')) { await snap(p, key + '-which'); ok(await wide(p), `${name}: "Which one" is not wider than the phone`); }
    const box = await p.evaluate(() => ['photos', 'corners', 'which', 'check'].find(s => !document.getElementById(s).hidden)); if (box !== 'check') { ok(box === 'which', `${name}: ${found} of 6 faces found; it stands on "${box}": ${await says(p)}`); await p.context().close(); continue; }
    await snap(p, key + '-check'); const got = await p.evaluate(() => decodeURIComponent(location.hash).split('=')[1]); ok(same(got, c), `${name}: ${found} of 6 faces found by itself, and "Is this your Skewb?" shows the right one`); ok(await wide(p), `${name}: the check is not wider than the phone`);
    ok(await p.evaluate(() => document.getElementById('yes').getBoundingClientRect().bottom <= innerHeight + scrollY + 200), `${name}: the buttons are near`);
    // a tap on a square and another colour: it is not possible any more, and back again
    const c0 = await p.locator('#checkCube').boundingBox(); await p.mouse.click(c0.x + c0.width * .36, c0.y + c0.height * .43); ok(await p.locator('#palette button').count() === 6, `${name}: a tap on a field shows the six colours`); const was = await p.locator('#palette [aria-pressed=true]').getAttribute('aria-label');
    await p.locator('#palette button:not([aria-pressed=true])').first().click(); ok(await p.isDisabled('#yes'), `${name}: with a wrong colour it can't start`); await snap(p, key + '-wrong'); await p.mouse.click(c0.x + c0.width * .36, c0.y + c0.height * .43); await p.locator(`#palette [aria-label="${was}"]`).click(); ok(await p.isEnabled('#yes'), `${name}: put right, it can`);
    await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(500); ok(/\S/.test(await p.textContent('#title')), `${name}: the guiding begins: ${await p.textContent('#title')}`); await p.click('#restart'); ok(await p.isVisible('#photos') && !(await p.locator('#thumbs > div > button').count()), `${name}: "Home" begins with no photos`);
    await p.context().close();
  }
  { const p = await site.page(), c = new Cube(SOLVED).turn("R L y R' side L'"), six = set(c, {}); errors.push(p.errors); six[3] = six[0]; await p.setInputFiles('#files', six.map(x => x.file)); await rest(p); await p.waitForTimeout(800); const t = await says(p); ok(/^Photos 1 and 4 show the same face\./.test(t), `one face twice: ${t}`); await snap(p, 'twice');
    await p.locator('#thumbs > div > button').nth(3).click(); await p.click('#remove'); ok(await says(p) === '1 more to go.', 'one removed: 1 more to go'); await p.context().close(); }
  // "Which one is your Skewb?" with six to choose from, and "None of these". Real photos seldom fit more than one, so the answer of assemble.js is put in its place
  for (const [name, w, h, he] of [['which', 390, 664, false], ['which, small, Hebrew', 320, 568, true]]) {
    const c = new Cube(SOLVED).turn("R L' y R side L"), many = [c, ...['R', 'L', "R'", "L'", 'R L'].map(m => c.copy().turn(m))].map(x => x.colours), key = name.replace(/\W+/g, '-');
    const p = await site.page('', look(w, h), p => p.route('**/src/assemble.js*', async t => { const a = await t.fetch(), body = (await a.text()).replace('export function assemble(', 'function _assemble(') + `\nexport const assemble = () => ({ cubes: ${JSON.stringify(many)}.map(x => new Cube(x)), unsures: [[], [], [], [], [], []] });`; await t.fulfill({ response: a, body }); })); errors.push(p.errors);
    if (he) { await p.click('#lang'); await p.waitForTimeout(200); } await p.setInputFiles('#files', set(c, {}).map(x => x.file)); await rest(p); await p.waitForTimeout(900);
    ok(await p.isVisible('#which') && await p.locator('#cubes button').count() === 6, `${name}: six Skewbs to choose from`); ok(await wide(p) && await p.evaluate(() => document.getElementById('whichNone').getBoundingClientRect().bottom <= innerHeight), `${name}: all of it on one screen, the buttons too`); await snap(p, key);
    await p.click('#whichNone'); const text = await p.textContent('#none'); ok(he ? !/קוביי?ה|שכבה/.test(text) && /סקיוב/.test(text) : !/cube|layer/i.test(text) && /Skewb/.test(text), `${name}: "None of these" speaks of a Skewb`); ok(await wide(p), `${name}: "None of these" is not wider than the phone`); await snap(p, key + '-none');
    await p.click('#noneBack'); await p.locator('#cubes button').nth(2).click(); await p.waitForTimeout(500); const got = await p.evaluate(() => decodeURIComponent(location.hash).split('=')[1]); ok(await p.isVisible('#check') && same([...got], new Cube(many[2])), `${name}: a tap on the third one opens the third one`);
  }
  for (const e of errors) for (const x of e) ok(false, 'error in the page: ' + x); await site.close(); console.log(bad ? `${bad} wrong` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 900)); process.exit(2); });
