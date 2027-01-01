// The gear in the menu (#272): the switch takes the signs (#266) away, also after a reload, and brings them back; without them no sentence explains them.   NODE_PATH=$(npm root -g) node test/signs_switch.cjs [live]
const { open, ready } = require('./site.cjs'); let bad = 0; const say = (is, t) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); };
(async () => {
  const app = await open(process.argv.includes('live') ? 'live' : '');
  for (const he of [false, true]) {
    const p = await app.page(320, 568), name = he ? 'Hebrew' : 'English'; if (he) await p.click('#lang');
    const watch = () => p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), show = Drawing.prototype.show; Drawing.prototype.show = function (...a) { if (this.el.id === 'cube') window.seen = this.signed ? this.signs.length : 0; return show.apply(this, a); }; });
    const there = () => p.evaluate(() => { dispatchEvent(new Event('resize')); return window.seen; }), flip = async () => { await p.click('#menuBtn'); await p.locator('#menu .m-line, #menu button', { hasText: he ? 'הגדרות' : 'Settings' }).first().click(); const s = p.locator('#menu .m-switch').first(); await s.click(); const on = await s.getAttribute('aria-checked'); await p.keyboard.press('Escape'); if (await p.locator('#menu:visible').count()) await p.keyboard.press('Escape'); return on; };
    const step = async () => { await p.evaluate(() => { location.hash = ''; }); await p.evaluate(() => { location.hash = 'ready=wgr-ufl&step=2.4'; }); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); await p.click('#pause'); await p.waitForTimeout(200); };
    await watch(); await step(); say(await there() === 4, `${name}: signs at first, ${await there()}`);
    say(await flip() === 'false' && await there() === 0, `${name}: the switch takes them away`);
    await p.reload(); await ready(p); await watch(); await step(); say(await there() === 0, `${name}: away after a reload too`);
    // the page where step 3 begins, opened again: it stands still, with all its sentences
    const said = async () => { await p.evaluate(() => { location.hash = 'ready=wgo-ubl&step=3'; }); await p.waitForTimeout(300); await p.click('#pause'); await p.click('#next'); await p.waitForTimeout(200); await p.click('#next'); await p.waitForFunction(() => /^(Step 3|שלב 3)/.test(document.getElementById('title').textContent), null, { timeout: 8000 }); await p.waitForTimeout(200); await p.reload(); await ready(p); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); return /Small signs|סימנים קטנים/.test(await p.evaluate(() => document.getElementById('told').textContent)); };
    say(!await said(), `${name}: without them nothing explains them`); await watch();
    say(await flip() === 'true' && await there() === 7, `${name}: and back`); say(await said(), `${name}: with them one sentence does`); say(!p.errors.length, `${name}: no errors ${p.errors.join()}`); await p.context().close();
  }
  await app.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 600)); process.exit(2); });
