// PART=1: every ready cube step by step; PART=2: advanced; PART=3: reloads, "I'm lost" and the screens; without it all, more than two minutes.
// ONLY='^The hardest.*, learn': only the jobs with such a name ("NAME OF THE READY CUBE, learn" or "quick"), to run a red one again.
// Every ready cube through the page to its end, in both ways: is the goal of the last step reached? And in the steps after step 2: "I'm lost", a reload, and small screens.
//   NODE_PATH=$(npm root -g) node test/steps.cjs [live] [OUTDIR]      OUTDIR: for pictures of the small screens
const { devices } = require('playwright'), path = require('path'), { open, ready, next, kept, toTheEnd, done } = require('./site.cjs'), args = process.argv.slice(2), live = args.includes('live'), out = args.find(a => a !== 'live');
const GOAL = 'step 6';      // how far the app goes today: 'step 5', then 'step 6' (site.cjs, done)
const SCREENS = { 'iPhone 13': devices['iPhone 13'], 'iPhone SE': { ...devices['iPhone SE'], viewport: { width: 375, height: 547 } }, 'in the Claude app': { ...devices['iPhone 13'], viewport: { width: 393, height: 480 } }, 'on its side': devices['iPhone 13 landscape'] };
(async () => {
  const site = await open(live ? 'live' : ''); let bad = 0; console.log(site.url); const wrong = t => { bad++; console.log('WRONG: ' + t); };
  const one = await site.page(), bank = await one.evaluate(async () => (await (await fetch('cubes.json')).json()).map(c => c.name)), later = bank.map((name, n) => [name, n]).filter(([name]) => /^Step \d/.test(name)), jobs = [], steps = {};
  /** To the first screen that belongs to a case of a later step, k screens on. */
  const into = async (p, k) => { for (let i = 0; i < 400 && !(await p.evaluate(() => /^Step \d/.test(document.getElementById('where').textContent) && document.getElementById('title').classList.contains('big'))); i++) await next(p); for (let i = 0; i < k; i++) await next(p); };
  const look = async p => `${(await kept(p)).at} ${await p.textContent('#title')} ${p.url().split('#')[1]}`;
  for (const [n, name] of bank.entries()) for (const way of ['learn', 'quick']) jobs.push([`${name}, ${way}`, async () => { const p = await site.page(); await ready(p, n); const e = await toTheEnd(p, way); steps[way] = (steps[way] || 0) + e.steps; if (!done(e.colours)[GOAL]) wrong(`${name}, ${way}: ends at "${e.title}" without ${GOAL}`); return p; }]);
  for (const [name, n] of later) jobs.push([`${name}: reload and lost`, async () => {
    const p = await site.page(); await ready(p, n); await into(p, 1); const was = await look(p); await p.reload(); await p.waitForSelector('#guide:not([hidden])', { timeout: 15000 }); await p.waitForTimeout(300); if (await look(p) !== was || await p.locator('#next').isDisabled()) wrong(`${name}: after a reload "${(await look(p)).slice(0, 40)}", not "${was.slice(0, 40)}", or Next is off`);
    await p.click('#lostBtn'); let back = 0; while (back < 3 && !(await p.locator('#lostNo').isDisabled())) { await p.click('#lostNo'); back++; } if (!back) wrong(`${name}: lost: no turn to go back to`); await p.click('#lostYes'); await p.waitForTimeout(100); const e = await toTheEnd(p, null); if (!done(e.colours)[GOAL]) wrong(`${name}: lost, ${back} turns back, and then "${e.title}" without ${GOAL}`); return p;
  }]);
  for (const [screen, look] of Object.entries(SCREENS)) for (const way of ['learn', 'quick']) jobs.push([`${screen}, ${way}`, async () => {
    const p = await site.page('', look), [name, n] = later[later.length - 1], seen = new Set(); await ready(p, n); await p.click(`[data-way=${way}]`);
    for (let k = 0; k < 90; k++) {
      const r = await p.evaluate(() => { const $ = id => document.getElementById(id), b = $('bar').getBoundingClientRect(), c = $('cube').getBoundingClientRect(), s = $('subtitle'), t = $('title'), w = $('where'); return { wide: document.documentElement.scrollWidth > innerWidth + 1, buttons: b.bottom <= innerHeight + 1, cube: Math.round(c.width), over: c.bottom > b.top + 1 && c.right > b.left, words: s.scrollHeight > s.clientHeight + 2, title: t.scrollWidth > t.clientWidth + 1, says: s.textContent, head: `${w.textContent} | ${t.textContent}`, end: $('title').textContent === 'Step 5 is done' }; });
      for (const [what, is] of [['wider than the screen', r.wide], ['the buttons are off the screen', !r.buttons], ['the cube is under the buttons', r.over], ['the cube is smaller than 120 px', r.cube < 120], ['the sentence is cut', r.words], ['the title is cut', r.title]]) if (is && !seen.has(what)) { seen.add(what); wrong(`${screen}, ${way}: ${what}: ${r.head}: "${r.says}"`); if (out) await p.screenshot({ path: path.join(out, `steps-${screen}-${way}-${seen.size}.png`.replace(/ /g, '-')) }); }
      if (out && k === 6) await p.screenshot({ path: path.join(out, `steps-${screen}-${way}.png`.replace(/ /g, '-')) }); if (r.end) break; await next(p); await p.waitForTimeout(30);
    }
    return p;
  }]);
  const part = +process.env.PART || 0; if (part) jobs.splice(0, jobs.length, ...jobs.filter(([name], i) => (i >= 2 * bank.length ? 3 : i % 2 + 1) === part));
  if (process.env.ONLY) jobs.splice(0, jobs.length, ...jobs.filter(([name]) => new RegExp(process.env.ONLY).test(name))); if (!jobs.length) wrong('nothing to run');
  await Promise.all([0, 1, 2, 3].map(async () => { for (let j; (j = jobs.shift());) try { const p = await j[1](); if (p.errors.length) wrong(`${j[0]}: ${p.errors.join('; ')}`); await p.context().close(); } catch (e) { wrong(`${j[0]}: ${e.message.split('\n')[0]}`); } }));
  await site.close(); console.log(`${bank.length} ready cubes, step by step (${steps.learn || 'not here:'} screens) and advanced (${steps.quick || 'not here'}); reload and "I'm lost" in ${later.length} of them; ${Object.keys(SCREENS).length} screens: ${bad ? 'WRONG' : 'all right'}`); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
