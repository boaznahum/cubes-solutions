// A reload goes on with the reader's cube: the moves, the scramble and what Undo can take back, the hold, the chosen corner and the view; "Reset" forgets it, and something unreadable does no harm.
//   NODE_PATH=$(npm root -g) node test/keep.cjs [live]
const { open, rest, state, press, quick } = require('./site.cjs'), KEY = 'polaris-cube';
(async () => {
  const site = await open(process.argv[2]), p = await site.page(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
  const again = async () => { await p.reload(); await p.waitForFunction(() => globalThis.polaris && document.querySelector('#say').innerText, null, { timeout: 60000 }); await p.evaluate(() => { polaris.ms = () => 10; }); };
  const all = async () => ({ ...await state(p), whole: await p.evaluate(() => polaris.state().whole.join()), view: await p.evaluate(() => JSON.stringify(polaris.view)), undo: await p.isEnabled('#undo'), say: await p.innerText('#say'), stored: await p.evaluate(k => localStorage.getItem(k), KEY) }), same = (a, b) => Object.keys(a).filter(k => a[k] !== b[k]).join(', ');
  const first = await all(); ok(first.stored === null, 'a new phone: nothing is stored'); let d;
  await press(p, 'scramble'); const mixed = await state(p), box = await p.locator('#cube').boundingBox(), x = box.x + box.width / 2, y = box.y + box.height / 2;
  await p.mouse.move(x, y); await p.mouse.down(); await p.mouse.move(x - 60, y + 20, { steps: 3 }); await p.mouse.up();
  const at = await p.evaluate(async () => { const { corner, on } = await import('./src/cube.js'), { camera } = await import('./src/render.js'), r = document.getElementById('cube').getBoundingClientRect(), o = Math.min(r.width, r.height) / 3.55, v = on(camera(polaris.view.yaw, polaris.view.pitch), corner('ULF')); return [r.left + r.width / 2 + v[0] * o, r.top + r.height / 2 - v[1] * o]; });
  await p.mouse.click(...at); await quick(p, 'turn', 'twistBack', 'left', 'turnBack'); let was = await all();
  ok(was.moves.split(' ').slice(30, 32).join(' ') === "ULF ulf'" && was.view !== first.view, `another corner and another view: ${was.moves.split(' ').slice(30).join(' ')}`);
  await again(); d = same(was, await all()); ok(!d, `a reload: the same cube, hold, corner and view ${d}`);
  await press(p, 'turn'); await rest(p); let s = await state(p); ok(s.moves.split(' ').length === 34 && JSON.parse(was.stored).chosen === 'ULF' && s.moves !== was.moves, 'the turning goes on');
  await quick(p, ...Array(6).fill('undo')); s = await all(); ok(s.pose === mixed.pose && !s.undo, 'Undo goes back to the scramble, over the reload');
  await p.evaluate(() => { polaris.ms = () => 60000; }); await press(p, 'all', 'left'); const kept = await p.evaluate(() => JSON.stringify(Object.values(polaris.last.pose).map(m => m.map(v => Math.round(v * 1e5) + 0)))); ok(await p.evaluate(() => polaris.busy), 'a movement is on its way'); await again(); s = await state(p); ok(s.pose === kept && !s.open && s.pose !== mixed.pose, 'a reload in the middle of a movement: both taps are done');
  await press(p, 'reset'); d = same(first, await all()); ok(!d, `Reset: as on a new phone, nothing stored ${d}`); await again(); d = same(first, await all()); ok(!d, `and after a reload too ${d}`);
  for (const [what, text] of [['no JSON', '{"form":1,"fr'], ['another form', '{"form":2,"from":[60],"plan":["URF"]}'], ['a move that is none', '{"form":1,"from":[60],"plan":["URX"]}'], ['a turn in the cube shape', '{"form":1,"from":[],"plan":["URF"]}'], ['null', 'null']]) { await p.evaluate(([k, t]) => localStorage.setItem(k, t), [KEY, text]); await again(); d = same(first, await all()); ok(!d, `stored: ${what}: the solved cube ${d}`); }
  await p.evaluate(([k, t]) => localStorage.setItem(k, t), [KEY, '{"form":1,"from":[60],"plan":["URF"],"chosen":"XYZ","view":{"yaw":"a","pitch":900}}']); await again(); s = await all(); ok(s.moves === 'URF' && s.view === first.view, 'a wrong corner and view: the cube, seen as at the start');
  await p.addInitScript(() => { for (const f of ['getItem', 'setItem', 'removeItem']) Storage.prototype[f] = () => { throw new Error('not allowed'); }; }); await p.reload(); await p.waitForFunction(() => globalThis.polaris, null, { timeout: 60000 }); await quick(p, 'all', 'turn'); ok((await state(p)).moves === 'URF', 'a browser that lets nothing be stored: the cube turns');
  ok(!p.errors.length, `no error ${p.errors.join('; ')}`); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
