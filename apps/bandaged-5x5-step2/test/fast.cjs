// ">>" (#84): always there beside Next; a tap, at any moment, stops the voice and runs to the start of the next sub-step, and no further; Pause stops it.
//   NODE_PATH=$(npm root -g) node test/fast.cjs [learn|quick]
const { devices } = require('playwright'), { open, ready } = require('./site.cjs');
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  await Promise.all((process.argv[2] ? [process.argv[2]] : ['learn', 'quick']).map(async way => {
    const p = await site.page('', devices['iPhone 13']); await ready(p, 5); await p.click(`[data-way=${way}]`); await p.waitForTimeout(300);
    const starts = await p.evaluate(async () => {       // where the sub-steps begin, by the page's own files
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { script, starts } = await load('guide.js'), { Cube } = await load('cube.js'), { readPage, readLater } = await load('page.js'), k = JSON.parse(localStorage.getItem('bandaged-step2'));
      const text = async f => (await fetch('../../guides/' + f)).text(), page = await text('bandaged-5x5/index.html'), later = readLater(page, JSON.parse(await text('bandaged-5x5/algs.json')), await text('beginner-3x3/index.html')), steps = script(new Cube(k.colours, k.tiles), readPage(page).cases, k.way, k.from, later);
      return steps.map((s, i) => starts(steps, i));
    });
    const now = () => p.evaluate(() => { const $ = id => document.getElementById(id), f = $('fast'), n = $('next'); return { at: JSON.parse(localStorage.getItem('bandaged-step2')).at, rush: f.getAttribute('aria-pressed') === 'true', fast: f.offsetParent !== null && !f.disabled, next: n.offsetParent !== null, pause: $('pause').textContent, title: $('title').textContent.trim(), end: $('skip').hidden, left: Math.round(f.getBoundingClientRect().left) }; });
    const wrong = [], seen = {}, place = (await now()).left; let taps = 0;
    const WHEN = [['at once', 0], ['while it talks', 700], ['later', 2500], ['when it waits', -1], ['after Pause', -2]];
    for (let k = 0; k < 40 && wrong.length < 4; k++) {
      const [when, ms] = WHEN[k % WHEN.length];
      if (ms > 0) await p.waitForTimeout(ms); else if (ms === -1) await p.waitForFunction(() => document.getElementById('pause').textContent === 'Repeat', null, { timeout: 25000 }).catch(() => 0); else if (ms === -2) { if ((await now()).pause === 'Pause') await p.click('#pause'); }
      const was = await now(), to = starts.findIndex((s, i) => s && i > was.at), name = `${way}, ${when}, screen ${was.at} ("${was.title.slice(0, 24)}")`; if (to < 0) break;
      if (!was.fast || !was.next || was.left !== place) { wrong.push(`${name}: the button is not there, or moved`); break; }
      await p.click('#fast'); taps++; seen[when] = (seen[when] || 0) + 1; const said = await p.evaluate(() => (window.played || []).length), t0 = Date.now(); let s = await now();
      if (k % 7 === 3 && s.rush) {      // Pause in the run: it stops at once; ">>" goes on
        await p.click('#pause'); await p.waitForTimeout(700); const a = await now(); await p.waitForTimeout(700); const b = await now(); if (a.at !== b.at || b.pause === 'Pause' && b.at < to) wrong.push(`${name}: Pause does not stop the run (${a.at}, ${b.at})`);
        if (b.at < to) await p.click('#fast'); s = await now(); seen.paused = (seen.paused || 0) + 1;
      }
      while ((s.at < to || s.rush) && Date.now() - t0 < 240000) { await p.waitForTimeout(60); s = await now(); }
      if (s.at !== to && !(s.at > to && !starts.slice(to + 1, s.at + 1).includes(true))) wrong.push(`${name}: it ran to ${s.at} ("${s.title.slice(0, 24)}"), not to ${to}`);
    }
    await p.click('#skip').catch(() => 0);
    for (let k = 0; k < 9 && !(await now()).end; k++) { await p.click('#skip'); await p.waitForTimeout(150); }
    await p.click('#back'); await p.waitForTimeout(200); const before = await now(); await p.click('#fast'); await p.waitForFunction(() => document.getElementById('pause').textContent === 'Repeat' && document.getElementById('fast').disabled, null, { timeout: 60000 }).catch(() => wrong.push('at the end ">>" is still on')); const last = await now(); if (last.rush || last.at !== starts.length - 1) wrong.push(`from ${before.at} it ran to ${last.at}, not to the end (${starts.length - 1})`);
    wrong.push(...p.errors); ok(!wrong.length, `${way}: ${taps} taps, ${JSON.stringify(seen)}; ${wrong.join('; ') || 'each one ran to the start of the next sub-step'}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
