// Which corner can give a leaf to which, and round which corner must the half turn? With the numbers of corner_names.cjs; every "turn, one twist, turn back" that changes only these two corners' leaves (and maybe the target's own).   node tools/polaris-cube/pairs.mjs
import { NAMES, PLACES, START, apply, kept, leaves, moves } from './leaves_rl_try.mjs';
const NO = { ULF: 1, URF: 2, DLF: 3, DRF: 4, ULB: 5, URB: 6, DLB: 7, DRB: 8 }, out = {};
for (const x of moves(NAMES, [])) for (const w of moves([], NAMES)) { const back = moves([x.corner], []).find(m => m.name !== x.name), s = [x, w, back].reduce((s, m) => apply(s, m.p), START); if (!kept(s)) continue; leaves(s).forEach((l, c) => l.forEach(v => { const from = v / 3 | 0; if (from !== c) (out[`${NO[NAMES[from]]} -> ${NO[NAMES[c]]}`] ??= new Set()).add(NO[x.corner]); })); }
for (const [k, v] of Object.entries(out).sort()) console.log(k, ' round', [...v].sort().join(' or ')); void PLACES;
