// The shared sentences say what the reader holds (#329, ../thing.js): in an app that gives its own word, "How to use the app" and the name of Auto never say "cube"; in all others they do. Both languages.
//   NODE_PATH=$(npm root -g) node apps/shared/test/thing.cjs APP
const [app] = process.argv.slice(2), fs = require('fs'), path = require('path'), { devices } = require('playwright'), { open, ready, discs } = require('./_site.cjs')(app), polaris = app === 'polaris-cube';
const own = /thing = \{ en: '(\w+)', he: \['([^']+)', '([^']+)'\]/.exec(fs.readFileSync(path.join(__dirname, '../..', app, 'src/app.js'), 'utf8')), word = { en: own ? own[1] : 'cube', he: own ? own[2] : 'קובייה' };
(async () => {
  let bad = 0; const ok = (yes, what) => { console.log(`${yes ? 'ok' : 'WRONG'}: ${what}`); if (!yes) bad++; }, site = await open(polaris ? '' : undefined), look = { ...devices['iPhone 13'], deviceScaleFactor: 1 };
  for (const l of ['en', 'he']) {
const p = polaris ? await site.page(look, { at: '', before: q => discs(q, site.url) }) : await site.page('', look); if (l === 'he') { await p.locator('.crumb').getByText('עברית').click(); await p.waitForTimeout(300); }
    ok(await p.evaluate(() => document.documentElement.lang) === l, `${l}: the page is in this language`);
    await p.click('#helpBtn'); const text = await p.locator('#menu').innerText(); await p.keyboard.press('Escape'); await p.waitForSelector('#menu', { state: 'detached' });
    if (polaris) { await p.evaluate(() => { location.hash = '#ready=p01&step=1.3'; }); await p.reload(); await p.waitForSelector('#guide:not([hidden])', { timeout: 60000 }); } else await ready(p, 3);
    const auto = await p.evaluate(() => document.getElementById('auto')?.title);      // its name is written when the guiding opens
    
    for (const [name, said] of [['the help', text], ...(auto ? [['Auto', auto]] : [])]) { const strange = own && said.split('\n').filter(s => /cube|קובי/i.test(s)); ok(said.includes(word[l]) && !(strange && strange.length), `${l}: ${name} says "${word[l]}"${strange && strange.length ? ', but also: ' + strange.join(' / ') : ''}`); }
    ok(!p.errors.length, `${l}: no errors ${p.errors.join(' ')}`);
  }
  await site.close(); console.log(`exit ${bad ? 1 : 0}`); process.exit(bad ? 1 : 0);
})();
