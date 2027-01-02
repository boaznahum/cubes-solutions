// The puzzle is a barrel: no screen of the app says "cube", in English or Hebrew, also not in a label, a tooltip or a part that is hidden now (#329).
//   NODE_PATH=$(npm root -g) node apps/redi-barrel/test/word.cjs [live]
const { open, ready, next } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2], false); let bad = 0;
  await Promise.all([false, true].map(async he => {
    const p = await site.page(), found = new Map(), seen = []; if (he) await p.click('#lang');
    const look = async where => {
      const l = await p.evaluate(() => {
        const l = [], walk = document.createTreeWalker(document.documentElement, NodeFilter.SHOW_TEXT); while (walk.nextNode()) if (!walk.currentNode.parentElement.closest('script, style')) l.push(walk.currentNode.data);
        for (const e of document.querySelectorAll('*')) for (const a of ['title', 'aria-label', 'alt', 'placeholder', 'content']) if (e.hasAttribute(a)) l.push(e.getAttribute(a)); return l.map(t => t.trim()).filter(Boolean);
      });
       const shown = await p.evaluate(() => document.body.innerText); if (seen.some(([w, t]) => w === where || (t === shown && !/menu|lost|guiding/.test(where)))) found.set('the same screen as before: did it open?', where); seen.push([where, shown]); for (const t of l) if (/\bcubes?\b|קובי/i.test(t) && !found.has(t)) found.set(t, where);
    };
    const back = async () => { await p.goto(site.url); await p.reload(); await p.waitForFunction(() => document.getElementById('choose').onclick); await p.waitForTimeout(400); };
    await look('home'); await p.click('#helpBtn'); await p.waitForSelector('#menu'); await look('help'); await p.keyboard.press('Escape'); await p.waitForSelector('#menu', { state: 'detached' });
    await p.click('#menuBtn'); await p.waitForSelector('#menu'); await look('menu'); for (const n of await p.locator('#menu button:visible').count().then(c => [...Array(c).keys()])) { const b = p.locator('#menu button:visible').nth(n); if (await b.count()) { await b.click().catch(() => {}); await p.waitForTimeout(150); await look(`menu, button ${n + 1}`); } if (!await p.$('#menu')) { await p.click('#menuBtn'); await p.waitForSelector('#menu'); } }
    for (const [id, name] of [['choose', 'ready barrels'], ['scramble', 'scramble'], ['mine', 'my barrels'], ['learn', 'tutorial'], ['byHand', 'by hand']]) { await back(); await p.click('#' + id); await p.waitForTimeout(400); await look(name); }
    for (let k = 0; k < 3; k++) await p.click('[data-do=on]'); await p.waitForTimeout(300); await look('by hand, pieces missing');
    await p.evaluate(async () => {      // one corner too many of a colour: no such barrel
      const load = f => import(new URL('src/' + f, location.href)), { scramble } = await load('bank.js'), { PLACES } = await load('barrel.js'), { look } = await load('legal.js'), b = scramble();
      const c = Object.fromEntries(PLACES.map(q => { const l = look(b, q); return [q, l.shape === 'middle edge' ? l.colour : `${l.colour}.${l.flat || 'edge'}`]; })), q = PLACES.find(q => q.length === 3), other = PLACES.find(x => x.length === 3 && c[x].split('.')[0] !== c[q].split('.')[0]);
      c[q] = `${c[other].split('.')[0]}.${c[q].split('.')[1]}`; localStorage.setItem('redi-barrel-hand', JSON.stringify({ c, side: 0 }));
    });
    await back(); await p.click('#byHand'); for (let k = 0; k < 4 && await p.isVisible('#hand'); k++) { await p.click('[data-do=on]'); await p.waitForTimeout(300); } await look('no such barrel');
    await back(); await ready(p, 11); for (let k = 0; k < 12; k++) { await look(`guiding, page ${k + 1}`); await next(p); }
    await p.click('#lostBtn'); await p.waitForTimeout(300); await look('lost'); if (await p.isVisible('#lostNo')) { await p.click('#lostNo'); await p.waitForTimeout(300); await look('lost, no'); }
    for (const e of p.errors) found.set(e, 'an error'); for (const [t, where] of found) { bad++; console.log(`WRONG ${he ? 'he' : 'en'}, ${where}: ${t.slice(0, 200)}`); }
    console.log(`${he ? 'Hebrew' : 'English'}: ${seen.length} looks`);
  }));
  await site.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.log(e); process.exit(1); });
