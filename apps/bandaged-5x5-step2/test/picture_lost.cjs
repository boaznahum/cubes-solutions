// A phone may empty every canvas while the page is in the background (#196), and take the WebGL picture away (#100). Back in the page each picture must be there again, point for point:
// the ready cubes, "My cubes", the scramble, the cube beside "By hand", the photos, the big one with its corners, "Which one is your cube?", "Is this your cube?", and the cube while solving, its floating faces too.
//   NODE_PATH=$(npm root -g) [PLAIN=1] node test/picture_lost.cjs [live]      PLAIN=1: the flat drawing, without WebGL
const { open, ready, readAll, facesOf, photosOf } = require('./site.cjs'), look = { viewport: { width: 390, height: 780 }, deviceScaleFactor: 1 };
const spy = () => { const get = HTMLCanvasElement.prototype.getContext, gl = new Set(), flat = new Set();
  HTMLCanvasElement.prototype.getContext = function (kind, ...a) { const g = get.call(this, kind, ...a); if (g) (/webgl/.test(kind) ? gl : flat).add(g); return g; };
  window.empty = lost => { let n = 0; if (lost) for (const g of gl) if (!g.isContextLost()) g.getExtension('WEBGL_lose_context')?.loseContext(); for (const g of flat) if (g.canvas.width) { g.save(); g.resetTransform(); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, g.canvas.width, g.canvas.height); g.restore(); n++; } return n; }; };
/** The canvases of this selector: how many points are painted, and a sum of all of them */
const points = sel => { let n = 0, sum = 0; const l = [...document.querySelectorAll(sel)]; for (const c of l) { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 0; i < d.length; i += 4) { if (d[i + 3] > 200) n++; sum = (Math.imul(sum, 31) + d[i] * 65536 + d[i + 1] * 256 + d[i + 2]) | 0; } } return { many: l.length, n, sum }; };
(async () => {
  const s = await open(process.argv[2]); let bad = 0; const ok = (is, what) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); };
  const page = async () => { const p = await s.page('?', look); await p.addInitScript(spy); await p.goto(s.url); await s.started(p); return p; };
  /** The picture stands still: twice the same */
  const still = async (p, sel) => { let was = await p.evaluate(points, sel); for (let k = 0; k < 40; k++) { await p.waitForTimeout(400); const now = await p.evaluate(points, sel); if (now.sum === was.sum && now.n > 0) return now; was = now; } return was; };
  const wiped = async (p, sel, what, away) => { for (const lost of process.env.PLAIN ? [false] : [false, true]) {
    const was = await still(p, sel); if (away) await away[0](); const n = await p.evaluate(lost => { const n = empty(lost); document.dispatchEvent(new Event('visibilitychange')); return n; }, lost); if (away) { await p.waitForTimeout(300); await away[1](); }
    let now; for (let k = 0; k < 20; k++) { await p.waitForTimeout(300); now = await p.evaluate(points, sel); if (now.sum === was.sum) break; }
    ok(was.many > 0 && was.n > 500 && now.sum === was.sum, `${what}${lost ? ', the WebGL picture taken too' : ''}: ${n} canvases emptied, ${was.many} looked at, ${was.n} points before, ${now.n} after`); } };
  const todo = [], part = (name, f) => todo.push([name, f]), one = async ([name, f]) => { const p = await page(); try { await f(p); ok(!p.errors.length, `${name}: no error ${p.errors.join(' | ')}`); } catch (e) { ok(false, `${name}: ${e.message.split('\n')[0]}`); } await p.close(); };
  const hide = (p, id, is) => p.evaluate(([id, is]) => { document.getElementById(id).hidden = is; }, [id, is]);
  part('the ready cubes', async p => { await p.click('#choose'); await p.waitForSelector('#list canvas'); await wiped(p, '#list canvas', 'the ready cubes'); });
  part('while solving', async p => { await ready(p, 3); await p.click('#sound'); await p.waitForTimeout(500); if (await p.isEnabled('#pause') && /Pause/.test(await p.textContent('#pause'))) await p.click('#pause'); await wiped(p, '#cube', 'the cube while solving, with its floating faces'); await wiped(p, '#cube', 'the cube while solving, emptied while another screen is open', [() => hide(p, 'guide', true), () => hide(p, 'guide', false)]);
    await p.goto(s.url + '?again'); await s.started(p); await p.click('#mine'); await p.waitForSelector('#mineList canvas'); await wiped(p, '#mineList canvas', '"My cubes"'); });
  part('the scramble', async p => { await p.click('#scramble'); await p.waitForFunction(() => document.getElementById('mixCube').style.visibility === '' && !/Scrambling/.test(document.getElementById('mixMoves').textContent)); await wiped(p, '#mixCube', 'the scramble'); });
  part('"By hand"', async p => { if (!await p.locator('#byHand').count()) return ok(false, '"By hand": there is no such page yet (#188)'); await p.click('#byHand'); for (const [i, c] of [...'WRGB'].entries()) { await p.click(`#hand [data-key=colour${c}]`); await p.click(`#hand .face button:nth-child(${i + 1})`); } await wiped(p, '#hand canvas', 'the cube beside "By hand"'); });
  part('the photos', async p => {
    await p.setInputFiles('#files', (await photosOf(p, (await facesOf(p, 3)).faces)).slice(0, 5)); await readAll(p, 5); await wiped(p, '#thumbs canvas', 'five photos'); await p.locator('#thumbs > div > button').first().click(); await p.waitForTimeout(400); await wiped(p, '#big', 'the big photo with its corners');
    const q = await page(); await q.setInputFiles('#files', await photosOf(q, (await facesOf(q, 3)).faces)); await readAll(q, 6); for (let k = 0; k < 6 && await q.locator('#which').isVisible(); k++) { await q.locator('#faces button').first().click(); await q.waitForTimeout(300); }
    await q.waitForSelector('#check:not([hidden])'); await wiped(q, '#checkCube', '"Is this your cube?"'); await wiped(q, '#checkCube', '"Is this your cube?", emptied while another screen is open', [() => hide(q, 'check', true), () => hide(q, 'check', false)]);
    await hide(q, 'check', true); await hide(q, 'photos', false); await wiped(q, '#thumbs canvas', 'six photos, after the cube was read'); ok(!q.errors.length, 'no error ' + q.errors.join(' | ')); await q.close(); });
  part('"Which one is your cube?"', async p => {      // after step 2 the yellow face can be put on four ways round: the page must ask
    const cubes = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).length); let asked = false;
    for (let n = cubes - 1; n >= 0 && !asked; n--) { await p.goto(s.url + '?n' + n); await s.started(p); await p.setInputFiles('#files', await photosOf(p, (await facesOf(p, n)).faces)); await readAll(p, 6); await p.waitForFunction(() => ['which', 'check'].some(x => !document.getElementById(x).hidden), null, { timeout: 60000 }); asked = await p.locator('#which').isVisible(); }
    ok(asked, 'a cube whose photos fit more than one'); if (asked) await wiped(p, '#which canvas', '"Which one is your cube?", its photo too'); });
  await Promise.all([0, 1].map(async () => { for (let x; (x = todo.shift());) await one(x); }));      // two at a time
  await s.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
