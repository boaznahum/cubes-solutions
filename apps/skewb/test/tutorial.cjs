// The Tutorial and the lessons in the page, on a phone (#230, #267):   NODE_PATH=$(npm root -g) node test/tutorial.cjs [OUTDIR: pictures]
// A new Skewb begins with the introduction, and one tap jumps over it, also when cubes.json comes 3 s late; a turn in each of the four steps -> its lesson -> back by each way: the same page, the same turn, also after a reload in the lesson;
// the page Tutorial: each lesson opens, Back leads to it, "Try it" opens the ready Skewb; both languages; no button cut.
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../shared/test/cubes.cjs'), out = process.argv[2], wrong = [], ok = (is, t) => { console.log((is ? 'ok: ' : 'WRONG: ') + t); if (!is) wrong.push(t); };
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch(), url = `http://localhost:${s.address().port}/apps/skewb/`;
  const open = async (he, size, hash = '', late = 0) => {
    const c = await b.newContext({ viewport: size, isMobile: true, hasTouch: true }), p = await c.newPage(); p.setDefaultTimeout(15000); p.on('pageerror', e => ok(false, e.message)); await p.addInitScript(he => { localStorage.setItem('skewb-lang', he ? 'he' : 'en'); if (!localStorage.getItem('skewb-sound')) localStorage.setItem('skewb-sound', JSON.stringify({ time: 1, on: false })); }, he);
    await p.route('**/src/app.js*', async r => { const a = await r.fetch(); await r.fulfill({ response: a, body: await a.text() + '\nwindow.app = { steps: () => steps, at: () => at, halt, resume, lessons, to: (i, n) => { at = i; resume(n, n !== null); }, now: () => `${steps[at].lesson || steps[at].stage} ${at} ${waits} ${packed(drawing.last[0])}` };' }); });
    if (late) await p.route('**/cubes.json', async r => { await new Promise(x => setTimeout(x, late)); await r.continue().catch(() => {}); });
    await p.goto(url + hash); await p.waitForFunction(() => window.app); return p;
  }, snap = (p, n) => out && p.screenshot({ path: path.join(out, `lesson-${n}.png`) }), cut = p => p.evaluate(() => [...document.querySelectorAll('#beside button, #tutorial button, #tutorial b, #tutorial span, #lesson')].filter(e => e.offsetWidth && (e.scrollWidth > e.clientWidth + 1 && e.clientWidth || e.getBoundingClientRect().right > innerWidth || e.getBoundingClientRect().left < 0)).map(e => e.textContent));
  const begin = async he => {
    const name = he ? 'Hebrew' : 'English', p = await open(he, he ? { width: 320, height: 568 } : { width: 390, height: 664 }, '', 3000), t = Date.now(); await p.click('#scramble'); await p.click('#mixGo'); await p.waitForSelector('#beside button:visible'); const ms = Date.now() - t;
    ok(ms < 2500 && /^puzzle/.test(await p.evaluate(() => app.now())), `${name}: a new Skewb begins with the introduction, after ${ms} ms, cubes.json 3 s late`); await p.waitForTimeout(700); await snap(p, `intro-${name}`); ok(!(await cut(p)).length, `${name}: the introduction, nothing cut ${await cut(p)}`);
    await p.click('#beside button'); await p.waitForFunction(() => app.now().startsWith('start 0')); ok(await p.locator('#beside button').innerText() === (he ? 'לקרוא את הסיבובים' : 'Read the moves'), `${name}: one tap, and the Skewb itself is there`); await p.waitForTimeout(600); ok(/^#cube=/.test(await p.evaluate(() => location.hash)), `${name}: its address`);
    await p.click('#restart'); await p.click('#learn'); await snap(p, `tutorial-${name}`); ok(await p.locator('#tutorial .lesson').count() === 8 && !(await cut(p)).length, `${name}: the Tutorial, eight rows ${await cut(p)}`);
    for (const id of ['puzzle', 'moves', 'steps.2', 'hold', 'star']) { await p.click(`#tutorial [data-lesson="${id}"]`); await p.waitForFunction(id => app.now().startsWith(id.split('.')[0]), id); await p.waitForTimeout(900); await snap(p, `${id}-${name}`); await p.click('#out'); await p.waitForSelector('#tutorial:visible'); } ok(true, `${name}: each lesson opens, Back leads to the Tutorial`);
    await p.locator('#tutorial .try').nth(2).click(); await p.waitForFunction(() => app.now().startsWith('top')); ok(true, `${name}: "Try it" beside Step 3 opens the ready Skewb there`); await p.context().close();
  };
  const back = async (stage, lesson) => {
    const p = await open(false, { width: 390, height: 664 }, '#ready=c05'); await p.waitForFunction(() => app.steps().length > 9);
    const was = await p.evaluate(stage => { const i = app.steps().findIndex(x => x.stage === stage && x.turn.length > 1); app.halt(); app.to(i, 2); return app.now(); }, stage), help = async () => { await p.click('#beside button'); await p.waitForFunction(l => app.now().startsWith(l), lesson); };
    for (const [how, go] of [['"To your step"', () => p.click('#beside button')], ['Back at the top', () => p.click('#out')], ["the phone's Back", () => p.goBack()], ['the end of the lesson', async () => { for (let k = 0; k < 40 && !(await p.evaluate(s => app.now().startsWith(s), stage)); k++) { await p.evaluate(() => { const n = document.getElementById('next'); n.click(); }); await p.waitForTimeout(60); } }], ['a reload', () => p.reload()]]) {
      await help(); await p.waitForTimeout(150); await go(); await p.waitForFunction(s => window.app?.steps().length && app.now().startsWith(s), stage).catch(() => {}); await p.waitForTimeout(150); const now = await p.evaluate(() => app.now()); ok(now === was, `${stage}, ${lesson}: ${how}: the same turn ${now === was ? '' : `${was} -> ${now}`}`); if (now !== was) break;
    }
    await p.context().close();
  };
  await Promise.all([begin(false), begin(true), back('white', 'moves'), back('yellow', 'hold')]); await Promise.all([back('top', 'star'), back('sides', 'star')]);
  console.log(wrong.length ? `${wrong.length} wrong` : 'all right'); await b.close(); s.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
