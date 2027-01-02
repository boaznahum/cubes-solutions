// A link into the app (link.js, #219) in the page itself: a new visitor, another link while the guiding is open, the other way, a reload, a step or a cube that isn't there, Hebrew; and the reader's own cube stays. Which page each link opens: the app's test/link.mjs.
//   NODE_PATH=$(npm root -g) node apps/shared/test/link.cjs APP [live] [OUTDIR for pictures]
const [app, ...rest] = process.argv.slice(2), { devices } = require('playwright'), path = require('path'), { open, ready, next } = require(`../../${app}/test/site.cjs`), out = rest.find(a => a !== 'live'), bad = [];
const APPS = {      // two links: what the top line and the heading say; the second one in the other way
  'beginner-3x3': { one: ['ready=c06&step=2.1', 'Step 2 of 6', 'White-red-green corner'], two: ['ready=c05&step=5&way=advanced', 'Step 5 of 6', 'Corners to their places'], end: 'ready=c06&step=1.9' },
  '2x2': { one: ['ready=c08&step=1.3', 'Step 1 of 3', 'White-blue-orange corner'], two: ['ready=c04&step=2&way=advanced', 'Step 2 of 3', 'Corners to their places'], end: 'ready=c08&step=1.9' },
  '2x2x3': { one: ['ready=c08&step=1.2', 'Step 1 of 3', 'D'], two: ['ready=c06&step=2&way=advanced', 'Step 2 of 3', 'The corners in order'], end: 'ready=c08&step=1.9' },
  'redi-barrel': { one: ['ready=c08&step=1.4', 'Step 1 of 3', 'The place to fill'], two: ['ready=c06&step=2&way=advanced', 'Step 2 of 3', 'Turn it over'], end: 'ready=c08&step=1.99' },
  skewb: { one: ['ready=c05&step=1.3', 'Step 1 of 4', 'The next corner'], two: ['ready=c04&step=2&way=advanced', 'Step 2 of 4', 'Yellow corners'], end: 'ready=c05&step=1.9' },
  'bandaged-5x5-step2': { one: ['ready=c23&step=4.2', 'Step 4', '5 yellow pieces not on top yet'], two: ['ready=c21&step=6a&way=advanced', 'Step 6a', 'The side edges'], end: 'ready=c23&step=4.99' } }, A = APPS[app];
const EXAMPLE = 'This is an example.', HE = 'זו דוגמה.';
(async () => {
  if (!A) { console.log(`WRONG: ${app} is not in the list of this test`); process.exit(1); }
  const site = await open(rest.includes('live') ? 'live' : undefined), look = { ...devices['iPhone 13'] }, see = p => p.evaluate(() => { const t = i => document.getElementById(i)?.innerText.trim() || ''; return { where: t('where'), title: t('title'), said: t('part') + ' ' + t('lines'), way: document.querySelector('[data-way][aria-pressed=true]')?.dataset.way }; });
  const shown = async (p, where, title, what) => { const ok = await p.waitForFunction(([w, t]) => !document.getElementById('guide').hidden && document.getElementById('where').innerText.trim().startsWith(w) && document.getElementById('title').innerText.trim() === t, [where, title], { timeout: 15000 }).then(() => true, () => false), s = await see(p); if (!ok) bad.push(`${what}: ${JSON.stringify(s)}`); return s; };
  const to = (p, hash) => p.evaluate(h => { location.hash = h; }, hash), errors = p => { if (p.errors.length) bad.push(...p.errors); };
  await Promise.all([
    async () => {      // a new visitor, then other links in the same page
      const p = await site.page('#' + A.one[0], look); let s = await shown(p, A.one[1], A.one[2], 'a new visitor'); if (!s.said.includes(EXAMPLE)) bad.push(`it doesn't say that it is an example: "${s.said}"`); if (!/beginner|learn/.test(s.way)) bad.push(`the way is ${s.way}`); if (out) await p.screenshot({ path: path.join(out, `link-${app}.png`) });
      await next(p); await p.waitForTimeout(300); if ((await see(p)).said.includes(EXAMPLE)) bad.push('the line stays on the next page');
      await to(p, A.two[0]); s = await shown(p, A.two[1], A.two[2], 'another link while the guiding is open'); if (!/advanced|quick/.test(s.way)) bad.push(`the second link: the way is ${s.way}`); if (!s.said.includes(EXAMPLE)) bad.push('the second link: no line');
      await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(400); const again = await see(p); if (again.where !== s.where || again.title !== s.title) bad.push(`a reload goes elsewhere: ${JSON.stringify(again)}`);
      await to(p, 'ready=nothing'); await p.waitForSelector('#bank:not([hidden])', { timeout: 8000 }).catch(() => bad.push('no such cube: the list is not there')); errors(p);
    },
    async () => {      // the reader's own cube
      const p = await site.page('', look); await ready(p, 1); await next(p); const kept = () => p.evaluate(() => Object.values(localStorage).join().match(/"from":"bank"/g)?.length || 0); await to(p, A.one[0]); await shown(p, A.one[1], A.one[2], 'after another cube'); await p.waitForTimeout(300); const n = await kept(); if (n < 2) bad.push(`the cube before the link is not kept: ${n}`);
      await to(p, A.end); await p.waitForTimeout(1500); const s = await see(p); if (/^(Step \d)/.test(s.where) && s.title === A.one[2]) bad.push('no such step: not the first page'); errors(p);
    },
    async () => {      // a link in the other way: the next cube begins in the reader's own way again, also after a reload, unless the reader chooses a way there
      const p = await site.page('', look), way = async () => (await see(p)).way, begin = async n => { await p.evaluate(() => document.getElementById('choose').click()); await p.waitForSelector('#list button'); await p.evaluate(n => document.querySelectorAll('#list button')[n].click(), n); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(600); return way(); };
      const own = await begin(0), link = async () => { await to(p, A.two[0]); await shown(p, A.two[1], A.two[2], 'a link in the other way'); await p.waitForTimeout(300); return way(); }, its = await link(); if (its === own) bad.push('the link is not in the other way');
      const next1 = await begin(1); if (next1 !== own) bad.push(`after a link in the other way the next cube begins as ${next1}, the reader had ${own}`);
      await link(); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(600); if (await way() !== its) bad.push('a reload changes the way of the link'); const next2 = await begin(2); if (next2 !== own) bad.push(`after a link and a reload the next cube begins as ${next2}, the reader had ${own}`);
      await p.evaluate(w => document.querySelector(`[data-way=${w}]`).click(), its); await p.waitForTimeout(500); const next3 = await begin(3); if (next3 !== its) bad.push(`the reader chose ${its}, and the next cube begins as ${next3}`); errors(p);
    },
    async () => {      // Hebrew, chosen before
      const p = await site.page('', { ...look, viewport: { width: 320, height: 568 } }); await p.click('#lang'); await p.waitForTimeout(300); await to(p, A.one[0]); await p.waitForSelector('#guide:not([hidden])', { timeout: 15000 }); await p.waitForTimeout(600); const s = await see(p); if (!s.said.includes(HE)) bad.push(`Hebrew: "${s.said}"`); if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) bad.push('Hebrew, 320 px: wider than the screen'); if (out) await p.screenshot({ path: path.join(out, `link-${app}-he.png`) }); errors(p);
    },
  ].map((f, i) => f().catch(e => bad.push(`part ${i + 1} stopped: ${e.message.split('\n')[0]}`))));
  console.log(bad.length ? bad.map(b => 'WRONG: ' + b).join('\n') : `ok: links into ${app}`); await site.close(); process.exit(bad.length ? 1 : 0);
})();
