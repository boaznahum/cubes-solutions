// The button "Moves" (#257): it opens the list, and every way back leads to the same step; the guiding stands still meanwhile; nothing is cut off.   NODE_PATH=$(npm root -g) node apps/shared/test/moves_page.cjs APP [live]
const [app, where] = process.argv.slice(2), own = require('./_site.cjs')(app); let bad = 0; const say = (ok, t) => { if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'}: ${t}`); };
(async () => {
  const s = await own.open(where === 'live' ? 'live' : '', false);
  for (const [w, h, he] of [[390, 664, false], [320, 568, true], [740, 330, false]]) {
    const at = `${w} x ${h}${he ? ', Hebrew' : ''}`, p = await s.page('', { viewport: { width: w, height: h }, hasTouch: true, isMobile: true }); if (he) await p.click('#lang');
    await own.ready(p, 5); if (!await p.locator('#movesBtn').count()) { say(false, `${at}: this app has no button "Moves"`); await p.context().close(); continue; } await p.waitForTimeout(1200); await p.click('#next').catch(() => {}); await p.waitForTimeout(600);
    if (await p.evaluate(() => !document.querySelector('#pause')?.classList.contains('on'))) await p.click('#pause').catch(() => {}); await p.waitForTimeout(1000);      // the turn that is under way is made to its end first
    const now = () => p.evaluate(() => [document.querySelector('#guide h2, #title')?.textContent, location.hash, document.getElementById('guide').hidden].join('|')), before = await now();
    const box = await p.evaluate(() => { const r = e => document.querySelector(e)?.getBoundingClientRect(), m = r('#movesBtn'), over = [...document.querySelectorAll('#guide button')].filter(b => b.id !== 'movesBtn' && b.offsetParent).filter(b => { const q = b.getBoundingClientRect(); return q.left < m.right - 1 && q.right > m.left + 1 && q.top < m.bottom - 1 && q.bottom > m.top + 1; }).map(b => b.id || b.textContent); return { seen: m.width >= 44 && m.height >= 44 && m.left >= 0 && m.right <= innerWidth && m.bottom <= innerHeight, over }; });
    say(box.seen && !box.over.length, `${at}: the button is whole and on no other${box.over.length ? ': ' + box.over : ''}`);
    for (const [name, back] of [['"Back"', () => p.click('#movesBack')], ['"Back to your step"', () => p.evaluate(() => document.getElementById('movesDone').click())], ['a tap on a picture', () => p.click('#moves figure')], ["the phone's own Back", () => p.goBack()]]) {
      await p.click('#movesBtn'); await p.waitForTimeout(300);
      const open = await p.evaluate(() => { const e = document.getElementById('moves'), all = e.querySelector('.all'), first = e.querySelector('canvas'), c = first.getContext('2d').getImageData(0, 0, first.width, first.height).data; let ink = 0; for (let i = 3; i < c.length; i += 4) if (c[i]) ink++; return { shown: !e.hidden, n: e.querySelectorAll('figure').length, wide: document.documentElement.scrollWidth <= innerWidth && all.scrollWidth <= all.clientWidth + 1, ink: ink > c.length / 40, cut: [...e.querySelectorAll('button')].filter(b => b.offsetParent && (b.scrollWidth > b.clientWidth + 1 || b.getBoundingClientRect().bottom > innerHeight + 1)).length }; });
      await back(); await p.waitForTimeout(500); const shut = await p.evaluate(() => document.getElementById('moves').hidden), after = await now();
      say(open.shown && open.n > 2 && open.wide && open.ink && !open.cut && shut && after === before, `${at}: ${open.n} moves, and ${name} leads to the same step${after === before ? '' : `: ${before} -> ${after}`}${open.cut ? ', a button is cut off' : ''}${open.ink ? '' : ', no picture'}`);
    }
    await p.click('#movesBtn'); const latin = await p.evaluate(() => [...document.querySelectorAll('#moves figcaption.words, #moves button, #moves h2')].map(e => e.textContent).filter(t => /[A-Za-z]{2}/.test(t))); await p.click('#movesBack'); if (he) say(!latin.length, `${at}: all its words are Hebrew ${latin.join()}`);
    const e = p.errors.filter(x => !/voice/.test(x)); say(!e.length, `${at}: no errors ${e.join()}`); await p.context().close();
  }
  await s.close(); console.log(bad ? `${bad} WRONG` : 'all right'); process.exitCode = bad ? 1 : 0;
})().catch(e => { console.error(e.message); process.exit(1); });
