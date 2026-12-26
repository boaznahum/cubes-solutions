// Boaz's comments on the app are GitHub issues with the label "3x3 app": is each one fixed?   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...: only these]
// One test for each issue, by its number, in TESTS. It looks at what the app does, not at how it is built. It says FIXED or OPEN; that an issue is open is not an error.
// issues: also compares with GitHub (gh api): an issue that has no test yet, or no status label, or whose title was changed; one that is closed or "live-check" and isn't fixed (exit 1
// for each of these); one that is fixed and has no label yet, or no topic; and what Boaz wrote last, to be read. Only his issues count: the repository is public.
const { execFileSync } = require('child_process'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), args = process.argv.slice(2), github = args.includes('issues'), only = args.filter(a => /^\d+$/.test(a)), address = args.find(a => a !== 'issues' && !only.includes(a));
const REPO = 'repos/boaznahum/cubes-solutions', BOAZ = 'boaznahum', TOPIC = '3x3 app', LIVE = 'live-check', STATUS = ['todo', 'working', 'blocked', LIVE], label = topic => topic.toLowerCase().replace(/ /g, '-'), api = q => JSON.parse(execFileSync('gh', ['api', `${REPO}/${q}`], { encoding: 'utf8', maxBuffer: 1e8 }));

/** Every step of many cubes, in both ways: made by the page's own files. Runs in the page. {way, stage, title, turn, say: [...], top: the colour on top, moves: [{move, arrows}], before, after: outlines} */
const allSteps = async () => {
  const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube, SOLVED, CELLS } = await load('cube.js'), { held, script } = await load('guide.js'), { readPage } = await load('page.js'), { carried } = await load('draw.js'), { drawn } = await load('arrows.js'), { simple } = await load('simple.js'), { startOf, table } = await load('colours.js');
  const { cases } = readPage(await (await fetch('../../guides/beginner-3x3/index.html')).text()), list = [], out = []; let seed = 11; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
  for (let n = 0; n < 40; n++) list.push(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')));
  for (const c of await (await fetch('cubes.json')).json()) { const ids = [...CELLS].sort(); list.push(new Cube(Object.fromEntries(ids.map((id, i) => [id, c.colours[i]])))); }
  for (const cube of list) for (const [way, rules] of [['beginner', simple(cases)], ['advanced', cases]]) {
    const base = startOf(cube, way); let home = null, away = null;
    for (const s of script(held(cube, base), rules, way)) {
      let arrows = 0; const moves = [], say = [], cyan = [0, 0]; let m = s.acts.find(a => a.marks) ? s.acts.filter(a => a.marks).pop().marks : s.before;
      // cyan: [turns where its outline is right, all turns that take the place away, bring it back, or come between]. The place goes with a turn of its own two or three faces and comes back with the next turn of that face
      const at = () => m.find(x => x.colour === 'cyan' && x.at)?.at, ride = (at, t) => carried([{ at, colour: 'orange' }], t)[0].at, same = (a, b) => !!a && [...a].sort().join() === [...b].sort().join();
      if (!at() || s.acts.some(a => a.marks) || !home) { home = at(); away = null; }
      for (const t of s.turn) {
        m = carried(m, t); if (!home) continue; if ('xyz'.includes(t[0])) { home = ride(home, t); away = null; continue; }
        const back = away && away[0] === t[0], was = away; if (back) away = null; else if (!away && home.includes(t[0])) away = t;
        if (was || away) { cyan[1]++; if (same(at(), away ? ride(home, away) : home)) cyan[0]++; }
      }
      for (const a of s.acts) { if (typeof a === 'string') say.push(a); else { if (a.say) say.push(a.say); if (a.arrows) arrows = a.arrows.length; if (a.move) { moves.push({ move: a.move, arrows }); arrows = 0; } } }
      out.push({ way, base, last: base === 'W' ? 'Y' : table(base).back.Y, stage: s.stage, title: s.title, sequence: (s.sequence || []).join(' '), at: s.at, say, moves, cyan, whole: s.acts.filter(a => /^[xyz]/.test(a.move || '')).map(a => { const p = a.arrows && drawn(a.arrows)[0].pts; return [a.move, p && p[0], p && p[p.length - 1]]; }), up: s.after.colours.U22, down: s.after.colours.D22, before: s.before.map(m => [m.at, m.colour]), after: s.marks.map(m => [m.at, m.colour]) });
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
  await p.setInputFiles('#files', photos); await p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 6 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), null, { timeout: 60000 }); await p.waitForTimeout(400);
  return p.evaluate(() => { const at = ['photos', 'which', 'check'].map(x => document.getElementById(x)).find(x => x && !x.hidden) || document.querySelector('main'); return { screen: at.id, text: at.innerText.replace(/\s+/g, ' '), says: [...document.querySelectorAll('[role=alert]')].map(x => x.offsetParent ? x.textContent : '').join(' ').trim(), start: at.id === 'check' && !document.getElementById('yes').disabled }; });
}
/** The page's address without the cube. */
const LIVE_OR = p => (p.first = p.first || p.url().split(/[?#]/)[0]);
const TESTS = {
  1: { says: 'say the role of a layer first, then its colour', test: async ({ steps }) => {      // "the first layer, the white one", "the last layer, the yellow one": in both ways, for every start colour, and it is true
    const wrong = [], all = await steps(), missing = [];
    for (const s of all) for (const t of s.say) {
      if (/\b(top|bottom) layers?\b(?!,? (of|on|looks?))/i.test(t) && !/\b(first|last|second) layer/i.test(t)) wrong.push(`${t} (no role)`);
      for (const c of Object.keys(NAMES)) {
        if (new RegExp(`\\b(whole )?${NAMES[c]} layer`, 'i').test(t)) wrong.push(`${t} (the colour first)`);
        const role = t.match(new RegExp(`\\b(first|last) layer, the ${NAMES[c]} one`, 'i')); if (role && s[role[1].toLowerCase() === 'first' ? 'base' : 'last'] !== c) wrong.push(`${t} (not its colour)`);
      }
    }
    for (const way of ['beginner', 'advanced']) for (const role of ['first', 'last']) if (!all.some(s => s.way === way && s.say.some(t => new RegExp(`\\b${role} layer, the \\w+ one`, 'i').test(t)))) missing.push(`${way}: never "the ${role} layer, the ... one"`);
    return [!wrong.length && !missing.length, wrong.length || missing.length ? [...missing, wrong.length ? `still said: ${few(wrong)}` : ''].filter(Boolean).join('; ') : 'the role is said first, then the colour, in both ways, and it is true'];
  } },
  2: { says: 'arrows also for moves that only set up', test: async ({ steps }) => {      // every turn that only sets up has an arrow before it: steps 2 to 4
    const no = {}, all = {};
    for (const s of await steps()) {
      const part = s.sequence.split(' ').length === 1 && s.moves.length === 1 ? s.moves[0] : null; if (!part || !/^[UD]/.test(part.move)) continue;
      if (!['corners', 'middle', 'up', 'sides'].includes(s.stage)) continue;
      all[s.stage] = (all[s.stage] || 0) + 1; if (!part.arrows) no[s.stage] = (no[s.stage] || 0) + 1;
    }
    const name = { corners: 'step 2', middle: 'step 3', up: 'step 4, yellow cross', sides: 'step 4, side colours' }, l = Object.keys(name).map(k => `${name[k]}: ${(all[k] || 0) - (no[k] || 0)} of ${all[k] || 0}`);
    return [Object.keys(all).length === 4 && !Object.keys(no).length, `set-up turns with an arrow: ${l.join(', ')}`];
  } },
  3: { says: 'highlight the pieces that change places', test: async ({ steps }) => {      // the pieces that change places have their outline from the first turn to the last
    const count = { places: [0, 0], swap: [0, 0] }, turns = {};      // and an arrow shows what the turn is for: not any face that moves, but the one that must come to the front (Boaz, 2026-12-25: y' went from the front to the right)
    for (const s of await steps()) for (const [m, from, to] of s.whole) { const t = turns[m] = turns[m] || [0, 0], front = to && Math.abs(to[0]) < .4 && to[2] > 1.4, right = { y: () => front && from[0] > .7, "y'": () => front && from[0] < -.7, y2: () => front, x2: () => to && to[1] > 1.4 }[m]; t[1]++; if (right && right()) t[0]++; }
    for (const s of await steps()) {
      const kind = s.stage === 'places' && s.sequence === CYCLE ? 'places' : s.stage === 'sides' && s.sequence === SWAP ? 'swap' : null; if (!kind || !s.moves.length) continue;
      const need = kind === 'places' ? 3 : 2, len = kind === 'places' ? 3 : 2, good = l => { const o = l.filter(m => m[1] === 'orange' && m[0].length === len); return new Set(o.map(m => m[0])).size === need && l.every(m => m[1] === 'cyan' || o.includes(m)); };
      count[kind][1]++; if (good(s.after) && (!s.at || good(s.before))) count[kind][0]++;
    }
    return [count.places[1] > 0 && count.swap[1] > 0 && Object.keys(turns).length > 1 && [...Object.values(count), ...Object.values(turns)].every(([a, b]) => a === b), `all moving pieces have their outline: step 5 in ${count.places.join(' of ')} screens, the swap in ${count.swap.join(' of ')}; the arrow of a whole-cube turn goes to the front (x2: to the top) from the side that comes there: ${Object.entries(turns).map(([m, v]) => `${m} ${v.join(' of ')}`).join(', ')}`];
  } },
  4: { says: 'switch the language while solving', test: async ({ page }) => {      // in the middle of a step: Hebrew and back, the same cube at the same step
    const p = await page(); await ready(p, 5); for (let k = 0; k < 4; k++) await next(p);      // a new phone at the normal address: a hidden button is not live
    const button = p.getByRole('button', { name: /^(עברית|English)$/ }), where = () => p.evaluate(() => { const k = JSON.parse(localStorage.getItem('beginner-3x3')); return k.at + ' ' + location.hash; }), hebrew = () => p.evaluate(() => /[א-ת]/.test(document.getElementById('subtitle').textContent + document.getElementById('where').textContent));
    if (!(await button.first().isVisible().catch(() => false))) return [false, 'no language button while guiding'];
    const spot = await button.first().boundingBox(), high = p.viewportSize().height; if (spot.y < 0 || spot.y + spot.height > high) return [false, `the language button is off the screen: ${Math.round(spot.y)} px down, the screen has ${high}`];
    const was = await where(), lang = await hebrew(); await button.first().click(); await p.waitForTimeout(600); const there = await hebrew(), same = await where() === was && await p.locator('#guide').isVisible();
    await button.first().click(); await p.waitForTimeout(600); const back = await hebrew() === lang && await where() === was;
    return [there !== lang && same && back && !p.errors.length, `the language changes: ${there !== lang}, the same cube and step: ${same}, and back: ${back} ${p.errors.join(' ')}`];
  } },
  5: { says: 'show My cubes even if the list is empty', test: async ({ page }) => {      // the first time ever: the button is there, and it leads to a screen that says something
    const p = await page(); if (!(await p.locator('#mine').isVisible())) return [false, 'the first time there is no button "My cubes"'];
    await p.click('#mine'); await p.waitForSelector('#library:not([hidden])', { timeout: 8000 }).catch(() => 0); await p.waitForTimeout(200); const there = await p.locator('#library').isVisible(), rows = await p.locator('#mineList .pick').count(), text = there ? (await p.locator('#library').innerText()).replace(/\s+/g, ' ') : '', empty = /no cubes?|empty|nothing|yet/i.test(text);
    if (there) await p.click('#mineBack'); const back = await p.locator('#photos').isVisible();
    return [there && !rows && empty && back && !p.errors.length, there ? `opens, and says: "${text.slice(0, 160)}"${empty ? '' : ' (nothing tells that there are no cubes yet)'}` : 'the button does nothing'];
  } },
  6: { says: 'stickers in wrong places: detect and announce', test: async ({ page }) => {      // moved stickers are announced, and never a false cube; a good cube opens as always
    const some = { 'two stickers': [['F12', 'L23']], 'four stickers': [['F12', 'L23'], ['U13', 'B32']], 'six stickers': [['F12', 'L23'], ['U13', 'B32'], ['R11', 'D12']] }, told = [];
    const good = await page(), g = await shown(good, await photosOf(good, await facesOf(good, 5))); if (!g.start || /sticker/i.test(g.text)) return [false, `a good cube doesn't open: ${g.screen}: ${g.says}`];
    for (const [name, swap] of Object.entries(some)) { const p = await page(), s = await shown(p, await photosOf(p, await facesOf(p, 5, swap))); const said = /sticker/i.test(s.text); told.push([name, said && (!s.start || swap.length === 1), s.start && !(said && swap.length === 1) ? `a false cube is offered, with "Yes, start". ${s.says}` : s.says]); /* two alone may also be a bad photo: then the page may ask */ }
    return [told.every(t => t[1]), told.map(([n, is, t]) => `${n} moved: ${is ? 'announced' : 'not announced'}: "${t.slice(0, 110)}"`).join('; ')];
  } },
  7: { says: 'no camera on Android, only the gallery', test: async ({ page }) => {      // Android opens the camera only for a button of its own (capture); the gallery must stay
    const p = await page(), look = await p.evaluate(() => [...document.querySelectorAll('#photos input[type=file]')].map(e => { const l = e.closest('label') || document.querySelector(`label[for="${e.id}"]`) || document.body, r = l.getBoundingClientRect(); return { camera: e.hasAttribute('capture'), seen: r.width > 40 && r.height > 30 && l !== document.body, text: l.innerText.trim() }; }));
    const camera = look.find(x => x.camera), gallery = look.find(x => !x.camera); if (!camera || !camera.seen) return [false, `no button for the camera (${look.map(x => `"${x.text}": the gallery`).join(', ')})`];
    const shots = await photosOf(p, await facesOf(p, 5)); for (const [k, s] of shots.entries()) { await p.setInputFiles('#photos input[type=file][capture]', s); await p.waitForFunction(k => document.querySelectorAll('#thumbs button').length === k && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), k + 1, { timeout: 30000 }); await p.waitForTimeout(300); }
    const on = await p.locator('#check').isVisible(); return [!!gallery && gallery.seen && on && !p.errors.length, `"${camera.text}" opens the camera, six photos one by one ${on ? 'give the cube' : "don't give the cube"}${gallery ? '' : ', but the gallery is gone'}`];
  } },
  8: { says: 'voice off as an icon at the top', test: async ({ page }) => {      // while guiding: a button for the voice at the top, big enough; it works at once and the step stays
    const p = await page(); await ready(p, 5); await next(p); const kept = () => p.evaluate(() => { const k = JSON.parse(localStorage.getItem('beginner-3x3')); return [k.at, k.sound]; });
    const find = click => p.evaluate(click => { const l = [...document.querySelectorAll('#guide button, #guide a, header button')].map(e => ({ e, r: e.getBoundingClientRect(), name: `${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`.trim() })).filter(x => /voice|sound|mute/i.test(x.name) && x.r.width > 0).sort((a, b) => a.r.top - b.r.top)[0]; if (!l) return null; if (click) l.e.click(); return { top: Math.round(l.r.top + scrollY), size: Math.round(Math.min(l.r.width, l.r.height)), name: l.name }; }, click);
    const b = await find(false); if (!b || b.top > 110) return [false, b ? `the button "${b.name}" is ${b.top} px from the top, below the cube` : 'no button for the voice'];
    const was = await kept(); await find(true); await p.waitForTimeout(300); const off = await kept(), name = (await find(false)).name; await find(true); await p.waitForTimeout(300); const on = await kept();
    return [b.size >= 32 && was[1] && !off[1] && on[1] && off[0] === was[0] && on[0] === was[0] && name !== b.name && !p.errors.length, `${b.top} px from the top, ${b.size} px big; off and on: ${was[1]}, ${off[1]}, ${on[1]}; its name changes: ${name !== b.name}`];
  } },
  9: { says: 'the cyan outline does not travel', test: async ({ steps }) => {      // steps 2 and 3: when a turn takes the cyan place away, its outline goes along, as the orange one does, and comes back with it (in step 1 it goes with the top)
    const n = {}; for (const s of await steps()) if (s.cyan[1] && ['corners', 'middle'].includes(s.stage)) { const k = n[s.stage] = n[s.stage] || [0, 0]; k[0] += s.cyan[0]; k[1] += s.cyan[1]; }
    return [Object.keys(n).length > 1 && Object.values(n).every(([a, b]) => a === b), 'the cyan outline is where its place is while the layers turn: ' + Object.entries(n).map(([k, v]) => `${k} ${v.join(' of ')}`).join(', ')];
  } },
  10: { says: 'a corner stuck on top always goes to the front right first', test: async ({ steps }) => {      // Beginner, step 2: only R' D' R takes a corner down, and nothing is turned on the back or the left
    const out = {}, OUT = ["R' D' R", "F' D' F", "B' D' B", "B D' B'"]; let turns = 0, back = 0;
    for (const s of await steps()) if (s.way === 'beginner' && s.stage === 'corners') {
      for (const { move } of s.moves) if (!/^[xyz]/.test(move)) { turns++; if (/^[BL]/.test(move)) back++; }
      const q = s.sequence.split(' ').filter(m => !/^[xyz]/.test(m)).join(' '); if (OUT.includes(q) && !(s.at > 0)) out[q] = (out[q] || 0) + 1;
    }
    return [out[OUT[0]] > 0 && Object.keys(out).length === 1 && !back, `corners taken down: ${Object.entries(out).map(([q, n]) => `${q} ${n} times`).join(', ')}; turns of the back or the left: ${back} of ${turns}`];
  } },
  88: { says: 'white cross without back moves in Beginner', test: async ({ steps }) => {      // step 1: nothing is turned on the back; the edge that needed U2 B U2 is still there in Advanced, or the test shows nothing
    const back = { beginner: 0, advanced: 0 }, turns = { beginner: 0, advanced: 0 }, seen = {};
    for (const s of await steps()) if (s.stage === 'cross') for (const { move } of s.moves) if (!/^[xyz]/.test(move)) { turns[s.way]++; if (/^B/.test(move)) { back[s.way]++; seen[`${s.way} ${s.sequence}`] = (seen[`${s.way} ${s.sequence}`] || 0) + 1; } }
    return [turns.beginner > 0 && !back.beginner && back.advanced > 0, `turns of the back in step 1: Beginner ${back.beginner} of ${turns.beginner}, Advanced ${back.advanced} of ${turns.advanced}${back.beginner ? '; ' + Object.entries(seen).filter(([k]) => k.startsWith('beg')).map(([k, n]) => `${k}: ${n} times`).join(', ') : ''}`];
  } },
  91: { says: 'a short text that says the app is safe', test: async ({ page }) => {      // on the first screen, in both languages, with a link to the code; it doesn't push the ways to start away; and it is true: nothing is sent while photos are read
    const wrong = [], EN = 'Free, nothing to install, no sign-up. Your photos stay on your phone. This is a plain web page on GitHub, and everyone can read its code.', CODE = /^https:\/\/github\.com\/boaznahum\/cubes-solutions\/tree\/main\/apps\/beginner-3x3\/?$/;
    const look = p => p.evaluate(() => { const a = [...document.querySelectorAll('a[href*="github.com"]')].find(e => e.getBoundingClientRect().height > 0), b = a && a.closest('p,div,footer'), ways = document.getElementById('ways').getBoundingClientRect(), r = b && b.getBoundingClientRect(); return { href: a && a.href, link: a && a.textContent.trim(), text: b ? b.textContent.replace(/\s+/g, ' ').trim() : '', below: r && r.top >= ways.bottom - 1, ways: ways.top >= 0 && ways.bottom <= innerHeight, cut: r && (r.left < -1 || r.right > innerWidth + 1) }; });
    for (const [w, h, he] of [[320, 568, 0], [320, 568, 1], [390, 664, 0], [390, 664, 1]]) { const p = await page('', { ...devices['iPhone 13'], viewport: { width: w, height: h }, deviceScaleFactor: 1 }), at = `${w}${he ? ' Hebrew' : ''}: `; if (he) { await p.click('#lang'); await p.waitForTimeout(400); } const x = await look(p);
      if (!x.href) { wrong.push(at + 'no link to the code on the first screen'); continue; } if (!CODE.test(x.href)) wrong.push(at + 'the link goes to ' + x.href); if (he ? !/[\u05d0-\u05ea]/.test(x.text) || x.text.length < 60 || /[A-Za-z]{3,}/.test(x.text.replace(/GitHub/g, '')) : x.text !== EN) wrong.push(`${at}it says "${x.text}"`); if (!x.below) wrong.push(at + 'it stands above the ways to start'); if (!x.ways) wrong.push(at + 'the ways to start are off the screen'); if (x.cut) wrong.push(at + 'it is cut'); }
    const p = await page(), sent = [], own = new URL(p.url()).host; p.on('request', r => { const u = new URL(r.url()); if (/^http/.test(u.protocol) && (u.host !== own || r.method() !== 'GET' || r.postData())) sent.push(`${r.method()} ${u.host}`); });
    const seen = await shown(p, await photosOf(p, await facesOf(p, 5))); if (!seen.start) wrong.push(`a good cube doesn't open: ${seen.says}`); if (sent.length) wrong.push('not true, something is sent: ' + sent[0]);
    return [!wrong.length, wrong.slice(0, 4).join('; ') || 'the text and the link to the code are on the first screen in both languages, below the ways to start; nothing is sent while six photos are read'];
  } },
  98: { says: 'a version number at the top, a new one with every push', test: async ({ page }) => {      // x.y, small and gray, near the top, the same as in src/version.js: on four screens of the app, three phones, both languages; it lies over nothing; and the app's files don't change without a higher number
    const bad = [], said = new Set(); let file = '';
    await Promise.all([[390, 664, 0], [320, 568, 0], [320, 568, 1], [844, 390, 0]].map(async ([width, height, he]) => { const p = await page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 1 }); if (he) { await p.click('#lang'); await p.waitForTimeout(400); }
      file = await p.evaluate(async () => { const r = await fetch('src/version.js', { cache: 'no-store' }); return r.ok ? (/VERSION\s*=\s*['"]([^'"]*)['"]/.exec(await r.text()) || [])[1] || '' : ''; });
      const look = async where => { const at = `${width}x${height}${he ? ' Hebrew' : ''}, ${where}: `, v = await p.evaluate(() => { const e = document.getElementById('version'); if (!e) return null; const r = e.getBoundingClientRect(), s = getComputedStyle(e), c = s.color.match(/[\d.]+/g).slice(0, 3).map(Number);
          const over = [...document.querySelectorAll('button, a, label, h1, h2, canvas, #subtitle')].filter(x => x !== e && !x.contains(e) && !e.contains(x)).find(x => { let q = x.getBoundingClientRect(); if (x.matches('a, .link') && x.textContent.trim()) { const word = document.createRange(); word.selectNodeContents(x); q = word.getBoundingClientRect(); }      /* a link: its word; its tap area is higher, and a tap goes through the number */
            return q.width && q.height && Math.min(q.right, r.right) - Math.max(q.left, r.left) > 1 && Math.min(q.bottom, r.bottom) - Math.max(q.top, r.top) > 1; });
          return { t: e.textContent.trim(), top: r.top + scrollY, shown: r.height > 0 && r.width > 0 && s.visibility !== 'hidden' && +s.opacity > .2, cut: r.left < -1 || r.right > innerWidth + 1, size: parseFloat(s.fontSize), gray: Math.max(...c) - Math.min(...c) < 40, over: over && (over.id || over.tagName), takes: document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2) === e, wide: document.documentElement.scrollWidth > innerWidth + 1 }; });
        if (!v || !v.shown) return bad.push(at + 'no version number'); said.add(v.t.replace(/[^\d.]/g, '')); if (!/^\D*\d+\.\d+$/.test(v.t)) bad.push(`${at}"${v.t}" is not x.y`); if (v.top > 120) bad.push(`${at}not at the top (${Math.round(v.top)} px)`);
        if (v.size > 14) bad.push(`${at}not small (${v.size} px)`); if (!v.gray) bad.push(at + 'not gray'); if (v.over) bad.push(`${at}it lies over ${v.over}`); if (v.takes) bad.push(at + 'it takes the tap of what is under it'); if (v.cut) bad.push(at + 'it is cut'); if (v.wide) bad.push(at + 'the page is too wide'); };
      await look('first screen'); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await look('My cubes'); await p.click('#mineBack'); await ready(p, 5); await look('guiding'); await p.click('#lostBtn'); await p.waitForSelector('#lost:not([hidden])'); await look("I'm lost"); }));
    if (!file) bad.unshift('no src/version.js'); else if ([...said].join() !== file) bad.push(`the page says ${[...said].join(', ') || 'nothing'}, the file ${file}`);
    // since the last version that the QA tested: when the app's files are not the same, the number is higher
    const git = (...a) => { try { return execFileSync('git', a, { cwd: __dirname, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim(); } catch { return ''; } }, was = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, 'qa_last.json'), 'utf8')).main, old = (/VERSION\s*=\s*['"]([^'"]*)/.exec(git('show', `${was}:apps/beginner-3x3/src/version.js`)) || [])[1];
    const changed = git('diff', '--name-only', was, 'HEAD', '--', '../index.html', '../app.css', '../cubes.json', '../src', '../voice'), [a, b] = [file, old || '0.0'].map(v => v.split('.').map(Number)); if (file && old && changed && !(a[0] > b[0] || a[0] === b[0] && a[1] > b[1])) bad.push(`the app changed since version ${old}, but the number is ${file}`);
    return [!bad.length, bad.slice(0, 5).join('; ') || `the version ${file} is at the top, small and gray, on four screens, three phones and in Hebrew`];
  } },
  95: { says: 'voice off, the text rolls by itself, and the pace can be set', test: async ({ page }) => {      // the sentences come from below in a fixed place, nothing else moves, Next and ">>" work at any moment, slow / normal / fast only without voice, kept for the next visit
    const wrong = [], state = p => p.evaluate(() => { const $ = id => document.getElementById(id), top = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round).join(' '); }, box = $('rolled'), r = box && box.getBoundingClientRect(), pace = $('pace');
      const lines = box ? [...box.querySelectorAll('*')].filter(e => !e.children.length && e.textContent.trim()).map(e => ({ t: e.textContent.trim(), y: e.getBoundingClientRect(), now: e.id === 'subtitle' || !!e.closest('#subtitle') })).filter(l => l.y.bottom > r.top + 4 && l.y.top < r.bottom - 4).map(l => ({ t: l.t, y: l.y.top, now: l.now })) : [];
      return { at: JSON.parse(localStorage['beginner-3x3']).at, now: $('subtitle').textContent.trim(), lines, place: [box && top(box), top(document.querySelector('#guide canvas')), top($('bar')), scrollY].join(' | '), next: !$('next').disabled, fast: !$('fast').disabled, pace: !!pace && pace.getBoundingClientRect().height > 0, on: pace && [...pace.querySelectorAll('[aria-pressed=true]')].map(b => b.dataset.pace).join(), seen: $('next').getBoundingClientRect().bottom <= innerHeight + 1 }; });
    const views = [[390, 664, 0], [320, 568, 0], [320, 568, 1], [844, 390, 0]], silent = async (w, h, he) => { const p = await page('', { ...devices['iPhone 13'], viewport: { width: w, height: h }, deviceScaleFactor: 1 }); if (he) { await p.click('#lang'); await p.waitForTimeout(400); } await ready(p, 5); await p.waitForTimeout(300); return p; };
    await Promise.all(views.map(async ([w, h, he], i) => { const p = await silent(w, h, he), at = `${w}x${h}${he ? ' Hebrew' : ''}: `; if (!i && (await state(p)).pace) wrong.push(at + 'the pace is there with the voice on'); await p.click('#sound'); await p.waitForTimeout(300); const first = await state(p), said = new Set(); let two = 0, grey = 0, moved = '', order = 0;
      if (!first.pace) wrong.push(at + 'no slow, normal, fast with the voice off'); else if (first.on !== 'normal') wrong.push(`${at}the pace begins with "${first.on}"`); if (!first.seen) wrong.push(at + 'the buttons are not on the screen');
      for (let k = 0; k < 70; k++) { const x = await state(p); if (x.at !== first.at) break; said.add(x.now); if (x.lines.length > 1) { two++; const n = x.lines.find(l => l.now); if (n && x.lines.some(l => l !== n && l.y > n.y + 2)) order++; } if (!x.next || !x.fast) grey++; if (x.place !== first.place) moved = `${first.place} then ${x.place}`; await p.waitForTimeout(100); }
      if (!two) wrong.push(at + 'never two sentences at the same time'); if (order > 3) wrong.push(at + 'the newest sentence is not at the bottom'); if (grey > 2) wrong.push(`${at}Next or ">>" is grey ${grey} times of 70 with the voice off`); if (moved) wrong.push(`${at}something moves: ${moved}`); if (said.size < 3) wrong.push(`${at}only ${said.size} sentences in 7 s`); }));
    const p = await silent(390, 664, 0); await p.click('#sound'); await p.waitForTimeout(700); const was = (await state(p)).at; await p.click('#next', { timeout: 2000 }).catch(() => 0); await p.waitForTimeout(500); if ((await state(p)).at === was) wrong.push('Next in the middle of the text does nothing');
    const took = {}; if ((await state(p)).pace) { await Promise.all(['slow', 'normal', 'fast'].map(async kind => { const q = await silent(390, 664, 0); await q.click('#sound'); await q.click(`#pace [data-pace=${kind}]`); await q.click('#first', { timeout: 200 }).catch(() => 0) /* grey on the first page */; const t0 = Date.now(), seen = new Set(); while (seen.size < 4 && Date.now() - t0 < 25000) { seen.add((await state(q)).now); await q.waitForTimeout(50); } took[kind] = Date.now() - t0;
      if (kind === 'slow') { await q.reload(); await q.waitForTimeout(1500); const x = await state(q); if (x.on !== 'slow') wrong.push('the pace is not kept for the next visit'); } })); if (!(took.slow > took.normal * 1.15 && took.normal > took.fast * 1.15)) wrong.push('slow, normal and fast are not different: ' + JSON.stringify(took)); }
    return [!wrong.length, wrong.slice(0, 5).join('; ') || `voice off: the text rolls in its place on four screens, nothing else moves, Next and ">>" always work; three more sentences take ${['slow', 'normal', 'fast'].map(k => `${k} ${(took[k] / 1000).toFixed(1)} s`).join(', ')}; the pace is kept`];
  } },
  21: { says: 'voice off while the clips still load', test: async ({ page }) => {      // a slow connection: the list of the clips never comes; off ends the waiting, and the step goes on with the subtitles
    const p = await page(), text = () => p.textContent('#subtitle'), waits = t => /voice is loading/.test(t); await p.route('**/voice/**/*.json', () => {}); await p.route('**/voice/index.json*', () => {}); await p.reload(); await p.waitForTimeout(1000);
    await ready(p, 5); await p.waitForFunction(() => /voice is loading/.test(document.getElementById('subtitle').textContent), null, { timeout: 5000 }); await p.click('#sound'); await p.waitForTimeout(1500); const after = await text();
    const more = await p.waitForFunction(t => document.getElementById('subtitle').textContent !== t, after, { timeout: 8000 }).then(text, () => after);
    return [!waits(after) && !waits(more) && more !== after && !p.errors.length, `the voice is turned off while it loads: the page says "${after}"${more === after ? ' and stays there' : `, then "${more}"`}`];
  } },
  29: { says: 'a button straight to the next step', test: async ({ page }) => {      // from the middle of a step, also while it speaks: the start of the next of the six steps, to the solved cube
    const p = await page(); await ready(p, 5); await next(p); await next(p); const step = () => p.evaluate(() => +(/(\d) of 6/.exec(document.getElementById('where').textContent) || [])[1] || 0), kept = () => p.evaluate(() => JSON.parse(localStorage.getItem('beginner-3x3')).at);
    const tap = () => p.evaluate(() => { const b = [...document.querySelectorAll('#guide button, #tools button')].find(e => e.id !== 'next' && e.getBoundingClientRect().width > 0 && !e.disabled && /next step|skip|\bstep \d/i.test(`${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`) && !/back|previous|start of/i.test(`${e.getAttribute('aria-label') || ''} ${e.title || ''}`)); if (b) b.click(); return !!b; });
    const way = [await step()]; for (let k = 0; k < 8 && await tap(); k++) { await p.waitForTimeout(250); const now = await step(); if (now && now <= way[way.length - 1]) return [false, `from step ${way[way.length - 1]} it goes to step ${now}`]; if (!now) break; way.push(now); if (k === 0) { const was = await kept(); await p.click('#back'); await p.waitForTimeout(250); const before = await step(); await next(p); if (before >= now || await kept() !== was) return [false, `it goes to the middle of step ${now}, not to its start`]; } }
    if (way.length < 2) return [false, 'no button to the next step'];
    const far = []; for (const [w, h] of [[390, 664], [360, 640], [320, 568]]) {      /* Boaz: "hidden at the top": beside Next, or just above it, big enough, on every phone; and only one such button */
      const q = await page(); await q.setViewportSize({ width: w, height: h }); await ready(q, 5); await next(q); const r = await q.evaluate(() => { const l = [...document.querySelectorAll('#guide button, #tools button')].filter(e => e.id !== 'next' && e.getBoundingClientRect().width > 0 && /next step|skip|\bstep \d/i.test(`${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`) && !/back|previous|start of/i.test(`${e.getAttribute('aria-label') || ''} ${e.title || ''}`)), n = document.getElementById('fast').getBoundingClientRect() /* >> stands between Next and it (issue 83) */, b = l[0].getBoundingClientRect(); return { many: l.length, gap: Math.round(Math.max(b.left - n.right, n.left - b.right, b.top - n.bottom, n.top - b.bottom)), size: Math.round(Math.min(b.width, b.height)), seen: b.right <= innerWidth && b.bottom <= innerHeight && b.top >= 0 && n.right <= innerWidth }; });
      if (r.many !== 1 || r.gap > 24 || r.size < 40 || !r.seen) far.push(`${w} px wide: ${r.many} button${r.many > 1 ? 's' : ''}, ${r.gap} px from >>, ${r.size} px big${r.seen ? '' : ', not on the screen'}`); }
    if (far.length) return [false, `the button is not beside >>: ${far.join('; ')}`]; const end = await p.evaluate(() => document.getElementById('next').disabled);
    return [way[way.length - 1] === 6 && way.every((n, i) => !i || n > way[i - 1]) && end && !p.errors.length, `the steps it goes to: ${way.join(', ')}, then ${end ? 'the end' : 'not the end'}`];
  } },
  34: { says: 'fast play sequences', test: async () => [true, 'replaced by issue 83'] },
  36: { says: 'a button to the start of the step, then to the previous step', test: async ({ page }) => {      // as in a music player: the start of this step; again within 2 seconds, or at the start already: the step before. All six buttons in one row, big enough
    const p = await page(); await ready(p, 5); const wait = ms => p.waitForTimeout(ms), state = () => p.evaluate(() => ({ step: +(/(\d) of 6/.exec(document.getElementById('where').textContent) || [])[1] || 0, at: JSON.parse(localStorage.getItem('beginner-3x3')).at, says: document.getElementById('guide').innerText.includes('Your cube must look like this now.') }));
    const press = back => p.evaluate(back => { const b = [...document.querySelectorAll('#bar button')].find(e => { const t = `${e.getAttribute('aria-label') || ''} ${e.title}`, old = /back|previous|start of/i.test(t); return !/^(back|next|pause|fast)$/.test(e.id) && e.getBoundingClientRect().width > 0 && !e.disabled && (back ? old && /step/i.test(t) : !old && /step|solved cube/i.test(t)); }); if (b) b.click(); return !!b; }, back);
    const inside = async () => { await next(p); await next(p); await wait(2300); }, start = {}, way = []; if (await press(true)) return [false, 'at the very start the button is not off'];
    let s = await state(); for (let k = 0; s.step !== 1 && k < 9; k++) { await next(p); s = await state(); } start[1] = s.at; for (let n = 1; n < 4; n++) { await press(false); await wait(200); s = await state(); start[s.step] = s.at; }
    const to = async (step, why) => { const was = await state(); if (!(await press(true))) return way.length ? `${why}: the button is off` : 'no button to the start of the step'; await wait(200); const now = await state(); way.push(now.step); if ((now.step || 1) !== step) /* the words before step 1 are its start too */ return `${why}: from step ${was.step} it goes to step ${now.step}, not ${step}`; if (step > 1 ? now.at !== start[step] : now.at > start[1]) return `${why}: not at the start of step ${step}`; return now.says || !now.at ? '' : `${why}: the page does not say how the cube must look now`; };
    const hold = () => p.evaluate(() => { const b = document.getElementById('pause'); if (/^Pause/.test(b.getAttribute('aria-label') || b.textContent)) b.click(); });
    await inside(); let bad = await to(4, 'in the middle of step 4') || await to(3, 'pressed again at once'); if (!bad) { await inside(); bad = await to(3, 'in the middle of step 3'); } if (!bad) { await hold(); await wait(2300); bad = await to(2, 'later, at the start of step 3'); } if (!bad) bad = await to(1, 'pressed again at once'); if (!bad) { await inside(); bad = await to(1, 'in the middle of step 1'); }
    if (bad) return [false, bad]; const wrong = [];
    await Promise.all([[0], [3], [2, 'Y', 4, 8, 6, 3], [3, 'Y', 4, 6, 6, 1], [1, 'Y', 4, 3, 3, 9]].map(async ([n, other, a = 5, b = 4, c = 6, d = 5]) => {      /* Boaz: "it jump to other cube": after a change between the two ways the steps begin anew; the button goes to the start of this step, not of the same number long before */
      const q = await page(); await ready(q, n);
      if (other) { const t = (await q.evaluate(() => location.hash)).replace(/[WYBRGO]{54}/, l => l.replace(/[WYBG]/g, c => ({ W: 'Y', Y: 'W', B: 'G', G: 'B' })[c])), u = q.url().split(/[?#]/)[0]; await q.goto('about:blank'); await q.goto(u + t); await q.waitForSelector('#guide:not([hidden])'); }      // the yellow layer is done, not the white one
      for (const [k, way] of [[a, 'advanced'], [b, 'beginner'], [c, 'advanced'], [d]]) { for (let i = 0; i < k && await q.locator('#skip').isEnabled(); i++) await next(q); if (way) { await q.click(`[data-way=${way}]`); await q.waitForTimeout(100); } }
      const all = await q.evaluate(() => { const at = () => JSON.parse(localStorage.getItem('beginner-3x3')).at, l = [], b = document.getElementById('back'); for (let k = at(); ; k--) { l[k] = +(/(\d) of 6/.exec(document.getElementById('where').textContent) || [])[1] || 0; if (!k) return l; b.click(); } }), last = all.length - 1;
      const start = k => { while (k && all[k - 1] === all[k]) k--; return k; }; for (let k = 0; k < last; k++) await next(q);
      for (let i = 0, now = last; now && i < 14; i++) {      /* all the way back; first words in the middle of the way (step 0 here) are a start too */
        const want = i || start(now) === now ? start(now - 1) : start(now); await q.waitForTimeout(i ? 120 : 2200);
        const x = await q.evaluate(() => { const b = [...document.querySelectorAll('#bar button')].find(e => !/^(back|next|pause|fast|skip)$/.test(e.id) && !e.disabled); if (b) b.click(); return JSON.parse(localStorage.getItem('beginner-3x3')).at; });
        if (x !== want) { wrong.push(`cube ${n}${other ? ', yellow first' : ''}, after changes between the two ways: from screen ${now} (step ${all[now]}) to screen ${x} (step ${all[x]}), and it should be ${want} (step ${all[want]})`); break; } now = x;
      }
    })); if (wrong.length) return [false, wrong.slice(0, 3).join('; ')];
    for (const [w, h] of [[390, 664], [360, 640], [320, 568]]) for (const he of [false, true]) {
      const q = await page(); await q.setViewportSize({ width: w, height: h }); if (he) { await q.click('#lang'); await q.waitForTimeout(300); } await ready(q, 5); await next(q);
      const r = await q.evaluate(() => { const l = [...document.querySelectorAll('#bar button')].map(e => e.getBoundingClientRect()).filter(b => b.width > 0), top = Math.min(...l.map(b => b.top)); return { many: l.length, rows: l.some(b => b.top - top > 8), small: Math.round(Math.min(...l.map(b => Math.min(b.width, b.height)))), seen: l.every(b => b.left >= 0 && b.right <= innerWidth && b.bottom <= innerHeight), cut: [...document.querySelectorAll('#bar button')].some(e => e.scrollWidth > e.clientWidth + 1) }; });
      if (r.many !== 6 || r.rows || r.small < 40 || !r.seen || r.cut) wrong.push(`${w} px${he ? ', Hebrew' : ''}: ${r.many} buttons${r.rows ? ', not in one row' : ''}, the smallest ${r.small} px${r.seen ? '' : ', not all on the screen'}${r.cut ? ', a word is cut' : ''}`);
    }
    if (wrong.length) return [false, wrong.join('; ')];
    return [!p.errors.length, `the steps it goes to: ${way.join(', ')}; six buttons in one row on three phones, in both languages`];
  } },
  40: { says: 'all ways to start a cube in one row', test: async ({ page }) => {      // take a photo, add photos, scramble, a ready cube: one row, one look, on the screen without scrolling, also with photos there; and each still works
    const wrong = [], look = p => p.evaluate(() => {
      const find = { 'Take a photo': '#shot', 'Add photos': '#files', Scramble: '#scramble', 'Ready cube': '#choose' }, l = Object.entries(find).map(([name, q]) => { let e = document.querySelector(q); if (e && e.matches('input')) e = e.closest('label') || document.querySelector(`label[for="${e.id}"]`); return { name, e, r: e && e.getBoundingClientRect() }; });
      const none = l.filter(x => !x.e || !x.r.width).map(x => x.name); if (none.length) return { bad: `${none.join(', ')}: not there` }; const all = f => l.map(f), far = v => Math.max(...v) - Math.min(...v), style = e => { const c = getComputedStyle(e); return [c.backgroundColor, c.color, c.borderRadius, c.fontSize].join(); };
      const cut = l.filter(x => { const t = document.createRange(); t.selectNodeContents(x.e); return x.e.scrollWidth > x.e.clientWidth + 1 || x.e.scrollHeight > x.e.clientHeight + 1 || [...t.getClientRects()].some(b => b.width > 2 && (b.left < x.r.left - 1 || b.right > x.r.right + 1)); }).map(x => x.name);
      const bad = [far(all(x => x.r.top)) > 4 && 'not in one row', far(all(x => x.r.height)) > 3 && 'not equally high', far(all(x => x.r.width)) > 12 && 'not equally wide', new Set(all(x => style(x.e))).size > 1 && 'not the same look', Math.min(...all(x => x.r.height)) < 44 && 'too low for a finger', cut.length && `cut: ${cut.join(', ')}`, l.some(x => x.r.bottom + scrollY > innerHeight || x.r.left < 0 || x.r.right > innerWidth) && 'not on the screen without scrolling'].filter(Boolean).join(', ');
      return { bad, top: Math.round(l[0].r.top + scrollY) }; });
    await Promise.all([[390, 664], [360, 640], [320, 568]].flatMap(([w, h]) => [false, true].map(async he => {
      const p = await page(); await p.setViewportSize({ width: w, height: h }); if (he) { await p.click('#lang'); await p.waitForTimeout(300); } const r = await look(p), at = `${w} px${he ? ', Hebrew' : ''}`; if (r.bad) { wrong.push(`${at}: ${r.bad}`); return; }
      if (w === 390 && !he) { await p.setInputFiles('#files', (await photosOf(p, await facesOf(p, 5))).slice(0, 5)); await p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 5 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), null, { timeout: 60000 }); const now = await look(p); if (now.bad || Math.abs(now.top - r.top) > 8) wrong.push(`with five photos: ${now.bad || 'the row has moved'}`); }
      if (p.errors.length) wrong.push(p.errors[0]);
    })));
    if (wrong.length) return [false, wrong.sort().slice(0, 3).join('; ')];
    const p = await page(), seen = q => p.locator(q).isVisible(); await p.click('#scramble'); const mix = await seen('#mix'); await p.click('#mixBack'); await p.click('#choose'); await p.waitForSelector('#list button'); await p.click('#bankBack'); const [open] = await Promise.all([p.waitForEvent('filechooser', { timeout: 5000 }).catch(() => null), p.locator('label:has(#files)').click()]);
    return [mix && !!open && !p.errors.length, `one row, one look, on three phones, in both languages, also with five photos; ${mix && open ? 'each opens its page' : 'a button does not work'}`];
  } },
  43: { says: 'delete a cube in "My cubes" with a trash icon', test: async ({ page }) => {      // a trash in the row of every cube, with a name or without; it deletes this one and no other, also after a reload; the last one gone: the empty list
    const p = await page(), home = async (p, he) => { await p.click('#restart'); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.waitForTimeout(150); }, names = p => p.locator('#mineList .pick b').allTextContents();
    const two = async p => { await ready(p, 5); await home(p); await p.locator('#mineList .link').first().click(); await p.fill('.naming input', 'Mine'); await p.click('.naming .go'); await p.click('#mineBack'); await ready(p, 1); await home(p); };
    const look = p => p.evaluate(() => [...document.querySelectorAll('#mineList > *')].map(row => {
      const say = b => `${b.getAttribute('aria-label') || ''} ${b.title} ${b.textContent}`, b = [...row.querySelectorAll('button')].find(b => !b.matches('.pick') && /delete|remove|למחוק|מחיקה|מחק|להסיר/i.test(say(b))), name = row.querySelector('.pick b').textContent; if (!b) return `"${name}": no trash in its row`;
      const r = b.getBoundingClientRect(), c = row.querySelector('.pick').getBoundingClientRect(), mid = (r.top + r.bottom) / 2; return !b.querySelector('svg') && !b.textContent.includes('🗑') ? `"${name}": no icon` : Math.min(r.width, r.height) < 43.5 ? `"${name}": the trash is ${Math.round(Math.min(r.width, r.height))} px small` : mid < c.top || mid > c.bottom ? `"${name}": not in the same row` : r.left < 0 || r.right > innerWidth ? `"${name}": not on the screen` : ''; }).filter(Boolean));
    await two(p); if ((await names(p)).length !== 2) return [false, `two cubes, and the list shows ${await names(p)}`]; const wrong = await look(p); if (wrong.length) return [false, wrong.join('; ')];
    await Promise.all([false, true].map(async he => { const q = await page(); await q.setViewportSize({ width: 320, height: 568 }); await two(q); if (he) { await q.click('#mineBack'); await q.click('#lang'); await q.waitForTimeout(300); await q.click('#mine'); await q.waitForTimeout(300); } wrong.push(...(await look(q)).map(t => `320 px${he ? ', Hebrew' : ''}: ${t}`)); }));
    if (wrong.length) return [false, wrong.join('; ')];
    const away = async name => { const row = p.locator('#mineList > *').filter({ hasText: name }).first(); await row.evaluate(r => [...r.querySelectorAll('button')].find(b => !b.matches('.pick') && /delete|remove/i.test(`${b.getAttribute('aria-label') || ''} ${b.title} ${b.textContent}`)).click()); await p.waitForTimeout(200);
      const asked = await p.evaluate(() => { const b = [...document.querySelectorAll('#library button, dialog button')].find(b => b.getBoundingClientRect().width && /^(yes|delete it|delete$|remove it)/i.test(b.textContent.trim())); if (b) b.click(); return !!b; }); await p.waitForTimeout(250); return asked; };
    const asked = await away('Mine'); let now = await names(p); if (now.length !== 1 || /Mine/.test(now[0])) return [false, `"Mine" deleted, and the list shows: ${now.join(', ') || 'nothing'}`];
    await away(now[0]); now = await names(p); const none = () => p.locator('#mineNone').isVisible(); if (now.length || !(await none())) return [false, `both deleted, and the list shows: ${now.join(', ') || 'no words about the empty list'}`];
    await p.goto(p.url().split('#')[0]); await p.waitForFunction(() => document.getElementById('mine').onclick); await p.waitForTimeout(200); await p.click('#mine'); await p.waitForTimeout(300); now = await names(p); return [!now.length && await none() && !p.errors.length, now.length ? `opened again, and ${now.join(', ')} is back` : `a trash in the row of each cube, with a name or without${asked ? ', it asks once' : ''}; the empty list says so, also when opened again`];
  } },
  45: { says: 'the buttons are gone right after an update', test: async ({ page }) => {      // a phone that still has the old style file: asked for by its bare name it gets an old one; the buttons of the first screen are there all the same, light and dark
    const wrong = []; await Promise.all(['light', 'dark'].map(async colorScheme => {
      const p = await page('', { ...devices['iPhone 13'], colorScheme }); const url = LIVE_OR(p); let old = 0; await p.route(u => /\/app\.css$/.test(u.href), r => (/no-cache|no-store|max-age=0/.test(r.request().headers()['cache-control'] || '') ? r.continue() : (old++, r.fulfill({ contentType: 'text/css', body: 'button { min-height: 48px; }' })))); await p.goto('about:blank'); await p.goto(url); await p.waitForTimeout(2500);
      const bad = await p.evaluate(() => ['#shot', '#files', '#scramble', '#choose', '#mine'].filter(q => { let e = document.querySelector(q); if (e && e.matches('input')) e = e.closest('label'); const r = e && e.getBoundingClientRect(); return !r || r.width < 40 || r.height < 30 || r.height > 130 || r.bottom > innerHeight; }));
      if (bad.length) wrong.push(`${colorScheme}: with the style file of the version before, ${bad.join(', ')} ${bad.length > 1 ? 'are' : 'is'} not to be seen`); if (p.errors.length) wrong.push(p.errors[0]); }));
    return [!wrong.length, wrong.length ? wrong.join('; ') : 'an old style file is never used for the new page, light and dark'];
  } },
  46: { says: 'another cube deletes the last cube', test: async ({ page }) => {      // a scrambled cube, a ready one, one from an address: all of them stay in "My cubes"; the same cube again is not a second row
    const p = await page(), rows = async () => { await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.waitForTimeout(150); const n = await p.locator('#mineList .pick').count(); await p.click('#mineBack'); return n; }, home = () => p.click('#restart'), url = LIVE_OR(p);
    await p.click('#scramble'); await p.click('#mixGo'); await next(p); await next(p); await home(); const got = [await rows()]; await ready(p, 5); await next(p); await home(); got.push(await rows());
    const hash = await (async () => { const q = await page(); await ready(q, 1); await next(q); return q.evaluate(() => location.hash); })(); await p.goto('about:blank'); await p.goto(url + hash); await p.waitForSelector('#guide:not([hidden])'); await home(); got.push(await rows()); await ready(p, 5); await next(p); await home(); got.push(await rows());
    return [got.join() === '1,2,3,3' && !p.errors.length, `the cubes in the list after a scrambled one, a ready one, one from an address, and the ready one again: ${got.join(', ')}${got.join() === '1,2,3,3' ? '' : ', and it should be 1, 2, 3, 3'}`];
  } },
  51: { says: 'save a cube before it is started', test: async ({ page }) => {      // on "Is this your cube?": Save, a name, OK: marked as saved, and in "My cubes" without a start; Cancel changes nothing
    const p = await page(), url = LIVE_OR(p), photos = await photosOf(p, await facesOf(p, 5)), seen = await shown(p, photos); if (!seen.start) return [false, `a good cube doesn't open: ${seen.says}`];
    const row = q => q.evaluate(() => { const yes = document.getElementById('yes'), l = [...yes.parentElement.querySelectorAll('button')].filter(b => b.offsetParent), save = [...document.querySelectorAll('#check button')].find(b => b.offsetParent && !['yes', 'no'].includes(b.id) && /save|שמ/i.test(`${b.id} ${b.textContent} ${b.getAttribute('aria-label') || ''}`)); if (!save) return null; if (!save.id) save.id = 'the-save'; const box = l.map(b => b.getBoundingClientRect());
      return { id: save.id, same: l.includes(save) && Math.max(...box.map(b => b.top)) - Math.min(...box.map(b => b.top)) < 6, small: box.some(b => b.height < 44 || b.width < 44), cut: l.some(b => b.scrollWidth > b.clientWidth + 1) || box.some(b => b.left < 0 || b.right > innerWidth + 1), saved: /saved|✅|✓|נשמר/i.test(`${save.textContent} ${save.getAttribute('aria-label') || ''}`), on: !save.disabled, no: /^no\b/i.test(document.getElementById('no').textContent.trim()) }; });
    let r = await row(p); if (!r) return [false, 'no button "Save" on that page']; const wrong = []; if (r.saved) wrong.push('it says saved before it is'); if (r.no) wrong.push('the button back still begins with "No"');
    const field = p.locator('input:visible:not([type=file])').first(), name = async (text, ok) => { await p.click(`#${r.id}`); await field.waitFor({ timeout: 4000 }); const was = await field.inputValue(); if (text) await field.fill(text); await p.locator('button:visible').filter({ hasText: ok ? /^(ok|save)$/i : /^cancel$/i }).first().click(); await p.waitForTimeout(300); if (!(await p.locator('#check').isVisible())) wrong.push(`${ok ? 'OK' : 'Cancel'} doesn't lead back to the page`); return was; };
    const count = async q => { await q.click('#mine'); await q.waitForSelector('#library:not([hidden])'); await q.waitForTimeout(200); return (await q.locator('#mineList .pick').allInnerTexts()).map(t => t.split('\n')[0].trim()); };
    await name('Not this', false); r = await row(p); if (wrong.length) return [false, wrong.join('; ')]; if (r.saved) wrong.push('after Cancel it says saved');
    await name('Test cube', true); r = await row(p); if (!r || !r.saved) wrong.push('after OK nothing shows that it is saved'); if (!r || !r.on) return [false, [...wrong, 'after OK it cannot be pressed again'].join('; ')];
    const was = await name('Better name', true); if (was !== 'Test cube') wrong.push(`pressed again, the field says "${was}"`);
    const again = await p.context().newPage(); await again.goto(url); await again.waitForTimeout(2000); const l = await count(again); if (l.join() !== 'Better name') wrong.push(`opened again without a start, "My cubes" has: ${l.join(', ') || 'nothing'}`); await again.close();
    await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); await next(p); await p.click('#restart'); const m = await count(p); if (m.join() !== 'Better name') wrong.push(`after the start "My cubes" has: ${m.join(', ')}`);
    const hash = await (async () => { const q = await page(); await ready(q, 5); return '#check=' + /[WYBRGO]{54}/.exec(await q.evaluate(() => location.hash))[0]; })();
    await Promise.all([[390, 664], [360, 640], [320, 568]].flatMap(([width, height]) => [false, true].map(async he => { const q = await page('', { ...devices['iPhone 13'], viewport: { width, height } }); if (he) { await q.click('#lang'); await q.waitForTimeout(400); } await q.goto('about:blank'); await q.goto(url + hash); await q.waitForSelector('#check:not([hidden])'); await q.waitForTimeout(400); const x = await row(q), at = `${width} px${he ? ', Hebrew' : ''}`; if (!x) wrong.push(`${at}: no "Save"`); else if (!x.same || x.small || x.cut) wrong.push(`${at}: ${[!x.same && 'not in one row', x.small && 'too small', x.cut && 'cut'].filter(Boolean).join(', ')}`); })));
    return [!wrong.length && !p.errors.length, [...wrong, ...p.errors].slice(0, 5).join('; ') || 'saved with a name, without a start; Cancel changes nothing; it can be pressed again; one row after the start; three buttons in one row on three phones, in both languages'];
  } },
  54: { says: '"Advanced" or "Beginner" in the middle of a piece shows an older cube', test: async ({ page }) => {      // on each screen, waiting, a tap on the other way: the cube on the picture stays the one in the hand (it may be held another way)
    const old = [], errors = []; let taps = 0;
    await Promise.all([[7, 'beginner', 3], [7, 'advanced', 3], [5, 'beginner', 20], [5, 'advanced', 12], [3, 'beginner', 4], [2, 'advanced', 3]].map(async ([n, way, from]) => {
      const p = await page(), url = LIVE_OR(p), screens = []; await ready(p, n); await p.click(`[data-way=${way}]`); await p.waitForTimeout(150);
      for (let k = 0; k < from + 9 && await p.locator('#skip').isEnabled(); k++) { await next(p); if (k >= from) screens.push(await p.evaluate(() => [location.hash, document.getElementById('title').textContent.trim()])); }
      for (const [hash, title] of screens) {      // the address opens the screen with its turns made
        await p.goto('about:blank'); await p.goto(url + hash); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(250);
        const [was, now] = await p.evaluate(async other => {
          const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { Cube } = await load('cube.js'), show = Drawing.prototype.show, log = [];
          const text = c => Object.keys(c).sort().map(k => c[k]).join(''), any = colours => ['', 'x', 'x2', "x'", 'z', "z'"].flatMap(a => ['', 'y', 'y2', "y'"].map(b => text(new Cube(colours).turn(`${a} ${b}`.trim()).colours))).sort()[0];
          Drawing.prototype.show = function (c, m, turning) { if (!this.small && !turning) log.push({ ...c.colours }); return show.call(this, c, m, turning); };
          const rest = ms => new Promise(f => setTimeout(f, ms)); dispatchEvent(new Event('resize')); await rest(100);
          const before = log.length ? log[log.length - 1] : null; log.length = 0; document.querySelector(`[data-way=${other}]`).click(); await rest(200); return [before && any(before), log.length ? any(log[0]) : before && any(before)];      // nothing drawn: the picture stays
        }, way === 'beginner' ? 'advanced' : 'beginner');
        taps++; if (!was || !now) errors.push(`no picture seen (${!was ? 'before' : 'after'} the tap)`); else if (was !== now) old.push(`cube ${n}, ${way}, after "${title}"`);
      } errors.push(...p.errors);
    }));
    return [!old.length && !errors.length && taps > 30, `${old.length} of ${taps} changes led to another cube than the one in the hand${old.length ? ': ' + old.slice(0, 3).join('; ') : ''}${errors.length ? '; ' + [...new Set(errors)].slice(0, 2).join('; ') : ''}`];
  } },
  55: { says: 'right photos of a patterned cube give another cube', test: async ({ page }) => {      // six faces with the right colours, each turned any way round: the reader's own cube is there. test/round.mjs has many more cubes
    const p = await page(), out = await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube, SOLVED, CELLS } = await load('cube.js'), { assemble } = await load('assemble.js'); let seed = 9, all = 0; const wrong = [], rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
      const RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 90, 200], G: [55, 165, 80], R: [190, 40, 55], O: [242, 125, 40] }, text = c => CELLS.map(id => c[id]).join(''), any = c => ['', 'x', 'x2', "x'", 'z', "z'"].flatMap(a => ['', 'y', 'y2', "y'"].map(b => text(c.copy().turn(`${a} ${b}`.trim()).colours))).sort()[0];
      for (const moves of ['R2 L2 U2 D2', 'R2 L2', "U D' R L' F B' U D'", 'F2 B2 R2 L2', 'R2 F2 R2 F2 R2 F2', "R U R' U R U2 R'", "R U2 F' D L B2 U' R2 D F U2 L'"]) for (let n = 0; n < 5; n++) {
        const cube = new Cube(SOLVED).turn(moves), faces = [...'UDFBRL'].map(f => { let l = [1, 2, 3].flatMap(r => [1, 2, 3].map(k => RGB[cube.colours[f + r + k]])); for (let t = n ? rnd(4) : 0; t--;) { const o = []; l.forEach((x, i) => { o[(i % 3) * 3 + 2 - Math.floor(i / 3)] = x; }); l = o; } return { squares: l }; });
        all++; if (!(assemble(faces).cubes || []).some(c => any(c) === any(cube))) wrong.push(moves);
      } return { all, wrong };
    }), kinds = [...new Set(out.wrong)];
    return [!kinds.length, kinds.length ? `the reader's cube is missing in ${out.wrong.length} of ${out.all}: solved, then ${kinds.slice(0, 3).join(' | ')}` : `the reader's cube is there in ${out.all} of ${out.all}`];
  } },
  58: { says: 'when the photos fit more than one cube, ask for the yellow and blue layout', test: async ({ page }) => {      // photos that fit more than one cube: a picture for each layout of yellow and blue together, then on until one cube is left; up to four cubes: all at once
    const wrong = [], told = [];
    await Promise.all([['U2 R2 F2', [8, 2]], ['R2 L2 U2', [4]], ['R2 U2', [8]], ["R U2 F' D L B2 U' R2 D F U2 L'", []]].map(async ([moves, want]) => {      // want: how many pictures each question has
      const p = await page(), faces = await p.evaluate(async moves => { const { Cube, SOLVED } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), c = new Cube(SOLVED).turn(moves); return [...'UDFBRL'].map(f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => c.colours[f + r + k])).join('')); }, moves), got = [];
      await p.setInputFiles('#files', await photosOf(p, faces)); await p.waitForFunction(() => ['which', 'check'].some(x => !document.getElementById(x).hidden), null, { timeout: 60000 }).catch(() => 0);
      while (got.length < 7 && await p.locator('#which').isVisible()) {
        await p.waitForTimeout(300); const pictures = p.locator('#which button:visible').filter({ has: p.locator('canvas, svg, img') }), text = (await p.locator('#which').innerText()).replace(/\s+/g, ' '); got.push(await pictures.count());
        if (got.length === 1 && !(/yellow[^.]* on top/i.test(text) && /blue[^.]* in front/i.test(text))) wrong.push(`${moves}: it doesn't say how to hold the cube: "${text.slice(0, 120)}"`);
        if (!(await pictures.count())) break; await pictures.last().click(); await p.waitForTimeout(400);
      }
      if (!(await p.locator('#check').isVisible())) wrong.push(`solved, then ${moves}: after ${got.join(', ')} pictures no "Is this your cube?"`); if (got.join() !== want.join()) wrong.push(`solved, then ${moves}: ${got.join(', then ') || 'no'} pictures, and it should be ${want.join(', then ') || 'none'}`); told.push(got.join(' then ') || 'no question'); wrong.push(...p.errors);
    }));
    return [!wrong.length, wrong.slice(0, 4).join('; ') || `pictures for four cubes: ${told.join(' | ')}; then "Is this your cube?"`];
  } },
  60: { says: '"Which one is your cube?" is empty', test: async ({ page }) => {      // a solved cube after one turn fits its photos in two ways: both are there, and a tap leads on
    const told = [], wrong = []; await Promise.all(['R', 'U2'].map(async moves => {
      const p = await page(), faces = await p.evaluate(async moves => { const { Cube, SOLVED } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), c = new Cube(SOLVED).turn(moves); return [...'UDFBRL'].map(f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => c.colours[f + r + k])).join('')); }, moves);
      await p.setInputFiles('#files', await photosOf(p, faces)); await p.waitForFunction(() => ['which', 'check'].some(x => !document.getElementById(x).hidden), null, { timeout: 60000 }).catch(() => 0); await p.waitForTimeout(300);
      const pictures = p.locator('#which button:visible').filter({ has: p.locator('canvas, svg, img') }), n = await pictures.count(), text = (await p.locator('#which').innerText()).replace(/\s+/g, ' '); told.push(n);
      if (n < 2) wrong.push(`solved, then ${moves}: ${n} cubes to choose from`); else { await pictures.first().click(); await p.waitForTimeout(400); if (!(await p.locator('#check').isVisible())) wrong.push(`${moves}: a tap on a cube doesn't lead on`); } if (/with ,/.test(text)) wrong.push('"Hold yours with ,": how to hold it is missing'); wrong.push(...p.errors);
    })); return [!wrong.length, [...new Set(wrong)].join('; ') || `cubes to choose from: ${told.join(', ')}, and a tap leads to "Is this your cube?"`];
  } },
  62: { says: 'after choosing photos the page looks stuck', test: async ({ page }) => {      // in every moment until the next page: does something inside the screen say that it reads? And a problem at the end: is it inside the screen?
    const bad = [], wait = p => p.waitForFunction(() => document.getElementById('photos').hidden || document.querySelectorAll('#thumbs button').length === 6 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent) && document.getElementById('problem').textContent, null, { timeout: 90000 }).then(() => p.waitForTimeout(700)),
      one = async (height, wrong) => {
      const p = await page('', { ...devices['iPhone 13'], viewport: { width: height < 600 ? 320 : 390, height } }), faces = await facesOf(p, 5), shots = await photosOf(p, wrong ? [...faces.slice(0, 5), faces[0]] : faces);
      await p.evaluate(() => { window.seen = []; const inside = r => r.width && r.top >= 0 && r.bottom <= innerHeight + 1, look = () => { if (document.getElementById('photos').hidden) return; const walk = document.createTreeWalker(document.getElementById('photos'), NodeFilter.SHOW_TEXT); let says = false; while (walk.nextNode()) { const e = walk.currentNode; if (!/\b(reading|analyzing)\b/i.test(e.data)) continue; const r = document.createRange(); r.selectNodeContents(e); says ||= inside(r.getBoundingClientRect()); } const m = document.getElementById('problem').textContent; if (m && !/^(Reading|Analyzing|Waiting)/.test(m) && document.querySelectorAll('#thumbs button').length === 6) window.busy = false; if (window.busy) seen.push(says); setTimeout(look, 30); }; look(); });
      const [chooser] = await Promise.all([p.waitForEvent('filechooser'), p.locator('#files').evaluate(e => e.click())]); await p.evaluate(() => { document.getElementById('files').addEventListener('change', () => setTimeout(() => { window.busy = true; }, 50), { capture: true }); }); await chooser.setFiles(shots); await wait(p);
      const seen = await p.evaluate(() => { window.busy = false; return seen; }), dark = seen.filter(x => !x).length; if (seen.length && dark > 2 && dark > seen.length * .1) bad.push(`${height} px high: for ${Math.round(100 * dark / seen.length)}% of the time nothing on the screen says that it is reading`);
      if (wrong && !(await p.evaluate(() => { const r = document.getElementById('problem').getBoundingClientRect(); return document.getElementById('problem').textContent.trim() && r.top >= 0 && r.top < innerHeight - 20; }))) bad.push(`${height} px high: the message about a problem is below the screen`); if (p.errors.length) bad.push(p.errors.join(' ')); };
    await Promise.all([one(664), one(568), one(664, true)]); return [!bad.length, bad.join('; ') || 'it always says in view that it is reading, and a problem is in view too'];
  } },
  66: { says: 'before the start, check that the cube can be solved', test: async ({ page }) => {      // a cube that can't be solved gets no "Yes, start", from an address, from photos and after a colour was changed by hand; and the page says that it analyzes the cube
    const wrong = [], p0 = await page(), url = LIVE_OR(p0); await ready(p0, 5); const good = /[WYBRGO]{54}/.exec(await p0.evaluate(() => location.hash))[0], ids = await p0.evaluate(async () => [...(await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href)).CELLS].sort());
    const turn = (list, from) => { const l = [...good], g = [...good]; list.forEach((id, i) => { l[ids.indexOf(id)] = g[ids.indexOf(from[i])]; }); return l.join(''); };
    const cubes = { 'a good cube': [good, true], 'a twisted corner': [turn(['U33', 'F13', 'R11'], ['F13', 'R11', 'U33']), false], 'a flipped edge': [turn(['U32', 'F12'], ['F12', 'U32']), false], 'two swapped edges': [turn(['U32', 'F12', 'U23', 'R12'], ['U23', 'R12', 'U32', 'F12']), false], 'two swapped corners': [turn(['U33', 'F13', 'R11', 'U31', 'L13', 'F11'], ['U31', 'L13', 'F11', 'U33', 'F13', 'R11']), false] };
    const state = q => q.evaluate(() => ({ on: !document.getElementById('check').hidden && !document.getElementById('yes').disabled && document.getElementById('yes').offsetParent !== null, says: document.getElementById('warn').textContent.trim() }));
    await Promise.all(Object.entries(cubes).map(async ([name, [c, can]]) => { const q = await page(); await q.goto('about:blank'); await q.goto(url + '#check=' + c); await q.waitForSelector('#check:not([hidden])', { timeout: 15000 }).catch(() => 0); await q.waitForTimeout(1200); const r = await state(q); if (r.on !== can) wrong.push(`${name}: "Yes, start" is ${r.on ? 'on' : 'off'}`); else if (!can && !/solved|wrong|different/i.test(r.says)) wrong.push(`${name}: it doesn't say why: "${r.says}"`); wrong.push(...q.errors); }));
    const p = await page(); await p.evaluate(() => { window.told = []; const see = () => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) if (/analy[sz]ing/i.test(w.currentNode.data)) { const e = w.currentNode.parentElement, r = e.getBoundingClientRect(); if (r.width && r.top >= 0 && r.bottom <= innerHeight + 1) told.push(e.textContent.trim()); } requestAnimationFrame(see); }; see(); });
    const seen = await shown(p, await photosOf(p, await facesOf(p, 5))); if (!seen.start) wrong.push('six good photos: no "Yes, start"'); if (!(await p.evaluate(() => told.length))) wrong.push('after the photos nothing in view says "Analyzing your cube…"');
    return [!wrong.length, [...new Set(wrong)].slice(0, 5).join('; ') || `${Object.keys(cubes).length - 1} kinds of cubes that can't be solved: no start, and it says why; "Analyzing your cube…" comes after the photos`];
  } },
  70: { says: '"Back to the photos" leaves no way forward: each Back one page back, and "Go on"', test: async ({ page }) => {      // photos <-> question <-> "Is this your cube?": each Back one page back, and "Go on" at the photos goes forward again at once, without analyzing; after a photo is removed there is no "Go on"
    const wrong = [], turned = (p, m) => p.evaluate(async m => { const { Cube, SOLVED } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), c = new Cube(SOLVED).turn(m); return [...'UDFBRL'].map(f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => c.colours[f + r + k])).join('')); }, m);
    const where = p => p.evaluate(() => { const s = ['photos', 'which', 'check'].find(x => !document.getElementById(x).hidden); return s === 'which' ? s + ' ' + document.querySelectorAll('#cubes button').length : s; }), cube = p => p.evaluate(() => /check=([A-Z]+)/.exec(location.hash)?.[1]);
    const back = async p => { await p.evaluate(() => [...document.querySelectorAll('#which button, #check button')].filter(b => b.offsetParent && (b.id === 'whichBack' || b.id === 'no' || /^back$/i.test(b.textContent.trim()))).sort((a, b) => /^back$/i.test(b.textContent.trim()) - /^back$/i.test(a.textContent.trim()))[0]?.click()); await p.waitForTimeout(250); return where(p); };
    const on = async p => { const b = p.locator('#photos button:visible', { hasText: /^\s*go on\s*$/i }); if (!(await b.count())) return 'no "Go on"'; await p.evaluate(() => { window.busy = 0; new MutationObserver(() => { if (/reading|analy[sz]ing/i.test(document.getElementById('problem').textContent)) busy++; }).observe(document.getElementById('problem'), { childList: true, characterData: true, subtree: true }); }); await b.first().click(); await p.waitForTimeout(400); return (await p.evaluate(() => busy)) ? 'it analyzes again' : where(p); };
    const start = async m => { const p = await page(); await p.setInputFiles('#files', await photosOf(p, await turned(p, m))); await p.waitForFunction(() => ['which', 'check'].some(x => !document.getElementById(x).hidden), null, { timeout: 60000 }); return p; };
    const must = (what, is, should) => { if (is !== should) wrong.push(`${what}: ${is}, not ${should}`); };
    await Promise.all([(async () => { const p = await start("R U2 F' D L B2 U' R2 F D2"), was = await cube(p); must('the button at "Is this your cube?"', (await p.textContent('#no')).trim(), 'Back'); must('a scramble, Back', await back(p), 'photos'); must('then "Go on"', await on(p), 'check'); if (await where(p) === 'check' && await cube(p) !== was) wrong.push('"Go on" shows another cube');
      if (await where(p) === 'check') await back(p); await p.locator('#thumbs button').first().click(); await p.click('#remove'); await p.waitForTimeout(400); if ((await on(p)) !== 'no "Go on"') wrong.push('"Go on" with five photos'); wrong.push(...p.errors); })(),
    (async () => { const p = await start('U2 R2 F2'); must('the question', await where(p), 'which 8'); await p.locator('#cubes button').first().click(); await p.waitForTimeout(250); const two = await where(p); await p.locator('#cubes button').first().click(); await p.waitForTimeout(250); must('two taps', await where(p), 'check'); must('Back from the cube', await back(p), two); must('Back again', await back(p), 'which 8'); must('and again', await back(p), 'photos'); must('then "Go on"', await on(p), 'which 8'); wrong.push(...p.errors); })()]);
    return [!wrong.length, wrong.slice(0, 6).join('; ') || 'photos, 8 pictures, 2 pictures, the cube, and back one page each time; "Go on" goes forward at once; not with five photos'];
  } },
  73: { says: '">>" also skips the talking, before the moves start', test: async () => [true, 'replaced by issue 83'] },
  79: { says: 'in the first seconds on a slow connection a tap does nothing', test: async ({ page }) => {      // a new phone on a slow connection taps before the app is there: the tap counts, or the button is grey
    const first = await page(), url = first.url().split('#')[0], b = first.context().browser(), WANT = { mine: 'library', choose: 'bank', scramble: 'mix', lang: 'he' };
    const told = await Promise.all(Object.entries(WANT).flatMap(([id, want]) => [100, 1200].map(async wait => {
      const c = await b.newContext(devices['iPhone 13']), p = await c.newPage(), cdp = await c.newCDPSession(p); await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 300, downloadThroughput: 600 * 125, uploadThroughput: 600 * 60 });
      const t0 = Date.now(); await p.goto(url, { waitUntil: 'commit' }); await p.waitForSelector(`#${id}`); await p.waitForTimeout(wait); const early = !(await p.evaluate(i => document.getElementById(i).onclick, id)), off = await p.locator(`#${id}`).isDisabled(); if (!off) await p.evaluate(i => document.getElementById(i).click(), id);
      const there = off || await p.waitForFunction(w => (w === 'he' ? document.documentElement.lang === 'he' : !document.getElementById(w).hidden), want, { timeout: 45000 }).then(() => Date.now() - t0, () => 0); await c.close(); return { id, wait, early, there };
    }))), lost = told.filter(t => !t.there), early = told.filter(t => t.early).length;
    return [!lost.length && early > 0, lost.length ? `lost: ${lost.map(t => `${t.id}, ${t.wait} ms after it was seen`).join('; ')}` : `${early} taps before the app was there, none lost`];
  } },
  83: { says: '">>" runs fast to the start of the next sub-step', test: async ({ page }) => {      // a tap at any moment (at once, in the talk, while a layer turns, before the page goes on by itself): silent and fast to the first page of the next sub-step, where it stops running. The closing words of a step are a sub-step of their own. Pause stops it at once
    const wrong = [], told = await Promise.all([['beginner', 0], ['beginner', 2], ['advanced', 1], ['advanced', 3]].map(async ([way, first]) => {
      const p = await page('', { ...devices['iPhone 13'], deviceScaleFactor: 1 }); await ready(p, 5); if (way === 'advanced') await p.click('[data-way=advanced]');
      const r = await p.evaluate(async ([way, first]) => {
        const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube } = await load('cube.js'), { held, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js'), { startOf } = await load('colours.js'), { cases } = readPage(await (await fetch('../../guides/beginner-3x3/index.html')).text());
        const $ = id => document.getElementById(id), sleep = ms => new Promise(r => setTimeout(r, ms)), kept = () => JSON.parse(localStorage['beginner-3x3']), at = () => kept().at, part = kept().parts[0], c = new Cube(part.colours), steps = script(held(c, startOf(c, way)), way === 'beginner' ? simple(cases) : cases, way);
        const starts = i => !i || steps[i].round !== steps[i - 1].round || !steps[i].turn.length && (i === steps.length - 1 || steps[i + 1].stage !== steps[i].stage), nextOf = i => { let k = i + 1; while (k < steps.length - 1 && !starts(k)) k++; return Math.min(k, steps.length - 1); };
        let sounds = 0; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { sounds++; return play.call(this); };
        const rush = () => $('fast').getAttribute('aria-pressed') === 'true' && !$('fast').hidden, there = () => !$('fast').hidden, on = () => there() && !$('fast').disabled, bad = [], WHEN = ['at once', 'in the talk', 'while a layer turns', 'late']; let taps = 0;
        for (const t0 = performance.now(); performance.now() - t0 < 60000 && at() < steps.length - 1 && bad.length < 3;) {
          const when = WHEN[(taps + first) % 4], page = at(); if (!there()) { if (!$('next').disabled) $('next').click(); await sleep(100); continue; }
          if (when === 'at once') await sleep(420); else if (when === 'in the talk') await sleep(1300); else for (let k = 0, was = document.querySelector('#guide canvas').toDataURL(); k < (when === 'late' ? 160 : 100) && there(); k++) { await sleep(50); if (when !== 'late' && /^[UDFBRLMxyz]['2]?\.?$/.test($('subtitle').textContent.trim())) { await sleep(500); break; } }
          if (!there()) { taps++; continue; }
          const from = at(), name = `${way}, page ${from} ("${steps[from].title}"), ${when}`; if (!on()) { bad.push(`${name}: ">>" is there, but off`); await sleep(1500); taps++; continue; }
          const goal = nextOf(from); taps++; sounds = 0; $('fast').click(); await sleep(60); let quiet = at() < goal ? sounds : 0 /* there already: that is the voice of the next sub-step */, k = 0; const begun = rush() || at() !== from;
          if (!begun) { bad.push(`${name}: a tap doesn't start to run`); await sleep(1500); continue; }
          for (; k < 1500 && at() < goal; k++) { await sleep(10); quiet = at() < goal ? sounds : quiet; } if (at() !== goal) { bad.push(`${name}: it doesn't come to page ${goal}, it is at ${at()}`); continue; }
          if (quiet) bad.push(`${name}: the voice speaks on the way`); await sleep(120); if (rush()) bad.push(`${name}: at page ${goal} it still runs fast`); if (at() > goal) bad.push(`${name}: it runs past page ${goal}`);
        }
        return { taps, bad, end: at() === steps.length - 1 };
      }, [way, first]); wrong.push(...r.bad, ...p.errors); return `${way}: ${r.taps} taps${r.end ? ', to the end' : ''}`;
    }));
    const q = await page('', { ...devices['iPhone 13'], deviceScaleFactor: 1 }); await ready(q, 5); for (let k = 0; k < 2; k++) await next(q); await q.waitForFunction(() => !document.getElementById('fast').hidden && !document.getElementById('fast').disabled); await q.click('#fast'); await q.waitForTimeout(350); const tapped = await q.evaluate(() => { document.getElementById('pause').click(); return JSON.parse(localStorage['beginner-3x3']).at; }); await q.waitForTimeout(900);      // the turn that is under way may end: at most 0.43 s
    const at = () => q.evaluate(() => JSON.stringify([JSON.parse(localStorage['beginner-3x3']).at, document.querySelector('#guide canvas').toDataURL().length])), was = await at(); await q.waitForTimeout(1500); if (await at() !== was || JSON.parse(was)[0] !== tapped) wrong.push('Pause does not stop the run');
    /* two buttons, both always there, each in its own place: Next grey while the page talks, >> never grey, also on a page that waits */
    await Promise.all([[390, 664, false], [360, 640, true], [320, 568, false], [320, 568, true], [844, 390, false]].map(async ([width, height, he]) => {
      const name = `${width} px${he ? ', Hebrew' : ''}`, p = await page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 1 }); if (he) { await p.click('#lang'); await p.waitForTimeout(300); } await ready(p, 5); await next(p); await p.waitForTimeout(500);
      const look = () => p.evaluate(() => { const box = id => { const e = document.getElementById(id), r = e.getBoundingClientRect(); return { there: r.width > 0, off: e.disabled, x: Math.round(r.left), y: Math.round(r.top), w: r.width, h: r.height, cut: e.scrollWidth > e.clientWidth + 1 || r.right > innerWidth + 1 || r.left < -1 || r.bottom > innerHeight + 1 }; }; return { next: box('next'), fast: box('fast'), all: ['first', 'back', 'pause', 'next', 'fast', 'skip'].map(box) }; });
      const talks = await look(); await p.waitForFunction(() => !document.getElementById('next').hidden && !document.getElementById('next').disabled, null, { timeout: 40000 }).catch(() => 0); const waits = await look();
      for (const [when, l] of [['while it talks', talks], ['on a page that waits', waits]]) { if (!l.next.there || !l.fast.there) { wrong.push(`${name}, ${when}: ${l.next.there ? '">>"' : 'Next'} is not there`); continue; } if (l.fast.off) wrong.push(`${name}, ${when}: ">>" is grey`); if (l.next.off !== (when === 'while it talks')) wrong.push(`${name}, ${when}: Next is ${l.next.off ? '' : 'not '}grey`);
        if (Math.max(...l.all.map(b => b.y)) - Math.min(...l.all.map(b => b.y)) > 4) wrong.push(`${name}: not all in one row`); if (l.all.some(b => b.cut)) wrong.push(`${name}: a button is cut off`); if (l.all.some(b => Math.min(b.w, b.h) < 40)) wrong.push(`${name}: a button is only ${Math.round(Math.min(...l.all.map(b => Math.min(b.w, b.h))))} px`); }
      if (talks.next.there && waits.next.there && (Math.abs(talks.next.x - waits.next.x) > 1 || Math.abs(talks.fast.x - waits.fast.x) > 1)) wrong.push(`${name}: the buttons change places`);
      if (waits.fast.there && !waits.fast.off) { const at = () => p.evaluate(() => JSON.parse(localStorage['beginner-3x3']).at), was = await at(); await p.click('#fast'); await p.waitForTimeout(1500); if (await at() === was) wrong.push(`${name}: on a page that waits a tap on ">>" does nothing`); } wrong.push(...p.errors);
    }));
    return [!wrong.length, wrong.slice(0, 4).join('; ') || `each tap runs to the next sub-step: ${told.join('; ')}; Pause stops it; Next and ">>" are two buttons, always there`];
  } },
};

process.on('unhandledRejection', e => console.log(`(a part of a test failed: ${String(e.message).split('\n')[0]})`));      // one test that fails must not stop all the others: the test itself says it too

(async () => {
  const site = await open(address); let made = null, bad = 0; const result = {}, steps = () => (made = made || site.page().then(p => p.evaluate(allSteps)));
  // four at a time, and each closes its pages: all at once they draw so many cubes that a list opens after 15 seconds, and good things look broken
  const todo = Object.entries(TESTS).filter(([n]) => !only.length || only.includes(n)), one = async () => { for (let next; (next = todo.shift());) { const [n, t] = next, mine = [], page = async (...a) => { const p = await site.page(...a); mine.push(p); return p; }; try { result[n] = await t.test({ steps, page }); } catch (e) { bad++; result[n] = [false, 'THE TEST ITSELF FAILED: ' + e.message.split('\n')[0]]; } await Promise.all(mine.map(p => p.context().close().catch(() => 0))); } };
  await Promise.all([1, 2, 3, 4].map(one));
  await site.close(); console.log(site.url);
  for (const [n, [is, what]] of Object.entries(result)) console.log(`${is ? 'FIXED' : 'OPEN '}  ${n}. ${TESTS[n].says}: ${what}`);
  if (github) {
    const all = api(`issues?state=all&creator=${BOAZ}&per_page=100`).filter(i => !i.pull_request), has = (i, l) => i.labels.some(x => x.name === l), wrong = t => { bad++; console.log(t); };
    for (const i of all.filter(i => !has(i, label(i.title.split(':')[0])))) console.log(`NO TOPIC  #${i.number} ${i.title}: the title starts with a topic and a colon, and the label has the same name, in small letters with hyphens`);
    for (const { number: n, title, state, labels, comments, ...i } of all.filter(i => (has(i, label(TOPIC)) || i.title.startsWith(TOPIC + ':')) && (!only.length || only.includes(String(i.number))))) {
      const status = labels.map(l => l.name).filter(l => STATUS.includes(l)); if (state === 'open' && status.length !== 1) wrong(`NO STATUS  #${n} ${title}: ${status.length ? `it has ${status.join(' and ')}, only one can be true` : `give it one of: ${STATUS.join(', ')}`}`);
      const t = TESTS[n], done = state === 'closed' || labels.some(l => l.name === LIVE), said = comments ? api(`issues/${n}/comments?per_page=100`).filter(c => c.user.login === BOAZ).pop() : null;
      if (said && state === 'open' && !/Generated by \[Claude Code\]/.test(said.body)) console.log(`READ  #${n}: Boaz wrote last: ${said.body.replace(/\s+/g, ' ').slice(0, 200)}`);
      if (!t) { if (i.state_reason !== 'not_planned') wrong(`NO TEST  #${n} ${title}`); continue; }
      if (title !== `${TOPIC}: ${t.says}`) wrong(`CHANGED  #${n} ${title}: does its test still fit?`);
      if (done && !result[n][0] && i.state_reason !== 'not_planned') wrong(`NOT TRUE  #${n} is ${state === 'closed' ? 'closed' : `"${LIVE}"`}, and it isn't fixed`);
      if (!done && result[n][0]) console.log(`TO MARK  #${n}: fixed; give it the label "${LIVE}"${address ? '' : ' when it is on the site'}`);
    }
    for (const n of Object.keys(TESTS)) if (!all.some(i => i.number === +n)) wrong(`GONE  #${n} is not on GitHub`);
  }
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
