// Boaz's comments on the app (the Google Sheet "Beginner 3x3 app: comments"): is each one fixed?   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [ROWS.json]
// One test for each row, in TESTS. It looks at what the app does, not at how it is built. It says FIXED or OPEN; that a comment is open is not an error.
// ROWS.json: the rows of the sheet as the Google Sheets tool gives them ({"values": [[...], ...]} or only the list). Then also: a row that has no test yet, a comment
// whose words were changed, "Fixed (Claude)" that isn't true (exit 1 for each of these), and rows that are fixed and not yet marked.
const fs = require('fs'), { open, ready, next } = require('./site.cjs'), args = process.argv.slice(2), file = args.find(a => a.endsWith('.json')), address = args.find(a => a !== file);

/** Every step of many cubes, in both ways: made by the page's own files. Runs in the page. {way, stage, title, turn, say: [...], top: the colour on top, moves: [{move, arrows}], before, after: outlines} */
const allSteps = async () => {
  const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube, SOLVED, CELLS } = await load('cube.js'), { held, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js'), { startOf } = await load('colours.js');
  const { cases } = readPage(await (await fetch('../../guides/beginner-3x3/index.html')).text()), list = [], out = []; let seed = 11; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
  for (let n = 0; n < 40; n++) list.push(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')));
  for (const c of await (await fetch('cubes.json')).json()) { const ids = [...CELLS].sort(); list.push(new Cube(Object.fromEntries(ids.map((id, i) => [id, c.colours[i]])))); }
  for (const cube of list) for (const [way, rules] of [['beginner', simple(cases)], ['advanced', cases]]) {
    const base = startOf(cube, way);
    for (const s of script(held(cube, base), rules, way)) {
      let arrows = 0; const moves = [], say = [];
      for (const a of s.acts) { if (typeof a === 'string') say.push(a); else { if (a.say) say.push(a.say); if (a.arrows) arrows = a.arrows.length; if (a.move) { moves.push({ move: a.move, arrows }); arrows = 0; } } }
      out.push({ way, stage: s.stage, title: s.title, sequence: (s.sequence || []).join(' '), at: s.at, say, moves, up: s.after.colours.U22, down: s.after.colours.D22, before: s.before.map(m => [m.at, m.colour]), after: s.marks.map(m => [m.at, m.colour]) });
    }
  }
  return out;
};
const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' }, SWAP = "R U R' U R U2 R' U", CYCLE = "U R U' L' U R' U' L", few = l => [...new Set(l)].slice(0, 3).join(' | ');
/** Six made-up photos: flat faces with black lines on a table. faces: nine letters each. */
const photosOf = (p, faces) => p.evaluate(faces => faces.map((f, n) => {
  const c = document.createElement('canvas'), g = c.getContext('2d'), C = { Y: '#ecde32', W: '#e4e2e0', B: '#285ac8', G: '#37a550', R: '#be2837', O: '#f27d28' }; c.width = 900; c.height = 1200; g.fillStyle = '#a89a86'; g.fillRect(0, 0, 900, 1200);
  g.translate(450, 600); g.rotate((n - 2.5) * .03); g.fillStyle = '#141414'; g.fillRect(-300, -300, 600, 600); [...f].forEach((x, i) => { g.fillStyle = C[x]; g.fillRect(-288 + (i % 3) * 196, -288 + Math.floor(i / 3) * 196, 184, 184); }); return c.toDataURL('image/png').split(',')[1];
}), faces).then(l => l.map((b, i) => ({ name: `${i + 1}.png`, mimeType: 'image/png', buffer: Buffer.from(b, 'base64') })));
/** The nine letters of each face of ready cube n; swap: these squares change places, as stickers do. */
const facesOf = (p, n, swap = []) => p.evaluate(async ([n, swap]) => {
  const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { ready } = await load('bank.js'), c = { ...ready((await (await fetch('cubes.json')).json())[n]).colours };
  for (const [a, b] of swap) [c[a], c[b]] = [c[b], c[a]]; return [...'UDFBRL'].map(f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => c[f + r + k])).join(''));
}, [n, swap]);
/** Adds the photos; what the page says then, and whether it lets the reader start. */
async function shown(p, photos) {
  await p.setInputFiles('#files', photos); await p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 6 && !/^Reading/.test(document.getElementById('problem').textContent), null, { timeout: 60000 }); await p.waitForTimeout(400);
  return p.evaluate(() => { const at = ['photos', 'which', 'check'].map(x => document.getElementById(x)).find(x => x && !x.hidden) || document.querySelector('main'); return { screen: at.id, text: at.innerText.replace(/\s+/g, ' '), says: [...document.querySelectorAll('[role=alert]')].map(x => x.offsetParent ? x.textContent : '').join(' ').trim(), start: at.id === 'check' && !document.getElementById('yes').disabled }; });
}
const TESTS = {
  1: { says: 'The white layer', test: async ({ steps }) => {      // a layer is named by its place first, and it is the right place
    const wrong = [];
    for (const s of await steps()) for (const t of s.say) for (const c of Object.keys(NAMES)) {
      if (new RegExp(`\\b(whole )?${NAMES[c]} layer`, 'i').test(t)) wrong.push(t);
      const place = t.match(new RegExp(`\\b(top|bottom) layer, the ${NAMES[c]} one`, 'i')); if (place && s[place[1].toLowerCase() === 'top' ? 'up' : 'down'] !== c) wrong.push(`${t} (it isn't there)`);
    }
    const said = (await steps()).flatMap(s => s.say).some(t => /\b(top|bottom) layer\b/i.test(t));
    return [!wrong.length && said, wrong.length ? `still said: ${few(wrong)}` : said ? 'the place is said first, and it is true' : 'no sentence says "top layer" or "bottom layer"'];
  } },
  2: { says: 'Some moves are only a set-up', test: async ({ steps }) => {      // every turn that only sets up has an arrow before it: steps 2 to 4
    const no = {}, all = {};
    for (const s of await steps()) {
      const part = s.sequence.split(' ').length === 1 && s.moves.length === 1 ? s.moves[0] : null; if (!part || !/^[UD]/.test(part.move)) continue;
      if (!['corners', 'middle', 'up', 'sides'].includes(s.stage)) continue;
      all[s.stage] = (all[s.stage] || 0) + 1; if (!part.arrows) no[s.stage] = (no[s.stage] || 0) + 1;
    }
    const name = { corners: 'step 2', middle: 'step 3', up: 'step 4, yellow cross', sides: 'step 4, side colours' }, l = Object.keys(name).map(k => `${name[k]}: ${(all[k] || 0) - (no[k] || 0)} of ${all[k] || 0}`);
    return [Object.keys(all).length === 4 && !Object.keys(no).length, `set-up turns with an arrow: ${l.join(', ')}`];
  } },
  3: { says: 'The 3-cycle: highlight', test: async ({ steps }) => {      // the pieces that change places have their outline from the first turn to the last
    const count = { places: [0, 0], swap: [0, 0] };
    for (const s of await steps()) {
      const kind = s.stage === 'places' && s.sequence === CYCLE ? 'places' : s.stage === 'sides' && s.sequence === SWAP ? 'swap' : null; if (!kind || !s.moves.length) continue;
      const need = kind === 'places' ? 3 : 2, len = kind === 'places' ? 3 : 2, good = l => { const o = l.filter(m => m[1] === 'orange' && m[0].length === len); return new Set(o.map(m => m[0])).size === need && l.length === need; };
      count[kind][1]++; if (good(s.after) && (!s.at || good(s.before))) count[kind][0]++;
    }
    return [count.places[1] > 0 && count.swap[1] > 0 && Object.values(count).every(([a, b]) => a === b), `all moving pieces have their outline: step 5 in ${count.places.join(' of ')} screens, the swap in ${count.swap.join(' of ')}`];
  } },
  4: { says: 'Cannot switch the language', test: async ({ page }) => {      // in the middle of a step: Hebrew and back, the same cube at the same step
    const p = await page('?he'); await ready(p, 5); for (let k = 0; k < 4; k++) await next(p);
    const button = p.getByRole('button', { name: /^(עברית|English)$/ }), where = () => p.evaluate(() => { const k = JSON.parse(localStorage.getItem('beginner-3x3')); return k.at + ' ' + location.hash; }), hebrew = () => p.evaluate(() => /[א-ת]/.test(document.getElementById('subtitle').textContent + document.getElementById('where').textContent));
    if (!(await button.first().isVisible().catch(() => false))) return [false, 'no language button while guiding'];
    const was = await where(), lang = await hebrew(); await button.first().click(); await p.waitForTimeout(600); const there = await hebrew(), same = await where() === was && await p.locator('#guide').isVisible();
    await button.first().click(); await p.waitForTimeout(600); const back = await hebrew() === lang && await where() === was;
    return [there !== lang && same && back && !p.errors.length, `the language changes: ${there !== lang}, the same cube and step: ${same}, and back: ${back} ${p.errors.join(' ')}`];
  } },
  5: { says: 'Show my cubes even if list is empty', test: async ({ page }) => {      // the first time ever: the button is there, and it leads to a screen that says something
    const p = await page(); if (!(await p.locator('#mine').isVisible())) return [false, 'the first time there is no button "My cubes"'];
    await p.click('#mine'); await p.waitForTimeout(500); const there = await p.locator('#library').isVisible(), rows = await p.locator('#mineList .pick').count(), text = there ? (await p.locator('#library').innerText()).replace(/\s+/g, ' ') : '', empty = /no cubes?|empty|nothing|yet/i.test(text);
    if (there) await p.click('#mineBack'); const back = await p.locator('#photos').isVisible();
    return [there && !rows && empty && back && !p.errors.length, there ? `opens, and says: "${text.slice(0, 160)}"${empty ? '' : ' (nothing tells that there are no cubes yet)'}` : 'the button does nothing'];
  } },
  6: { says: 'Stickers in wrong places', test: async ({ page }) => {      // moved stickers are announced, and never a false cube; a good cube opens as always
    const some = { 'two stickers': [['F12', 'L23']], 'four stickers': [['F12', 'L23'], ['U13', 'B32']], 'six stickers': [['F12', 'L23'], ['U13', 'B32'], ['R11', 'D12']] }, told = [];
    const good = await page(), g = await shown(good, await photosOf(good, await facesOf(good, 5))); if (!g.start || /sticker/i.test(g.text)) return [false, `a good cube doesn't open: ${g.screen}: ${g.says}`];
    for (const [name, swap] of Object.entries(some)) { const p = await page(), s = await shown(p, await photosOf(p, await facesOf(p, 5, swap))); const said = /sticker/i.test(s.text); told.push([name, said && (!s.start || swap.length === 1), s.start && !(said && swap.length === 1) ? `a false cube is offered, with "Yes, start". ${s.says}` : s.says]); /* two alone may also be a bad photo: then the page may ask */ }
    return [told.every(t => t[1]), told.map(([n, is, t]) => `${n} moved: ${is ? 'announced' : 'not announced'}: "${t.slice(0, 110)}"`).join('; ')];
  } },
  7: { says: 'On Android there is no option to take pictures', test: async ({ page }) => {      // Android opens the camera only for a button of its own (capture); the gallery must stay
    const p = await page(), look = await p.evaluate(() => [...document.querySelectorAll('#photos input[type=file]')].map(e => { const l = e.closest('label') || document.querySelector(`label[for="${e.id}"]`) || document.body, r = l.getBoundingClientRect(); return { camera: e.hasAttribute('capture'), seen: r.width > 40 && r.height > 30 && l !== document.body, text: l.innerText.trim() }; }));
    const camera = look.find(x => x.camera), gallery = look.find(x => !x.camera); if (!camera || !camera.seen) return [false, `no button for the camera (${look.map(x => `"${x.text}": the gallery`).join(', ')})`];
    const shots = await photosOf(p, await facesOf(p, 5)); for (const [k, s] of shots.entries()) { await p.setInputFiles('#photos input[type=file][capture]', s); await p.waitForFunction(k => document.querySelectorAll('#thumbs button').length === k && !/^Reading/.test(document.getElementById('problem').textContent), k + 1, { timeout: 30000 }); await p.waitForTimeout(300); }
    const on = await p.locator('#check').isVisible(); return [!!gallery && gallery.seen && on && !p.errors.length, `"${camera.text}" opens the camera, six photos one by one ${on ? 'give the cube' : "don't give the cube"}${gallery ? '' : ', but the gallery is gone'}`];
  } },
};

(async () => {
  const site = await open(address); let made = null, bad = 0; const result = {}, steps = () => (made = made || site.page().then(p => p.evaluate(allSteps)));
  await Promise.all(Object.entries(TESTS).map(async ([n, t]) => { try { result[n] = await t.test({ steps, page: site.page }); } catch (e) { bad++; result[n] = [false, 'THE TEST ITSELF FAILED: ' + e.message.split('\n')[0]]; } }));
  await site.close(); console.log(site.url);
  for (const [n, [is, what]] of Object.entries(result)) console.log(`${is ? 'FIXED' : 'OPEN '}  ${n}. ${TESTS[n].says}: ${what}`);
  if (file) {
    const j = JSON.parse(fs.readFileSync(file, 'utf8')), rows = (j.values || j).filter(r => /^\d+$/.test(r[0]) && r[1] || !r[0] && r[1]);
    for (const [n, text, mark = ''] of rows) {
      const t = TESTS[n], marked = /✅/.test(mark);
      if (!t) { bad++; console.log(`NO TEST  row ${n || '(no number)'}: ${text}`); continue; }
      if (!text.replace(/["“”]/g, '').startsWith(t.says)) { bad++; console.log(`CHANGED  row ${n}: ${text}: does its test still fit?`); }
      if (marked && !result[n][0]) { bad++; console.log(`NOT TRUE  row ${n} is marked fixed, and it is open`); }
      if (!marked && result[n][0]) console.log(`TO MARK  row ${n}: fixed; put "✅ Live" and the date in "Fixed (Claude)"${address ? '' : ' when it is on the site'}`);
    }
    for (const n of Object.keys(TESTS)) if (!rows.some(r => r[0] === n)) console.log(`GONE  row ${n} is not in the sheet any more`);
  }
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
