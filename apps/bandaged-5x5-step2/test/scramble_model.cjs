// "Scramble a cube" (#76) as a reader does it: the moves are read from the page, done on a solved cube with the guide's own model.py (not the app's cube), and compared with the cube that the page starts.
//   NODE_PATH=$(npm root -g) node test/scramble_model.cjs [N, default 24] [live]
const path = require('path'), { execFileSync } = require('child_process'), { devices } = require('playwright'), { open, kept } = require('./site.cjs'), args = process.argv.slice(2), N = +args.find(a => /^\d+$/.test(a)) || 24;
const MODEL = `
import json, sys
from cube_model import M, AT, pairs
for moves, colours, tiles in json.load(sys.stdin):
    st = tuple(range(len(M.STICKERS)))
    try:
        st = M.run(moves, st, M.BARS, check=True)
    except M.Blocked as e:
        print('WRONG a long tile blocks', e, 'in', moves); continue
    # the reader holds yellow on top and blue in front: the model's U and F
    paint = dict(U='Y', D='W', F='B', B='G', R='R', L='O')
    cube = {AT[i]: paint[AT[st[i]][0]] for i in AT}
    off = [k for k in cube if cube[k] != colours[k]]
    same = sorted(' '.join(sorted(t)) for t in tiles) == pairs(st)
    print('ok' if not off and same else f'WRONG {len(off)} squares differ, tiles the same: {same}, after {moves}')
`;
(async () => {
  const site = await open(args.includes('live') ? 'live' : undefined), got = [];
  await Promise.all([...Array(3)].map(async (_, k) => { for (let n = 0; n < N / 3; n++) {
    const p = await site.page('', devices['iPhone 13']); await p.click('#scramble'); const there = () => p.waitForFunction(() => !document.getElementById('mixGo').disabled && document.querySelectorAll('#mixMoves span').length, null, { timeout: 30000 }); await there();
    const read = () => p.evaluate(() => [...document.querySelectorAll('#mixMoves span')].map(e => e.textContent.trim()).join(' ')); if (n % 2) { const was = await read(); await p.click('#mixNew'); await p.waitForTimeout(50); await there(); if (await read() === was) got.push(['the same again', {}, []]); }
    const moves = await read(); await p.click('#mixGo'); await p.waitForSelector('#guide:not([hidden])'); const c = await kept(p); got.push([moves, c.colours, c.tiles]); if (p.errors.length) console.log('WRONG', p.errors.join(' ')); await p.context().close(); } }));
  const out = execFileSync('python3', ['-c', MODEL], { cwd: __dirname, input: JSON.stringify(got), env: { ...process.env, PYTHONPATH: __dirname } }).toString().trim().split('\n'), bad = out.filter(l => l !== 'ok');
  console.log(bad.slice(0, 5).join('\n') + (bad.length ? '\n' : '') + `${out.length - bad.length} of ${out.length} scrambles from the page: no turn is blocked on a real cube, and it is the cube that the page starts`); await site.close(); process.exit(bad.length || out.length < N ? 1 : 0);
})().catch(e => { console.log(e.message); process.exit(2); });
