// The links into an app (../link.js, #219), for its test/link.mjs. Every ready cube keeps its id; every step that a link can name opens the right page; every link of the guide opens a page.
//   links({ FIXED, bank, stepsOf(cube, way), pageOf, steps: [every step that a link may name, without its parts], first(s, step): is this the page where that step begins?, guide: its text, app: its folder, no: [links that open nothing] })
//   list: every address with its page;  ids: the lines for FIXED
import { asked } from '../link.js';
const sum = t => { let h = 0; for (const c of t) h = h * 31 + c.charCodeAt(0) | 0; return (h >>> 0).toString(36); };
export function links({ FIXED, bank, stepsOf, pageOf, steps: names, first, guide, app, no = [], more = () => {} }) {
  const what = process.argv[2], bad = [], all = new Map();
  if (what === 'ids') { console.log(bank.map(c => `  ${c.id}: '${sum(c.colours)}',`).join('\n')); process.exit(); }
  for (const [id, s] of Object.entries(FIXED)) { const c = bank.find(c => c.id === id); if (!c) bad.push(`${id} is gone`); else if (sum(c.colours) !== s) bad.push(`${id} is another cube now`); }
  for (const c of bank) if (!FIXED[c.id]) bad.push(`"${c.name}" (${c.id || 'no id'}) is not in FIXED`);
  if (new Set(bank.map(c => c.id)).size !== bank.length) bad.push('an id is there twice');
  const made = (c, way) => { const k = c.id + way; if (!all.has(k)) all.set(k, stepsOf(c, way)); return all.get(k); };
  const open = hash => { const a = asked(hash), c = a && bank.find(c => c.id === a.ready); if (!c) return null; const steps = made(c, a.way), i = pageOf(steps, a.step); return i < 0 ? null : { i, steps, s: steps[i] }; };
  let pages = 0; const seen = new Set();
  for (const c of bank) for (const way of ['beginner', 'advanced']) {
    const at = step => open(`#ready=${c.id}&step=${step}&way=${way}`), here = `${c.id}, ${way}, step`; if (open(`#ready=${c.id}&way=${way}`)?.i !== 0) bad.push(`${here}: without a step not the first page`);
    for (const n of names) {
      const r = at(n), want = made(c, way).findIndex(s => first(s, n)); if ((r ? r.i : -1) !== want) bad.push(`${here} ${n}: page ${r?.i}, not ${want}`); if (r) seen.add(n);
      let was = r?.i ?? -1, k = 1; for (let p; (p = at(`${n}.${k}`)); k++, pages++) { if (p.i <= was) bad.push(`${here} ${n}.${k}: page ${p.i}, not after page ${was}`); if (p.s.done || p.s.intro) bad.push(`${here} ${n}.${k} opens "${p.s.title}"`); was = p.i; seen.add(n + '.'); if (what === 'list' && way === 'beginner') console.log(`#ready=${c.id}&step=${n}.${k}   ${c.name}: ${p.s.name || p.s.title}`); }
      if (!r && k > 1) bad.push(`${here} ${n} has parts and no beginning`);
    }
  }
  for (const n of names) if (!seen.has(n) || !seen.has(n + '.')) bad.push(`no ready cube has step ${n} with a part`);
  for (const l of ['#ready=nothing', '#cube=x', ...no]) if (open(l)) bad.push(`${l} opens a page`);
  let there = 0; for (const [, h] of guide.matchAll(new RegExp(`apps/${app}/(#ready=[^"]*)`, 'g'))) { there++; if (!open(h.replaceAll('&amp;', '&'))) bad.push(`the guide has ${h}: no such page`); }
  more((hash, is, good) => { const r = open(hash); if (!r || !good(r)) bad.push(`${hash}: not ${is}, but ${r ? `"${r.s.name || r.s.title}"` : 'nothing'}`); });
  console.log(bad.join('\n') || `ok: ${bank.length} cubes with their ids, ${pages} parts, ${there} links in the guide`); process.exit(bad.length ? 1 : 0);
}
