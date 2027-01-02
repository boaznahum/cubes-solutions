// Is "My cubes" exactly as before? For code of it that only moves (#140). The walk of apps/shared/test/cubes.cjs in two checkouts: at every step the same picture, point by point, the same page (rows, words, names of the buttons) and the same things kept in the browser.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/same_cubes.cjs OLD_CHECKOUT [APP ...] [--out DIR: the pictures of both]
// The same picture: no point differs by more than 2 of 255. The browser rounds the edge of a button that way, also between two runs of one version (the Skewb's, 1 of 255); and a bar that stays at the top stands still for the picture.
// Not compared: how the drawing of a pencil or a trash is written down; its picture is.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { serve, walk } = require('../../apps/shared/test/cubes.cjs');
const args = process.argv.slice(2), o = args.indexOf('--out'), out = o < 0 ? null : args.splice(o, 2)[1], [old, ...only] = args, ROOTS = { old: path.resolve(old), new: path.join(__dirname, '../..') }, APPS = only.length ? only : ['2x2', 'beginner-3x3', 'bandaged-5x5-step2', 'skewb', 'polaris-cube'];
/** What the page shows and keeps, as text; the version and its order of keys don't count. */
const page = () => {
  const tidy = x => (Array.isArray(x) ? x.map(tidy) : x && typeof x === 'object' ? Object.fromEntries(Object.keys(x).sort().map(k => [k, tidy(x[k])])) : x), box = document.getElementById('library').cloneNode(true); for (const s of box.querySelectorAll('svg')) s.replaceWith(s.querySelector('path').getAttribute('d'));
  const plain = e => `<${e.tagName.toLowerCase()} ${[...e.attributes].filter(a => !['width', 'height'].includes(a.name) && a.value !== '').map(a => `${a.name}=${a.value}`).sort().join(' ')}>${[...e.childNodes].map(c => (c.nodeType === 3 ? c.data.trim() : c.nodeType === 1 ? plain(c) : '')).join('|')}`; let kept = {}; try { kept = Object.fromEntries(Object.entries(localStorage).map(([k, v]) => { try { return [k, tidy(JSON.parse(v))]; } catch { return [k, v]; } })); } catch { /* it keeps nothing */ }
  return { page: plain(box), kept: JSON.stringify(tidy(kept)), address: location.hash, focus: document.activeElement === document.body ? 'nothing' : document.activeElement?.textContent || document.activeElement?.tagName };
};
/** The biggest difference of a point in two pictures; 255: not of the same size. */
const apart = async (p, x, y) => p.evaluate(async l => {
  const [a, b] = await Promise.all(l.map(async t => { const i = await createImageBitmap(await (await fetch(`data:image/png;base64,${t}`)).blob()), c = new OffscreenCanvas(i.width, i.height), g = c.getContext('2d'); g.drawImage(i, 0, 0); return g.getImageData(0, 0, i.width, i.height); }));
  if (a.width !== b.width || a.height !== b.height) return 255; let most = 0; for (let i = 0; i < a.data.length; i++) most = Math.max(most, Math.abs(a.data[i] - b.data[i])); return most;
}, [x, y].map(q => q.toString('base64')));
(async () => {
  const b = await chromium.launch(), blank = await b.newPage(), say = console.log; let bad = 0; if (out) fs.mkdirSync(out, { recursive: true });
  for (const app of APPS) {
    const got = {}; for (const [k, root] of Object.entries(ROOTS)) {
      const s = await serve(root), seen = got[k] = {}; console.log = () => {};
      const wrong = await walk(b, `http://localhost:${s.address().port}/apps/${app}/`, app, async (name, { p }) => { const shot = await p.screenshot({ fullPage: true, caret: 'hide', animations: 'disabled', style: '.top { position: static !important; } #version { visibility: hidden; }' }); seen[name] = { ...await p.evaluate(page), shot }; if (out) fs.writeFileSync(path.join(out, `${app}-${name.replace(/[^\w]+/g, '-')}-${k}.png`), shot); }).catch(e => [e.message]); console.log = say; s.close();
      if (wrong.length) { if (k === 'new') bad++; console.log(`${k === 'new' ? 'WRONG' : 'NOTE'}: ${app}, ${k}: the walk itself: ${wrong.join('; ')}`); }
    }
    const names = [...new Set([...Object.keys(got.old), ...Object.keys(got.new)])], other = []; for (const n of names) for (const part of ['shot', 'page', 'kept', 'address', 'focus']) { const [x, y] = [got.old[n]?.[part], got.new[n]?.[part]]; if (!x || !y ? x !== y : part === 'shot' ? !x.equals(y) && await apart(blank, x, y) > 2 : x !== y) { const at = part === 'shot' || !x || !y ? 0 : [...x].findIndex((c, i) => c !== y[i]); other.push(`${n}, ${part}${part === 'shot' ? '' : `:\n    old ...${String(x).slice(Math.max(0, at - 40), at + 80)}\n    new ...${String(y).slice(Math.max(0, at - 40), at + 80)}`}`); } }
    bad += other.length || !names.length; console.log(other.length || !names.length ? `WRONG: ${app}: ${other.length} of ${names.length * 5} are other than before:\n  ${other.slice(0, 8).join('\n  ')}` : `ok: ${app}: ${names.length} steps, picture, page, what is kept, address: all the same`);
  }
  await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
