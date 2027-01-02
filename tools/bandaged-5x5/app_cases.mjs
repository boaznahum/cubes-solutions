// Do the guide's links into the app open the case that they name (#219)?   node tools/bandaged-5x5/app_cases.mjs
// A change of the app's moves changes the ready cubes after it, so a link can open another case and still work. Which cube has which case: app_examples.mjs.
//   a link in a caption: the part it opens has the id of the sequence in that caption, only that one, and its turns (before them only turns that bring the piece)
//   a link of a case of Step 2: the first case after it is that case;  the links of Steps 1 and 5: WANT
import fs from 'node:fs';
import { pages, part } from './app_examples.mjs';
import { asked } from '../../apps/shared/link.js'; import { pageOf } from '../../apps/bandaged-5x5-step2/src/link.js';
const file = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8'), html = file('guides/bandaged-5x5/index.html'), bank = JSON.parse(file('apps/bandaged-5x5-step2/cubes.json'));
const open = t => t.replaceAll('&amp;', '&').replaceAll('&#x27;', "'").replace(/([RULDFB])w('|2|)/g, (_, l, n) => `${l.toLowerCase()}${n} ${l}${n}`).split(/\s+/).filter(Boolean).join(' ');      // Fw' = f' F'
const TWIST = "Rw' Dw' Rw Dw Rw' Dw' Rw Dw";
const WANT = { 'The cross': ['1.cross', ''], 'The corners': ['1.corners', ''], 'Second layer, to the right': ['5.middle', "Uw Rw Uw' Rw' Uw' Fw' Uw Fw"], 'Second layer, to the left': ['5.middle', "Uw' Lw' Uw Lw Uw Fw Uw' Fw'"], 'The cross, a dot': ['5.cross', "Fw Uw Rw Uw' Rw' Fw'"], 'The cross, a line': ['5.cross', "Fw Uw Rw Uw' Rw' Fw'"], 'The cross, an L': ['5.cross', "Fw Uw Rw Uw' Rw' Fw'"], 'The cross, a line, Advanced': ['5.cross', "Fw Rw Uw Rw' Uw' Fw'"],
  'The side colours': ['5.sides', "Rw Uw Rw' Uw Rw Uw2 Rw' Uw"], 'The corners to their places': ['5.places', "Uw Rw Uw' Lw' Uw Rw' Uw' Lw"], 'A corner, once': ['5.twist', TWIST], 'A corner, twice': ['5.twist', `${TWIST} ${TWIST}`] };      // (the line: only Advanced has the guide's moves for it)
const bad = [], had = new Set(); let n = 0;
/** These turns, after turns that only bring the piece (y, U, Uw), and maybe one more of them at the end. */
const fits = (turns, want) => { const t = open(turns), w = open(want), i = t.indexOf(w), side = /^((y|U|u)[2']? ?)*$/; return i >= 0 && side.test(t.slice(0, i)) && side.test(t.slice(i + w.length).trim()); };
for (const m of html.matchAll(/apps\/bandaged-5x5-step2\/(#ready=[^"]*)">▶ ([^<]*), in the app</g)) {
  const link = asked(m[1].replaceAll('&amp;', '&')), cube = bank.find(c => c.id === link.ready), words = m[2], say = t => bad.push(`${m[1]} "${words}": ${t}`); n++; if (!cube) { say('no such cube'); continue; }
  const steps = pages(cube, link.way); if (link.step && pageOf(steps, link.step) < 0) { say('no such part'); continue; }
  const num = /^Case (\d+)$/.exec(words);
  if (num) { const at = link.step ? pageOf(steps, link.step) : 0, first = steps.slice(at).find(s => s.place?.number)?.place.number, sec = html.slice(0, m.index).match(/id="step2-p(\d+)"/g).pop(); if (first !== +num[1] || sec !== `id="step2-p${num[1]}"`) say(`shows case ${first}, under ${sec}`); had.add(words); continue; }
  const its = part(steps, link.step), turns = its.flatMap(s => s.turn || []).join(' '), ids = [...new Set(its.map(s => s.place?.id).filter(i => i && i !== 'set'))];
  if (WANT[words]) { const [where, want] = WANT[words]; if (!link.step.startsWith(where + '.') || want && !fits(turns, want)) say(`shows ${ids}: ${turns}`); const see = /^The cross, (a dot|a line|an L)/.exec(words)?.[1]; if (see && !its.some(s => s.title?.toLowerCase() === see.toLowerCase())) say('shows not ' + see); had.add(words); continue; }
  if (words === 'Parity') { if (ids[0] !== 's6b-parity' || !turns.startsWith('u ')) say(`shows ${ids}: ${turns}`); had.add('s6b-parity'); continue; }
  const from = html.lastIndexOf('<figcaption>', m.index), cap = html.slice(from, m.index), alg = /data-alg="([^":]+):[^"]*">([^<]*)</.exec(cap); if (!alg || cap.includes('</figcaption>')) { say('no sequence in its caption'); continue; }
  if (ids[0] !== alg[1] || ids.length > 1 || !fits(turns, alg[2])) say(`should be ${alg[1]}, shows ${ids}: ${turns}`); had.add(alg[1]);
}
// Which of the guide's pictures with a sequence, and which cases, have no link?
const none = [...new Set([...html.matchAll(/data-alg="(s[346][^":]*):/g)].map(x => x[1]))].filter(i => !had.has(i)).concat([...Array(11)].map((_, i) => `Case ${i + 1}`).filter(w => !had.has(w)), Object.keys(WANT).filter(w => !had.has(w)));
console.log(bad.join('\n') || `ok: ${n} links open the case that they name`); console.log('without a link:', none.join(', ') || 'none'); process.exit(bad.length || !n ? 1 : 0);
