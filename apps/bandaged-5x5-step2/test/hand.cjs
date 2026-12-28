// "Enter your cube" (#188) as a reader uses it: a scrambled cube, tap by tap, to the guiding, its long tiles too; mistakes, undo, a reload, "Back" from "Is this your cube?", narrow phones, both languages.
//   NODE_PATH=$(npm root -g) node test/hand.cjs [live]      It knows the page only from outside: its buttons, and the names of the squares in cube.js (blue in front, yellow on top).
const { open, tap, kept } = require('./site.cjs'), args = process.argv.slice(2); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const phone = (width, height) => ({ viewport: { width, height }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 });
(async () => {
  const { Cube, CELLS, pieceOf, kind } = await import('../src/cube.js'), { scramble, SOLVED } = await import('../src/scramble.js'); let r = 7; const rnd = () => (r = r * 48271 % 2147483647) / 2147483647, cube = scramble(rnd, 60).cube, real = cube.colours, long = cube.long(), lay = c => Object.entries(c.long()).map(p => p.join()).sort().join(' ');
  /** Is what the page keeps this cube, held any way? */
  const isCube = (k, x) => !!k && ['', 'x', 'x2', "x'", 'z', "z'"].some(a => ['', 'y', 'y2', "y'"].some(b => { const y = x.copy().turn(`${a} ${b}`), c = new Cube(k.colours, k.tiles); return CELLS.every(id => c.colours[id] === y.colours[id]) && lay(c) === lay(y); }));
  const s = await open(args.includes('live') ? 'live' : ''), tools = p => ({
    pick: k => p.click(`#hand [data-key=colour${k}]`), go: () => p.click('#hand [data-do=on]'), undo: () => p.click('#hand [data-do=undo]'), say: () => p.textContent('#hand .say'),
    /** What the side in front shows: {square: its colour or ''} */
    side: () => p.evaluate(() => Object.fromEntries([...document.querySelectorAll('#hand .face [data-key]')].map(b => [b.dataset.key, b.classList.contains('has') ? getComputedStyle(b.querySelector('i')).backgroundColor : '']))),
    wrong: () => p.evaluate(() => [...document.querySelectorAll('#hand .face .wrong')].map(b => b.dataset.key)), full: () => p.evaluate(() => { const l = [...document.querySelectorAll('#hand .sides i')].map(e => [e.classList.contains('has'), parseFloat(e.style.width) * parseFloat(e.style.height)]), one = Math.min(...l.map(x => x[1])); return l.reduce((n, [has, size]) => n + (has ? Math.round(size / one) : 0), 0); }),      // a long tile that is one field counts as its two squares
    ready: () => p.waitForFunction(() => !document.getElementById('warn').classList.contains('clock')),      // "Analyzing your cube…" is over (#67)
   
    tap: id => p.click(`#hand .face [data-key=${id}]`), async put(id, k = real[id]) { await this.pick(k); await this.tap(id); },
    /** All empty squares of this side, colour by colour. Gives the number of taps. */
    async fill(want = real) { let taps = 0; for (const k of 'YWBGRO') { let picked = false; for (const id of Object.keys(await this.side())) if (want[id] === k && !(await this.side())[id]) { if (!picked) await this.pick(k); picked = true; await this.tap(id); taps++; } } return taps; },
    async all(want) { let taps = 0; for (let n = 0; n < 6; n++) { taps += await this.fill(want); if (n < 5) await this.go(); } return taps; } });
  const begin = async (look = phone(390, 780), query = '') => { const p = await s.page(query, look); await p.click('#byHand'); await p.waitForSelector('#hand:not([hidden])'); return [p, tools(p)]; };
  { // the whole way
    const [p, t] = await begin(), given = await t.full(); ok(given === 6 || given === 0, `an empty cube, ${given} squares are there`); const taps = await t.all(), n = await t.full();
    ok(n === 150 && /fit/i.test(await t.say()), `${taps} taps fill all ${n} squares: "${await t.say()}"`); ok(taps < 150 - given, `long tiles fill themselves: ${150 - given - taps} taps fewer than squares`);
    await t.go(); await t.ready(); ok(await p.isVisible('#check') && await p.isEnabled('#yes') && /^(The first layer.*so we begin with step 1\.)?$/.test((await p.textContent('#warn')).trim()), `"Is this your cube?", nothing wrong with it: "${await p.textContent('#warn')}"`);
    // Back, and a square changed there: it stays, also after a reload; one Undo takes it back (#189)
    const same = async () => { const c = {}; for (let i = 0; i < 6; i++) { await p.click(`#hand [data-key=side${i}]`); Object.assign(c, await t.side()); } return c; };
    await p.click('#no'); ok(await p.isVisible('#hand') && await t.full() === 150, 'Back: all squares are still there'); const was = await same(); if (await p.textContent('#hand [data-do=on]') !== 'Done') await p.click('#hand [data-key=side5]'); await t.go();
    for (const reload of [false, true]) {
      const id = CELLS.find(x => x[0] === 'F' && kind(x) === 'corner'); await tap(p, id); await p.waitForSelector('#palette:not([hidden])'); const other = p.locator('#palette button[aria-pressed=false]').first(); await other.click(); await p.waitForTimeout(300);
      ok(!await p.isEnabled('#yes') || await p.locator('#yes').isHidden() || !!(await p.textContent('#warn')).trim(), `a wrong colour for ${id} at "Is this your cube?": told`);
      if (reload) { await p.reload(); await p.waitForSelector('#check:not([hidden])'); } await p.click('#no'); const now = await same(), differ = Object.keys(was).filter(x => now[x] !== was[x]); ok(differ.length >= 1 && differ.length <= 2 && !/they fit/i.test(await t.say()), `Back${reload ? ' after a reload' : ''}: the change is there (${differ.join(' ')}): "${await t.say()}"`);
      await t.undo(); const then = await same(); ok(Object.keys(was).every(x => then[x] === was[x]) && /fit/i.test(await t.say()), 'one Undo: as before'); await t.go(); if (!await p.isVisible('#check')) { await p.click('#hand [data-key=side5]'); await t.go(); }
    }
    await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); ok(isCube(await kept(p), cube), 'the guiding begins with the cube that was entered, its 16 long tiles too'); ok(!p.errors.length, 'no error ' + p.errors.join(' | '));
  }
  // other cubes: colours and long tiles as they are; also one that is almost solved
  await Promise.all([50, 40, 3, 0].map(async n => { const x = n ? scramble(rnd, n).cube : SOLVED(), [p, t] = await begin(); await t.all(x.colours); const say = await t.say(); await t.go(); await t.ready(); const on = await p.isVisible('#check'); if (on && await p.isEnabled('#yes') && await p.isVisible('#yes')) await p.click('#yes'); await p.waitForTimeout(500); ok(on && (!n || isCube(await kept(p), x)) && !p.errors.length, `${n ? `a cube after ${n} turns` : 'a solved cube'}: "${say}" ${p.errors.join(' ')}`); await p.close(); }));
  { // mistakes, one by one
    const [p, t] = await begin(), side = Object.keys(await t.side()), edge = side.find(id => kind(id) === 'wing' && long[id] && kind(long[id]) === 'x'); await t.tap(side[0]); ok((await t.side())[side[0]] === '' && /colour/i.test(await t.say()), `a square before a colour: "${await t.say()}"`);
    await t.put(side[0]); await t.undo(); ok((await t.side())[side[0]] === '', 'one tap back'); await t.all(); if (edge) { await p.click('#hand [data-key=side0]'); const c = await t.side(); ok(!!c[edge] && (c[long[edge]] ?? c[edge]) === c[edge], `the long tile ${edge} ${long[edge]} has one colour`); const full = await t.full(); await t.pick(real[edge]); await t.tap(edge); ok(await t.full() === full - 2, `one tap on it empties both squares: ${full - await t.full()}`); await t.undo(); ok(await t.full() === full && /fit/i.test(await t.say()), 'one Undo brings both back'); }
    const corner = CELLS.filter(id => kind(id) === 'corner'), w = corner[0], [a, b] = pieceOf(w), at = async id => { for (let i = 0; i < 6; i++) { await p.click(`#hand [data-key=side${i}]`); if (id in await t.side()) return; } }; await at(a); await t.put(a, real[b]); await at(b); await t.put(b, real[a]); ok(!/they fit/i.test(await t.say()) && await p.textContent('#hand [data-do=on]') !== 'Done', `two colours of a corner changed places: "${await t.say()}"`); await t.undo(); await t.undo();
    const e = CELLS.find(id => kind(id) === 'midge'), [m, n] = pieceOf(e); await at(m); await t.put(m, real[n]); await at(n); await t.put(n, real[m]); ok(!/they fit/i.test(await t.say()), `an edge middle flipped: "${await t.say()}"`); await t.undo(); await t.undo(); ok(/fit/i.test(await t.say()), 'and back again');
    const before = await t.full(); await p.reload(); await p.waitForSelector('#hand:not([hidden])'); ok(await t.full() === before, `a reload keeps all ${before}`); ok(!p.errors.length, 'no error ' + p.errors.join(' | '));
  }
  // 320 wide and on its side, both languages: nothing beside the screen, nothing cut, squares big enough to tap
  for (const [w, h] of [[320, 568], [390, 664], [740, 360]]) for (const he of [false, true]) {
    const [p, t] = await begin(phone(w, h), he ? '?lang=he' : ''); await t.fill(); await p.waitForTimeout(200);
    const l = await p.evaluate(() => { const out = [], W = document.documentElement.clientWidth; if (document.documentElement.scrollWidth > W) out.push('wider than the screen'); for (const e of document.querySelectorAll('#hand button, #hand p, #hand h2')) { const q = e.getBoundingClientRect(); if (q.width && (q.left < -1 || q.right > W + 1)) out.push('beside the screen: ' + (e.textContent || e.dataset.key)); if (e.scrollWidth > e.clientWidth + 1) out.push('cut: ' + e.textContent); } const b = document.querySelector('#hand .face [data-key]').getBoundingClientRect(); if (b.width < 24) out.push(`a square is only ${Math.round(b.width)} px`); return [...new Set(out)]; });
    const english = he ? await p.evaluate(() => document.getElementById('hand').innerText.match(/[a-z]{2,}/gi)) : null; ok(!l.length && !english && !p.errors.length, `${w} x ${h}, ${he ? 'Hebrew' : 'English'} ${[...l, ...(english || [])].slice(0, 5).join(' | ')} ${p.errors.join(' ')}`); await p.close();
  }
  console.log(bad ? `WRONG: ${bad}` : 'all right'); await s.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
