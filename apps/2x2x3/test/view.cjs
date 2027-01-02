// The hidden faces and the size of the cube (#258, #268) and the smooth zoom (#271), in the page.   NODE_PATH=$(npm root -g) node test/view.cjs [live] [folder for pictures]      ONLY=320,568,en before it: that screen alone
// On every page of all ready cubes, both ways: the cube is wider than in 1.34 (the largest picture of 10.44 cubies in the room), nothing of it is off the picture or under a button, every outlined square is seen, and the faces change only where a new piece begins.
const { open } = require('./site.cjs'), out = process.argv.slice(2).find(a => a !== 'live');
(async () => {
  const site = await open(process.argv.includes('live') ? 'live' : ''); let bad = 0;
  await Promise.all([[390, 664], [320, 568], [844, 390]].flatMap(s => ['en', 'he'].map(l => [...s, l])).filter(s => !process.env.ONLY || s.join() === process.env.ONLY).map(async ([w, h, lang]) => {
    const p = await site.page('', { viewport: { width: w, height: h }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }); if (lang === 'he') await p.click('#lang');
    await p.evaluate(() => document.querySelector('#choose').click()); await p.waitForSelector('#list button'); await p.evaluate(() => document.querySelector('#list button').click()); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300);
    const r = await p.evaluate(async () => {
      const at = f => import(new URL('src/' + f, location.href).href), [{ place, needed }, { Cube }, { made, first }, { readPage }, { ready }, { squares }] = await Promise.all(['view.js', 'cube.js', 'way.js', 'page.js', 'bank.js', 'cube.js'].map(at));
      const rules = readPage(await (await fetch('../../guides/2x2x3/index.html')).text()).cases, bank = await (await fetch('cubes.json')).json(), $ = id => document.getElementById(id), o = $('cubebox').getBoundingClientRect(), W = o.width, H = o.height, was = Math.min(W, .98 * H, 520) / (10.44 / 1.5), l = new Set(), sizes = {};
      const free = ['pace', 'movesBtn'].map($).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]);
      for (const f of ['', 'L', 'B', 'D', 'LB', 'LD', 'BD', 'LBD']) { const { s, ox, oy } = place(W, H, f, free), c = Math.cos(Math.PI / 6); sizes[f] = s / was; if (ox - 2 * c * s < 0 || ox + 2 * c * s > W || oy - 2 * s < 0 || oy + 2 * s > H) l.add(`faces "${f}": the cube is off the picture`); if (s <= 6) l.add(`faces "${f}": no room found`); }
      let pages = 0; const used = {};
      for (const c of bank) for (const way of ['beginner', 'advanced']) {
        const steps = made([first(ready(c).colours, way)], rules, 'bank'), faces = needed(steps);
        steps.forEach((s, i) => { pages++; used[faces[i]] = (used[faces[i]] || 0) + 1;
          for (const m of [...s.before, ...s.marks, ...s.acts.flatMap(a => a.marks || [])]) for (const id of m.ids || squares(m.at)) if ('LBD'.includes(id[0]) && !faces[i].includes(id[0])) l.add(`${c.id} ${way} page ${i}: ${id} is outlined, and not drawn`);
          if (i && faces[i] !== faces[i - 1] && s.round === steps[i - 1].round && s.stage === steps[i - 1].stage) l.add(`${c.id} ${way} page ${i}: other faces in the middle of a piece`); });
      }
      for (const f in used) if (sizes[f] <= 1) l.add(`faces "${f}": not wider than in 1.34: ${sizes[f].toFixed(2)}`);
      return { l: [...l], pages, used, sizes: Object.fromEntries(Object.keys(used).map(f => [f || 'none', +sizes[f].toFixed(2)])) };
    });
    console.log(`${r.l.length || p.errors.length ? 'WRONG' : 'ok   '} ${w} x ${h}, ${lang}: ${r.pages} pages; as wide as in 1.34, times: ${JSON.stringify(r.sizes)}; pages: ${JSON.stringify(r.used)}`); for (const x of [...r.l.slice(0, 8), ...p.errors]) { bad++; console.log('      ' + x); }
    if (out) { for (const [n, step] of [[1, '1'], [2, '1.2'], [3, '2'], [4, '3']]) { await p.evaluate(s => { location.hash = '#ready=c08&step=' + s; }, step); await p.waitForTimeout(4500); await p.screenshot({ path: `${out}/view-${w}-${lang}-${n}.png` }); } }
    await p.context().close();
  }));
  await site.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
