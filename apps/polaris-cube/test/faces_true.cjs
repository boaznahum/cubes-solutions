// Step 3 with Next, page by page as a reader does: does every field of the hidden faces have the colour that this piece has on the cube now, at the start and at the end of each page? Grey: a piece that the page doesn't speak of.
//   NODE_PATH=$(npm root -g) node test/faces_true.cjs [CUBE ...]
const { discs, open } = require('./site.cjs'), cubes = process.argv.slice(2);
(async () => {
  const site = await open(''); let bad = 0;
  await Promise.all((cubes.length ? cubes : ['p01', 'p02', 'p03']).map(async cube => {
    const p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, hasTouch: true }, { at: '' }); await discs(p, site.url); await p.reload(); await p.waitForFunction(() => globalThis.app);
    await p.evaluate(async () => {
      Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 });
      const root = location.href.split(/[?#]/)[0], { placed, layout, HIDDEN } = await import(root + 'src/flat.js'), { GUIDE } = await import(root + 'src/guide.js'), HOME = { O: 'U', R: 'D', Y: 'F', W: 'B', G: 'R', B: 'L' };
      globalThis.check = cube => { const d = app.drawing, lay = layout(cube), out = [], g = d.g; let n = 0, grey = 0;
        for (const f of HIDDEN) for (const [place, q] of Object.entries(lay.at)) { if (!place.includes(':') || !place.slice(0, 3).includes(f)) continue; let at; try { at = d.at(placed(place, d.stand)); } catch { continue; } const first = place[4], on = HIDDEN.find(x => { try { return place.slice(0, 3).includes(x); } catch { return false; } }); void on;
          if (first !== f) continue; const px = [...g.getImageData(Math.round(at[0]), Math.round(at[1]), 1, 1).data].slice(0, 3), names = [...lay.see[place]].map(c => GUIDE.colours[HOME[c]]), near = c => c.every((v, i) => Math.abs(v - px[i]) < 12), pale = near([184, 182, 176]), marked = d.last[1].some(m => m.piece === q || m.place === place); n++; grey += pale;
          if (marked) continue; const wants = d.matters && !d.matters(q); if (wants ? !pale : !names.some(near)) out.push(`${place} ${q}: ${px} and not ${wants ? 'grey' : lay.see[place]}`); }
        return { n, grey, out }; };
      const { show } = app.drawing; app.drawing.show = function (c, m, t) { const r = show.call(this, c, m, t); if (this.wait && !t) { this.wait = false; globalThis.begun = check(c); } return r; };
    });
    await p.evaluate(l => { location.hash = l; }, `ready=${cube}&step=3`); await p.waitForFunction(() => app.steps.length && !app.busy, null, { timeout: 60000 }); let pages = 0, fields = 0; const wrong = [];
    for (;;) {
      const s = await p.evaluate(() => ({ i: app.at, stage: app.steps[app.at].stage, title: app.steps[app.at].title, end: app.steps[app.at].end, open: app.steps[app.at].after.open })); if (s.stage !== 'leaves' || s.end || !s.open) break; pages++;
      const [a, b] = await p.evaluate(() => [globalThis.begun, check(app.steps[app.at].after)]); for (const [when, r] of [['start', a], ['end', b]]) if (r) { fields += r.n; r.out.forEach(x => wrong.push(`page ${s.i + 1} ${s.title}, ${when}: ${x}`)); }
      await p.evaluate(() => { app.drawing.wait = true; document.getElementById('next').click(); }); await p.waitForFunction(i => app.at !== i && !app.busy, s.i, { timeout: 60000 });
    }
    bad += wrong.length; console.log(`${wrong.length ? 'WRONG' : 'ok   '} ${cube}: ${pages} pages, ${fields} leaves on the hidden faces, ${wrong.length} wrong${wrong.length ? '\n  ' + wrong.slice(0, 8).join('\n  ') : ''} ${p.errors.join()}`); await p.context().close();
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
