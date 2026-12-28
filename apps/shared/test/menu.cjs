// The menu of an app (#141, ../menu.js): on three screens and in both languages every release note is one line and nothing leaves the screen; Back, the cross, a tap beside it and Escape close it, and the page stays;
// while guiding everything waits behind it, 15 seconds long, and goes on after it, but not when the reader had pressed Pause; the guide, or the page with all apps, and Back again: the same cube, the same step; the newest note is the version of the app; the button stands where the page itself puts it, also in a page from before the menu.
//   NODE_PATH=$(npm root -g) node apps/shared/test/menu.cjs APP [OUTDIR for pictures]
const [app, out] = process.argv.slice(2), { devices } = require('playwright'), fs = require('fs'), path = require('path'), { open, ready, next } = require(`../../${app}/test/site.cjs`), bad = [], KEY = { 'bandaged-5x5-step2': 'bandaged-step2' }[app] || app;
if (!ready) { console.log(`NOT RUN: the site.cjs of ${app} can't go to a step; its own page.cjs looks at its menu`); process.exit(0); }
const ok = (yes, what) => { if (!yes) bad.push(what); }, look = (width, height) => ({ ...devices['iPhone 13'], viewport: { width, height } });
const at = p => p.evaluate(k => JSON.parse(localStorage.getItem(k)).at, KEY), shut = async p => !(await p.locator('#menu').count()), title = p => p.evaluate(() => `${document.getElementById('title').textContent} | ${document.getElementById('subtitle').textContent}`);
const hebrew = async p => { await p.locator('.crumb').getByText('עברית').click(); await p.waitForTimeout(300); }, press = async (p, part) => { await p.click('#menuBtn'); if (part) await p.click(`#menu [data-part=${part}]`); };
/** What is wrong with the open menu. */
const faults = p => p.evaluate(() => {
  const bad = [], lines = e => { const r = document.createRange(); r.selectNodeContents(e); return new Set([...r.getClientRects()].map(q => Math.round(q.top))).size; }, m = document.getElementById('menu'), q = m.getBoundingClientRect();
  for (const e of m.querySelectorAll('li span, .m-row span')) { if (lines(e) > 1) bad.push('two lines: ' + e.textContent); if (!e.textContent.trim()) bad.push('an empty line'); }
  for (const e of m.querySelectorAll('*')) { const r = e.getBoundingClientRect(); if (r.left < q.left - 1 || r.right > q.right + 1) { bad.push(`wider than the menu: ${e.textContent.slice(0, 30)}`); break; } }
  for (const b of m.querySelectorAll('li b')) if (b.scrollWidth > b.clientWidth + 1) bad.push(`the number ${b.textContent} touches its line`);
  const about = [...m.querySelectorAll('.m-in p')], he = document.documentElement.lang === 'he';      // "About" names the makers first, and ends with the contact line of the guides (#161)
  if (m.querySelector('[data-part=about]').getAttribute('aria-expanded') === 'true') { const plain = e => e.textContent.replace(/[\u2066-\u2069]/g, ''); if (plain(about[0]) !== (he ? 'נוצר על ידי בועז נחום ו-Claude' : 'Made by Boaz Nahum and Claude') || lines(about[0]) > 1) bad.push(`the makers: "${about[0].textContent}" in ${lines(about[0])} lines`);
    const last = about.at(-1), a = last.querySelector('a'); if (!plain(last).startsWith(he ? 'שאלות או תיקונים: ' : 'Questions or corrections: ') || a?.href !== 'mailto:' + a?.textContent || lines(a) > 1) bad.push('the contact line: ' + last.textContent); a.scrollIntoView({ block: 'nearest' }); const r = a.getBoundingClientRect(); if (!a.contains(document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2))) bad.push("a tap doesn't reach the address"); m.scrollTop = 0; }
  if (document.documentElement.scrollWidth > innerWidth) bad.push('wider than the screen'); if (q.bottom > innerHeight || q.left < 0 || q.right > innerWidth) bad.push('the menu leaves the screen');
  for (const e of m.querySelectorAll('.m-row')) { e.scrollIntoView({ block: 'nearest' }); const r = e.getBoundingClientRect(), hit = document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2); if (!e.contains(hit)) bad.push(`a tap doesn't reach "${e.textContent}"`); if (r.height < 44) bad.push(`"${e.textContent}" is only ${Math.round(r.height)} px high`); } m.scrollTop = 0;
  const b = document.getElementById('menuBtn').getBoundingClientRect(); if (!document.getElementById('menuBtn').contains(document.elementFromPoint((b.left + b.right) / 2, (b.top + b.bottom) / 2))) bad.push("a tap doesn't reach the cross");
  return bad;
});
(async () => {
  const site = await open(), errors = [], page = async (...a) => { const p = await site.page(...a); errors.push(p.errors); return p; }; if (out) fs.mkdirSync(out, { recursive: true });
  const screens = [[390, 664], [320, 568], [844, 390]].flatMap(s => [[...s, false], [...s, true]]).map(([w, h, he]) => async () => {
    const p = await page('', look(w, h)), where = `${w}x${h}${he ? ' Hebrew' : ''}`; if (he) await hebrew(p);
    const button = () => p.evaluate(() => ['menuBtn', 'version', 'tools', 'lang'].map(id => { const r = document.getElementById(id).getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round).join(); }).join(' '));
    for (const screen of ['first', 'guiding']) {
      if (screen === 'guiding') { await ready(p, 3); await p.waitForTimeout(400); }
      const a = await button(); await p.evaluate(() => { document.getElementById('menuCss').disabled = true; }); const b = await button(); await p.evaluate(() => { document.getElementById('menuCss').disabled = false; }); ok(a === b, `${where}, ${screen}: the first line jumps when the menu's looks arrive: ${b} -> ${a}`);
      for (const part of ['', 'notes', 'about']) { await press(p, part); for (const x of await faults(p)) bad.push(`${where}, ${screen}, ${part || 'open'}: ${x}`); if (out) await p.screenshot({ path: path.join(out, `${app}-${w}-${he ? 'he' : 'en'}-${screen}-${part || 'open'}.png`) }); await p.click('#menuBtn'); await p.waitForTimeout(60); ok(await shut(p), `${where}: the cross doesn't close it`); }
      ok(await p.getAttribute('#menuBtn', 'aria-label') === (he ? 'תפריט' : 'Menu'), `${where}: the name of the button for a screen reader`);
    } await p.context().close();
  });
  const closing = async () => {
    const p = await page(), url = p.url(), length = () => p.evaluate(() => history.length), n = await length(); await ready(p, 3); const here = p.url();
    await press(p); await p.goBack(); await p.waitForTimeout(100); ok(await shut(p) && p.url() === here && await p.locator('#guide').isVisible(), 'Back does not only close the menu');
    for (const [name, close] of [['the cross', () => p.click('#menuBtn')], ['a tap beside it', () => p.mouse.click(200, 640)], ['Escape', () => p.keyboard.press('Escape')]]) { await press(p); await close(); await p.waitForTimeout(100); ok(await shut(p) && p.url() === here && await p.locator('#guide').isVisible(), `${name} does not only close the menu`); ok(await p.evaluate(() => !history.state?.menu), `${name}: an entry of the menu stays behind`); }
    ok(await length() <= n + 1, 'the menu leaves entries behind'); await p.click('#menuBtn', { clickCount: 2, delay: 5 }); await p.waitForTimeout(150); ok(await shut(p) && p.url() === here, 'two quick taps');
    await p.goBack().catch(() => {}); ok(!p.url().startsWith(url.split('#')[0]), 'after the menu one Back does not leave the app any more'); await p.context().close();
  };
  const step = async () => {
    const p = await page(); await ready(p, 3); for (let i = 0; i < 4; i++) await next(p); const was = await at(p), said = await title(p); await press(p, 'notes'); await p.keyboard.press('ArrowRight'); await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(1500); ok(await at(p) === was && await title(p) === said, 'the step changes while the menu is open');
    await p.click('#menuShade', { position: { x: 5, y: 640 } }); await p.waitForTimeout(100); await next(p); ok(await at(p) === was + 1, 'after the menu, Next does not go on'); const now = await at(p), words = await title(p);
    const name = t => t.split(' | ')[0];
    for (const [k, to, url, head] of [[0, 'the guide', /\/guides\/[^/]+\/$/, /./], [1, 'the page with all apps', /\/apps\/$/, /^Cube apps$/]]) {      // both links, and Back
      await press(p); await p.locator('#menu .m-row').nth(k).click(); await p.waitForURL(url); ok(head.test(await p.textContent('h1')), `${to}: another page`); if (k) ok(await p.locator(`#apps a[href="${app}/"]`).count() === 1, `${to} doesn't have this app`);
      await p.goBack(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(400); ok(await shut(p), `back from ${to} the menu is open`); ok(await at(p) === now && name(await title(p)) === name(words), `${to} and back: ${words} became ${await title(p)}`);      // the sentence under it says how to go on, as after a reload
    }
    await p.context().close();
  };
  const state = p => p.evaluate(k => JSON.stringify([JSON.parse(localStorage.getItem(k)).at, document.getElementById('title').textContent, document.getElementById('subtitle').textContent, document.getElementById('cube').toDataURL().length, [...document.getElementById('cube').toDataURL()].reduce((h, c) => (h * 31 + c.charCodeAt(0)) | 0, 0)]), KEY);
  const paused = p => p.evaluate(() => document.getElementById('pause').className === 'on'), waits = (after, stay) => async () => {      // the guiding runs, the menu opens after so many ms: in a sentence, in a turn, between them
    const p = await page(), where = `opened ${after} ms after Next, for ${stay} ms`; await ready(p, 3); await next(p); await p.waitForTimeout(after); await press(p, 'notes'); const said = await p.textContent('#subtitle'); let a = '', rest = false; for (let i = 0; i < 8 && !rest; i++) { await p.waitForTimeout(500); const now = await state(p); rest = now === a; a = now; }      // a turn or an outline that has begun ends first, as with Pause
    ok(rest && await p.textContent('#subtitle') === said, `${where}: it does not come to rest behind the menu, or the sentence changes`); await p.waitForTimeout(stay - 1500); const b = await state(p); ok(a === b, `${where}: the guiding goes on behind it: ${a} -> ${b}`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(100); ok(!(await paused(p)), `${where}: it does not go on after it`); let on = false; for (let i = 0; i < 60 && !on; i++) { await p.waitForTimeout(250); on = await state(p) !== b; } ok(on, `${where}: nothing moves after it`); await p.context().close();
  };
  const kept = after => async () => {      // Safari keeps the page in its memory while the reader is in the guide, and Back shows it as it was. Here: the guide's address answers "no content", so the page stays
    const p = await page(), where = `menu ${after} ms after Next, the guide, Back to a page that was kept`; await ready(p, 3); await next(p); await p.waitForTimeout(after); await press(p); await p.route(/\/guides\/[^/]+\/$/, r => r.fulfill({ status: 204 })); await p.locator('#menu .m-row').first().click(); await p.waitForTimeout(300); await p.evaluate(() => dispatchEvent(new PageTransitionEvent('pageshow', { persisted: true }))); await p.waitForTimeout(2500);
    ok(await shut(p), `${where}: the menu is open`); const was = await at(p), a = await state(p); await p.waitForTimeout(3000); ok(await state(p) === a, `${where}: it goes on by itself`); if (await paused(p)) await p.click('#pause'); else if (await p.isEnabled('#next')) await p.click('#next'); else ok(false, `${where}: a dead end, no Go on and no Next`);
    let on = false; for (let i = 0; i < 160 && !on; i++) { await p.waitForTimeout(250); on = await at(p) > was; if (!on && await p.isEnabled('#next')) await p.click('#next'); } ok(on, `${where}: after "Go on" it never comes to the next page`); await p.context().close();
  };
  const taps = async after => {      // voice off, fast: how many taps on Next do six pages need? With the menu, the guide and Back so many ms after the first one (0: without them). A page that waits for the reader stands on Repeat
    const p = await page(); await ready(p, 0); if (await p.isVisible('#sound')) await p.click('#sound'); await p.locator('[data-pace=fast]').click(); await next(p);
    if (after) { await p.waitForTimeout(after); await press(p); await p.route(/\/guides\/[^/]+\/$/, r => r.fulfill({ status: 204 })); await p.locator('#menu .m-row').first().click(); await p.waitForTimeout(500); if (await paused(p)) await p.click('#pause'); }
    const word = () => p.getAttribute('#pause', 'title'), end = Date.now() + 70000, list = []; let still = 0; while (await at(p) < 7 && Date.now() < end) { await p.waitForTimeout(200); still = await word() === 'Repeat' ? still + 1 : 0; if (still > 12) { still = 0; list.push(await at(p)); await p.click('#next'); } }
    const to = await at(p); await p.context().close(); return `Next on page ${list.join(', ') || '-'}, to page ${to}`;
  };
  const runs = async () => { const [plain, a] = await Promise.all([taps(0), taps(700)]); ok(plain === a && /to page 7/.test(a), `after the menu, the guide and Back the pages do not follow each other as before: ${plain}; then ${a}`); };
  const own = async () => { const p = await page(); await ready(p, 3); await next(p); await p.waitForTimeout(500); await p.click('#pause'); ok(await paused(p), 'Pause does not pause'); await press(p); await p.waitForTimeout(300); await p.click('#menuBtn'); await p.waitForTimeout(1500); ok(await paused(p), "the reader's own Pause is gone after the menu"); await p.context().close(); };
  const said = async () => {
    const p = await page(), r = await p.evaluate(async () => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { NOTES, ABOUT } = await load('notes.js'), { VERSION } = await load('version.js'); return { NOTES, ABOUT, VERSION, code: (await fetch(ABOUT.guide)).ok }; }), num = v => v.split('.').map(Number);
    ok(r.NOTES[0][0] === r.VERSION, `the version is ${r.VERSION}, the newest release note is for ${r.NOTES[0][0]}: write its line in src/notes.js`); ok(r.NOTES.every(([v], i, l) => !i || num(l[i - 1][0])[0] > num(v)[0] || num(l[i - 1][0])[0] === num(v)[0] && num(l[i - 1][0])[1] > num(v)[1]), 'the release notes are not in order'); ok(r.NOTES.every(n => n.length === 3 && /^[^א-ת]+$/.test(n[1]) && /[א-ת]/.test(n[2])), 'a release note without English or Hebrew'); ok(r.code, 'the address of the guide');
    await press(p, 'about'); ok(await p.locator('#menu .m-in p:not(.ask) a').getAttribute('href') === `https://github.com/boaznahum/cubes-solutions/tree/main/apps/${app}`, 'the address of the code'); await p.context().close();
    const q = await page(); await q.route(/\/$|index\.html$/, async x => { const y = await x.fetch(), t = await y.text(); await x.fulfill({ response: y, body: t.replace(/<button id="menuBtn"[\s\S]*?<\/button>/, '<a href="../../guides/">← The guide</a>').replace(/#menuBtn \{[^}]*\}/, '') }); }); await q.reload(); await q.waitForSelector('#menuBtn'); await q.waitForTimeout(300); await press(q, 'notes'); for (const x of await faults(q)) bad.push('a page from before the menu: ' + x); ok(!(await q.locator('.crumb a').count()), 'a page from before the menu keeps the old link too'); await q.context().close();
  };
  const all = [waits(700, 15000), waits(2300, 4000), waits(4200, 4000), waits(3800, 4000), waits(4600, 4000), waits(6500, 4000), kept(700), kept(4200), runs, ...screens, closing, step, said, own]; await Promise.all([0, 1, 2, 3].map(async () => { while (all.length) await all.shift()(); }));
  for (const e of errors) for (const x of e) bad.push('error in the page: ' + x); await site.close(); console.log(bad.length ? bad.map(b => 'WRONG: ' + b).join('\n') : `ok: ${app}: the menu, on three screens, English and Hebrew`); process.exit(bad.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
