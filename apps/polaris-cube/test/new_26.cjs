// A quick look at what came with 2.6: icons at the top and the gear (#275), the click of a turn (#274), the smooth zoom (#271), the locks that travel with their star (#276).
//   [ONLY=icons | click | zoom | locks] NODE_PATH=$(npm root -g) node test/new_26.cjs [live] [OUTDIR: with pictures]
const { discs, open } = require('./site.cjs'), args = process.argv.slice(2), out = args.find(a => a !== 'live'); let bad = 0; const ok = (good, what) => { console.log(`${good ? 'ok   ' : 'WRONG'} ${what}`); if (!good) bad++; };
(async () => {
  const site = await open(args.includes('live') ? 'live' : '');
  const guide = async ({ width = 390, he = false, calm = false, voice = false, fast = true, way = '' } = {}) => {
    const p = await site.page({ viewport: { width, height: width < 390 ? 568 : 780 }, deviceScaleFactor: out && !fast ? 2 : 1, isMobile: true, hasTouch: true, reducedMotion: calm ? 'reduce' : 'no-preference' }, { at: '', voice });
    if (fast) { await discs(p, site.url); await p.reload(); await p.waitForFunction(() => globalThis.app); } if (he) await p.click('#lang');
    await p.click('#choose'); await p.click('#list button'); await p.waitForFunction(() => globalThis.app && app.steps.length); if (way) await p.click(`[data-way=${way}]`); return p;
  };
  const parts = {
    async icons() {
      await Promise.all([[320, false], [320, true], [390, true], [768, false]].map(async ([width, he]) => {
        const p = await guide({ width, he }), name = `${width} ${he ? 'Hebrew' : 'English'}`;
        await p.evaluate(() => app.go(app.steps.findIndex(s => s.stage === 'corners'))); await p.waitForTimeout(300);      // in the introduction there is no "I'm lost"
        const r = await p.evaluate(() => { const l = ['lostBtn', 'again', 'out', 'restart', 'gearBtn'].map(id => document.getElementById(id)), box = l.map(e => e.getBoundingClientRect()), all = [...document.querySelectorAll('.crumb button')].filter(e => e.offsetWidth).map(e => e.getBoundingClientRect()); return { n: l.filter(e => e.querySelector('svg') && e.title && e.offsetWidth).length, names: l.map(e => e.title), small: box.filter(b => b.width < 42 || b.height < 48).length, in: box.every(b => b.left >= 0 && b.right <= innerWidth && b.top >= 0) && document.documentElement.scrollWidth <= innerWidth, over: all.some((a, i) => all.some((b, j) => j > i && Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1)) }; });
        ok(r.n === 5 && !r.small && r.in && !r.over && (!he || r.names.every(n => !/[a-z]/i.test(n))), `${name}: five icons at the top ${JSON.stringify(r)}`); if (out) await p.screenshot({ path: `${out}/icons-${name.replace(' ', '-')}.png` });
        await p.click('#gearBtn'); ok(await p.locator('#menu [role=switch], #menu input[type=checkbox], #menu [aria-checked]').count() >= 2, `${name}: the gear opens Settings, with the signs and the sound`); if (out) await p.screenshot({ path: `${out}/settings-${name.replace(' ', '-')}.png` });
      }));
    },
    async click() {
      const p = await guide({ way: 'advanced' });
      const r = await p.evaluate(async () => {
        const { clicks } = await import(new URL('../shared/click.js', location.href.split(/[?#]/)[0]).href), d = app.drawing, real = d.sound, { solved, step } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), log = []; Object.assign(app.PACE, { turn: 300, wholeTurn: 300, openTurn: 300, afterTurn: 10 });
        const play = async m => { log.length = 0; d.sound = { slide: () => log.push('slide'), click: () => log.push('click'), stop: () => log.push('stop') }; const c = m.kind === 'all' ? solved() : step(solved(), { kind: 'all', what: 60 }).next; app.go.run++; const p = d.play(c, m); await p; return log.join(); };
        const turn = await play({ kind: 'turn', what: 'URF' }), twist = await play({ kind: 'twist', what: 'urf' }), hold = await play({ kind: 'hold', what: 'UB' }), all = await play({ kind: 'all', what: 60 });
        d.sound = { slide: () => log.push('slide'), click: () => log.push('click'), stop: () => log.push('stop') }; log.length = 0; const half = d.play(step(solved(), { kind: 'all', what: 60 }).next, { kind: 'turn', what: 'URF' }); await new Promise(r => setTimeout(r, 60)); d.stop(); await half; d.sound = real; return { turn, twist, hold, all, broken: log.join(), real: !!real?.click, made: typeof clicks };
      });
      ok(r.turn === 'slide,click' && r.twist === 'slide,click' && r.all === 'slide,click', `a turn, a twist, and every corner half a click: one slide, one click ${JSON.stringify(r)}`); ok(r.hold === '', 'the whole puzzle turns: no sound'); ok(r.broken === 'slide,stop', 'a turn that is broken off: no click'); ok(r.real, 'the app gives its drawing the sound');
      // through the browser's own sound: what really starts
      const heard = async on => { const q = await guide({ way: 'advanced', voice: on }); await q.evaluate(() => { window.started = 0; const s = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (...a) { if (!this.loop && this.buffer?.duration < .25) started++; return s.apply(this, a); }; Object.assign(app.PACE, { turn: 200, openTurn: 200, wholeTurn: 200, afterTurn: 10 }); const i = app.steps.findIndex(s => s.turn.some(m => m.kind === 'turn')), c = app.steps[i]; window.done = app.drawing.play(c.cube, c.turn.find(m => m.kind === 'turn')).then(() => true); }); await q.evaluate(() => window.done); await q.waitForTimeout(200); return q.evaluate(() => started); };
      const [on, off] = await Promise.all([heard(true), heard(false)]); ok(on === 1, `voice on: ${on} click for one turn`); ok(off === 0, `voice off: ${off} clicks`);
    },
    async zoom() {
      if (out) {      // the way from Step 2 to Step 3, halfway: another size, and the view turns a little
        const q = await guide({ way: 'advanced', fast: false }); await q.evaluate(async () => { const d = app.drawing, i = app.steps.findIndex(s => s.stage === 'leaves'), a = app.steps[i - 1], b = app.steps[i]; app.go(i - 1); await new Promise(r => setTimeout(r, 1500)); app.go.run++; d.stop(); d.show(a.cube, a.marks); d.clock = () => { let k = 0; return () => (k++ ? .5 : 0); }; d.next = () => new Promise(r => setTimeout(r, 200)); app.go(i); }); await q.waitForTimeout(6000);
        await q.screenshot({ path: `${out}/zoom-half.png` }); await q.close();
      }
      for (const calm of [false, true]) {
        const p = await guide({ calm }), r = await p.evaluate(async () => {
          const d = app.drawing, g = d.g, draw = g.drawImage; let scales = []; const show = d.show; d.show = function (...a) { const r = show.apply(this, a); if (this.onWay) scales.push(1); if (this.onWay) scales[scales.length - 1] = { s: this.s }; return r; }; g.drawImage = function (c, ...a) { if (a.length === 4 && this.globalCompositeOperation === 'lighter') scales.push(a[2] / c.width); return draw.call(this, c, ...a); };
          const rows = []; for (let i = 1; i < app.steps.length && rows.length < 60; i++) { if (app.steps[i].stage === app.steps[i - 1].stage && !app.steps[i].simple === !app.steps[i - 1].simple && !app.steps[i].map === !app.steps[i - 1].map) continue; d.stop(); app.go(i - 1); await new Promise(r => setTimeout(r, 150)); const was = d.s; scales = []; app.go(i); for (let k = 0; k < 120 && (k < 20 || scales.length && k < 100); k++) { await new Promise(r => setTimeout(r, 10)); } const l = scales.map(x => x.s || x * d.s); rows.push({ i, was: Math.round(was), now: Math.round(d.s), n: l.length, first: l[0], jump: Math.max(0, ...l.map((x, j) => Math.abs(x - (j ? l[j - 1] : was)) / was)) }); }
          return rows; });
        const change = r.filter(x => Math.abs(x.was - x.now) > .02 * x.now), jumps = change.filter(x => x.n < 5 || x.jump > .12);
        if (calm) ok(r.every(x => !x.n), 'reduce motion: no zoom'); else ok(change.length && !jumps.length, `${change.length} of ${r.length} changes of stage change the size, each goes smoothly ${JSON.stringify(jumps.length ? jumps : change.slice(0, 3))}`);
      }
    },
    async locks() {
      if (out) {      // the puzzle itself, in the middle of a turn
        const q = await guide({ way: 'advanced', fast: false }); await q.evaluate(async () => { const { step } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), d = app.drawing, s = app.steps.find(s => s.stage === 'stars' && s.sequence && s.before.some(m => m.badge)), i = app.steps.indexOf(s); app.go(i); d.stop(); app.go.run++; const m = s.turn[0], x = step(s.cube, m); d.show(s.cube, s.before, { pose: x.at(.4), f: .4, moving: x.moving, whole: false, next: x.next, faces: d.faces, more: true }); });
        await q.screenshot({ path: `${out}/locks-turning.png` }); await q.close();
      }
      const p = await guide({ way: 'advanced' }), r = await p.evaluate(async () => {
        const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, signs = P.signs, rows = []; let now = null; Object.assign(app.PACE, { turn: 250, wholeTurn: 250, afterTurn: 10, beforeMoves: 10, sentence: 10, letter: 1, arrow: 10 });
        const { AXIS } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), on = (m, v) => [0, 1, 2].map(i => m[3 * i] * v[0] + m[3 * i + 1] * v[1] + m[3 * i + 2] * v[2]);
        P.signs = function (pose, marks) { if (this === app.drawing && now && this.last[2]) for (const m of marks) if (m.badge === 'safe') (now[m.star] ||= new Set()).add(JSON.stringify(pose[m.star]).slice(0, 60)); return signs.call(this, pose, marks); };
        for (const s of app.steps.filter(s => s.stage === 'stars' && s.sequence)) { now = {}; let c = s.cube; const { step } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href); let marks = s.before; const { carried } = await import(new URL('src/script.js', location.href.split(/[?#]/)[0]).href); app.drawing.stop(); for (const m of s.turn.slice(0, 5)) { await app.drawing.play(c, m, marks); c = step(c, m).next; marks = carried(marks, m); } rows.push({ locks: s.before.filter(m => m.badge === 'safe').length, seen: Object.values(now).map(x => x.size) }); now = null; }
        return rows; });
      ok(r.length && r.some(x => x.locks) && r.every(x => x.seen.length === x.locks && x.seen.every(n => n > 3)), `Step 2: in each row of moves the locks are there and go with their stars ${JSON.stringify(r)}`);
    },
  };
  for (const [k, f] of Object.entries(parts)) if (!process.env.ONLY || process.env.ONLY === k) await f();
  await site.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
