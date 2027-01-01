// Previews for #217, to be discussed; the app itself is not changed: only in this browser the drawing gets three hidden faces in a row, "Front" below the front side, and a view that shows the front larger.
//   NODE_PATH=$(npm root -g) node test/preview_217.cjs OUTDIR      -> names, intro, next, star, next-today (.png)
const { open } = require('./site.cjs'), out = process.argv[2]; if (!out) { console.error('OUTDIR is missing'); process.exit(2); }
const PATCH = [
  ['yaw: 32, pitch: 27', 'yaw: 25, pitch: 27'], ['const SMALL = .625', 'const SMALL = .5'],
  ["px = Math.min(w / 2 / this.s - .88, 2.3) * (f === 'L' || (f === 'D' && faces.includes('B')) ? -1 : 1), py = -Math.min(1.72, (h - this.y) / this.s - .98) + (f === 'D' ? .12 : 0)", 'px = 1.72 * { L: -1, D: 0, B: 1 }[f], py = -((h - this.y) / this.s - .98)'],
  ["(f === 'D' ? 1.02 : .9) * this.s", '.86 * this.s'],
  ['g.font = `600 ${size}px system-ui, sans-serif`; g.textAlign', 'g.font = `700 ${size * 1.15}px ui-monospace, "DejaVu Sans Mono", monospace`; g.textAlign'],      // a small l with a tail
  ['    if (this.small) return;\n', "    if (this.small) return; if (!turning) { const g = this.g, z = .2 * this.s, p = this.at([-.55, -1.02, 1]); g.save(); g.font = `600 ${z}px system-ui, sans-serif`; g.textAlign = 'center'; g.fillStyle = '#1b1b1b'; const [x, y] = [p[0], p[1] + 1.5 * z]; g.beginPath(); g.roundRect(x - 1.75 * z, y - .95 * z, 3.5 * z, 1.4 * z, .4 * z); g.fill(); g.fillStyle = '#fff'; g.fillText('Front', x, y + .1 * z); g.restore(); }\n"]];
(async () => {
  const site = await open(''), start = async patched => {
    const p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 2, hasTouch: true }, { at: '', before: patched && (async p => { let t = await (await p.request.get(site.url + 'src/draw.js')).text(); for (const [a, b] of PATCH) { if (!t.includes(a)) throw new Error('draw.js has changed: ' + a); t = t.replace(a, () => b); } await p.route('**/src/draw.js*', r => r.fulfill({ contentType: 'text/javascript', body: t })); }) });
    await p.evaluate(() => Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }));
    await p.click('#choose'); await p.click('#list button:nth-child(1)'); await p.waitForFunction(() => app.steps && !app.busy, null, { timeout: 60000 }); return p;
  };
  /** One page: which: how to find its step; title, where, text: what stands there; faces, marks, ring, arrow */
  const stage = (p, o) => p.evaluate(async o => {
    const { matters, pieceAt } = await import('./src/script.js'), { GUIDE } = await import('./src/guide.js'), l = app.steps, i = o.which === 'star' ? l.findIndex(s => s.sequence?.length === 4) : o.which === 'corners done' ? l.findIndex(s => s.stage === 'stars') : l.findIndex(s => s.title === 'Which corner is next?' && s.acts.some(a => /pink/.test(a.say) && a.marks?.length > 1)), s = l[i], d = app.drawing, $ = id => document.getElementById(id);
    if (!s) throw new Error('no such page: ' + o.which); d.stop(); d.arrows = []; d.close = null; d.away = false; d.leaves = false; d.faces = o.faces || []; d.matters = o.all ? null : o.which === 'corners done' ? q => q.startsWith('corner') : matters(s);
    const marks = o.marks || (o.which === 'next' ? s.marks : []); d.show(s.cube, marks); if (o.arrow) await d.grow(s.cube, marks, s.turn[0], 1);
    $('title').className = ''; $('title').innerHTML = o.title; $('where').textContent = o.where; $('tips').hidden = true; $('rolled').querySelectorAll('.old').forEach(e => e.remove()); $('subtitle').textContent = o.text; $('rolled').scrollTop = 1e6; document.querySelector('.ring')?.remove();
    if (!o.ring) return null;
    // the four sides as you hold it, seen from above, white below: the front at the bottom. The corner done, at the bottom front left, has the colours of the left and of the front
    const ORDER = ['blue', 'red', 'green', 'orange'], INK = { blue: '#1f55a5', red: '#e8323c', green: '#5fd05a', orange: '#f07030' }, C = { U: 'orange', D: 'red', R: 'green', L: 'blue' }, has = GUIDE.pieces[pieceAt(s.cube, 'DLF')].colours, two = [...has].map(f => C[f]).filter(Boolean), left = two.find(c => two.includes(ORDER[(ORDER.indexOf(c) + 1) % 4])), k = ORDER.indexOf(left), [L, F, R, B] = [0, 1, 2, 3].map(n => ORDER[(k + n) % 4]);
    const dot = (c, x, y, on) => `<circle cx="${x}" cy="${y}" r="13" fill="${INK[c]}" stroke="${on ? '#e5007d' : '#0004'}" stroke-width="${on ? 4 : 1}"/>`, tip = 'marker-end="url(#t)" fill="none" stroke="#7a3fd0" stroke-width="3"', next = o.ring === 'next';
    $('cubebox').insertAdjacentHTML('beforeend', `<svg class="ring" viewBox="0 0 110 122" style="position:absolute;top:-14px;right:-8px;width:84px"><defs><marker id="t" viewBox="0 0 8 8" refX="5" refY="4" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#7a3fd0"/></marker></defs><path ${tip} d="M31 78A32 32 0 0 0 39 88"/><path ${tip} d="M71 88A32 32 0 0 0 80 78"/><path ${tip} d="M80 38A32 32 0 0 0 71 28"/><path ${tip} d="M39 28A32 32 0 0 0 31 38"/><circle cx="55" cy="58" r="13" fill="#fff" stroke="#0006"/>${dot(L, 18, 58)}${dot(F, 55, 95, next)}${dot(R, 92, 58, next)}${dot(B, 55, 21)}<text x="55" y="120" text-anchor="middle" font-size="11" fill="currentColor">front</text></svg>`);
    return { left: L, front: F, right: R };
  }, o);
  const p = await start(true), shot = async (name, o) => { const r = await stage(p, o); await p.waitForTimeout(300); await p.screenshot({ path: `${out}/${name}.png` }); console.log(name, JSON.stringify(r)); }, ALL = ['L', 'D', 'B'], label = (place, l) => ({ place, colour: 'cyan', label: l });
  await shot('names', { which: 'corners done', all: true, title: 'The names of the moves', where: 'Before Step 1', text: "R, L, B turn half the puzzle. l and d twist only that corner. With ' : anticlockwise.", marks: [label('URF', 'R'), label('ULF', 'L  l'), label('URB', 'B'), label('DRF', 'd')] });
  await shot('intro', { which: 'corners done', faces: ALL, ring: 'all', title: 'The corners: the goal', where: 'Step 1 of 3: The corners', text: 'White at the bottom. Round it the sides always go blue, red, green, orange.' });
  const r = await stage(p, { which: 'next', faces: ALL, ring: 'next', title: 'Which corner is next?', where: 'Step 1 of 3: The corners', text: '' });
  await shot('next', { which: 'next', faces: ALL, ring: 'next', title: 'Which corner is next?', where: 'Step 1 of 3: The corners', text: `The front is ${r.front}. After ${r.front} comes ${r.right}. So the next corner is white, ${r.front} and ${r.right}.` });
  await shot('star', { which: 'star', faces: ALL, arrow: true, title: "<span style=\"font-family:ui-monospace,monospace\"><b>R'</b> <span style=\"opacity:.45\">L R L'</span></span>", where: 'Step 2 of 3: The stars', text: "R', Right down: the top star goes to the front." });
  await p.context().close(); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
