// How large the Skewb is in the guiding, and whether all that matters is seen (#258, #268, #271):   NODE_PATH=$(npm root -g) node test/view.cjs [OUTDIR: pictures] [ONLY=390x664]
// For each phone and both languages: the Skewb is larger than in 1.36 (its width / 6.2), every outlined square that is hidden has its face, the view changes only where a piece or a case begins,
// nothing touches the edge of the picture, also in the middle of every kind of turn and with every arrow of the whole Skewb; no button lies on the Skewb.
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../shared/test/cubes.cjs'), out = process.argv[2], wrong = [];
const SIZES = [[390, 664], [320, 568], [844, 390], [820, 1100]].filter(([w, h]) => !process.env.ONLY || process.env.ONLY === `${w}x${h}`);
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch();
  const one = async (w, h, he) => {
    const name = `${w}x${h}${he ? ' Hebrew' : ''}`, p = await (await b.newContext({ viewport: { width: w, height: h }, isMobile: w < 900, hasTouch: true })).newPage(); p.setDefaultTimeout(30000); p.on('pageerror', e => wrong.push(`${name}: ${e.message}`));
    await p.route('**/src/app.js*', async r => { const a = await r.fetch(); await r.fulfill({ response: a, body: await a.text() + '\nwindow.app = { drawing, halt, go, pages: () => steps, to: i => { at = i; halt(); } };' }); });
    await p.goto(`http://localhost:${s.address().port}/apps/skewb/#ready=c05`); await p.waitForSelector('#guide:not([hidden])'); if (he) await p.evaluate(() => document.getElementById('lang').click()); await p.evaluate(() => app.halt());
    const r = await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), [{ needed }, { squares, spec }, { carried }, { drawn: arrows }] = await Promise.all(['view.js', 'cube.js', 'draw.js', 'arrows.js'].map(load));
      const d = app.drawing, steps = app.pages(), N = needed(steps), bad = [], views = {}, el = d.el, r = devicePixelRatio, old = Math.min(el.clientWidth, el.clientHeight * .98, 520) / 6.2;
      const edge = what => { const { width: w, height: h } = el, g = d.g; for (const [x, y, a, b] of [[0, 0, w, 1], [0, h - 1, w, 1], [0, 0, 1, h], [w - 1, 0, 1, h]]) { const q = g.getImageData(x, y, a, b).data; for (let i = 3; i < q.length; i += 4) if (q[i] > 20) { bad.push(`${what}: cut at the edge`); return; } } };
      steps.forEach((x, i) => { const has = l => l.flatMap(m => m.ids || squares(m.at)).every(id => !'LBD'.includes(id[0]) || N[i].includes(id[0])); if (![x.before, x.marks, ...x.acts.map(a => a.marks || [])].every(has)) bad.push(`page ${i + 1}: an outlined square is not seen`); if (i && N[i] !== N[i - 1] && x.stage === steps[i - 1].stage && x.round === steps[i - 1].round) bad.push(`page ${i + 1}: the view changes in the middle`); });
      for (const f of new Set(N)) {
        const i = N.indexOf(f); app.to(i); d.arrows = []; d.show(steps[i].cube, steps[i].before); edge(`view "${f}"`); views[f] = +(d.seat.s / old).toFixed(2); if (d.seat.s <= old) bad.push(`view "${f}": not larger (${d.seat.s.toFixed(0)}, before ${old.toFixed(0)})`);
        const free = d.free(); for (const [l, t, R, B] of free) { const q = d.g.getImageData(Math.max(0, l * r), Math.max(0, t * r), Math.max(1, (R - l) * r), Math.max(1, (B - t) * r)).data; let n = 0; for (let k = 3; k < q.length; k += 4) if (q[k] > 60) n++; if (n > 20) bad.push(`view "${f}": a button lies on the Skewb`); }
        for (const m of ['R', "L'", 'y', 'side']) for (const t of [.3, .5, .7]) { const c = steps[i].cube; d.show(c, [], { move: spec(m), name: m, f: t, part: t, next: c.copy().turn(m), then: [], more: () => false }); edge(`view "${f}", ${m} at ${t}`); }
        for (const m of ['y', "y'", 'y2', 'side']) { d.arrows = arrows([['hands', m]]); d.show(steps[i].cube, []); edge(`view "${f}", the arrow of ${m}`); } d.arrows = [];
      }
      return { bad, views, list: N.join(' ') };
    });
    wrong.push(...r.bad.map(t => `${name}: ${t}`)); console.log(`${name}: so many times as large as in 1.36: ${Object.entries(r.views).map(([f, k]) => `${f || 'none'} ${k}`).join(', ')}`);
    if (out) for (const f of Object.keys(r.views)) { await p.evaluate(async f => { const { needed } = await import(new URL('src/view.js', location.href.split(/[?#]/)[0]).href), N = needed(app.pages()); app.to(N.findIndex((x, i) => x === f && app.pages()[i].turn.length || x === f && i === N.lastIndexOf(f))); }, f); await p.screenshot({ path: path.join(out, `view-${name.replace(' ', '-')}-${f || 'none'}.png`) }); }
    await p.context().close();
  };
  await Promise.all(SIZES.flatMap(([w, h]) => [false, true].map(he => one(w, h, he))));
  console.log(wrong.length ? wrong.map(t => 'WRONG: ' + t).join('\n') : 'ok: larger everywhere, nothing cut'); await b.close(); s.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
