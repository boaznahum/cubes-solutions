// The outlines while the moves are played (#3, #9, #75), in the real guiding of an app: Auto plays ready cubes to the end, and every picture is looked at.
//   NODE_PATH=$(npm root -g) node apps/shared/test/outlines.cjs APP [CUBES: how many ready cubes, from easy to hard, 6] [live]
//   AT=8: eight pages at a time, in place of 3 (nothing is drawn, so most of the time is waiting)
// 1. cyan: a place that is outlined before a turn is still outlined while it turns, and after it.   2. pink: the same for the piece that moves.   3. every step that plays turns has pink at some time.
// It reads what the app hands to its drawing: which squares, which colour. It can't see whether the outline is round the right place, or whether it travels with the right turns: look at that, and in the app's own test.
const { chromium } = require('playwright'), path = require('path'), { serve } = require('./cubes.cjs'), [app, ...rest] = process.argv.slice(2), N = +rest.find(a => /^\d+$/.test(a)) || 6, live = rest.includes('live');
if (!app) { console.error('APP is missing'); process.exit(2); }
const QUICK = { sentence: 40, letter: 0, shortest: 40, longest: 40, beforeMoves: 30, nextPage: 30, turn: 50, halfTurn: 50, wholeTurn: 50, openTurn: 50, afterTurn: 20, firstWords: 20, outline: 30, outlineNamed: 30, soonOutline: 30, afterCase: 30, arrow: 30, roll: 20, flash: 30, flashNamed: 30, autoBreak: 30, autoTurn: 1, autoLongest: 30, autoLook: 30 };
// The clock of the page runs so many times as fast, all of it alike (timers and the time of day), so the same pictures come in the same order; CLOCK=1: the real one. What turns or fades keeps its real length:
// shorter than a picture of the screen, nobody would see its middle, and faults were missed (Skewb: 6 of 8).
const FAST = +process.env.CLOCK || 5; for (const k of ['turn', 'halfTurn', 'wholeTurn', 'openTurn', 'afterTurn', 'outline', 'outlineNamed', 'soonOutline', 'flash', 'flashNamed']) QUICK[k] *= FAST;
const CLOCK = k => { const wait = window.setTimeout.bind(window), now = performance.now.bind(performance), day = Date.now.bind(Date), t0 = now(), d0 = day(); window.setTimeout = (f, ms = 0, ...more) => wait(f, ms / k, ...more); performance.now = () => t0 + (now() - t0) * k; Date.now = () => d0 + (day() - d0) * k; };
(async () => {
  const s = live ? null : await serve(path.join(__dirname, '../../..')), url = `${live ? 'https://boaznahum.github.io/cubes-solutions/' : `http://localhost:${s.address().port}/`}apps/${app}/`, b = await chromium.launch(), lost = { cyan: [], orange: [] }, seen = { cyan: 0, orange: 0 }, bare = new Map(); let turns = 0, cubes = 0; const wrong = [];
  const play = async n => {
    const p = await (await b.newContext({ viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true })).newPage(); p.on('pageerror', e => wrong.push(`cube ${n + 1}: ${e.message}`)); await p.addInitScript(CLOCK, FAST); await p.goto(url); await p.waitForSelector('#choose:visible');
    await p.evaluate(async QUICK => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { PACE } = await load('pace.js'), { Drawing: { prototype: D } } = await load('draw.js'); for (const k in QUICK) if (k in PACE) PACE[k] = QUICK[k];
      window.log = []; const list = (marks, c) => (marks || []).filter(m => m.colour === c && (m.alpha ?? 1) > .5).length, title = () => (document.getElementById('title') || document.getElementById('where') || {}).textContent || '';
      D.show = function (cube, marks, turning) { this.last = [cube, marks, turning]; if (this.el.id === 'cube') window.log.push([list(marks, 'cyan'), list(marks, 'orange'), +!!turning, title().trim()]); };      // nothing is drawn: a computer without a graphics card would need a second for each picture
    }, QUICK);
    await p.click('#choose'); await p.waitForSelector('#list button'); const many = await p.locator('#list button').count(); if (n >= many) return p.context().close(); await p.locator('#list button').nth(Math.floor(n * many / Math.min(N, many))).click(); await p.waitForSelector('#guide:not([hidden])');
    if (await p.locator('#sound:visible').count()) await p.click('#sound'); await p.click('#auto');
    const end = await p.waitForFunction(() => document.getElementById('auto').disabled, null, { timeout: 240000, polling: 200 }).then(() => true, () => false); if (!end) wrong.push(`cube ${n + 1}: Auto didn't come to the end in 4 minutes`);
    const log = await p.evaluate(() => window.log); cubes++; await p.context().close();
    for (let i = 1; i < log.length; i++) {
      if (!log[i][2] || log[i - 1][2]) continue; turns++; let j = i; while (j < log.length && log[j][2]) j++;      // one turn: the pictures i to j - 1; before it i - 1, after it j
      const t = log[i][3]; for (const [k, c] of [[0, 'cyan'], [1, 'orange']]) if (log[i - 1][k]) { seen[c]++; if (log.slice(i, j).some(x => !x[k])) lost[c].push(t); }
      const e = bare.get(t) || [0, 0]; e[0]++; if (log[i][1]) e[1]++; bare.set(t, e);
    }
  };
  let next = 0; await Promise.all(Array.from({ length: +process.env.AT || 3 }, async () => { while (next < N) await play(next++); }));      // so many pages at a time; none waits for the slowest of its group
  const where = l => [...new Set(l)].slice(0, 6).join(' | ');
  for (const [c, name] of [['cyan', 'cyan, the place'], ['orange', 'pink, the piece']]) { if (!seen[c]) wrong.push(`${name}: never outlined before a turn`); else if (lost[c].length) wrong.push(`${name}: gone when the turn begins, ${lost[c].length} of ${seen[c]} times: ${where(lost[c])}`); }
  const none = [...bare].filter(([, [n, pink]]) => n && !pink).map(([t, [n]]) => `${t} (${n})`);
  if (!turns) wrong.push('no turn was seen');
  console.log(`${app}: ${cubes} cubes, ${turns} turns; outlined before a turn: cyan ${seen.cyan}, pink ${seen.orange}`); if (none.length) console.log(`LOOK: turns without any pink: ${none.slice(0, 12).join(' | ')}`);
  console.log(wrong.length ? wrong.map(w => 'WRONG: ' + w).join('\n') : 'ok: the outlines stay while the moves are played'); await b.close(); s?.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
