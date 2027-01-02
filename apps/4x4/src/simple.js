// The two ways. None has a move of its own: each uses a part of the guides' cases.
// One pair flipped (Boaz, 2027-01-02, "the long one is in the advanced section in the guide and in the application"): Beginner the short sequence, Advanced the long one.
// The 3x3 steps: as apps/beginner-3x3/src/simple.js, where the reasons stand: one sequence for one job.
import { simple as simple3 } from './simple3.js';
export const WAYS = ['beginner', 'advanced'];
export function rulesOf({ cases, cases3 }, way) {
  if (!WAYS.includes(way)) throw new Error('no such way: ' + way);
  const long = way === 'advanced', flipped = cases.find(c => c.case === (long ? 'flipped-long' : 'flipped'));
  return { cases: [...cases.filter(c => !c.case.startsWith('flipped')), { ...flipped, case: 'flipped', long }], cases3: long ? cases3 : simple3(cases3) };
}
