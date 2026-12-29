// The row of buttons under the drawing (bar.js, #140) in every state, with a made-up app of nine pages in three steps: how each button looks, and what a tap does. Then: does the app load it, and are its six buttons there?
//   NODE_PATH=$(npm root -g) node apps/shared/test/bar.cjs APP
// The buttons in the real guiding: the app's own tests. As before a change? tools/cube-infra/same_buttons.cjs
const { chromium } = require('playwright'), path = require('path'), { serve } = require('./cubes.cjs'), app = process.argv[2]; if (!app) { console.error('APP is missing'); process.exit(2); }
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), at = `http://localhost:${s.address().port}/`, b = await chromium.launch(), p = await b.newPage(), wrong = []; p.on('pageerror', e => wrong.push(e.message)); await p.goto(at + 'apps/shared/marks.js');
  wrong.push(...await p.evaluate(async () => {
    const { Bar } = await import('./bar.js'), wrong = []; let checks = 0; const is = (what, got, want) => { checks++; if (JSON.stringify(got) !== JSON.stringify(want)) wrong.push(`${what}: ${JSON.stringify(got)}, not ${JSON.stringify(want)}`); };
    const make = auto => {
      document.body.innerHTML = `<div id="guide"><div id="pace"></div>${['first', 'back', 'pause', 'next', 'fast', 'skip'].map(i => `<button id="${i}"><svg><path/></svg></button>`).join('')}</div>`;
      const a = { at: 0, busy: false, turned: 0, went: [], nexts: 0, runs: 0, stops: 0, steps: [...'111222333'].map((n, i) => ({ step: +n, end: i === 8, done: i === 8 })) }, voice = { on: true, stop: () => { a.stops++; } }, $ = i => document.getElementById(i);
      const bar = new Bar({ T: t => t, voice, now: () => a, number: i => a.steps[i].step, go: i => { a.went.push(i); a.at = i; a.busy = true; a.turned = 0; bar.free(); bar.hurry(false); bar.says('Pause'); bar.show(false); }, next: () => { a.nexts++; }, runOn: () => { a.runs++; }, ...auto ? { auto: { box: $('pace'), PACE: { autoBreak: 1, autoTurn: 1, autoLongest: 2 } } } : {} });
      const rests = () => { a.busy = false; a.turned = 1; bar.says('Repeat'); bar.show(true); }, tap = i => $(i).click(), next = () => `${$('next').disabled ? 'off' : 'on'}${$('next').classList.contains('calls') ? ' calls' : ''}${$('next').classList.contains('unasked') ? ' unasked' : ''}`, went = () => a.went.splice(0); return { a, bar, voice, $, rests, tap, next, went };
    };
    for (const auto of [false, true]) {
      const { a, bar, voice, $, rests, tap, next, went } = make(auto), n = auto ? 'with Auto, ' : ''; bar.show(true); is(n + 'the page waits', [next(), $('fast').disabled], ['on calls', false]);
      tap('pause'); is(n + 'Repeat', [went(), $('pause').title, next()], [[0], 'Pause', 'off']); voice.on = false; bar.show(false); is(n + 'without the voice', next(), 'on'); voice.on = true; bar.show(false);
      tap('pause'); is(n + 'Pause', [bar.paused, bar.holds, a.stops, $('pause').title, $('pause').className, next()], [true, 1, 1, 'Go on', 'on', 'on']); let free = false; bar.gate.then(() => { free = true; }); await null; is(n + 'held', free, false);
      tap('pause'); await null; await null; is(n + 'Go on', [bar.paused, free, $('pause').title, next(), went()], [false, true, 'Pause', 'off', []]);
      tap('fast'); is(n + '>>', [bar.rush, $('fast').className, $('fast').getAttribute('aria-pressed'), a.stops], [true, 'on', 'true', 2]); tap('fast'); is(n + '>> again', a.stops, 2); tap('pause'); tap('fast'); is(n + '>> on Pause', [bar.paused, bar.rush], [false, true]); rests(); bar.hurry(false); tap('fast'); is(n + '>> while it waits', a.runs, 1);
      tap('skip'); is(n + 'to the next step', [went(), bar.jumped, bar.looks(3)], [[3], 3, false]); tap('skip'); is(n + 'once more', went(), [6]); tap('skip'); is(n + 'there is none', [went(), bar.ahead()], [[], null]);
      a.at = 8; a.busy = false; bar.show(true); is(n + 'the end', [next(), $('fast').disabled], ['off', true]); a.at = 5; tap('first'); is(n + 'to the start of the step', went(), [3]); tap('first'); is(n + 'twice: the step before', went(), [0]); tap('back'); is(n + 'Back on the first page', went(), []); a.at = 4; tap('back'); is(n + 'Back', went(), [3]); tap('first'); is(n + 'at the start, no turn made', went(), [0]);
      tap('next'); is(n + 'a grey Next', a.nexts, 0); rests(); tap('next'); is(n + 'Next is the app\'s', a.nexts, 1); a.busy = true; bar.show(false);
      const menu = async left => { bar.menu(true); const w = bar.left(), was = bar.paused; bar.menu(false, left); return [was, bar.paused, await w]; }; is(n + 'the menu', await menu(false), [true, false, false]); tap('pause'); is(n + 'the menu on Pause', await menu(false), [true, true, false]); tap('pause'); is(n + 'to the guide', (await menu(true)).slice(0, 2), [true, true]); tap('pause'); rests(); is(n + 'to the guide while it waits', await menu(true), [false, false, true]);
      const twice = async ms => { await new Promise(r => setTimeout(r, 2100)); a.at = 5; a.turned = 1; tap('first'); await new Promise(r => setTimeout(r, ms)); a.turned = 1; tap('first'); return went(); }; if (!auto) is('Back twice, 1.7 and 2.2 seconds between', [await twice(1700), await twice(2200)], [[3, 0], [3, 3]]);
      if (!auto) { is('no Auto', [bar.auto, document.getElementById('auto')], [null, null]); continue; }
      went(); tap('auto'); is('Auto while it waits', [went(), bar.auto.on, next()], [[1], true, 'on unasked']); tap('pause'); is('Pause in Auto', next(), 'on unasked'); tap('auto'); is('off on Pause', [bar.paused, next()], [true, 'on']); tap('auto'); is('on: it goes on', [bar.paused, went()], [false, []]); tap('skip'); is('Auto, to the next step: a look first', [went(), bar.looks(3), bar.looks(3)], [[3], true, false]);
      a.at = 8; a.busy = false; bar.auto.end(); bar.show(true); is('Auto at the end', [$('auto').disabled, bar.auto.on], [true, false]);
    }
    return wrong.length ? wrong : checks > 40 ? [] : [`only ${checks} checks`];
  }));
  await p.goto(`${at}apps/${app}/`); await p.waitForLoadState('networkidle'); const six = await p.evaluate(() => [['first', 'back', 'pause', 'next', 'fast', 'skip'].filter(i => typeof document.querySelector(`#bar #${i}`)?.onclick !== 'function').join(), performance.getEntriesByType('resource').some(e => e.name.includes('/shared/bar.js'))]); if (six[0] || !six[1]) wrong.push(`${app}: without a tap: ${six[0]}; bar.js loaded: ${six[1]}`);
  console.log(wrong.length ? wrong.map(w => 'WRONG: ' + w).join('\n') : `ok: ${app}: the six buttons in every state, with Auto and without`); await b.close(); s.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
