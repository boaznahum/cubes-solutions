// "Enter your cube" (#189) as a reader uses it: the cube of the six real photos from the first tap to the guiding; mistakes, undo, a reload, away and back, a phone on its side, narrow phones, both languages.
//   NODE_PATH=$(npm root -g) node test/hand.cjs [live]
const { open } = require('./site.cjs'); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const phone = (width, height) => ({ viewport: { width, height }, isMobile: true, hasTouch: true });
(async () => {
  const s = await open(process.argv[2] === 'live' ? 'live' : ''), { SIDES } = await import('../src/hand.js'), real = require('./hand_cube.cjs').real();
  const at = id => `#hand .face [data-key=${id}]`, tools = p => ({
    pick: k => p.click(`#hand [data-key=colour${k}]`), tap: id => p.click(at(id)), go: () => p.click('#hand [data-do=on]'), undo: () => p.click('#hand [data-do=undo]'), say: () => p.textContent('#hand .say'), where: () => p.textContent('#hand h2 small'),
    async put(id, k = real[id]) { await this.pick(k); await this.tap(id); }, full: () => p.locator('#hand .sides i.has').count(), wrong: () => p.locator('#hand .face .wrong').count(), colour: id => p.evaluate(q => { const i = document.querySelector(q + ' i'); return i.parentNode.classList.contains('has') ? getComputedStyle(i).backgroundColor : ''; }, at(id)),
    async side(n) { for (const [id] of SIDES[n].cells) if (!await this.colour(id)) await this.put(id); } });

  { // the whole way, and what can go wrong on it
    const p = await s.page('', phone(390, 780)), t = tools(p), [a, b, c, d] = SIDES[0].cells.map(x => x[0]); await p.click('#byHand'); ok((await t.where()).includes('1 of 6') && await t.full() === 0, 'an empty cube, side 1 of 6');
    await t.tap(a); ok(await t.full() === 0 && /Tap a colour first/.test(await t.say()), 'a square before a colour: nothing happens, a line says why');
    await t.put(a, 'G'); const green = await t.colour(a); await t.put(a); ok(await t.colour(a) && await t.colour(a) !== green && await t.full() === 1, 'another colour on a full square: it is changed');
    await t.tap(a); ok(!await t.colour(a), 'the same colour again: empty'); await t.undo(); ok(!!await t.colour(a), 'one tap back: there again'); await t.undo(); ok(await t.colour(a) === green, 'and one more: the colour before');
    await t.put(a); for (const id of [b, c, d]) await t.put(id); await t.go(); ok((await t.where()).includes('2 of 6') && /to the left/.test(await p.textContent('#hand .how')), 'the next side, with how to turn the cube');
    await p.click('#hand [data-do=empty]'); ok(await t.full() === 0 && await p.locator('#hand [data-do=empty]').isHidden(), '"Empty all"'); await t.undo(); ok(await t.full() === 4 && (await t.where()).includes('2 of 6'), 'one tap back brings all of it back, on the side where it was');
    await t.side(1); const before = await t.full(); await p.waitForTimeout(100); await p.reload(); await p.waitForSelector('#hand:not([hidden])'); ok(await t.full() === before && before === 8 && (await t.where()).includes('2 of 6'), 'a reload keeps all');
    await t.undo(); ok(await t.full() === 7, 'also what to undo'); await t.side(1);
    await p.click('#hand [data-do=back]'); ok((await t.where()).includes('1 of 6') && /as in the picture/.test(await p.textContent('#hand .how')), 'back one side'); await p.click('#hand [data-do=back]'); ok(await p.isVisible('#photos'), 'and back to the first page');
    await p.goto(new URL('../../guides/2x2/index.html', s.url).href); await p.goBack(); await p.waitForFunction(() => document.getElementById('byHand')?.onclick); await p.click('#byHand'); ok(await t.full() === 8, 'away to another page and back: kept');
    await t.go(); await t.side(1); await t.go(); if (!(await t.where()).includes('3 of 6')) await p.click('#hand [data-key=side2]');
    const L = SIDES[2].cells[0][0]; await t.put(L, 'B'); ok(/corner has blue twice/.test(await t.say()) && await t.wrong() === 1 && await p.locator('#hand .sides i.wrong').count() === 2, `a fault, at once: "${await t.say()}", its squares are framed`);
    await t.put(L); ok(!await t.wrong() && /to go/.test(await t.say()), 'put right: the fault is gone');
    await t.side(2); for (const n of [3, 4, 5]) { await t.go(); await t.side(n); } ok(/fit/.test(await t.say()) && await p.textContent('#hand [data-do=on]') === 'Done', `full: "${await t.say()}"`);
    await t.go(); ok(await p.isVisible('#check') && await p.isEnabled('#yes') && !await p.textContent('#warn'), '"Is this your cube?", nothing wrong with it');
    await p.click('#no'); ok(await p.isVisible('#hand') && await t.full() === 24, 'back from there: all squares are still there'); await t.go();
    await p.reload(); await p.waitForSelector('#check:not([hidden])'); await p.click('#no'); ok(await p.isVisible('#hand') && await t.full() === 24, 'also after a reload'); await t.go(); await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])');
    ok(/This is your cube/.test(await p.textContent('#rolled')) && await p.textContent('#title') === 'Your cube', 'the guiding begins'); const k = await p.evaluate(() => JSON.parse(localStorage.getItem('2x2'))); ok(k.from === 'hand', 'and knows where the cube came from');
    await p.goto(s.url); await p.waitForFunction(() => document.getElementById('mine').onclick); await p.click('#byHand'); ok(await t.full() === 0, 'the next cube begins empty'); await p.click('#hand [data-do=back]'); await p.click('#mine'); await p.waitForSelector('#mineList .pick'); ok(/cube you entered|Last cube/.test(await p.textContent('#mineList')), 'it is in "My cubes"'); ok(!p.errors.length, 'no error ' + p.errors.join());
  }
  for (const last of [5, 2]) {      // a colour put right on "Is this your cube?": there after Back, and "Undo" takes it back; done on the last side, or on another one, when the cube is held otherwise
    const p = await s.page('', phone(390, 780)), t = tools(p), has = () => p.evaluate(() => JSON.parse(localStorage.getItem('2x2-hand')).c), other = (a, b) => Object.keys(a).filter(k => a[k] !== b[k]); await p.click('#byHand'); for (let n = 0; n < 6; n++) { if (n) await t.go(); await t.side(n); } if (last < 5) await p.click(`#hand [data-key=side${last}]`);
    const was = await has(); await t.go(); const right = await p.evaluate(() => location.hash), change = async () => { const r = await p.locator('#checkCube').boundingBox(); await p.mouse.click(r.x + r.width * .5, r.y + r.height * .4); await p.evaluate(() => [...document.querySelectorAll('#palette button')].find(x => x.getAttribute('aria-pressed') !== 'true').click()); };
    await change(); if (last < 5) { await p.reload(); await p.waitForSelector('#check:not([hidden])'); } await p.click('#no'); const l = other(was, await has()); ok(l.length === 1 && await t.full() === 24, `done on side ${last + 1}${last < 5 ? ', then a reload' : ''}: a colour put right on the check is there after Back (${l.length} square changed)`);
    await t.undo(); ok(!other(was, await has()).length && await p.isVisible(at(l[0])), '"Undo" takes it back, and shows its side'); await p.click(`#hand [data-key=side${last}]`); await t.go(); ok(await p.evaluate(() => location.hash) === right && await p.isEnabled('#yes'), 'then the check shows the cube as it was entered'); ok(!p.errors.length, 'no error ' + p.errors.join()); await p.close();
  }
  { // a browser that keeps nothing: the address does
    const p = await s.page('', phone(390, 780), q => q.addInitScript(() => { Object.defineProperty(window, 'localStorage', { get() { throw new Error('no'); } }); })), t = tools(p); await p.click('#byHand'); await t.side(0); await t.go(); await t.put(SIDES[1].cells[0][0]); await p.reload(); await p.waitForSelector('#hand:not([hidden])'); ok(await t.full() === 5 && (await t.where()).includes('2 of 6'), 'nothing can be kept in this browser: a reload still has all');
  }
  for (const [w, h] of [[320, 568], [390, 780], [667, 375], [844, 390], [1200, 800]]) for (const he of [false, true]) {      // everything on the screen, nothing cut, squares for a thumb
    const p = await s.page('', w < 1000 ? phone(w, h) : { viewport: { width: w, height: h } }), t = tools(p); if (he) await p.click('#lang'); await p.click('#byHand'); const wrong = [];
    for (let n = 0; n < 6; n++) {
      await t.side(n); if (n === 2) { await t.put(SIDES[2].cells[0][0], 'B'); }
      wrong.push(...await p.evaluate(n => {
        const l = [], W = document.documentElement.clientWidth, H = innerHeight; if (document.documentElement.scrollWidth > W) l.push('scrolls sideways');
        for (const e of document.querySelectorAll('#hand button, #hand p, #hand h2, #hand canvas')) { const r = e.getBoundingClientRect(); if (!r.width) continue; const name = e.dataset.do || e.dataset.key || e.className || e.tagName; if (r.left < -1 || r.right > W + 1) l.push(`${name} beside the screen`); if (r.bottom > H + 1 && name !== 'empty' && !e.querySelector('[data-do=empty]')) l.push(`${name} below the screen (${Math.round(r.bottom - H)})`); if (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 3 && e.tagName !== 'CANVAS' && !e.closest('.face, .sides')) l.push(`${name}: cut`); }
        const q = document.querySelector('#hand .face button').getBoundingClientRect(); if (q.width < 44) l.push(`squares only ${Math.round(q.width)}`); const f = document.querySelector('#hand .face').getBoundingClientRect(), c = document.querySelector('#hand canvas').getBoundingClientRect(); if (f.right > c.left && c.right > f.left && f.bottom > c.top && c.bottom > f.top) l.push('the cube lies on the squares');
        const ring = document.querySelector('#hand .colours [aria-pressed=true]').getBoundingClientRect(), num = document.querySelector('#hand .colours [aria-pressed=true]').nextSibling, a = document.createRange(); a.selectNodeContents(num); if (a.getBoundingClientRect().top < ring.bottom + 4) l.push('the ring on the number');
        return l.map(x => `side ${n + 1}: ${x}`);
      }, n));
      if (n === 2) await t.put(SIDES[2].cells[0][0]); if (n < 5) await t.go();
    }
    ok(!wrong.length && !p.errors.length, `${w} x ${h}, ${he ? 'Hebrew' : 'English'} ${[...new Set(wrong)].slice(0, 5).join(' | ')} ${p.errors.join()}`); if (he) { const left = await p.evaluate(() => document.getElementById('hand').innerText.match(/[a-z]{2,}/gi)); ok(!left, `only Hebrew ${left || ''}`); } await p.close();
  }
  { const p = await s.page('', phone(320, 568)), over = await p.evaluate(() => [...document.querySelectorAll('#ways > *')].filter(e => e.scrollWidth > e.clientWidth + 1).length); ok(!over && await p.evaluate(() => document.documentElement.scrollWidth) === 320, 'the five ways fit in one row at 320'); }
  console.log(bad ? `WRONG: ${bad}` : 'all right'); await s.close(); process.exit(bad ? 1 : 0);
})();
