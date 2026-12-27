// The photos of the real scrambled Skewb (tools/skewb/photos/scrambled-*.jpg) in the whole page on a phone, as Boaz does it: the six files, the four dots where the app is not sure, "Is this your Skewb?", then guided until it is solved.
//   NODE_PATH=$(npm root -g) node test/real_page.cjs [OUTDIR for pictures] [live]
const { devices } = require('playwright'), path = require('path'), fs = require('fs'), { open, next } = require('./site.cjs'), out = process.argv.slice(2).find(a => a !== 'live'), DIR = path.join(__dirname, '../../../tools/skewb/photos/'); let bad = 0; const ok = (is, what) => { if (!is) bad++; console.log(is ? 'ok   ' : 'WRONG', what); };
(async () => {
  const { SEEN, fits } = await import('./real_scrambled.mjs'), { Cube, CELLS } = await import('../src/cube.js'), names = Object.keys(SEEN), site = await open(process.argv.includes('live') ? 'live' : '', false), p = await site.page('', devices['iPhone 13']);
  const snap = async n => { if (out) { fs.mkdirSync(out, { recursive: true }); await p.screenshot({ path: path.join(out, n + '.png') }); } };
  await p.setInputFiles('#files', names.map(c => `${DIR}scrambled-${c}.jpg`)); await p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 6 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), null, { timeout: 60000 }); await p.waitForTimeout(600); await snap('1-photos');
  const reds = await p.evaluate(() => [...document.querySelectorAll('#thumbs button')].map((b, i) => b.classList.contains('bad') ? i : -1).filter(i => i >= 0)); console.log('      it asks for the four dots of:', reds.map(i => names[i]).join(', ') || 'none');
  ok(!reds.length, 'all six faces are found without a dot'); if (reds.length) await p.locator('#thumbs button.bad').first().click();
  for (const i of reds) { if (!await p.isVisible('#corners')) break; await snap(`2-corners-${names[i]}`);
    const b = await p.locator('#big').boundingBox(); for (const q of SEEN[names[i]].slice(1)) { await p.mouse.move(b.x + (q[0] + 12) * b.width / 1500, b.y + (q[1] - 9) * b.height / 2000); await p.mouse.down(); await p.mouse.move(b.x + q[0] * b.width / 1500, b.y + q[1] * b.height / 2000, { steps: 3 }); await p.mouse.up(); }
    await p.click('#cornersOk'); await p.waitForTimeout(200); }
  await p.waitForSelector('#check:not([hidden])', { timeout: 30000 }).catch(() => {}); await p.waitForTimeout(700); await snap('3-check'); if (!await p.isVisible('#check')) { ok(false, `no "Is this your Skewb?": ${await p.textContent('#problem')}`); process.exit(1); }
  const got = [...await p.evaluate(() => decodeURIComponent(location.hash).split('=')[1])], cube = new Cube(Object.fromEntries(CELLS.map((id, i) => [id, got[i]]))); ok(fits(cube), `"Is this your Skewb?" shows the real one: ${got.join('')}`);
  await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); await p.click('[data-pace=fast]').catch(() => {}); await snap('4-guiding');
  let n = 0; for (; n < 400 && !/solved!|You did it|Solved/i.test(await p.evaluate(() => document.getElementById('title').textContent + document.getElementById('subtitle').textContent)); n++) await next(p); await p.waitForTimeout(500); await snap('5-end'); ok(n < 400, `guided to the end with ${n} times Next: "${await p.textContent('#title')}"`); ok(!p.errors.length, 'no error ' + p.errors);
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 900)); process.exit(2); });
