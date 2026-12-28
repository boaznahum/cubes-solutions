// Is each issue of the Polaris app done? From outside, as a reader on a phone.   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...: only these]
// One test for each issue, by its number. It says FIXED or OPEN; that an issue is open is not an error.
// issues: also compares with GitHub: an open issue of the app without a test here, or "live-check" and not done (exit 1 for each).
const { execFileSync } = require('child_process'), { open, rest, state } = require('./site.cjs'), args = process.argv.slice(2), only = args.filter(a => /^\d+$/.test(a));
const TESTS = {
  154: { says: 'the whole app', test: async ({ page }) => {
    // Its parts one after the other (PLAN.md). The flag went away with 1.0, on Boaz's word: not in the title, not in the two lists of apps.
    const p = await page(), first = await state(p); await p.click('#all'); await rest(p); await p.click('#turnBack'); await rest(p); const s = await state(p), cube = !first.open && s.open && s.moves === "URF'" && !p.errors.length;
    const parts = { 'the live cube': cube, 'Step 1': await p.locator('#guide').count() > 0, 'Step 2': await p.evaluate(async () => { const { SAY } = await import('./src/say.js'); return !!SAY.over.stars; }), 'Step 3': await p.evaluate(async () => { const { SAY } = await import('./src/say.js'); return !!SAY.end?.solved; }), 'the voice': await p.locator('#sound').count() > 0, 'photos': await p.locator('#files').count() > 0, 'no flag "Under construction"': !/Under construction/.test(await p.textContent('#name')) && await p.evaluate(async () => { for (const [f, to] of [['../index.html', 'polaris-cube/'], ['../../guides/index.html', '../apps/polaris-cube/']]) { const li = new DOMParser().parseFromString(await (await fetch(f)).text(), 'text/html').querySelector(`#apps a[href="${to}"]`); if (!li || li.querySelector('.flag')) return false; } return true; }) };
    const l = Object.keys(parts).filter(k => !parts[k]); return [!l.length, l.length ? `there: ${Object.keys(parts).filter(k => parts[k]).join(', ') || 'nothing'}; not yet: ${l.join(', ')}` : 'all its parts are there', cube];
  } },
  188: { says: 'enter the cube by hand', test: async ({ page }) => { const p = await page(undefined, { at: '' }); await p.click('#byHand'); const n = await p.locator('.face button').count(); await p.click('[data-key=colourR]'); await p.click('.face button >> nth=0'); const is = n === 13 && await p.locator('.face .has').count() === 1; return [is, `a side has ${n} fields, and a tap colours one`, !p.errors.length]; } },
  201: { says: 'by hand: "fields", never "squares"', test: async ({ page }) => {      // in both languages, also after a colour is chosen and a field coloured
    const p = await page(undefined, { at: '' }), said = []; await p.click('#byHand'); const look = async () => said.push(await p.locator('#hand').innerText()); await look(); await p.click('[data-key=colourR]'); await look(); await p.click('.face button >> nth=0'); await look();
    await p.evaluate(() => { document.documentElement.lang = 'he'; }); await p.waitForTimeout(300); await look();
    const all = said.join('\n'), bad = /square|משבצ/i.test(all), is = !bad && /field/.test(all) && /שדות|שדה/.test(said[3]); return [is, bad ? 'it still says squares' : is ? 'fields / שדות' : `no word for the fields: ${said[3].slice(0, 200)}`, !p.errors.length]; } },
  196: { says: 'every picture comes back after the background', test: async ({ page }) => {      // the other screens: page.cjs. Here also the two pictures of "Is this your cube?"
    const cube = await page(undefined, { at: '' }), at = await cube.evaluate(async () => { const { FIELDS, read } = await import('./src/hand.js'), { ready } = await import('./src/bank.js'), c = read(ready((await (await fetch('cubes.json')).json())[9])); return '#check=' + FIELDS.map(id => c[id]).join('') + '0'; });
    const said = []; let good = true;
    for (const [what, hash, least] of [['the live cube', '#turn', 3], ['"Is this your cube?"', at, 2]]) {
      const p = await page(undefined, { at: hash }), points = () => p.evaluate(() => [...document.querySelectorAll('canvas')].filter(c => c.clientWidth).map(c => { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) n += d[i] > 128; return n; }));
      await p.waitForTimeout(1500); const was = await points(), none = await p.evaluate(() => { let left = 0; for (const c of document.querySelectorAll('canvas')) { const g = c.getContext('2d'); if (!c.width || !g) continue; g.clearRect(0, 0, c.width, c.height); left += g.getImageData(0, 0, c.width, c.height).data.some(v => v); } return left; });
      await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForTimeout(2500); const now = await points(), ok = was.length >= least && was.every(n => n > 500) && !none && now.join() === was.join() && !p.errors.length; good &&= ok; said.push(`${what}: ${was.length} pictures, ${ok ? 'all back' : `${was} -> ${now}`}`);
    }
    return [good, said.join('; '), good];
  } },
  201: { says: '"By hand" doesn\'t say "squares"', test: async ({ page }) => {      // the fields are stars, corners and leaves. It waits for `words` in ../../shared/byhand.js
    const said = [], errors = [];
    for (const [lang, word] of [['English', /squares?/i], ['Hebrew', /משבצ/]]) { const p = await page(undefined, { at: '' }); errors.push(p.errors); if (lang === 'Hebrew') await p.click('#lang'); await p.click('#byHand'); let text = await p.textContent('#hand'); await p.click('[data-key=colourR]'); await p.click('.face button >> nth=0'); text += await p.textContent('#hand'); if (text.length < 40) throw new Error('no text on the page'); if (word.test(text)) said.push(lang); }
    return [!said.length, said.length ? `it still says it: ${said.join(', ')}` : 'in neither language', !errors.flat().length];
  } },
};
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), done = {}; let bad = 0;
  for (const n of Object.keys(TESTS).filter(n => !only.length || only.includes(n))) {
    let r; try { r = await TESTS[n].test(site); if (r[2] === false) bad++; } catch (e) { r = [false, 'ERROR ' + e.message.split('\n')[0]]; bad++; }      // r[2]: what is on the site already works
    done[n] = r[0]; console.log(`${r[0] ? 'FIXED' : 'OPEN '} #${n} ${TESTS[n].says}: ${r[1]}`);
  }
  if (args.includes('issues')) for (const i of JSON.parse(execFileSync('gh', ['api', 'repos/boaznahum/cubes-solutions/issues?state=open&labels=polaris-app&per_page=100'], { encoding: 'utf8' }))) {
    if (!TESTS[i.number]) { bad++; console.log(`WRONG #${i.number} has no test: ${i.title}`); } else if (i.labels.some(l => l.name === 'live-check') && done[i.number] === false) { bad++; console.log(`WRONG #${i.number} is live-check and not done`); }
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
