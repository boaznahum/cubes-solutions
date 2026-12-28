// The photo sets of real cubes must always be recognized (Boaz, 2026-12-25). The whole page, as a reader: add the six photos, and what does it say?
//   NODE_PATH=$(npm root -g) node test/photo_sets.cjs DIR [live [NAME]]      DIR: the sets of photos as in the README, DIR/black/N, DIR/plain/N, DIR/real/NAME. All real cubes, and the first two of the made-up ones
// Always too: test/sets/NAME, every set of Boaz's that was once read wrong (Boaz, 2026-12-26). DIR may be left out ("-"): then only those.
// (test/photos.py DIR sets looks at all of them, but not at the page. The first real photos are in Drive.)
// truth.json: {"seen": the nine squares of each photo, as a person sees them, "fits": can it be a real cube (test/photo_fit.mjs)}. The made-up photos of make_photos.py work too.
// fits: true  -> the page must find the six faces without help and show exactly this cube.
// cubes: n    -> so many real cubes fit these six faces: the page must ask which one it is; each choice must show these six faces.
// fits: false -> it must find the six faces, and must not offer "Yes, start" for a cube that isn't there.
const fs = require('fs'), path = require('path'), { open } = require('./site.cjs'), [dir = '-', address, only] = process.argv.slice(2), QUARTER = [6, 3, 0, 7, 4, 1, 8, 5, 2];
const around = s => [0, 1, 2, 3].reduce(l => [...l, QUARTER.map(i => l[l.length - 1][i]).join('')], [s]).slice(0, 4);
(async () => {
  const { CELLS } = await import('../src/cube.js'), sorted = [...CELLS].sort(), site = await open(address), OURS = path.join(__dirname, 'sets'), at = d => (d.startsWith('sets/') ? path.join(__dirname, d) : path.join(dir, d)), sets = [...fs.readdirSync(OURS).filter(d => !only || d === only).map(d => `sets/${d}`), ...(dir === '-' ? [] : ['real', 'black', 'plain']).flatMap(k => (fs.existsSync(path.join(dir, k)) ? fs.readdirSync(path.join(dir, k)).filter(d => k === 'real' || +d < 2).map(d => `${k}/${d}`) : []))].filter(d => fs.existsSync(path.join(at(d), 'truth.json'))); let bad = 0;
  console.log(site.url); for (const k of dir === '-' ? [] : ['real', 'black', 'plain']) if (!sets.some(d => d.startsWith(k))) { console.log(`WRONG: no photos in ${path.join(dir, k)}`); bad++; }
  await Promise.all([0, 1, 2].map(async lane => { for (const d of sets.filter((_, i) => i % 3 === lane)) {
    const truth = JSON.parse(fs.readFileSync(path.join(at(d), 'truth.json'), 'utf8')), { fits = true, cubes = 1 } = truth, seen = truth.seen || [...'UDFBRL'].map(f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => truth.squares[f + r + k])).join('')), wrong = [], p = await site.page(), t0 = Date.now(); let note = '';
    try {
      await p.setInputFiles('#files', [1, 2, 3, 4, 5, 6].map(k => path.join(at(d), k + '.jpg')));
      await p.waitForFunction(() => document.querySelectorAll('#thumbs > div > button').length === 6 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), null, { timeout: 90000 }); await p.waitForTimeout(500);
      const asked = await p.evaluate(() => !document.getElementById('which').hidden); for (let n = 0; n < 4 && await p.evaluate(() => !document.getElementById('which').hidden); n++) { await p.click('#cubes button'); await p.waitForTimeout(300); }
      const s = await p.evaluate(() => ({ lost: [...document.querySelectorAll('#thumbs > div > button')].map((b, i) => (/corners/.test(b.textContent) ? i + 1 : 0)).filter(Boolean), says: document.getElementById('problem').textContent, screen: ['photos', 'which', 'check'].find(x => !document.getElementById(x).hidden), hash: location.hash, yes: !document.getElementById('yes').disabled, warn: document.getElementById('warn').textContent }));
      if (s.lost.length) wrong.push(`no face found in photo ${s.lost.join(', ')}`);
      const c = s.screen === 'check' ? Object.fromEntries(sorted.map((id, i) => [id, s.hash.split('=')[1][i]])) : null, face = f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => c[f + r + k])).join('');
      const off = c ? [...'UDFBRL'].map(face).filter(f => !around(f).includes(seen.find(x => x[4] === f[4]))) : [];
      if (fits && !c) wrong.push(`no cube is shown (${s.screen}: ${s.says})`);
      if (fits && off.length) wrong.push(`read wrong: ${off.map(f => `${f} is ${seen.find(x => x[4] === f[4])}`).join(', ')}`);
      if (fits && c && !s.yes) wrong.push(`"Yes, start" is off: ${s.warn}`);
      if (fits && asked !== cubes > 1) wrong.push(asked ? 'it asks which cube it is, and only one fits' : `it doesn't ask which cube it is, and ${cubes} fit`);
      if (!fits && c && s.yes) wrong.push(`offers a cube that isn't there, ${off.length} faces differ from the photos`);
      note = s.says || s.warn;
      if (/sticker/i.test(note) === fits) wrong.push(fits ? 'a good cube is said to have stickers in wrong places' : `it doesn't say that stickers are in wrong places`);
    } catch (e) { wrong.push(e.message.split('\n')[0]); }
    wrong.push(...p.errors); if (wrong.length) bad++;
    console.log(`${wrong.length ? 'WRONG' : 'ok'}: set ${d}${fits ? '' : ' (no real cube)'}, ${((Date.now() - t0) / 1000).toFixed(0)} s: ${wrong.join('; ') || (fits ? 'the right cube' : 'six faces found, and no false cube')}${note ? ` [the page says: ${note}]` : ''}`);
    await p.close();
  } }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
