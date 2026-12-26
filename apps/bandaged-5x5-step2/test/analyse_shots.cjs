// Pictures of #67: the sand clock on the photo page, and "Is this your cube?" with a cube that can't be solved (a flipped edge); and of #15: two stickers changed places, then one of them put right.
//   NODE_PATH=$(npm root -g) node test/analyse_shots.cjs OUTDIR [he] [small] [live]
const path = require('path'), { devices } = require('playwright'), { open, facesOf, photosOf, warned } = require('./site.cjs'), [out, ...opt] = process.argv.slice(2), he = opt.includes('he');
(async () => {
  const site = await open(opt.includes('live') ? 'live' : undefined), p = await site.page(he ? '?he' : '', opt.includes('small') ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13']), name = opt.filter(o => o !== 'live').map(o => '-' + o).join('');
  if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
  const { colours: c } = await facesOf(p, 3), shot = n => p.screenshot({ path: path.join(out, `analyse${name}-${n}.png`) });
  await p.setInputFiles('#files', await photosOf(p, (await facesOf(p, 3, { F53: c.D13, D13: c.F53 })).faces));
  await p.waitForSelector('#problem.clock', { timeout: 60000 }); await shot('1-clock');
  await p.waitForSelector('#check:not([hidden])'); console.log(await warned(p), '| Yes:', await p.locator('#yes').isVisible(), p.errors.filter(e => !/voice\/he/.test(e))); await p.locator('#warn').scrollIntoViewIfNeeded(); await shot('2-no');
  // two small stickers of different edges and colours change places
  const q = await site.page(he ? '?he' : '', opt.includes('small') ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13']); if (he) { await q.click('.crumb .lang'); await q.waitForTimeout(300); }
  const [a, b] = await q.evaluate(async n => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { judge } = await load('assemble.js'), { ready } = await load('bank.js'), cube = ready((await (await fetch('cubes.json')).json())[n]), long = cube.long(), ids = Object.keys(cube.colours).filter(id => /^[FR](52|54|25|22|24)$/.test(id) && !long[id]);      // (two that make no other real cube)
    for (const x of ids) for (const y of ids) { const m = cube.copy(); [m.colours[x], m.colours[y]] = [m.colours[y], m.colours[x]]; if (m.colours[x] !== m.colours[y] && judge(m).odd.length) return [x, y]; } }, 3);
  await q.setInputFiles('#files', await photosOf(q, (await facesOf(q, 3, { [a]: c[b], [b]: c[a] })).faces)); await q.waitForSelector('#check:not([hidden]), #which:not([hidden])', { timeout: 60000 });
  if (await q.locator('#which').isVisible()) { await shot2('which'); await q.locator('#faces button').first().click(); }
  await q.waitForSelector('#check:not([hidden])'); const says = await warned(q), told = /stickers seem|מדבקות שלא במקום/.test(says); console.log(`${told ? 'ok' : 'WRONG'}: ${a} and ${b} changed places: ${says} | Yes: ${await q.locator('#yes').isVisible()}`, q.errors.filter(e => !/voice\/he/.test(e))); await q.locator('#warn').scrollIntoViewIfNeeded(); await shot2('3-moved');
  async function shot2(n) { await q.screenshot({ path: path.join(out, `analyse${name}-${n}.png`) }); }
  if (!told) process.exitCode = 1;
  await site.close();
})().catch(e => { console.error(e); process.exit(2); });
