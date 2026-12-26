// Pictures of the purple arrows (#14, #63), each at the moment before its turn, on a phone.
//   NODE_PATH=$(npm root -g) node test/arrow_shots.cjs cases|step1|step2|step3|step5|step6|turns|row|short OUT.png [he] [small] [live]
// cases: the cases of step 4; step1 ...: the rows of moves of this step, each once; turns: one of each turn before a case, in every step; row: "elsewhere on the front", screen by screen; short: the same in Advanced.
const { devices, chromium } = require('playwright'), { open } = require('./site.cjs'), [, , what, out, ...how] = process.argv, KEEP = 'bandaged-step2';
(async () => {
  const site = await open(how.includes('live') ? 'live' : ''), look = how.includes('small') ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13'], first = await site.page('', look);
  const wanted = await first.evaluate(async what => {
    const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), text = async f => (await fetch('../../guides/' + f)).text(), { ready } = await load('bank.js'), { script } = await load('guide.js'), { readLater, readPage } = await load('page.js');
    const page = await text('bandaged-5x5/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(await text('bandaged-5x5/algs.json')), await text('beginner-3x3/index.html')), got = new Map(), way = what === 'short' ? 'quick' : 'learn';
    for (const c of await (await fetch('cubes.json')).json()) {
      const cube = ready(c), all = script(cube, cases, way, 'bank', later), start = all.findIndex(s => s.title === 'No case starts here');
      all.forEach((s, at) => {
        const arrows = s.acts.some(a => a.arrows?.length), turn = !s.sequence && s.acts.find(a => a.move), four = s.place?.part === 4;
        const key = what === 'turns' ? turn && `${s.place?.part || 2} ${turn.move}` : /^step/.test(what) ? arrows && s.sequence && what === `step${s.place?.part || 2}` && `${s.place.number || s.place.name || s.place.id || ''} ${s.place.number ? '' : s.sequence.join(' ')}` : what === 'cases' ? four && arrows && s.sequence && (s.at ? s.at === 1 : !s.gaps) && s.place.id + (s.at || 0) : start >= 0 && at >= start && at < start + 12 && !got.has('end') && `${at - start}`;
        if (key && !got.has(key)) got.set(key, { colours: cube.colours, tiles: cube.tiles, from: 'bank', way, at, look: JSON.stringify([s.title, s.after.colours]), sound: false });
      });
      if (start >= 0 && ['row', 'short'].includes(what)) break;
    }
    return [...got].sort((a, b) => a[0].localeCompare(b[0], 'en', { numeric: true }));
  }, what);
  console.log(wanted.map(([k]) => k).join(', '));
  const shots = Array(wanted.length), jobs = [...wanted.entries()];
  await Promise.all([0, 1, 2, 3].map(async () => {
    const p = await site.page('', look); if (how.includes('he')) await p.click('.crumb .lang');
    for (let job; (job = jobs.shift());) {
      const [n, [, k]] = job; await p.evaluate(([key, k]) => { const he = localStorage.getItem(key + '-lang'); localStorage.clear(); if (he) localStorage.setItem(key + '-lang', he); localStorage.setItem(key, k); }, [KEEP, JSON.stringify(k)]); await p.goto(`${site.url}?${n}`); await p.waitForFunction(() => document.getElementById('cubes')?.onclick || document.getElementById('mine')?.onclick);
      await p.click('#mine'); await p.locator('#mineList .pick').first().click(); await p.waitForSelector('#guide:not([hidden])');
      // until the arrow has stopped growing, or the step is over
      await p.evaluate(async () => { const e = document.getElementById('cube'), g = e.getContext('2d'), ink = () => { const d = g.getImageData(0, 0, e.width, e.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 2] > 190 && d[i] > 100 && d[i] < 190 && d[i + 1] < 110) n++; return n; }; let was = 0; for (let k = 0; k < 300; k++) { const n = ink(); if (n > 40 && Math.abs(n - was) < 3) break; was = n; if (/Repeat|שוב/.test(document.getElementById('pause').textContent)) break; await new Promise(r => setTimeout(r, 60)); } const b = document.getElementById('pause'); if (/Pause|השהיה|עצירה|הפסקה/.test(b.textContent)) b.click(); });
      shots[n] = (await p.screenshot()).toString('base64');
    }
    if (p.errors.length) console.log(p.errors.join('\n'));
  }));
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 2100, height: 1400 } }); await q.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(6,auto);gap:6px;background:#888;width:max-content">${shots.map(x => `<img style="height:640px" src="data:image/png;base64,${x}">`).join('')}`);
  await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out }); await b.close(); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
