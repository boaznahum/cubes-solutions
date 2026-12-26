// "Which one is your cube?" (#53): photos that fit more than one cube: the page shows them all, one face at a time, and goes on with the one that is tapped.
//   NODE_PATH=$(npm root -g) node test/which.cjs [live] [OUT.png]      the pictures: OUT.png in English, OUT.png.he.png in Hebrew on the smallest phone
const { devices } = require('playwright'), { open, facesOf, photosOf, shown, taken, toTheEnd } = require('./site.cjs'), { none, fresh } = require('../../shared/test/_none.cjs'), out = process.argv.slice(2).find(a => a !== 'live');
const spin = k => (k % 5) * 5 + 4 - Math.floor(k / 5), INNER = [2, 3, 4].flatMap(r => [2, 3, 4].map(c => `${r}${c}`));
/** The photo turned by n quarters, with its long tiles. */
const turned = (f, n) => { let { letters, joins } = f; for (let k = 0; k < n; k++) { const o = []; [...letters].forEach((x, i) => { o[spin(i)] = x; }); letters = o.join(''); joins = joins.map(t => t.map(spin)); } return { ...f, letters, joins }; };
/** Which picture shows this face? By the colours in the middle of its squares, as an eye does it. */
const tapRight = async (p, colours) => {
  const n = await p.evaluate(async colours => {
    const { HEX } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), l = [...document.querySelectorAll('#faces canvas')], seen = l.map(c => [1, 2, 3, 4, 5].map(r => [1, 2, 3, 4, 5].map(k => { const u = c.width / 7, d = c.getContext('2d').getImageData(Math.round((k + .5) * u), Math.round((r + .5) * u), 1, 1).data, hex = '#' + [0, 1, 2].map(i => d[i].toString(16).padStart(2, '0')).join(''); return Object.keys(HEX).find(x => HEX[x] === hex) || '?'; }).join('')).join(''));
    const face = [...'UDFBRL'].map(f => [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(k => colours[f + r + k])).join('')), at = seen.map((s, i) => (face.includes(s) ? i : -1)).filter(i => i >= 0); return { all: l.length, different: new Set(seen).size, at };
  }, colours);
  if (n.at.length !== 1) return { ...n, lost: true }; await p.locator('#faces button').nth(n.at[0]).click(); await p.waitForTimeout(250); return n;
};
(async () => {
  const site = await open(process.argv.includes('live') ? 'live' : ''); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; }, on = (p, id) => p.locator(id).isVisible(), text = (p, id) => p.textContent(id);
  const { carry, pieceOf } = await import('../src/cube.js'), turnedBy = m => c => Object.fromEntries(Object.keys(c).map(id => [carry(m)[id], c[id]]));
  const one = async (name, n, { layer = null, turns = 0, he = false, change = layer ? turnedBy(layer) : () => ({}), wrong = () => ({}), pictures = [4] } = {}) => {
    const p = await site.page('', he ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13']); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    const first = (await facesOf(p, n)).colours, own = change(first), truth = { ...first, ...own }, misread = wrong(truth), { faces } = await facesOf(p, n, { ...own, ...misread });
    faces[0] = turned(faces[0], turns); await shown(p, await photosOf(p, faces)); const told = [];
    const answer = async () => { while (await on(p, '#which')) { const r = await tapRight(p, { ...truth, ...(told.wrong ? misread : {}) }); if (r.lost || r.different !== r.all) { told.push(`lost: ${JSON.stringify(r)}`); break; } told.push(r.all); } };
    if (await on(p, '#which')) { const wide = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth); if (wide) told.push('too wide'); const low = await p.evaluate(() => Math.round(document.getElementById('faces').getBoundingClientRect().bottom - innerHeight)); if (low > 0) told.push(`the pictures end ${low} px below the screen`); if (out && (he || turns === 1 && n === 14)) await p.screenshot({ path: he ? out + '.he.png' : out }); if (he) { const t = await p.evaluate(() => document.getElementById('which').innerText); if (/[a-z]{3}/i.test(t)) told.push('English: ' + t); } }
    // around each picture are the colours of the faces next to it, their middle squares, and the words name one of them; a warning where the tiles there have another colour (#64)
    if (await on(p, '#which')) {
      const seen = await p.evaluate(async () => { const { HEX } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), pix = (c, x, y) => { const u = c.width / 7, d = c.getContext('2d').getImageData(Math.round(x * u), Math.round(y * u), 1, 1).data, hex = '#' + [0, 1, 2].map(i => d[i].toString(16).padStart(2, '0')).join(''); return Object.keys(HEX).find(k => HEX[k] === hex) || '?'; }, k = [1.5, 2.5, 3.5, 4.5, 5.5]; return [...document.querySelectorAll('#faces canvas')].map(c => [k.map(x => pix(c, x, .55)), k.map(x => pix(c, x, 6.45)), k.map(y => pix(c, .55, y)), k.map(y => pix(c, 6.45, y))].map(l => l.join('')).join(' ')); });
      const col = { ...truth, ...misread }, real = ['1*', '5*', '*1', '*5'].map(a => { const next = pieceOf('U' + a.replace('*', 3)).find(id => id[0] !== 'U')[0]; return col[next + '33'].repeat(5); }).join(' ');
      if (seen.some(s => s !== real)) told.push(`around the pictures ${seen[0]}, on the cube ${real}`);
      const how = await text(p, '#whichHow'), careful = await on(p, '#whichTurned'); if (!he && (careful !== !!layer || !/keep the face with the blue middle square at the bottom/.test(how))) told.push(`says "${how}", careful: ${careful}`);
    }
    if (await on(p, '#which')) { const how = await text(p, '#whichHow'), hold = [...how.matchAll(/(?:the |הפאה ה|האמצעי ה)([a-zא-ת]+) (?:face|middle)/g)].map(m => m[1]).filter(c => c !== 'face'); told.push(...(await none(p, he, hold, n => out && (he || turns === 1 && n === 'none') && p.screenshot({ path: `${out}.${n}${he ? '.he' : ''}.png` })))); if (!he && hold.length !== 2) told.push(`the colours of "${how}": ${hold}`); }      // #145
    told.wrong = true; await answer();      // the pictures show what was read
    for (const id of Object.keys(misread)) {      // the reader puts it right on the next page
      if (!(await on(p, '#check'))) break; const at = await p.evaluate(async id => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), e = document.getElementById('checkCube'), d = new Drawing(e); d.size(); const hit = []; for (let y = 0; y < e.clientHeight; y += 3) for (let x = 0; x < e.clientWidth; x += 3) if (d.squareAt(x, y) === id) hit.push([x, y]); return hit[hit.length >> 1]; }, id);
      await p.click('#checkCube', { position: { x: at[0], y: at[1] } }); await p.click(`#palette [data-colour=${truth[id]}]`); await p.waitForTimeout(250); told.wrong = false; await answer();
    }
    if (told.join() !== pictures.join()) { ok(false, `${name}: pictures ${told}, not ${pictures}; ${await text(p, '#whichHow')} | ${await text(p, '#warn')}`); return; }
    const got = (await taken(p)).colours, off = Object.keys(truth).filter(id => got[id] !== truth[id]), errors = p.errors.filter(e => !/voice\/he/.test(e));
    ok(!off.length && !errors.length, `${name}: ${pictures.length ? `asked with ${pictures.join(', then ')} pictures` : 'nothing is asked'}, ${off.length ? `${off.length} squares wrong` : 'the right cube starts'} ${errors}`);
    if (!turns && !he && !Object.keys(own).length) { const e = await toTheEnd(p); ok(/6/.test(e.title), `${name}: to the end: ${e.title}`); } await p.context().close();
  };
  // the solved cube, but two pieces inside the yellow and two inside the white face changed places: 4 x 4 cubes
  const C = { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }, both = c => Object.fromEntries(Object.keys(c).map(id => [id, ['U22', 'U23'].includes(id) ? 'W' : ['D22', 'D23'].includes(id) ? 'Y' : C[id[0]]]));
  const p0 = await site.page(''), last = await p0.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => c.name === 'Step 6: a short one'));      // its long tiles stand as on the solved cube
  await Promise.all([one('its photo as it is', 14), one('turned by a quarter', 14, { turns: 1 }), one('turned by a half', 14, { turns: 2 }), one('Hebrew, the smallest phone', 14, { turns: 3, he: true })]);
  await Promise.all([one('the top two layers turned, Uw', 14, { layer: 'Uw', turns: 1 }), one("the top two layers turned, Uw', the long tiles home", last, { turns: 2, layer: "Uw'", change: c => turnedBy("Uw'")(both(c)), pictures: [4, 4] }), one('Uw2, Hebrew, the smallest phone', 14, { layer: 'Uw2', he: true })]);
  await Promise.all([one('only one cube fits', 0, { pictures: [], turns: 2 }), one('a middle square of another face was read wrong', 14, { turns: 2, wrong: c => { const id = Object.keys(c).find(id => /^D[24][24]$/.test(id) && c[id] !== 'O'); return { [id]: 'O' }; } }), one('a square on the edge of the yellow face was read wrong', 14, { turns: 3, wrong: () => ({ U12: 'W' }) }), one('two faces', last, { turns: 1, change: both, pictures: [4, 4] })]);
  { const p = await site.page(''); await shown(p, await photosOf(p, (await facesOf(p, 14)).faces)); ok(await on(p, '#which') && await fresh(p), '"None of these", "New photos": the first screen without the old photos'); await p.context().close(); }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
