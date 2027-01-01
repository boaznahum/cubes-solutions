// The lines of how-to-create-a-cube/CAPABILITIES.md, column "polaris app", that had no test (PLAN.md, line 3).   NODE_PATH=$(npm root -g) node test/cells.cjs [live]
// ok / WRONG: a line that says "yes". TODO: what is missing of a line that says "todo": no error, but the cell stays "todo" until this says nothing is missing.
const { open } = require('./site.cjs');
let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; }, todo = what => console.log(`TODO  ${what}`);
const ready = async (page, at, look) => { const p = await page(look, { at }); await p.waitForSelector('#guide:not([hidden])'); return p; };
(async () => {
  const site = await open(process.argv.includes('live') ? 'live' : ''), { page } = site;

  // "The introduction is a step of its own before Step 1, and can be skipped: Skip intro"
  for (const [width, height, he] of [[390, 664, false], [320, 568, true]]) {
    const p = await ready(page, '#ready=p01', { viewport: { width, height }, hasTouch: true }); if (he) await p.click('#lang2');
    const r = await p.evaluate(async () => { const order = [...new Set(app.steps.map(s => s.stage))], wrong = []; let intro = 0;
      for (let i = 0; i < app.steps.length; i++) { app.go(i); const b = document.getElementById('skipIntro'), r = b.getBoundingClientRect(), is = app.steps[i].stage === 'intro'; if (is) intro++; if (is !== (!b.hidden && r.width > 0) || is && (r.height < 44 || r.right > innerWidth || r.left < 0)) wrong.push(i); }
      return { order, wrong, intro }; });
    let lands = 0; for (const i of [0, Math.floor(r.intro / 2), r.intro - 1]) { await p.evaluate(i => app.go(i), i); await p.evaluate(() => document.getElementById('skipIntro').click()); if (await p.evaluate(() => app.steps[app.at].stage) === 'start') lands++; }
    ok(r.order.slice(0, 3).join() === 'intro,start,corners' && !r.wrong.length && lands === 3 && !p.errors.length, `Skip intro, ${width}${he ? ' Hebrew' : ''}: ${r.intro} pages before the cube; the button on each of them and on no other (${r.wrong.length} wrong); from the first, a middle and the last one to the cube: ${lands} of 3 ${p.errors}`);
  }

  // "Advanced starts from what is done already; the beginner always at the same place"
  {
    const p = await page(undefined, { at: '' }), r = await p.evaluate(async () => {
      const load = f => import(new URL(f, location.href.split(/[?#]/)[0]).href), { script } = await load('src/script.js'), { ready } = await load('src/bank.js'), { step } = await load('src/cube.js'), l = await (await fetch('cubes.json')).json(), order = ['corners', 'stars', 'leaves'], wrong = []; let states = 0;
      const turns = (steps, stage) => steps.filter(s => s.stage === stage).reduce((n, s) => n + s.turn.filter(m => m.kind !== 'hold').length, 0), corners = steps => steps.filter(s => s.stage === 'corners' && s.big).length;
      for (const c of l) { const whole = script(ready(c), 'beginner', {});
        for (const [i, s] of whole.entries()) { const before = whole[i - 1]; if (!before || !order.includes(before.stage)) continue;
          const over = before.stage !== s.stage, corner = before.stage === 'corners' && before.big; if (!over && !corner) continue;
          for (const way of ['beginner', 'advanced']) { states++; const now = script(s.cube, way, {}), done = order.slice(0, order.indexOf(before.stage) + (over ? 1 : 0));
            if (done.some(stage => turns(now, stage))) wrong.push(`${c.id} ${way}, ${done.at(-1)} done: turned again`);
            if (corner && !over && corners(now) > corners(whole.slice(i))) wrong.push(`${c.id} ${way}: a corner that is done is done again`); } } }
      return { states, wrong: wrong.slice(0, 4), many: wrong.length };
    });
    ok(r.states > 40 && !r.many && !p.errors.length, `Advanced and Beginner start from what is done: ${r.states} half-solved cubes, ${r.many} begin again ${r.wrong.join('; ')}`);
  }

  // "One way to do one job; the beginner turns the whole cube rather than use moves on the back". The Back turn B of Step 3 is Boaz's own method (#227).
  {
    const p = await page(undefined, { at: '' }), r = await p.evaluate(async () => {
      const load = f => import(new URL(f, location.href.split(/[?#]/)[0]).href), { script } = await load('src/script.js'), { ready } = await load('src/bank.js'), l = await (await fetch('cubes.json')).json(), turns = {};
      for (const c of l) for (const s of script(ready(c), 'beginner', {})) if (['corners', 'stars', 'leaves'].includes(s.stage)) for (const m of s.turn) if (m.kind === 'turn') (turns[s.stage] ||= new Set()).add(m.what);
      return Object.fromEntries(Object.entries(turns).map(([k, v]) => [k, [...v].sort().join(' ')]));
    });
    ok(r.corners === "URF URF'" && r.stars === "ULF ULF' URF URF'" && r.leaves === "ULB ULB'" && !p.errors.length, `One way, and no turn on the back but Step 3's B: turns of Step 1 "${r.corners}", Step 2 "${r.stars}", Step 3 "${r.leaves}"`);
  }

  // "A part that is done twice, for two places, says which time it is ("part 1 of 2"), and a turn of the whole cube between them says what goes where": Step 3, the first four corners and the last four
  {
    const p = await page(undefined, { at: '' }), r = await p.evaluate(async () => {
      const load = f => import(new URL(f, location.href.split(/[?#]/)[0]).href), { script } = await load('src/script.js'), { ready } = await load('src/bank.js'), { SAY } = await load('src/say.js'), l = await (await fetch('cubes.json')).json(), n = { beginner: [0, 0], advanced: [0, 0] }; let titled = 0;
      for (const way of ['beginner', 'advanced']) for (const c of l) { const s = script(ready(c), way, {}).filter(x => x.stage === 'leaves'), t = s.flatMap(x => x.acts.map(a => a.say || a)); if (!s.some(x => /of 2: the last/.test(x.part))) continue; /* its last four need nothing: nothing to say (fours.mjs looks at many cubes) */ n[way][0]++; if (t.includes(SAY.leaf.last4) || t.includes(SAY.leaf.wait4)) n[way][1]++; if (s.some(x => /part [12] of 2|(first|last) four/i.test(`${x.title} ${x.part}`))) titled++; }
      return { ...n, titled };
    });
    const there = r.beginner[0] > 3 && r.titled === r.beginner[0] + r.advanced[0] && r.beginner[0] === r.beginner[1] && r.advanced[0] === r.advanced[1];
    if (there) ok(true, 'Step 3 says which four it is on');
    else todo(`Step 3, first four / last four: the title or the line say it in ${r.titled} solves; the sentence "now the last four" comes in ${r.beginner[1]} of ${r.beginner[0]} Beginner solves and ${r.advanced[1]} of ${r.advanced[0]} Advanced ones`);
  }

  // "The Tutorial has lessons that are played on the page of the guiding, with its buttons: each sentence with its own outlines, every turn on a page of its own; a link opens one page of a lesson"
  {
    const p = await page(undefined, { at: '' }); await p.click('#tutorialLink'); await p.click('#puzzle'); await p.waitForSelector('#guide:not([hidden])');
    const bar = await p.evaluate(() => ['first', 'back', 'pause', 'next', 'fast'].every(id => document.getElementById(id).clientWidth)), back = await p.isVisible('#lessonBack');
    const q = await ready(page, '#learn=puzzle&step=gaps'), gaps = await q.evaluate(() => app.steps[app.at].id), m = await ready(page, '#learn=moves&step=Rp'), rp = await m.evaluate(() => app.steps[app.at].title);
    ok(bar && back && gaps === 'gaps' && rp === "R'" && !p.errors.length && !q.errors.length && !m.errors.length, `Lessons on the page of the guiding, with its buttons and "Back"; a link opens one page: ${gaps}, ${rp}`);
    const r = await p.evaluate(async () => { const { LESSONS, lesson } = await import(new URL('src/lesson.js', location.href.split(/[?#]/)[0]).href), all = Object.keys(LESSONS).flatMap(n => lesson(n).map(s => ({ n, s }))); return { pages: all.length, many: all.filter(x => x.s.turn.length > 1).length, most: Math.max(...all.map(x => x.s.turn.length)), noId: all.filter(x => !x.s.id).length }; });
    if (r.many || r.noId) todo(`Lessons: ${r.many} of ${r.pages} pages play more than one turn (up to ${r.most}); ${r.noId} pages have no name for a link`); else ok(true, 'every turn on a page of its own, every page with a link');
  }

  await site.close(); console.log(bad ? `${bad} WRONG` : 'all ok'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
