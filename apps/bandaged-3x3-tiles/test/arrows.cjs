// The arrows while a page is played (#265, #260, #259): with the goal comes the arrow from the corner to its place, with the last sentence the one of the first turn, and none while it turns; the whole cube gets an axis and a ring; a page that stands still keeps its arrow. Playing and standing, both languages, wide and narrow.   NODE_PATH=$(npm root -g) node test/arrows.cjs [live]
const { open, ready } = require('./site.cjs'); let bad = 0; const say = (is, t) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); };
(async () => {
  const app = await open(process.argv.includes('live') ? 'live' : '');
  const one = async ([w, h, he]) => {
    const p = await app.page(w, h), name = `${w} ${he ? 'Hebrew' : 'English'}`; if (he) await p.click('#lang');
    const watch = () => p.evaluate(async () => { const at = f => import(new URL(f, location.href.split(/[?#]/)[0]).href), { Drawing } = await at('src/draw.js'), { PACE } = await at('src/pace.js'), show = Drawing.prototype.show; Object.assign(PACE, { sentence: 300, letter: 0, shortest: 300, longest: 300 }); window.seen = []; Drawing.prototype.show = function (...a) { if (this.el.id === 'cube') window.seen.push({ n: document.querySelectorAll('#told p:not(.old)').length, turns: !!a[2], arrows: this.arrows.map(x => (x.axis ? 'ring ' + x.axis.join('') : x.pts[0].map(v => v.toFixed(1)).join())) }); return show.apply(this, a); }; });
    /** What is drawn from this link on, page after page, to the first turn: the shows of its last page */
    const play = async hash => {
      await p.evaluate(() => { location.hash = ''; window.seen = []; }); await p.evaluate(h => { location.hash = h; }, hash);
      for (let i = 0; i < 4; i++) { await p.waitForFunction(() => window.seen.some(x => x.turns) || /Repeat|שוב/.test(document.getElementById('pause').textContent + document.getElementById('pause').title + document.getElementById('pause').ariaLabel), null, { timeout: 15000 }); if (await p.evaluate(() => window.seen.some(x => x.turns))) break; await p.evaluate(() => { window.seen = []; }); await p.click('#next'); }
      const l = await p.evaluate(() => window.seen); await p.click('#pause'); return l;
    };
    await watch(); const l = await play('ready=ygr-ufl&step=2.1'), by = n => [...new Set(l.filter(x => x.n === n && !x.turns).flatMap(x => x.arrows))];
    say(!by(1).length, `${name}: no arrow with "Now"`); say(by(2).length === 1, `${name}: one with "Goal"`); say(by(3).some(a => a !== by(2)[0]), `${name}: the first turn with "What to do"`); say(l.filter(x => x.turns).every(x => !x.arrows.length), `${name}: none while it turns`);
    // a page on which the whole cube turns twice, from its first picture to its end
    await p.evaluate(() => { location.hash = ''; }); await p.reload(); await ready(p); await watch(); await p.evaluate(() => { location.hash = 'ready=wgo-ubl'; }); await p.waitForFunction(() => window.seen.some(x => x.turns) && /Repeat|שוב/.test(document.getElementById('pause').outerHTML), null, { timeout: 20000 });
    const r = await p.evaluate(() => window.seen), turns = r.filter((x, i) => x.turns && !r[i - 1]?.turns).length, rings = r.filter((x, i) => x.arrows[0] && !r[i - 1]?.arrows[0]).map(x => x.arrows[0]); say(turns === 2 && rings.length === 2 && rings.every(x => x.startsWith('ring')) && rings[0] !== rings[1], `${name}: ${turns} turns of the whole cube, each with its ring (${rings})`);
    // the same page, opened again before its first turn: it stands still
    await p.evaluate(() => { location.hash = ''; }); await p.evaluate(() => { location.hash = 'ready=ygr-ufl&step=2.1'; }); await p.waitForTimeout(500); await p.click('#pause'); const here = await p.evaluate(() => location.hash);
    await p.reload(); await ready(p); await p.waitForSelector('#guide:not([hidden])'); await watch(); await p.setViewportSize({ width: w + 20, height: h }); await p.waitForFunction(() => window.seen.length, null, { timeout: 5000 }); const stands = await p.evaluate(() => window.seen.at(-1).arrows); say(stands?.length === 1 && /^#cube=/.test(here), `${name}: still there on the page that stands, ${stands}`);
    say(!p.errors.length, `${name}: no errors ${p.errors.join()}`); await p.context().close();
  };
  await Promise.all([[390, 664, false], [320, 568, true]].map(one)); await app.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 600)); process.exit(2); });
