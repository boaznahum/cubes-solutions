// Boaz's three simple rules (2026-12-25) in what the reader gets: the finished steps of a solve, in both modes. No code of the solution is used here.
//   1. the white cross his way   2. one swap in the yellow cross   3. one corner sequence, once or twice, never the reverse
export const SWAP = "R U R' U R U2 R' U", CYCLE = "U R U' L' U R' U' L", BACK = "L' U R U' L U R' U'";
const IN = ["F'", 'F', "U' R U", "U L' U'", "U' R' U", "U L U'", 'U2 B U2', "U2 B' U2", 'U2 R U2', "U2 L' U2", 'F2', "F' U' R U"], OUT = ["R'", "U R' U'", "U2 R' U2", "U' R' U"], DOWN = ['D', "D'", 'D2'];
const isTurn = m => !/^[xyz]/.test(m), of = (steps, stage) => steps.filter(s => s.stage === stage);
export function broken(steps) {
  const bad = [], cross = of(steps, 'cross'), all = steps.flatMap(s => s.turn).join(' ');
  // the turns for one edge (a round is one piece), without those of the whole cube
  for (const round of new Set(cross.map(s => s.round))) {
    const row = cross.filter(s => s.round === round).flatMap(s => s.turn).filter(isTurn).join(' ');
    if (!row) continue;
    const ways = [...IN, ...OUT.flatMap(o => IN.slice(0, 3).filter((_, i) => i !== 1).map(i => `${o} ${i}`)), ...DOWN.flatMap(d => ['F2', "F' U' R U"].map(i => `${d} ${i}`))];
    if (!ways.includes(row)) bad.push('step 1, one edge: ' + row);
  }
  for (const s of cross) {
    if (s.turn.filter(isTurn).length > 1) bad.push('step 1: more than one turn on one screen');
    if (s.sequence && s.sequence.length > 1) bad.push('step 1: a row of letters');
    const i = s.acts.findIndex(a => a.move && isTurn(a.move));
    if (i >= 0 && !s.acts.slice(0, i).some(a => typeof a === 'string' || (a.say && !a.move))) bad.push('step 1: a turn without its reason: ' + s.turn);
  }
  if (cross.flatMap(s => s.turn).some(m => 'EMS'.includes(m[0]))) bad.push('step 1: a middle-layer turn');
  if (` ${all} `.includes(` ${BACK} `)) bad.push('the reverse corner sequence');
  const sides = of(steps, 'sides').flatMap(s => s.turn).join(' ').split(SWAP).join(' ').split(' ').filter(Boolean);
  if (sides.some(m => m[0] !== 'U')) bad.push('step 4b: something that is not the swap: ' + sides.join(' '));
  const places = of(steps, 'places').flatMap(s => s.turn).filter(isTurn).join(' ').split(CYCLE), n = places.length - 1;
  if (places.some(x => x.trim()) || n > 3) bad.push('step 5: not the one sequence, or too often');
  for (const s of steps) for (const a of s.acts) if (/clockwise|reverse/.test(a.say || a)) bad.push('a way round is spoken of: ' + (a.say || a));
  return bad;
}
