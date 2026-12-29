// "My cubes" in one app, as a reader (#140, #20, #43, #46): cubes come into the list, five without a name stay, a name, the trash, a reload, a browser that keeps nothing, broken data; and the store by itself.
//   NODE_PATH=$(npm root -g) node apps/shared/test/cubes.cjs APP [live: the app on the site]
// Does the page look and keep exactly as before a change? tools/cube-infra/same_cubes.cjs, with the same walk.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' };
const serve = root => new Promise(r => { const s = http.createServer((q, a) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { a.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); a.end(d); }); }).listen(0, () => r(s)); });
/** A phone that has never seen the page. Its clock stands still, and goes on by a minute with later(): so two versions of an app keep the same times. shut: the browser keeps nothing. */
async function visit(b, url, { width = 390, height = 664, he = false, shut = false } = {}) {
  const c = await b.newContext({ viewport: { width, height }, hasTouch: true, isMobile: true }), p = await c.newPage(), errors = []; p.on('pageerror', e => errors.push(e.message));
  await p.addInitScript(() => { const at = () => +(sessionStorage.getItem('test-time') || 1.7e12); Date.now = at; window.later = () => sessionStorage.setItem('test-time', at() + 60000); });
  if (shut) await p.addInitScript(() => Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('denied', 'SecurityError'); } }));
  if (/polaris/.test(url)) await require('../../polaris-cube/test/site.cjs').discs(p, url);      // a computer without a graphics card needs a second for a picture of it: discs instead
  await p.goto(url); await p.waitForSelector('#mine:visible'); await p.waitForLoadState('networkidle'); if (he) { await p.click('#lang'); await p.waitForTimeout(200); }
  const own = p.locator('#mineList .own'), t = { p, errors, own, later: () => p.evaluate(() => later()), hash: () => p.evaluate(() => decodeURIComponent(location.hash)),
    list: async () => { await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); }, back: () => p.click('#mineBack'), names: () => p.locator('#mineList .pick b').allTextContents(),
    guiding: async () => { await p.waitForSelector('#guide:not([hidden])'); await p.waitForFunction(() => /^#cube=/.test(location.hash)); },
    /** Ready cube n from the first screen, some pages on, and back to the first screen. Returns the address it had. */
    begin: async (n, pages = 0) => { await t.later(); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(n).click(); await t.guiding(); return t.on(pages); },
    on: async pages => {
      await p.evaluate(async pages => { const $ = id => document.getElementById(id), at = () => location.hash.split(';')[2]; for (; pages > 0; pages--) { const was = at(); for (let k = 0; at() === was; k++) { if (k > 1500) throw new Error('Next does not work'); if (!$('next').disabled) $('next').click(); else if (/^(Pause|הפסקה|השהיה|עצירה)/.test($('pause').textContent + $('pause').ariaLabel)) $('pause').click(); await new Promise(r => setTimeout(r, 20)); } } }, pages);
      const h = await t.hash(); await p.click('#restart'); await p.waitForSelector('#mine:visible'); return h; },
    pencil: n => own.nth(n).locator('.link').first().click(), trash: n => own.nth(n).locator('.link').last().click(), open: async n => { await t.later(); await own.nth(n).locator('.pick').click(); await t.guiding(); } };
  return t;
}
/** The walk of the reader. see(name): between the steps, for who compares. Returns what is wrong. */
async function walk(b, url, app, see = async () => {}) {
  const wrong = [], ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${app}: ${what}`); if (!is) wrong.push(what); }, byTime = app.startsWith('bandaged');      // there the list is by time alone; elsewhere those with a name come last
  const reader = async () => {
    const t = await visit(b, url), { p, own } = t; await t.list(); ok(await p.locator('#mineNone').isVisible() && await p.locator('#mineHow').isHidden() && await p.locator('#mineLost').isHidden() && !await own.count(), 'nothing begun: the list says so'); await see('empty', t); await t.back();
    const first = await t.begin(0, 2); await t.begin(1, 1); await t.list(); ok(await own.count() === 2, 'two cubes begun: both are there'); await see('two', t);
    await t.pencil(1); await p.waitForSelector('.naming'); ok(await p.evaluate(() => document.activeElement === document.querySelector('.naming input')), 'the pencil: a field for the name, ready to write'); await see('the field', t);
    await p.fill('.naming input', '   '); await p.keyboard.press('Enter'); ok(await p.locator('.naming').isVisible(), 'an empty name is not taken'); await p.locator('.naming button').last().click(); ok(!await p.locator('.naming').count() && await own.count() === 2, 'Cancel: nothing has changed'); await see('cancelled', t);
    await t.pencil(1); await p.fill('.naming input', ' My <b>first</b> one '); await p.keyboard.press('Enter'); await p.waitForSelector('.naming', { state: 'detached' }); ok((await t.names())[1] === 'My <b>first</b> one', 'it has its name, as it was written'); await see('named', t); await t.back();
    for (const n of [2, 3, 4, 5, 6]) await t.begin(n); await t.list(); const all = await t.names(); ok(all.length === 6 && all.includes('My <b>first</b> one'), `five others after it: the last five stay, and the one with a name (${all.length})`); await see('six', t);
    const mine = all.indexOf('My <b>first</b> one'); ok(mine === 5, 'it is the last of the list'); await t.open(mine); const again = await t.hash(), short = h => byTime ? h : h.replace(/;[^;]*/, ''); ok(short(again).split(';')[byTime ? 2 : 1] === short(first).split(';')[byTime ? 2 : 1] && again.split(';').at(-1) === first.split(';').at(-1), 'it goes on where it was'); await p.reload(); await t.guiding(); ok(await t.hash() === again, 'a reload keeps it'); await t.on(1);
    await t.list(); const now = await t.names(), k = now.indexOf('My <b>first</b> one'); ok(now.length === 6 && k === (byTime ? 0 : 5), 'after more pages still one row'); await see('after a reload', t);
    await t.pencil(k); ok(await p.inputValue('.naming input') === 'My <b>first</b> one', 'the field begins with its name'); await p.fill('.naming input', 'Renamed'); await p.locator('.naming .go').click(); await p.waitForSelector('.naming', { state: 'detached' }); ok((await t.names())[k] === 'Renamed', 'another name');
    await t.trash(k); ok(await own.count() === 6 && /Renamed/.test(await own.nth(k).textContent()) && await own.nth(k).locator('button').count() === 2, 'the trash asks first'); await see('the question', t); await own.nth(k).locator('button').last().click(); ok(await own.count() === 6, 'No: nothing is gone');
    await t.trash(k); await own.nth(k).locator('button').first().click(); await p.waitForFunction(() => document.querySelectorAll('#mineList .own').length === 5); const left = await t.names(); ok(!left.includes('Renamed') && left.length === 5, 'Yes: it is gone, and no other'); await see('five', t);
    await t.trash(0); await own.nth(0).locator('button').first().click(); await p.waitForFunction(() => document.querySelectorAll('#mineList .own').length === 4); await see('four', t); await t.back(); await t.begin(3); await t.list(); ok(await own.count() === 4, 'the same ready cube again: no second row'); await see('the same again', t);
    await p.goto('about:blank'); await p.goto(url); await p.waitForSelector('#mine:visible'); await t.list(); ok(await own.count() === 4, 'opened again: all there'); await see('opened again', t); ok(!t.errors.length, `no error ${t.errors}`);
  };
  const other = async (name, look, says) => { const t = await visit(b, url, look), { p, own } = t; await t.begin(0, 1); await t.begin(1); await t.list(); await see(name, t); await t.pencil(0); await see(name + ', the field', t); await p.locator('.naming button').last().click(); await t.trash(0); await see(name + ', the question', t); await own.nth(0).locator('button').last().click(); await says(t); ok(!t.errors.length, `${name}: no error ${t.errors}`); };
  await Promise.all([reader(),
    other('small, Hebrew', { width: 320, height: 568, he: true }, async ({ p }) => { const text = await p.locator('#library').innerText(), wide = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth); ok(!wide && !/[a-z]{3}/i.test(text), 'small, Hebrew: it fits, and no English is left'); }),
    other('keeps nothing', { shut: true }, async ({ p, own }) => ok(await own.count() === 2 && await p.locator('#mineLost').isVisible(), 'a browser that keeps nothing: both are there until it is closed, and the page says so')),
    (async () => { const t = await visit(b, url), { p } = t; await t.begin(0); const keys = await p.evaluate(() => Object.keys(localStorage)); for (const x of ['{', '"a"', '{"a":1}', '{"list":[null,{}]}', '[1,null,{}]']) { await p.goto('about:blank'); await p.goto(url); await p.waitForSelector('#mine:visible'); await p.evaluate(([keys, x]) => keys.filter(k => !/-(lang|sound|pace)$/.test(k)).forEach(k => localStorage.setItem(k, x)), [keys, x]); await p.reload(); await p.waitForSelector('#mine:visible'); await t.list(); ok(!await t.own.count() && !t.errors.length, `broken data ${x}: an empty list ${t.errors}`); } })()]);
  return wrong;
}
/** The store alone, without an app. */
async function alone(b, at) {
  const p = await b.newPage(); await p.goto(at + 'apps/shared/marks.js');
  const got = await p.evaluate(async () => {
    const { store } = await import('./cubes.js'), out = {}; let now = 1000; Date.now = () => now += 10; localStorage.clear(); const copied = [], own = () => store({ key: 't', start: k => k.parts[0], old: ['t-old'], copy: k => copied.push(k) }), s = own(), k = (name, from = 'bank', more = {}) => ({ parts: [name], from, id: s.idFor({ parts: [name] }), ...more }), starts = () => s.recent().map(x => x.parts[0]).join('');
    localStorage['t-old'] = JSON.stringify({ parts: ['O'], from: 'photos', time: 1 }); out.old = starts(); s.save(k('P', 'photos')); for (const n of 'abcdef') { now += 1000; s.save(k(n)); } out.few = starts(); out.oldGone = !s.last('t-old');
    s.call(s.recent()[5], 'photo'); out.named = [starts(), s.named().map(x => x.name).join()]; now += 1000; s.save({ ...s.named()[0], name: undefined, at: 7 }); out.more = [s.named()[0].name, s.named()[0].at, s.named().length]; out.sameId = s.idFor({ parts: ['f'] }) === s.recent()[0].id;
    s.remove(s.recent()[0]); out.removed = starts(); s.remove(s.named()[0]); out.none = [s.named().length, s.last(), s.way()]; out.again = own().recent().map(x => x.parts[0]).join(''); out.copied = [...new Set(copied)].sort().join(); return out;
  });
  const want = { old: 'O', few: 'fedcbP', oldGone: true, named: ['fedcb', 'photo'], more: ['photo', 7, 1], sameId: true, removed: 'edcb', none: [0, null, 'beginner'], again: 'edcb', copied: 't,t-mine,t-old,t-recent' }, wrong = Object.keys(want).filter(n => JSON.stringify(want[n]) !== JSON.stringify(got[n]));
  console.log(wrong.length ? `WRONG: the store: ${wrong.map(n => `${n}: ${JSON.stringify(got[n])}, not ${JSON.stringify(want[n])}`).join('; ')}` : 'ok: the store: five and the newest from photos, a name, the same cube once, the trash, an old key'); return wrong;
}
module.exports = { serve, walk };
if (require.main === module) (async () => {
  const app = process.argv[2], live = process.argv[3] === 'live', SITE = 'https://boaznahum.github.io/cubes-solutions/'; if (!app) { console.error('APP is missing'); process.exit(2); }
  const s = await serve(path.join(__dirname, '../../..')), at = `http://localhost:${s.address().port}/`, b = await chromium.launch(live && process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY } } : {}), wrong = [...live ? [] : await alone(b, at), ...await walk(b, `${live ? SITE : at}apps/${app}/`, app)];
  await b.close(); s.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
