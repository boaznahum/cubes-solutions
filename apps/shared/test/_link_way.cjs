// A link into the app in the other way (#219): the next cube begins in the reader's own way again, and an advanced reader stays one after a link for beginners. The 2x2, Skewb and bandaged 5x5 have it in link.cjs.
//   NODE_PATH=$(npm root -g) node apps/shared/test/_link_way.cjs APP [live]
const [app, where] = process.argv.slice(2), { open } = require(`../../${app}/test/site.cjs`), link = { 'polaris-cube': 'ready=p02', 'bandaged-3x3-tiles': 'ready=wgr-ubl', 'beginner-3x3': 'ready=c06&step=2.1' }[app];
(async () => {
  const site = await open(where), p = await site.page(), bad = []; await p.waitForFunction(() => document.getElementById('choose').onclick);
  const way = async () => { await p.waitForFunction(() => !document.getElementById('guide').hidden && /^#cube=/.test(location.hash), null, { timeout: 30000 }); await p.waitForTimeout(300); return p.evaluate(() => document.querySelector('[data-way][aria-pressed=true]')?.dataset.way); };
  const begin = async n => { await p.evaluate(() => document.getElementById('choose').click()); await p.waitForSelector('#list button'); await p.evaluate(n => document.querySelectorAll('#list button')[n].click(), n); return way(); }, to = async w => { await p.evaluate(h => { location.hash = h; }, `${link}&way=${w}`); await p.waitForFunction(w => document.querySelector('[data-way][aria-pressed=true]')?.dataset.way === w, w, { timeout: 15000 }).catch(() => bad.push(`the link doesn't open in the way "${w}"`)); return way(); };
  const is = (got, want, what) => { if (got !== want) bad.push(`${what}: ${got}, not ${want}`); };
  is(await begin(0), 'beginner', 'a new reader'); await to('advanced'); is(await begin(2), 'beginner', 'the cube after an advanced link');
  await p.evaluate(() => document.querySelector('[data-way=advanced]').click()); await p.waitForTimeout(300); is(await begin(3), 'advanced', 'the reader chose advanced'); await to('beginner'); is(await begin(2), 'advanced', 'the cube after a link for beginners');
  if (p.errors?.length) bad.push(...p.errors); console.log(bad.length ? bad.map(b => 'WRONG: ' + b).join('\n') : `ok: a link into ${app} keeps the reader's way`); await site.close(); process.exit(bad.length ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
