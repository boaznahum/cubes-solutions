// A voice clip that never arrives in the Polaris app: the sentence stays as a subtitle, Next comes back, Pause and the speaker still work (#207).
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/voice_hang.cjs ROOT      ROOT: a checkout of this repository
const path = require('path'), [root = path.join(__dirname, '../..')] = process.argv.slice(2);
const { open } = require(path.resolve(root, 'apps/polaris-cube/test/site.cjs'));
let bad = 0;
const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
(async () => {
  const site = await open('');
  for (const hebrew of [false, true]) {
    let hang = true;
    const p = await site.page({ viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true }, { at: '', voice: true, before: p => p.route(/voice\/(he\/)?\d+\.m4a/, r => (hang ? undefined : r.continue())) });
    const name = hebrew ? 'Hebrew' : 'English';
    if (hebrew) await p.click('#lang');
    const next = () => p.evaluate(() => !document.getElementById('next').disabled);
    const back = ms => p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: ms }).then(() => true, () => false);
    const text = async () => (await p.textContent('#subtitle')).trim();
    const t = Date.now();
    await p.click('#step1');
    await p.waitForTimeout(3000);
    ok(!await next() && await text(), `${name}: while the clip is awaited, Next is off and the sentence is on the screen`);
    ok(await back(180000), `${name}: Next comes back (after ${Math.round((Date.now() - t) / 1000)} s)`);
    await p.click('#next');
    await p.waitForTimeout(2000);
    await p.click('#pause');
    const shown = await text();
    await p.waitForTimeout(14000);
    ok(await text() === shown, `${name}: Pause while a clip hangs: the sentence waits`);
    await p.click('#pause');
    await p.click('#sound');
    ok(await back(60000), `${name}: the speaker off while a clip hangs: the page goes on`);
    hang = false;
    await p.click('#sound');
    await p.waitForTimeout(500);
    if (await next()) await p.click('#next');
    ok(await back(120000), `${name}: the speaker on again and the clips arrive: the next page ends`);
    ok(!p.errors.filter(e => !/voice\//.test(e)).length, `${name}: no error ${p.errors.slice(0, 2)}`);
    await p.context().close();
  }
  await site.close();
  console.log(bad ? `${bad} wrong` : 'all right');
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(2); });
